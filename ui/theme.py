"""Light and dark themes shared across all platekit widgets."""

from __future__ import annotations

from pathlib import Path

LIGHT = {
    "bg": "#ffffff",
    "panel": "#f3f6fa",
    "card": "#f1f5f9",
    "text": "#192942",
    "dim": "#52647b",
    "grid": "#d5dfea",
    "header_bg": "#ebf0f7",
    "well_empty": "#f3f6fa",
    "well_border": "#d5dfea",
    "selection": "#2563eb",
    "pipet_active": "#f59e0b",
    "qc_ok": "#dcfce7",
    "qc_warn": "#fef3c7",
    "qc_err": "#fee2e2",
}

DARK = {
    "bg": "#1c2431",
    "panel": "#131b26",
    "card": "#222e3e",
    "text": "#e3ebf8",
    "dim": "#a1b1c6",
    "grid": "#344459",
    "header_bg": "#222e3e",
    "well_empty": "#202b3b",
    "well_border": "#344459",
    "selection": "#86b6ff",
    "pipet_active": "#fbbf24",
    "qc_ok": "#14532d",
    "qc_warn": "#713f12",
    "qc_err": "#7f1d1d",
}


def theme(name: str) -> dict:
    return DARK if name == "dark" else LIGHT


def app_qss(dark: bool) -> str:
    p = dict(DARK if dark else LIGHT, assets=Path(__file__).with_name("assets").as_posix())
    return """
    QWidget { color: %(text)s; font-size: 13px; selection-background-color: #215bcb;
              selection-color: white; }
    QMainWindow, QDialog, QMenuBar, QToolBar, QStatusBar, QScrollArea, QScrollArea > QWidget > QWidget,
    QTabWidget, QTabBar { background: %(panel)s; }
    QMenu, QToolTip, QComboBox QAbstractItemView {
        background: %(bg)s; color: %(text)s; border: 1px solid %(grid)s; padding: 4px; }
    QMenu::item { padding: 5px 24px; }
    QMenu::item:selected { background: #215bcb; color: white; }
    QMenuBar::item { padding: 7px 9px; }
    QMenuBar::item:selected, QToolButton:hover, QPushButton:hover { background: %(header_bg)s; }
    QToolBar { padding: 4px 8px; spacing: 3px; border-top: 1px solid %(grid)s; }
    QToolBar::separator { width: 1px; background: %(grid)s; margin: 4px 6px; }
    QToolButton { background: transparent; padding: 5px 7px; border: none; border-radius: 4px; }
    QToolButton#close:hover { background: #e84c55; }
    QToolButton#close:pressed { background: #cf3842; }
    QToolButton#close, QToolButton#minimize, QToolButton#maximize { border-radius: 0; }
    QToolButton:pressed, QPushButton:pressed { background: %(grid)s; }
    QLabel#brand { font-size: 19px; font-weight: bold; padding: 0 12px 0 6px; }
    QLabel#heading { font-size: 16px; font-weight: bold; }
    QLabel#project, QStatusBar, QStatusBar QLabel, QGroupBox QLabel { color: %(dim)s; font-size: 12px; }
    QStatusBar { border-top: 1px solid %(grid)s; }
    QStatusBar::item { border: none; }
    QProgressBar { background: %(grid)s; border: none; border-radius: 3px; }
    QProgressBar::chunk { background: %(selection)s; border-radius: 3px; }
    QTabWidget::pane { border: none; border-top: 1px solid %(grid)s; background: %(panel)s; }
    QTabBar::tab { background: %(panel)s; color: %(dim)s; padding: 8px 15px;
                   border: 1px solid transparent; border-top-left-radius: 5px; border-top-right-radius: 5px; }
    QTabBar::tab:hover { background: %(header_bg)s; }
    QTabBar::tab:selected { background: %(bg)s; color: %(selection)s;
                            border-color: %(grid)s; border-bottom-color: %(bg)s; font-weight: bold; }
    QWidget#canvas { background: %(bg)s; }
    QSplitter::handle { background: %(grid)s; }
    QSplitter::handle:hover { background: %(selection)s; }
    QGroupBox { font-weight: bold; border: none; border-top: 1px solid %(grid)s;
                margin-top: 9px; padding: 13px 3px 4px; }
    QGroupBox::title { subcontrol-origin: margin; left: 0; padding-right: 8px; background: %(panel)s; }
    QScrollArea { border: none; }
    QLineEdit, QAbstractSpinBox, QComboBox, QPlainTextEdit, QTextEdit, QTableView {
        background: %(bg)s; border: 1px solid %(grid)s; border-radius: 4px; padding: 4px 6px; }
    QLineEdit:focus, QAbstractSpinBox:focus, QComboBox:focus, QPlainTextEdit:focus,
    QPushButton:focus, QToolButton:focus { border: 1px solid %(selection)s; }
    QTableView { padding: 0; gridline-color: %(grid)s; alternate-background-color: %(panel)s; }
    QComboBox::drop-down { border: none; width: 22px; }
    QAbstractSpinBox::up-button, QAbstractSpinBox::down-button { border: none; width: 18px; }
    QComboBox::down-arrow, QAbstractSpinBox::down-arrow {
        image: url("%(assets)s/down.svg"); width: 12px; height: 8px; }
    QAbstractSpinBox::up-arrow { image: url("%(assets)s/up.svg"); width: 12px; height: 8px; }
    QScrollBar:vertical { width: 12px; background: %(panel)s; margin: 0; }
    QScrollBar::handle:vertical { background: %(grid)s; min-height: 28px; border-radius: 4px; margin: 2px; }
    QScrollBar::handle:vertical:hover { background: %(dim)s; }
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
    QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical { background: transparent; }
    QHeaderView::section, QTableCornerButton::section {
        background: %(header_bg)s; color: %(text)s; border: none; padding: 5px; font-size: 12px; }
    QPushButton { background: %(bg)s; border: 1px solid %(grid)s; border-radius: 4px; padding: 6px 10px; }
    QPushButton#primaryBtn { background: #215bcb; color: white; border-color: #215bcb; font-weight: bold; }
    QPushButton#primaryBtn:hover { background: #194aa8; }
    QPushButton#primaryBtn:focus { border-color: %(text)s; }
    QWidget:disabled { color: %(dim)s; }
    """ % p
