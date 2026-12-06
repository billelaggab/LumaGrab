"""شارة نوع المحتوى (فيديو / ريلز / صوت / رابط مباشر).
التنسيق كامل عبر QSS (objectName) ليتكيّف تلقائيًا مع المظهر الفاتح/الداكن.
"""

from __future__ import annotations

from typing import Optional

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel

from app.models.download_task import VideoKind


KIND_TEXT = {
    VideoKind.VIDEO: "Video",
    VideoKind.REEL: "Reel",
    VideoKind.AUDIO: "Audio",
    VideoKind.DIRECT: "Direct",
}


class KindBadge(QLabel):
    """شارة صغيرة تُظهر نوع المحتوى."""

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
        self.set_kind(kind, text)

    def set_kind(self, kind: VideoKind, text: Optional[str] = None) -> None:
        display_text = text or KIND_TEXT.get(kind, "Video")
        self.setText(display_text)
