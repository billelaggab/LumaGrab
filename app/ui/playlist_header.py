"""بطاقة قائمة التشغيل: فسيفساء 4 صور مصغرة + عدّاد + تقدم إجمالي + طي.

تظهر بصف مستقل في طابور التحميل فوق فيديوهات القائمة، وتجمعها عند
الطي (إخفاء صفوف الأبناء) أو تكشفها عند النقر.
"""

from __future__ import annotations

from typing import Optional

from PySide6.QtCore import QEvent, Qt, Signal
from PySide6.QtWidgets import (
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from app.core.thumbnail_cache import ThumbnailCache
from app.i18n.translator import Translator
from app.models.download_task import VideoKind
from app.ui import icons
from app.ui.styles.tokens import SPACING, ICON_SIZE
from app.ui.widgets.speed_progress_bar import SpeedProgressBar
from app.ui.widgets.thumbnail_label import ThumbnailLabel


class PlaylistHeader(QWidget):
    """رأس بطاقة قائمة التشغيل القابلة للطي."""

    toggle_requested = Signal(str)  # playlist_id

    TILE_SIZE = 64  # عرض بلاطة الصورة المصغرة داخل الفسيفساء

    def __init__(
        self,
        playlist_id: str,
        title: str,
        translator: Translator,
        cache: ThumbnailCache,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.playlist_id = playlist_id
        self.translator = translator
        self.cache = cache
        self._expanded = True
        self._tile_urls: list[Optional[str]] = [None, None, None, None]

        self.setMinimumHeight(96)
        self.setObjectName("playlistHeader")
        # ضروري ليرسم QSS الخلفية والحدود على QWidget مخصص
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        main = QHBoxLayout(self)
        main.setContentsMargins(
            SPACING["md"], SPACING["sm"], SPACING["md"], SPACING["sm"]
        )
        main.setSpacing(SPACING["md"])

        # فسيفساء 2×2 من صور الحلقات الأربع الأولى (رمز "مجلد")
        mosaic_host = QWidget()
        grid = QGridLayout(mosaic_host)
        grid.setContentsMargins(0, 0, 0, 0)
        grid.setSpacing(2)
        self.tiles: list[ThumbnailLabel] = []
        for i in range(4):
            tile = ThumbnailLabel(
                self.cache, kind=VideoKind.VIDEO, base_size=self.TILE_SIZE
            )
            grid.addWidget(tile, i // 2, i % 2)
            self.tiles.append(tile)
        main.addWidget(mosaic_host, 0, Qt.AlignmentFlag.AlignVCenter)

        # النصوص والتقدم
        body = QVBoxLayout()
        body.setSpacing(SPACING["xs"])
        self.title_label = QLabel()
        self.title_label.setObjectName("itemTitle")
        self.title_label.setWordWrap(False)
        body.addWidget(self.title_label)
        self.meta_label = QLabel()
        self.meta_label.setObjectName("itemMeta")
        body.addWidget(self.meta_label)
        self.progress = SpeedProgressBar()
        body.addWidget(self.progress)
        main.addLayout(body, 1)

        # زر الطي/الكشف
        self.toggle_btn = QPushButton()
        self.toggle_btn.setObjectName("iconButton")
        self.toggle_btn.setFixedSize(26, 26)
        self.toggle_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.toggle_btn.clicked.connect(self._on_toggle_clicked)
        main.addWidget(self.toggle_btn, 0, Qt.AlignmentFlag.AlignVCenter)

        self.set_title(title)
        self._apply_direction()
        self.set_state(total=0, done=0, failed=0, percent=0.0, expanded=True)

    # ------------------------------------------------------------------
    # المحتوى
    # ------------------------------------------------------------------
    def set_title(self, title: str) -> None:
        self._full_title = title or ""
        self._render_title()
        self.title_label.setToolTip(self._full_title)

    def add_thumbnail(self, url: Optional[str]) -> None:
        """يملأ أول بلاطة فارغة بالصورة المصغرة التالية."""

        if not url:
            return
        for i, tile in enumerate(self.tiles):
            if self._tile_urls[i] is None:
                self._tile_urls[i] = url
                tile.set_url(url)
                return

    def set_state(
        self,
        *,
        total: int,
        done: int,
        failed: int,
        percent: float,
        expanded: bool,
    ) -> None:
        """يحدّث العدّاد وشريط التقدم وسهم الطي."""

        parts = [
            self.translator.tr_plural("playlist.items", total),
            self.translator.tr("playlist.progress", done=done, total=total),
        ]
        if failed:
            parts.append(self.translator.tr("playlist.failed", n=failed))
        self.meta_label.setText("  ·  ".join(parts))

        self.progress.set_value(float(percent))

        if expanded != self._expanded:
            self._expanded = expanded
        self._render_toggle_icon(expanded)
        key = "playlist.collapse" if expanded else "playlist.expand"
        tip = self.translator.tr(key)
        self.toggle_btn.setToolTip(tip)
        self.toggle_btn.setAccessibleName(tip)

    # ------------------------------------------------------------------
    # السلوك
    # ------------------------------------------------------------------
    @property
    def expanded(self) -> bool:
        return self._expanded

    def _render_toggle_icon(self, expanded: bool) -> None:
        """سهم الطي: لأسفل حين مكشف، ونحو بداية السطر حين مطوي (يتبع RTL)."""

        rtl = self.layoutDirection() == Qt.LayoutDirection.RightToLeft
        if expanded:
            name = "fa6s.chevron-down"
        else:
            name = "fa6s.chevron-left" if rtl else "fa6s.chevron-right"
        icons.set_button_icon(self.toggle_btn, name, "subtle", size=ICON_SIZE["md"])

    def _on_toggle_clicked(self) -> None:
        self.toggle_requested.emit(self.playlist_id)

    def _render_title(self) -> None:
        """يقطع العنوان الطويل بنقاط حسب العرض المتاح."""

        full = self._full_title
        width = self.title_label.width()
        if width <= 0:
            self.title_label.setText(full)
            return
        metrics = self.title_label.fontMetrics()
        self.title_label.setText(
            metrics.elidedText(full, Qt.TextElideMode.ElideRight, max(80, width - 4))
        )

    def _apply_direction(self) -> None:
        rtl = self.layoutDirection() == Qt.LayoutDirection.RightToLeft
        alignment = (
            (Qt.AlignmentFlag.AlignRight if rtl else Qt.AlignmentFlag.AlignLeft)
            | Qt.AlignmentFlag.AlignVCenter
        )
        self.title_label.setAlignment(alignment)
        self.meta_label.setAlignment(alignment)

    def changeEvent(self, event: QEvent) -> None:
        if event.type() == QEvent.Type.LayoutDirectionChange:
            self._apply_direction()
            self._render_toggle_icon(self._expanded)
        super().changeEvent(event)

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self._render_title()
