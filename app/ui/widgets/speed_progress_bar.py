"""شريط تقدم مع عرض السرعة والنسبة."""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QProgressBar, QVBoxLayout, QWidget

from app.utils.helpers import format_bytes, format_speed


class SpeedProgressBar(QWidget):
    """مكوّن مركب: شريط progress + نص السرعة والنسبة."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(2)

        self.bar = QProgressBar(self)
        self.bar.setTextVisible(False)
        self.bar.setFixedHeight(8)

        self.label = self._create_label("0%")
        layout.addWidget(self.bar)
        layout.addWidget(self.label)

    def _create_label(self, text: str):
        from PySide6.QtWidgets import QLabel
        lbl = QLabel(text)
        lbl.setAlignment(Qt.AlignmentFlag.AlignRight)
        lbl.setStyleSheet("font-size: 11px; color: #6B6B6B;")
        return lbl

    def _ensure_determinate(self) -> None:
        # بعد set_indeterminate يصبح المدى (0,0)؛ يجب إعادة ضبطه قبل عرض قيمة
        if self.bar.maximum() == 0 and self.bar.minimum() == 0:
            self.bar.setRange(0, 100)

    def set_value(self, percent: float) -> None:
        self._ensure_determinate()
        self.bar.setValue(int(percent))
        self.label.setText(f"{percent:.0f}%")

    def set_info(self, percent: float, speed: float, downloaded: int, total: int) -> None:
        self._ensure_determinate()
        self.bar.setValue(int(percent))
        speed_text = format_speed(speed)
        size_text = f"{format_bytes(downloaded)} / {format_bytes(total)}"
        self.label.setText(f"{percent:.0f}%  ·  {speed_text}  ·  {size_text}")

    def set_indeterminate(self, text: str = "") -> None:
        self.bar.setRange(0, 0)
        self.label.setText(text or "…")