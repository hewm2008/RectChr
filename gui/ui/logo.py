from functools import lru_cache
from pathlib import Path as _Path

from PySide6.QtCore import QByteArray, QRectF, Qt
from PySide6.QtGui import QIcon, QPainter, QPixmap
from PySide6.QtSvg import QSvgRenderer

_LOGO_FILE = _Path(__file__).resolve().parent.parent.parent / "doc" / "RectChr_logo.svg"
LOGO_SVG = _LOGO_FILE.read_text(encoding="utf-8")
# Square app/taskbar icon: a standalone emblem so it never depends on where the
# wordmark sits inside the horizontal logo SVG.
_ICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 86 86">
  <rect x="6.5" y="6.5" width="73" height="73" rx="16" ry="16" fill="#f4fafa" stroke="#0b8f87" stroke-width="3"/>
  <rect x="19.5" y="25" width="24.3" height="8" rx="2.2" fill="#c72470"/>
  <rect x="19.5" y="39" width="45" height="8" rx="2.2" fill="#49418b"/>
  <rect x="19.5" y="53" width="33.4" height="8" rx="2.2" fill="#0b9b91"/>
</svg>
"""


def logo_pixmap(square=False, size=64):
    source = _ICON_SVG if square else LOGO_SVG
    renderer = QSvgRenderer(QByteArray(source.encode("utf-8")))
    if not renderer.isValid():
        raise ValueError("Invalid RectChr logo SVG")
    if square:
        pixmap = QPixmap(size, size)
        pixmap.fill(Qt.transparent)
    else:
        pixmap = QPixmap(538, 172)
        pixmap.fill(Qt.white)
    painter = QPainter(pixmap)
    try:
        renderer.render(painter, QRectF(pixmap.rect()))
    finally:
        painter.end()
    if not square:
        pixmap.setDevicePixelRatio(2)
    return pixmap


@lru_cache(maxsize=1)
def application_icon():
    icon = QIcon()
    for size in (16, 24, 32, 48, 64, 128, 256):
        icon.addPixmap(logo_pixmap(square=True, size=size))
    return icon
