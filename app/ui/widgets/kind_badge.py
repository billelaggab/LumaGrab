"""شارة نوع المحتوى (فيديو / ريلز / صوت / رابط مباشر)."""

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
        kind: VideoKind = VideoKind.VIDEO,
        text: Optional[str] = None,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setFixedHeight(22)
        self.setMinimumWidth(56)
        self.set_kind(kind, text)

    def set_kind(self, kind: VideoKind, text: Optional[str] = None) -> None:
        self.setText(text or KIND_TEXT.get(kind, "Video"))
        self.setStyleSheet(
            "border-radius: 11px; background: rgba(245, 183, 0, 0.15); "
            "color: #F5B700; font-size: 11px; font-weight: bold; "
            "padding: 0 8px;"
        )
