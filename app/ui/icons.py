"""أيقونات QtAwesome مركزية: ألوان من رموز المظهر وإعادة تلوين عند تبديله.

لماذا ملف واحد للجميع؟
- الألوان تُشتق من رموز التصميم (tokens) فتتبع المظهر الفاتح/الداكن
  واللون المميز الذي يغيّره المستخدم وقت التشغيل.
- أيقونة QtAwesome تُلوَّن لحظة إنشائها ولا تتغيّر وحدها، لذا نسجّل كل
  ودجت يستعمل أيقونة في سجلّ خفيف، وعند تبديل المظهر نعيد رسمها كلها
  (ThemeManager._apply يستدعي refresh() بعد تطبيق أوراق الأنماط).
- إن غاب QtAwesome (بيئة اختبار مخفّضة مثلاً) تعود دوالّنا بأيقونات
  فارغة بدل أن تسقط الواجهة.
"""

from __future__ import annotations

import logging
import weakref
from typing import Optional

from PySide6.QtCore import QObject, QSize, Signal
from PySide6.QtGui import QAction, QIcon, QPixmap
from PySide6.QtWidgets import QAbstractButton, QLabel, QTabWidget

from app.ui.styles.tokens import DARK_FLAT, ICON_SIZE

logger = logging.getLogger("lumagrab.ui")


class _IconNotifier(QObject):
    """يبثّ إشعاراً بعد إعادة تلوين الأيقونات (لودجتات تحسب محتواها بنفسها)."""

    refreshed = Signal()


notifier = _IconNotifier()

try:
    import qtawesome as _qta
except Exception:  # pragma: no cover - qtawesome غير مثبّت
    _qta = None

# الدور اللوني ← مفتاح الرمز المسطّح في tokens (حُفظ على مستوى المظهر)
_ROLE_KEYS: dict[str, str] = {
    "text": "text",
    "subtle": "text_subtle",
    "muted": "text_muted",
    "accent": "accent",
    "on_accent": "text_on_accent",
    "success": "success",
    "error": "error",
    "warning": "warning",
}
_FALLBACK_COLOR = "#7E8899"

# حالة الوحدة (تُصفَّر عند تبديل المظهر)
_tokens_cache: Optional[dict[str, str]] = None
_icon_cache: dict[tuple[str, str, str], QIcon] = {}
_registry: list[tuple[weakref.ReferenceType, str, str, str, int, int]] = []
_unknown: set[str] = set()

# قيد السجل: (مرجع الودجت، النوع، اسم الأيقونة، الدور، الحجم، فهرس التبويب)


# ------------------------------------------------------------------
# الألوان
# ------------------------------------------------------------------
def _tokens() -> dict[str, str]:
    """رموز المظهر الحالي (أو الداكن افتراضياً حين لا يوجد ThemeManager)."""

    global _tokens_cache
    if _tokens_cache is None:
        try:
            from app.ui.theme_manager import ThemeManager

            instance = ThemeManager.instance()
            _tokens_cache = instance.tokens() if instance else dict(DARK_FLAT)
        except Exception:
            _tokens_cache = dict(DARK_FLAT)
    return _tokens_cache


def color_for(role: str) -> str:
    """لون Hex لدور لوني (text / subtle / accent / on_accent ...)."""

    value = _tokens().get(_ROLE_KEYS.get(role, role), _FALLBACK_COLOR)
    if not isinstance(value, str) or not value.startswith("#"):
        return _FALLBACK_COLOR
    return value


# ------------------------------------------------------------------
# الأيقونات
# ------------------------------------------------------------------
def icon(name: str, role: str = "text") -> QIcon:
    """أيقونة QtAwesome ملوّنة بلون الدور، مع تخزين مؤقت."""

    color = color_for(role)
    disabled = color_for("muted")
    key = (name, color, disabled)
    cached = _icon_cache.get(key)
    if cached is not None:
        return cached
    built = _build(name, color, disabled)
    _icon_cache[key] = built
    return built


def _build(name: str, color: str, disabled: str) -> QIcon:
    if _qta is None:  # pragma: no cover
        return QIcon()
    if name in _unknown:
        return QIcon()
    try:
        return _qta.icon(name, color=color, color_disabled=disabled)
    except Exception as exc:
        # اسم أيقونة غير موجود في الخط: ننبّه مرة واحدة ثم نكتم
        _unknown.add(name)
        logger.warning("QtAwesome: أيقونة غير معروفة %r (%s)", name, exc)
        return QIcon()


def pixmap(name: str, role: str = "text", size: int = ICON_SIZE["lg"]) -> QPixmap:
    """صورة نقطية للأيقونة بحجم محدَّد (للاستعمالات المؤقتة)."""

    return icon(name, role).pixmap(size, size)


def rich_icon(name: str, role: str = "subtle", size: int = 12) -> str:
    """وسم ``<img>`` لأيقونة داخل نص QLabel (يحفظ الصورة في ملف مؤقت).

    تُكتب الصورة إلى مجلد ui/icons باسم يحمل اللون، فتتغيّر مع المظهر
    وتبقى الأسماء القديمة بلا أثر (ملفات معدودة).
    """

    if _qta is None:
        return ""
    try:
        from app.utils.paths import app_data_dir

        out_dir = app_data_dir() / "ui" / "icons"
        out_dir.mkdir(parents=True, exist_ok=True)
        color = color_for(role)
        safe = name.replace(".", "-").replace("/", "-")
        path = out_dir / f"{safe}-{color.lstrip('#').lower()}-{size}.png"
        if not path.exists():
            if not pixmap(name, role, size).save(str(path), "PNG"):
                return ""
        return f'<img src="{path.as_posix()}" width="{size}" height="{size}">'
    except Exception as exc:  # pragma: no cover
        logger.warning("QtAwesome: تعذّر تجهيز أيقونة نصّية %r (%s)", name, exc)
        return ""


# ------------------------------------------------------------------
# الربط بالودجتات (يسمح بإعادة التلوين لاحقاً)
# ------------------------------------------------------------------
def _paint(widget, kind: str, name: str, role: str, size: int, index: int) -> None:
    """يطبّق الأيقونة على الودجت دون تسجيل (رسم أول أو إعادة تلوين)."""

    ico = icon(name, role)
    if kind == "button":
        widget.setIconSize(QSize(size, size))
        widget.setIcon(ico)
    elif kind == "label":
        widget.setPixmap(ico.pixmap(size, size))
    elif kind == "action":
        widget.setIcon(ico)
    elif kind == "tab":
        widget.setTabIcon(index, ico)


def _register(widget, kind: str, name: str, role: str, size: int, index: int) -> None:
    entry = (weakref.ref(widget), kind, name, role, size, index)
    for i, old in enumerate(_registry):
        if old[0]() is widget:
            _registry[i] = entry
            return
    _registry.append(entry)


def set_button_icon(
    button: QAbstractButton,
    name: str,
    role: str = "text",
    size: int = ICON_SIZE["md"],
) -> None:
    """يضع أيقونة على زر ويسجّلها لإعادة التلوين عند تبديل المظهر."""

    _paint(button, "button", name, role, size, 0)
    _register(button, "button", name, role, size, 0)


def set_label_icon(
    label: QLabel,
    name: str,
    role: str = "muted",
    size: int = ICON_SIZE["md"],
) -> None:
    """يضع أيقونة كصورة داخل تسمية ويسجّلها لإعادة التلوين."""

    _paint(label, "label", name, role, size, 0)
    _register(label, "label", name, role, size, 0)


def set_action_icon(action: QAction, name: str, role: str = "text") -> None:
    """يضع أيقونة على QAction (قائمة شريط النظام مثلاً) ويسجّلها."""

    _paint(action, "action", name, role, ICON_SIZE["md"], 0)
    _register(action, "action", name, role, ICON_SIZE["md"], 0)


def set_tab_icon(tabs: QTabWidget, index: int, name: str, role: str = "text") -> None:
    """يضع أيقونة على تبويب ويسجّلها لإعادة التلوين."""

    _paint(tabs, "tab", name, role, ICON_SIZE["md"], index)
    _register(tabs, "tab", name, role, ICON_SIZE["md"], index)


def registered_count() -> int:
    """عدد العناصر المسجَّلة (للاختبارات)."""

    return len(_registry)


def refresh() -> None:
    """يعيد بناء الأيقونات ورسمها باللون الجديد بعد تغيّر المظهر."""

    global _tokens_cache
    _tokens_cache = None
    _icon_cache.clear()
    alive = []
    for entry in _registry:
        widget = entry[0]()
        if widget is None:
            continue
        try:
            _paint(widget, *entry[1:])
        except RuntimeError:  # حُذف الـ C++ خلف الودجت
            continue
        alive.append(entry)
    _registry[:] = alive
    notifier.refreshed.emit()
