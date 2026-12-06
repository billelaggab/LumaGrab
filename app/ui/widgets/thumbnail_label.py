"""مكون عرض الصورة المصغرة مع تحميل كسول وصورة مؤقتة.
يدعم نسبة عرض لارتفاع 16:9 للفيديو العادي و 9:16 للريلز/الشورتس.
"""

from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QLabel

from app.core.thumbnail_cache import ThumbnailCache
from app.models.download_task import VideoKind


# مراجع حيّة للخيوط الجارية حتى لا يجمعها جامع القمامة قبل انتهائها،
# ولا نُعلّقها بالودجت لأنه قد يُحذف أثناء التحميل (إلغاء/مسح القائمة).
_LIVE_LOADERS: set["ThumbnailLoader"] = set()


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
    """ Label يعرض الصورة المصغرة، يحملها كسولاً عند تزويد رابط.
    يضبط الأبعاد تلقائياً حسب نوع المحتوى:
    - Video: 16:9 (عرض > ارتفاع)
    - Reel: 9:16 (ارتفاع > عرض)
    """

    # نسبة العرض للارتفاع لكل نوع
    ASPECT_RATIOS = {
        VideoKind.VIDEO: (16, 9),
        VideoKind.REEL: (9, 16),
        VideoKind.AUDIO: (1, 1),
        VideoKind.DIRECT: (16, 9),
    }

    def __init__(
        self,
        cache: ThumbnailCache,
        kind: VideoKind = VideoKind.VIDEO,
        base_size: int = 160,  # الحجم الأساسي للعرض (للفيديو) أو الارتفاع (للريلز)
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.cache = cache
        self._kind = kind
        self._base_size = base_size
        self._url: str | None = None
        self._loader: ThumbnailLoader | None = None

        # حساب الأبعاد حسب النسبة
        self._width, self._height = self._calculate_size(base_size, kind)
        self.setFixedSize(self._width, self._height)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setScaledContents(False)  # نتحكم في التحجيم يدويًا للحفاظ على النسبة
        # التنسيق عبر QSS (objectName) — يتكيّف مع المظهر الفاتح/الداكن
        self.setObjectName("thumb")
        self._show_placeholder()

    def _calculate_size(self, base_size: int, kind: VideoKind) -> tuple[int, int]:
        """يحسب العرض والارتفاع بناءً على الحجم الأساسي ونوع المحتوى."""
        w_ratio, h_ratio = self.ASPECT_RATIOS.get(kind, (16, 9))

        if kind == VideoKind.REEL:
            # للريلز: القاعدة هي الارتفاع، نحسب العرض
            height = base_size
            width = int(base_size * w_ratio / h_ratio)
        else:
            # للفيديو/الصوت/الرابط المباشر: القاعدة هي العرض، نحسب الارتفاع
            width = base_size
            height = int(base_size * h_ratio / w_ratio)

        return width, height

    def set_kind(self, kind: VideoKind) -> None:
        """يغيّر نوع المحتوى ويحدث الأبعاد."""
        if kind != self._kind:
            self._kind = kind
            self._width, self._height = self._calculate_size(self._base_size, kind)
            self.setFixedSize(self._width, self._height)
            # إعادة تحميل الصورة بالأبعاد الجديدة إذا كانت موجودة
            if self._url:
                self.set_url(self._url)

    def _show_placeholder(self) -> None:
        self.clear()
        self.setText("🖼")

    def set_url(self, url: str | None) -> None:
        """يحدد رابط الصورة ويبدأ التحميل الكسول."""

        # تجاهل الطلبات المتكررة لنفس الرابط (يُستدعى refresh كثيراً أثناء التقدم)
        if url == self._url:
            return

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
        loader = ThumbnailLoader(self.cache, url)
        loader.loaded.connect(self._on_loaded)
        _LIVE_LOADERS.add(loader)

        def _cleanup(l=loader) -> None:
            _LIVE_LOADERS.discard(l)
            l.deleteLater()

        # تحرير الخيط بعد انتهائه حتى لا تتراكم الكائنات مع كل تحديث
        loader.finished.connect(_cleanup)
        self._loader = loader
        loader.start()

    def _on_loaded(self, url: str, path: Path) -> None:
        if url == self._url:
            self._set_pixmap(path)

    def _set_pixmap(self, path: Path) -> None:
        pixmap = QPixmap(str(path))
        if not pixmap.isNull():
            # تحجيم مع الحفاظ على نسبة العرض للارتفاع
            scaled = pixmap.scaled(
                self._width, self._height,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
            self.setPixmap(scaled)