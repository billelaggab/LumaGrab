"""مدير المظاهر: توليد QSS من القالب والألوان وتطبيقه على التطبيق."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

from PySide6.QtCore import QObject, Signal
from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import QApplication

from app.ui.styles.tokens import DARK, LIGHT


class ThemeManager(QObject):
    """إدارة المظهر (فاتح / داكن / حسب النظام) وتوليد أوراق الأنماط."""

    theme_changed = Signal(str)  # اسم المظهر الجديد

    def __init__(self, app: QApplication, template_path: Path, parent=None) -> None:
        super().__init__(parent)
        self.app = app
        self.template_path = template_path
        self._theme = "system"  # light | dark | system
        self._template = template_path.read_text(encoding="utf-8") if template_path.exists() else ""
        self._apply_system_theme()
        self._watch_system_theme()

    # ------------------------------------------------------------------
    # إعدادات
    # ------------------------------------------------------------------
    @property
    def theme(self) -> str:
        return self._theme

    def set_theme(self, theme: str) -> None:
        """يغيّر المظهر: light | dark | system."""

        if theme not in ("light", "dark", "system"):
            return
        self._theme = theme
        self._apply()
        self.theme_changed.emit(theme)

    def tokens(self, theme: Optional[str] = None) -> dict[str, str]:
        """يعيد قاموس الألوان للمظهر المحدد."""

        t = theme or self._theme
        if t == "system":
            t = "dark" if self._is_system_dark() else "light"
        return DARK if t == "dark" else LIGHT

    # ------------------------------------------------------------------
    # التطبيق
    # ------------------------------------------------------------------
    def _apply(self) -> None:
        """توليد QSS وتطبيقه على التطبيق."""

        tokens = self.tokens()
        qss = self._template
        for key, value in tokens.items():
            qss = qss.replace("{{" + key + "}}", value)
        self.app.setStyleSheet(qss)

    def _apply_system_theme(self) -> None:
        """يتبنى مظهر النظام عند البدء."""

        self._theme = "system"
        self._apply()

    def _watch_system_theme(self) -> None:
        """يتابع تغيير مظهر النظام أثناء التشغيل."""

        try:
            self.app.styleHints().colorSchemeChanged.connect(self._on_system_color_changed)
        except Exception:
            pass

    def _on_system_color_changed(self, color_scheme) -> None:
        if self._theme != "system":
            return
        self._apply()
        self.theme_changed.emit("system")

    @staticmethod
    def _is_system_dark() -> bool:
        try:
            scheme = QGuiApplication.styleHints().colorScheme()
            from PySide6.QtCore import Qt
            return scheme == Qt.ColorScheme.Dark
        except Exception:
            return False