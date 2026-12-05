"""شارة نوع المحتوى (فيديو / ريلز / صوت / رابط مباشر)."""

from __future__ import annotations

from typing import Optional

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel

from app.models.download_task import VideoKind
from app.ui.styles.tokens import resolve_token, get_theme_dict, SPACING, RADIUS, TYPOGRAPHY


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
        display_text = text or KIND_TEXT.get(kind, "Video")
        self.setText(display_text)

        theme = get_theme_dict("light")  # will be resolved at runtime by ThemeManager
        text_color = resolve_token("accent_text", theme)

        radius = RADIUS["full"]  # 9999 → fully rounded pill shape
        font_size = TYPOGRAPHY["size"]["xs"]
        font_weight = TYPOGRAPHY["weight"]["bold"]
        padding_h = SPACING["xs"]  # 4
        padding_v = 2

        self.setStyleSheet(
            f"border-radius: {radius}px; "
            f"background: rgba(245, 183, 0, 0.15); "
            f"color: {text_color}; "
            f"font-size: {font_size}px; "
            f"font-weight: {font_weight}; "
            f"padding: {padding_v}px {padding_h}px;"
        )