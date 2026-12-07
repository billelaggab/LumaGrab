"""شارة نوع المحتوى (فيديو / ريلز / صوت / رابط مباشر).
التنسيق كامل عبر QSS (objectName) ليتكيّف تلقائيًا مع المظهر الفاتح/الداكن،
ونص الشارة يبدأ بأيقونة QtAwesome تُعاد تلوينها عند تبديل المظهر.
"""

from __future__ import annotations

from typing import Optional

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel

from app.models.download_task import VideoKind
from app.ui import icons

KIND_TEXT = {
    VideoKind.VIDEO: "Video",
    VideoKind.REEL: "Reel",
    VideoKind.AUDIO: "Audio",
    VideoKind.DIRECT: "Direct",
}

# أيقونة QtAwesome لكل نوع محتوى
KIND_ICONS = {
    VideoKind.VIDEO: "fa6s.video",
    VideoKind.REEL: "fa6s.mobile-screen",
    VideoKind.AUDIO: "fa6s.music",
    VideoKind.DIRECT: "fa6s.link",
}

_ICON_SIZE = 10  # قطر أيقونة الشارة (أصغر من خط النص بمقدار يسير)


class KindBadge(QLabel):
    """شارة صغيرة تُظهر نوع المحتوى مع أيقونته."""

    def __init__(
        self,
        kind: VideoKind,
        text: Optional[str] = None,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.setObjectName("kindBadge")
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setFixedHeight(22)
        self.setMinimumWidth(56)
        self._kind = kind
        self.set_kind(kind, text)
        # لون الأيقونة يتبع المظهر ← نعيد تركيب نص الشارة عند تبديله
        icons.notifier.refreshed.connect(self._render)

    def set_kind(self, kind: VideoKind, text: Optional[str] = None) -> None:
        self._kind = kind
        self._text = text or KIND_TEXT.get(kind, "Video")
        # قارئ الشاشة يسمع النص الخام لا وسم الصورة
        self.setAccessibleName(self._text)
        self._render()

    def _render(self) -> None:
        icon_html = icons.rich_icon(
            KIND_ICONS.get(self._kind, "fa6s.video"), "subtle", _ICON_SIZE
        )
        self.setText(f"{icon_html} {self._text}" if icon_html else self._text)
