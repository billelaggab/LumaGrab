"""مكون عرض الصورة المصغرة مع تحميل كسول وصورة مؤقتة."""

from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QLabel

from app.core.thumbnail_cache import ThumbnailCache


class ThumbnailLoader(QThread):
    """خيط تحميل صورة مصغرة واحد."""

    loaded = Signal(str, Path)  # url, path

    def __init__(self, cache: ThumbnailCache, url: str, parent=None) -> None:
        super().__init__(parent)
        self.cache = cache
        self.url = url

    def run(self) -> None:
        path = self.cache.download(self.url)
        if path:
            self.loaded.emit(self.url, path)


class ThumbnailLabel(QLabel):
    """ Label يعرض الصورة المصغرة، يحملها كسولاً عند تزويد رابط."""

    def __init__(self, cache: ThumbnailCache, size: int = 90, parent=None) -> None:
        super().__init__(parent)
        self.cache = cache
        self._size = size
        self._url: str | None = None
        self._loader: ThumbnailLoader | None = None
        self.setFixedSize(size, size)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setScaledContents(True)
        self.setStyleSheet("border-radius: 8px; background: #333333;")
        self._show_placeholder()

    def _show_placeholder(self) -> None:
        self.clear()
        self.setText("🖼")

    def set_url(self, url: str | None) -> None:
        """يحدد رابط الصورة ويبدأ التحميل الكسول."""

        self._url = url
        if not url:
            self._show_placeholder()
            return

        # التحقق من الكاش
        cached = self.cache.get(url)
        if cached:
            self._set_pixmap(cached)
            return

        self._show_placeholder()
        self._loader = ThumbnailLoader(self.cache, url)
        self._loader.loaded.connect(self._on_loaded)
        self._loader.start()

    def _on_loaded(self, url: str, path: Path) -> None:
        if url == self._url:
            self._set_pixmap(path)

    def _set_pixmap(self, path: Path) -> None:
        pixmap = QPixmap(str(path))
        if not pixmap.isNull():
            self.setPixmap(pixmap.scaled(
                self._size, self._size,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            ))