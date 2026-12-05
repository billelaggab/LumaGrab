"""مدير المظاهر: توليد QSS من القالب والألوان وتطبيقه على التطبيق."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

from PySide6.QtCore import QObject, Signal
from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import QApplication

from app.ui.styles.tokens import DARK_FLAT, LIGHT_FLAT


class ThemeManager(QObject):
    """إدارة المظهر (فاتح / داكن / حسب النظام) وتوليد أوراق الأنماط."""

    theme_changed = Signal(str)  # اسم المظهر الجديد
    accent_changed = Signal(str)  # اللون المميز الجديد

    _instance: Optional["ThemeManager"] = None

    def __init__(self, app: QApplication, template_path: Path, parent=None) -> None:
        super().__init__(parent)
        self.app = app
        self.template_path = template_path
        self._theme = "system"  # light | dark | system
        self._accent_color = "#FFC933"  # اللون المميز الافتراضي (ذهبي)
        self._template = template_path.read_text(encoding="utf-8") if template_path.exists() else ""
        self._apply_system_theme()
        self._watch_system_theme()
        ThemeManager._instance = self

    @classmethod
    def instance(cls) -> Optional["ThemeManager"]:
        return cls._instance

    # ------------------------------------------------------------------
    # إعدادات
    # ------------------------------------------------------------------
    @property
    def theme(self) -> str:
        return self._theme

    @property
    def accent_color(self) -> str:
        return self._accent_color

    def set_theme(self, theme: str) -> None:
        """يغيّر المظهر: light | dark | system."""

        if theme not in ("light", "dark", "system"):
            return
        self._theme = theme
        self._apply()
        self.theme_changed.emit(theme)

    def set_accent_color(self, color: str) -> None:
        """يغيّر اللون المميز ويعيد تطبيق الثيم."""
        self._accent_color = color
        self._apply()
        self.accent_changed.emit(color)

    def tokens(self, theme: Optional[str] = None) -> dict[str, str]:
        """يعيد قاموس الألوان للمظهر المحدد."""

        t = theme or self._theme
        if t == "system":
            t = "dark" if self._is_system_dark() else "light"
        base_tokens = DARK_FLAT if t == "dark" else LIGHT_FLAT
        
        # إضافة/استبدال اللون المميز
        result = dict(base_tokens)
        
        accent = self._accent_color
        accent_hover = self._adjust_color(accent, -20)
        accent_pressed = self._adjust_color(accent, -40)
        
        # تحديث الرموز الأساسية (Lowercase) لضمان توافقها مع القالب
        result["accent"] = accent
        result["accent_hover"] = accent_hover
        result["accent_pressed"] = accent_pressed
        result["border_focus"] = accent
        result["focus_ring"] = accent
        
        # تحديث الرموز الكبيرة (Uppercase) للتوافق مع الاختبارات أو الكود القديم
        result["ACCENT"] = accent
        result["ACCENT_HOVER"] = accent_hover
        result["ACCENT_PRESSED"] = accent_pressed
        
        return result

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

    def _adjust_color(self, hex_color: str, amount: int) -> str:
        """يعدل سطوع اللون (موجب = أفتح، سالب = أغمق)."""
        hex_color = hex_color.lstrip("#")
        r = int(hex_color[0:2], 16)
        g = int(hex_color[2:4], 16)
        b = int(hex_color[4:6], 16)

        def clamp(v: int) -> int:
            return max(0, min(255, v))

        r = clamp(r + amount)
        g = clamp(g + amount)
        b = clamp(b + amount)

        return f"#{r:02X}{g:02X}{b:02X}"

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