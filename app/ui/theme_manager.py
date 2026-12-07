"""مدير المظاهر: توليد QSS من القالب والألوان وتطبيقه على التطبيق."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

from PySide6.QtCore import QObject, QPoint, Qt, Signal
from PySide6.QtGui import QColor, QGuiApplication, QPainter, QPolygon, QPixmap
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

        # سهم القائمة المنسدلة: صورة مولَّدة بلون النص الهادئ للمظهر الحالي
        result["combo_arrow"] = f'url("{self._ensure_arrow_png(result.get("text_muted", "#7A8699"))}")'

        # أوزان الخط: نقرّبها إلى الوجوه المتاحة فعلياً للعائلة الأساسية
        self._snap_weights(result)

        return result

    # رموز الأوزان التي تُقرَّب إلى الوجوه المتاحة
    _WEIGHT_TOKENS = (
        "typo_weight_normal",
        "typo_weight_medium",
        "typo_weight_semibold",
        "typo_weight_bold",
    )

    @staticmethod
    def _snap_weights(tokens: dict[str, str]) -> None:
        """يُقرّب رموز أوزان الخط إلى أوزان الوجوه المسجَّلة للعائلة الأساسية.

        خط Rubik يُشحن بوجهين فقط: Regular (400) وBold (700)، بينما تطلب
        رموز التصميم 500 (medium) و600 (semibold) لا وجود لهما. يختار Qt
        صمتاً أقرب وجه (500→400، 600→700)، لكن الاعتماد على ذلك الضمني
        هشّ: فإن أُضيف وجه وسيط لاحقاً تتغيّر النتيجة دون أن يلاحظ أحد.
        فنُصرّح بالوجه الحقيقي (أقرب وزن متاح، عند التساوي الأدنى) فلا يُطلب
        وزن غير موجود ولا مجال لرسم اصطناعي.

        إن لم تكن عائلة مسجَّلة (بيئة اختبار / خط مفقود) نُبقي أوزان التصميم.
        """

        family = tokens.get("typo_family", "").split(",")[0].strip().strip('"')
        if not family:
            return
        try:
            from PySide6.QtGui import QFontDatabase

            db = QFontDatabase()
            styles = db.styles(family)
            available = sorted({db.font(family, style, 10).weight() for style in styles})
        except Exception:
            return
        if not available:
            return  # العائلة غير مسجَّلة → لا نُخَيّر التصميم

        for key in ThemeManager._WEIGHT_TOKENS:
            if key not in tokens:
                continue
            try:
                requested = int(tokens[key])
            except ValueError:
                continue
            nearest = min(available, key=lambda w: (abs(w - requested), w))
            tokens[key] = str(nearest)

    @staticmethod
    def _ensure_arrow_png(color: str) -> str:
        """يولّد (أو يعيد مسار) صورة سهم القائمة المنسدلة بلون محدَّد.
        مطلوبة لأن Qt لا يرسم مثلثًا من الحدود ولا يقبل صوراً مضمّنة."""

        try:
            from app.utils.paths import app_data_dir

            out_dir = app_data_dir() / "ui"
            out_dir.mkdir(parents=True, exist_ok=True)
            path = out_dir / f"combo-arrow-{color.lstrip('#').lower()}.png"

            if not path.exists():
                pm = QPixmap(12, 8)
                pm.fill(Qt.GlobalColor.transparent)
                painter = QPainter(pm)
                painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
                painter.setPen(Qt.PenStyle.NoPen)
                painter.setBrush(QColor(color))
                painter.drawPolygon(
                    QPolygon([QPoint(2, 2), QPoint(10, 2), QPoint(6, 7)])
                )
                painter.end()
                pm.save(str(path), "PNG")

            # مسارات Windows بشرطة مائلة فقط داخل url() حتى لا تُعامل كهروب
            return path.as_posix()
        except Exception:
            return ""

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
        # أيقونات QtAwesome تُلوَّن وقت الإنشاء ← نعيد رسم المسجَّلة باللون الجديد
        try:
            from app.ui import icons

            icons.refresh()
        except Exception:
            pass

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