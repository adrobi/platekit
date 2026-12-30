"""Small vector symbols rendered at Qt's standard icon sizes."""

from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon, QPainter, QPixmap
from PySide6.QtSvg import QSvgRenderer

_PATHS = {
    "minimize": "M4 12h16",
    "maximize": "M5 5h14v14H5Z",
    "restore": "M4 8h12v12H4Z M8 8V4h12v12h-4",
    "close": "M5 5l14 14M19 5 5 19",
    "new": "M5 3h10l4 4v14H5Z M12 9v8m-4-4h8",
    "open": "M3 19V5h7l3 3h7v3 M3 19l3-8h16l-3 8Z",
    "save": "M4 3h13l4 4v14H4Z M8 3v6h8V3 M8 21v-8h9v8",
    "undo": "M9 5l-6 6 6 6 M3 11h11q7 0 7 8",
    "redo": "M15 5l6 6-6 6 M21 11H10q-7 0-7 8",
    "clear": "M9 19l-6-6L14 2l7 7-10 10H9Zm-2-10 7 7m-4 3h11",
    "pipetting": "M13 6l5 5M14 7l4-4q3-1 3 3l-4 4 M14 8 4 18l-1 3 4-1 10-10",
    "exp_xlsx": "M3 4h18v16H3ZM3 10h18M3 15h18M10 10v10",
    "exp_bench": "M5 2h14v20H5ZM9 7h6M9 12h6M9 17h4",
    "grid": "M3 3h18v18H3ZM9 3v18M15 3v18M3 9h18M3 15h18",
    "mix": "M9 3h6M10 3v7L4 19q-1 2 2 2h12q3 0 2-2l-6-9V3M8 14h8",
    "drop": "M12 2C10 6 5 10 5 14a7 7 0 0 0 14 0C19 10 14 6 12 2ZM9 14q0 3 3 3",
    "export": "M3 13v7h18v-7M12 3v12M7 8l5-5 5 5",
    "moon": "M20 15A9 9 0 0 1 9 4a9 9 0 1 0 11 11Z",
    "sun": "M17 12a5 5 0 1 1-10 0 5 5 0 1 1 10 0M12 1v2m0 18v2M1 12h2m18 0h2M4 4l2 2m12 12 2 2M4 20l2-2M18 6l2-2",
    "copy": "M8 8h13v13H8ZM4 16H3V3h13v1",
    "paste": "M8 5H4v16h16V5h-4M8 3h8v4H8ZM8 12h8m-8 4h6",
    "plus": "M4 12h16M12 4v16",
    "minus": "M4 12h16",
    "check": "M4 12l5 5L20 6",
    "sync": "M4 10a8 8 0 0 1 15-2l1 2m-5 0h5V5M20 14a8 8 0 0 1-15 2l-1-2m5 0H4v5",
}


def icon(name: str, color: str = "currentColor") -> QIcon:
    if name == "logo":
        body = '<rect width="24" height="24" rx="6" fill="#215bcb"/>'
        for x in (6, 12, 18):
            for y in (6, 12, 18):
                opacity = 0.55 if x == 18 else 1
                body += f'<circle cx="{x}" cy="{y}" r="2" fill="white" opacity="{opacity}"/>'
    else:
        body = (f'<path d="{_PATHS[name]}" stroke="{color}" stroke-width="1.8" '
                'stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">{body}</svg>'
    renderer = QSvgRenderer(svg.encode())
    result = QIcon()
    for size in (16, 20, 24, 32, 48, 64, 128):
        pixmap = QPixmap(size, size)
        pixmap.fill(Qt.GlobalColor.transparent)
        with QPainter(pixmap) as painter:
            renderer.render(painter)
        result.addPixmap(pixmap)
    return result
