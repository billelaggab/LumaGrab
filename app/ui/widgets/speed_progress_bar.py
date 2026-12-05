"""شريط تقدم مع سطر إحصاءات: النسبة والسرعة والحجم والوقت المتبقي."""

from __future__ import annotations

from PySide6.QtCore import QEvent, Qt
from PySide6.QtWidgets import QLabel, QProgressBar, QVBoxLayout, QWidget

from app.ui.styles.tokens import SPACING, RADIUS, TYPOGRAPHY
from app.utils.helpers import format_bytes, format_seconds, format_speed


class SpeedProgressBar(QWidget):
    """مكوّن مركب: شريط progress + نص الإحصاءات."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(SPACING["xs"])

        self.bar = QProgressBar(self)
        self.bar.setObjectName("itemProgress")
        self.bar.setTextVisible(False)
        self.bar.setFixedHeight(SPACING["xs"])
        self.bar.setRange(0, 100)
        self.bar.setInvertedAppearance(
            self.layoutDirection() == Qt.LayoutDirection.RightToLeft
        )

        self.label = QLabel("0%")
        self.label.setObjectName("itemStats")
        self.label.setStyleSheet(
            f"font-size: {TYPOGRAPHY['size']['xs']}px; "
            f"font-weight: {TYPOGRAPHY['weight']['medium']};"
        )
        self._apply_direction()

        layout.addWidget(self.bar)
        layout.addWidget(self.label)

    def _apply_direction(self) -> None:
        rtl = self.layoutDirection() == Qt.LayoutDirection.RightToLeft
        self.bar.setInvertedAppearance(rtl)
        self.label.setAlignment(
            (Qt.AlignmentFlag.AlignRight if rtl else Qt.AlignmentFlag.AlignLeft)
            | Qt.AlignmentFlag.AlignVCenter
        )

    def changeEvent(self, event: QEvent) -> None:
        # في RTL يبدأ التقدم من اليمين وتُحاذى الإحصاءات يمينًا
        if event.type() == QEvent.Type.LayoutDirectionChange:
            self._apply_direction()
        super().changeEvent(event)

    def _ensure_determinate(self) -> None:
        # بعد set_indeterminate يصبح المدى (0,0)؛ يجب إعادة ضبطه قبل عرض قيمة
        if self.bar.maximum() == 0 and self.bar.minimum() == 0:
            self.bar.setRange(0, 100)

    def set_value(self, percent: float) -> None:
        self._ensure_determinate()
        self.bar.setValue(int(percent))
        self.label.setText(f"{percent:.0f}%")

    def set_info(
        self,
        percent: float,
        speed: float,
        downloaded: int,
        total: int,
        eta: int = 0,
    ) -> None:
        """يعرض النسبة والسرعة والحجم، ويُخفي ما ليس متاحًا."""

        self._ensure_determinate()
        self.bar.setValue(int(percent))

        parts = [f"{percent:.0f}%"]
        if speed and speed > 0:
            parts.append(format_speed(speed))
        if total and total > 0:
            parts.append(f"{format_bytes(downloaded)} / {format_bytes(total)}")
        if eta and eta > 0:
            parts.append(f"ETA {format_seconds(eta)}")
        self.label.setText("  ·  ".join(parts))

    def set_message(self, text: str) -> None:
        """يستبدل سطر الإحصاءات برسالة حالة (فشل/إلغاء)."""

        self.label.setText(text)

    def set_indeterminate(self, text: str = "") -> None:
        self.bar.setRange(0, 0)
        self.label.setText(text or "…")