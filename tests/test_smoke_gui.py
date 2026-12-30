"""GUI smoke tests: run Qt offscreen, no display required."""

from __future__ import annotations

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest


@pytest.fixture(scope="module")
def qapp():
    from PySide6.QtWidgets import QApplication

    return QApplication.instance() or QApplication([])


@pytest.fixture(autouse=True)
def no_config_writes(monkeypatch):
    monkeypatch.setattr("ui.main_window.save_config", lambda *a, **k: None)


def test_entry_point_importable():
    from plate_cli import main
    from ui.main_window import MainWindow, run

    assert callable(main)
    assert callable(run)
    assert MainWindow is not None


def test_main_window_renders_and_switches_tabs(qapp):
    from plate_core.sessions import AppConfig
    from ui.main_window import MainWindow

    win = MainWindow(AppConfig(language="ru", theme="dark"))
    win.show()
    assert len(win.plate.occupied_wells()) == 48

    # Switch across all tabs and ensure offscreen rendering works
    for tab_idx in range(win.tabs.count()):
        win.tabs.setCurrentIndex(tab_idx)
        assert not win.grab().isNull()

    # Switch language and theme
    win.switch_language("en")
    win.apply_theme(False)
    assert not win.grab().isNull()

    # Smart Fill via MainWindow handler
    win._on_smart_fill(
        {
            "samples_text": "S1; 35.0\nS2; 12.0",
            "assays_text": "Gene1",
            "replicates": 2,
            "direction": "row",
            "include_ntc": True,
            "include_pos": False,
            "start_selected": False,
        }
    )
    assert len(win.plate.occupied_wells()) == 6
    win.undo_edit()
    assert len(win.plate.occupied_wells()) == 48
    win.close()


def test_pipetting_dialog_stepping(qapp):
    from plate_core.editing import build_demo_plate
    from plate_core.normalization import NormalizationConfig
    from plate_core.presets import builtin_recipes
    from ui.pipetting_dialog import PipettingDialog

    plate = build_demo_plate()
    recipe = builtin_recipes()["pcr_standard"]
    dlg = PipettingDialog(plate, recipe, NormalizationConfig())
    dlg.show()
    assert len(dlg.steps) == 48
    dlg.next_step()
    assert dlg.current_idx == 1
    dlg.prev_step()
    assert dlg.current_idx == 0

    # Switch to column-wise multichannel mode
    dlg.mode_combo.setCurrentIndex(1)
    assert len(dlg.steps) == 12
    assert not dlg.grab().isNull()
    dlg.close()


def test_compact_designer(qapp):
    from PySide6.QtCore import Qt
    from PySide6.QtTest import QTest

    from plate_core.sessions import AppConfig
    from ui.main_window import MainWindow

    win = MainWindow(AppConfig(language="ru", theme="light", color_mode="role"))
    win.resize(1024, 660)
    win.show()
    qapp.processEvents()
    assert not win.windowIcon().isNull()
    assert all(not win.tabs.tabIcon(i).isNull() for i in range(4))
    assert win.color_combo.currentData() == win.plate_widget.color_mode == "role"
    assert win.occupancy.value() == 48
    assert win.occupancy.maximum() == 96
    assert win.inspector.widget().width() <= win.inspector.viewport().width()

    grid = win.plate_widget
    point = grid._well_rect(1, 2).center().toPoint()
    QTest.mouseClick(grid, Qt.MouseButton.LeftButton, pos=point)
    assert "B3" in win.selection_label.text()
    assert win.inspector.sample_edit.text() == win.plate.get_well(1, 2).sample
    win.theme_button.click()
    assert win.act_dark_theme.isChecked()
    assert grid.theme_name == "dark"
    win.switch_language("en")
    assert win.theme_button.text() == "Light"
    win.act_dark_theme.trigger()
    assert grid.theme_name == "light"
    assert win.theme_button.text() == "Dark"
    assert grid.selected_coords == {(1, 2)}
    win.close()


def test_title_menu_and_resize_handles(qapp):
    from PySide6.QtCore import QPoint, Qt
    from PySide6.QtTest import QTest

    from plate_core.sessions import AppConfig
    from ui.main_window import MainWindow
    from ui.window_frame import ResizeGrip

    win = MainWindow(AppConfig(language="ru", theme="light"))
    win.show()
    qapp.processEvents()
    bar = win.title_menu
    assert win.windowFlags() & Qt.WindowType.FramelessWindowHint
    grips = win.findChildren(ResizeGrip)
    assert len(grips) == 8
    for grip in grips:
        assert win.childAt(grip.geometry().center()) is grip

    pos = QPoint(bar.actionGeometry(win.menu_help.menuAction()).right() + 30, 16)
    QTest.mouseDClick(bar, Qt.MouseButton.LeftButton, pos=pos)
    qapp.processEvents()
    assert win.isMaximized()
    assert all(not grip.isVisible() for grip in grips)
    assert bar.buttons["maximize"].toolTip() == "Восстановить"
    bar.buttons["maximize"].click()
    qapp.processEvents()
    assert not win.isMaximized()
    assert all(grip.isVisible() for grip in grips)
    bar.buttons["minimize"].click()
    assert win.isMinimized()
    win.showNormal()
    bar.buttons["close"].click()
    assert not win.isVisible()


def test_pipetting_progress_counts_confirmed_steps(qapp):
    from plate_core.editing import build_demo_plate
    from plate_core.models import Plate
    from plate_core.normalization import NormalizationConfig
    from plate_core.presets import builtin_recipes
    from ui.pipetting_dialog import PipettingDialog

    dlg = PipettingDialog(build_demo_plate(), builtin_recipes()["pcr_standard"], NormalizationConfig())
    bar = dlg.progress_bar
    assert not bar.isTextVisible() and bar.height() == 6
    for mode in range(dlg.mode_combo.count()):
        dlg.mode_combo.setCurrentIndex(mode)
        total = len(dlg.steps)
        assert bar.value() == 0 and bar.maximum() == total
        for i in range(total):
            assert bar.value() == i
            assert dlg.progress_label.text().endswith(f"  {100 * i // total} %")
            dlg.next_step()
        assert bar.value() == total
        assert dlg.progress_label.text().endswith("100 %")
        dlg.prev_step()
        assert bar.value() == total - 1
        dlg.reset_steps()
        assert bar.value() == 0
    dlg.plate = Plate()
    dlg._rebuild_steps()
    assert bar.value() == 0 and bar.maximum() == 1
    assert dlg.progress_label.text().endswith("  0 %")
    dlg.close()
