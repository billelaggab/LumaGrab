"""حقل إدخال بأيقونة داخلية على جهة بداية النص (رابط، بحث، مجلد ...).

الحقل عادي QLineEdit؛ الأيقونة تسمية طفلة تُوضع قبل بداية النص حسب
اتجاه الواجهة (RTL/LTR) ويُوسَع هامش النص بمقدارها حتى لا تتداخل.
"""

from __future__ import annotations

from PySide6.QtCore import QEvent, Qt
from PySide6.QtWidgets import QLabel, QLineEdit

from app.ui import icons

_ICON_SIZE = 14  # قطر الأيقونة داخل الحقل
_GAP = 4         # المسافة بين الأيقونة والنص
_PAD = 8         # حشو القالب الأفقي (base.qss.tpl: QLineEdit { padding: 0 8px })


class IconLineEdit(QLineEdit):
    """QLineEdit مع أيقونة داخلية ثابتة."""

    def __init__(
        self,
        icon_name: str = "",
        icon_role: str = "muted",
        text: str = "",
        parent=None,
    ) -> None:
        super().__init__(text, parent)
        self._icon_name = icon_name
        self._icon_role = icon_role

        self._icon_label = QLabel(self)
        self._icon_label.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents, True
        )

        if icon_name:
            self.set_icon(icon_name, icon_role)
        else:
            self._icon_label.hide()
            self._position_icon()

    # ------------------------------------------------------------------
    # الأيقونة
    # ------------------------------------------------------------------
    def set_icon(self, name: str, role: str = "muted") -> None:
        """يغيّر أيقونة الحقل (وتُسجَّل لإعادة التلوين مع المظهر)."""

        self._icon_name = name
        self._icon_role = role
        icons.set_label_icon(self._icon_label, name, role, size=_ICON_SIZE)
        self._icon_label.show()
        self._position_icon()

    def _position_icon(self) -> None:
        """يضع الأيقونة عند حافة المحتوى ويُوسّع هامش النص بمقدارها.

        لا يعتمد على cursorRect لأنه يعطي موضع النص الخاطئ في RTL؛
        الحساب هندسي من حشو القالب (QSS: padding 0 8px على QLineEdit).
        """

        rtl = self.layoutDirection() == Qt.LayoutDirection.RightToLeft
        if not self._icon_name:
            self.setTextMargins(0, 0, 0, 0)
            self._icon_label.hide()
            return

        margin = _ICON_SIZE + _GAP
        if rtl:
            # حاوية النص محاذاة لليمين (Qt لا يعكس المحاذاة وحدها) والأيقونة قبلها
            self.setTextMargins(0, 0, margin, 0)
            self.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            x = self.width() - _PAD - _ICON_SIZE
        else:
            self.setTextMargins(margin, 0, 0, 0)
            self.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
            x = _PAD
        self._icon_label.setVisible(True)

        if self.width() <= 0:
            return
        x = max(1, min(x, self.width() - _ICON_SIZE - 1))
        y = max(0, (self.height() - _ICON_SIZE) // 2)
        self._icon_label.setGeometry(x, y, _ICON_SIZE, _ICON_SIZE)

    # ------------------------------------------------------------------
    # دورة الحياة
    # ------------------------------------------------------------------
    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self._position_icon()

    def changeEvent(self, event: QEvent) -> None:
        if event.type() in (
            QEvent.Type.LayoutDirectionChange,
            QEvent.Type.StyleChange,
            QEvent.Type.FontChange,
            QEvent.Type.ApplicationPaletteChange,
        ):
            self._position_icon()
        super().changeEvent(event)
