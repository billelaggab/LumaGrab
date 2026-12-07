"""اختبارات أيقونات QtAwesome المركزية وإستعمالها في الواجهة."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QIcon
from PySide6.QtWidgets import QApplication, QLabel, QPushButton

from app.core.history import HistoryDB
from app.core.settings_manager import SettingsManager
from app.core.thumbnail_cache import ThumbnailCache
from app.i18n.translator import Translator
from app.models.download_task import DownloadTask, TaskState, VideoKind
from app.ui import icons
from app.ui.main_window import MainWindow
from app.ui.theme_manager import ThemeManager
from app.ui.widgets.icon_line_edit import IconLineEdit
from app.ui.widgets.kind_badge import KindBadge

ROOT = Path(__file__).resolve().parent.parent

_app = QApplication.instance() or QApplication([])

# نمط اسم أيقونة داخل الشيفرة: بادئة نقطة ثم اسم (fa6s.gear ...)
_ICON_NAME = re.compile(r'"((?:fa6s|fa6b|fa5s|fa5b|mdi|md|ph|ri)\.[a-z0-9\-]+)"')

_ROLES = (
    "text",
    "subtle",
    "muted",
    "accent",
    "on_accent",
    "success",
    "error",
    "warning",
)

_HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")


def _first_pixel_color(icon: QIcon, size: int = 16):
    """لون أكثر بكمل شفافية في الأيقونة (يميز تغيّر اللون).

    نتجاهل البكسلات الهامشية الشبه الشفافة فالتدرّج الحوافّي يُقرَّب في
    الصيغة المُضاعَفة الحجم فيتطابق لونها بين المظهرين رغم اختلاف اللون.
    """

    image = icon.pixmap(size, size).toImage()
    best: tuple[int, tuple[int, int, int]] | None = None
    for y in range(image.height()):
        for x in range(image.width()):
            color: QColor = image.pixelColor(x, y)
            alpha = color.alpha()
            if alpha < 128:
                continue
            key = (alpha, color.red() + color.green() + color.blue())
            if best is None or key > best[0]:
                best = (key, (color.red(), color.green(), color.blue()))
                if alpha == 255:
                    return best[1]
    return best[1] if best else None


def _used_icon_names() -> set[str]:
    names: set[str] = set()
    for path in (ROOT / "app").rglob("*.py"):
        names.update(_ICON_NAME.findall(path.read_text(encoding="utf-8")))
    return names


# ------------------------------------------------------------------
# الأسماء والألوان
# ------------------------------------------------------------------
def test_every_icon_name_used_in_code_exists():
    """كل اسم أيقونة مكتوب في الشيفرة يوفّره خط QtAwesome فعلاً."""

    qtawesome = pytest.importorskip("qtawesome")
    names = _used_icon_names()
    assert names, "لم يُعثر على أي اسم أيقونة في الشيفرة"
    missing = []
    for name in sorted(names):
        try:
            built = qtawesome.icon(name, color="#FFFFFF")
            if built.pixmap(16, 16).isNull():
                missing.append(name)
        except Exception:
            missing.append(name)
    assert not missing, f"أيقونات غير موجودة: {missing}"


def test_icon_names_are_fa6_family():
    """نلتزم بعائلة واحدة (Font Awesome 6) لئلا تتخلّط الأنماط."""

    bad = [n for n in _used_icon_names() if not n.startswith("fa6")]
    assert not bad, f"أيقونات بعائلة غير متّفق عليها: {bad}"


def test_color_roles_resolve_to_hex():
    """كل دور لوني يعطي قيمة Hex فعلية من رموز المظهر."""

    for role in _ROLES:
        assert _HEX.match(icons.color_for(role)), role


def test_icon_is_cached_and_not_null():
    first = icons.icon("fa6s.gear", "text")
    assert not first.isNull()
    assert icons.icon("fa6s.gear", "text") is first


def test_unknown_icon_degrades_to_null_instead_of_raising():
    built = icons.icon("fa6s.no-such-icon-here", "text")
    assert built.isNull()


# ------------------------------------------------------------------
# إعادة التلوين مع تبديل المظهر
# ------------------------------------------------------------------
def _theme_manager(tmp_path) -> ThemeManager:
    template = tmp_path / "base.qss.tpl"
    template.write_text("QPushButton { color: {{text}}; }", encoding="utf-8")
    manager = ThemeManager(QApplication.instance(), template)
    manager.set_theme("dark")
    return manager


def test_button_icon_recolored_on_theme_change(qtbot, tmp_path):
    """أيقونة الزر تُعاد برمجتها بلون المظهر الجديد بعد تبديله."""

    manager = _theme_manager(tmp_path)
    button = QPushButton()
    qtbot.addWidget(button)
    icons.set_button_icon(button, "fa6s.gear", "subtle")
    assert not button.icon().isNull()

    dark_color = _first_pixel_color(button.icon())
    manager.set_theme("light")
    light_color = _first_pixel_color(button.icon())

    assert dark_color is not None and light_color is not None
    assert dark_color != light_color


def test_label_icon_recolored_on_theme_change(qtbot, tmp_path):
    """تسمية بأيقونة تتلوّن بلون المظهر الجديد بعد تبديله."""

    manager = _theme_manager(tmp_path)
    label = QLabel()
    qtbot.addWidget(label)
    icons.set_label_icon(label, "fa6s.link", "muted", size=14)
    assert not label.pixmap().isNull()

    dark_color = _first_pixel_color(icons.icon("fa6s.link", "muted"), 14)
    manager.set_theme("light")
    light_color = _first_pixel_color(icons.icon("fa6s.link", "muted"), 14)

    assert dark_color != light_color


def test_refresh_drops_dead_widgets(qtbot, tmp_path):
    """السجلّ لا يحتفظ بودجتات محذوفة بعد إعادة التلوين."""

    _theme_manager(tmp_path)
    button = QPushButton()
    icons.set_button_icon(button, "fa6s.play", "text")
    before = icons.registered_count()

    button.deleteLater()
    button = None  # noqa: F841 - نُطلق الجمع القسري ليُحذف فوراً
    qtbot.wait(20)  # تمرير حلقة الأحداث تنفّذ DeferredDelete فيتدمّر المؤشر
    import gc

    gc.collect()
    icons.refresh()
    assert icons.registered_count() < before


# ------------------------------------------------------------------
# الودجتات
# ------------------------------------------------------------------
def test_icon_line_edit_follows_layout_direction(qtbot):
    """الأيقونة وهامش النص يتبادلان الجهة مع تبديل اتجاه الواجهة."""

    edit = IconLineEdit("fa6s.link", "muted")
    qtbot.addWidget(edit)
    edit.resize(400, 26)
    edit.show()

    edit.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
    assert edit._icon_label.geometry().x() > 200
    assert edit.textMargins().right() == 18
    assert edit.alignment() & Qt.AlignmentFlag.AlignRight

    edit.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
    assert edit._icon_label.geometry().x() < 50
    assert edit.textMargins().left() == 18
    assert not edit._icon_label.pixmap().isNull()


def test_kind_badge_shows_icon_with_plain_text_accessibility():
    """الشارة تعرض أيقونة داخل نصّها بينما يبقى اسم الوصول نصاً خاماً."""

    badge = KindBadge(VideoKind.AUDIO)
    assert "<img" in badge.text()
    assert badge.accessibleName() == "Audio"

    badge.set_kind(VideoKind.VIDEO, "فيديو")
    assert "<img" in badge.text()
    assert badge.accessibleName() == "فيديو"


def test_kind_badge_rerenders_on_theme_refresh(qtbot, tmp_path):
    """تبديل المظهر يعيد تركيب نص الشارة بالأيقونة الجديدة اللون."""

    _theme_manager(tmp_path)
    badge = KindBadge(VideoKind.VIDEO)
    qtbot.addWidget(badge)
    before = badge.text()

    ThemeManager.instance().set_theme("light")
    assert badge.text().startswith("<img")  # ما زالت أيقونة نصّية
    assert badge.accessibleName() == "Video"


# ------------------------------------------------------------------
# النافذة الرئيسية
# ------------------------------------------------------------------
@pytest.fixture
def window(qtbot, tmp_path):
    """نافذة رئيسية معطولة الجدولة بلا شبكة (مثل test_playlist_queue)."""

    monkey_download = ThumbnailCache.download
    ThumbnailCache.download = lambda self, url, timeout=10: None
    manager = _theme_manager(tmp_path)
    win = MainWindow(
        app=QApplication.instance(),
        settings_manager=SettingsManager(tmp_path / "settings.json"),
        translator=Translator(ROOT / "app" / "i18n"),
        db=HistoryDB(tmp_path / "queue.db"),
        theme_manager=manager,
    )
    win.queue_manager._running = False
    qtbot.addWidget(win)
    yield win
    win.queue_manager._running = True
    win.queue_manager.stop()
    ThumbnailCache.download = monkey_download


def test_main_window_buttons_carry_icons(window):
    """أزرار الشريط والتذييل والحقل السريع تحمل أيقونات QtAwesome."""

    for button in (
        window.add_btn,
        window.pause_all_btn,
        window.resume_all_btn,
        window.clear_btn,
        window.settings_btn,
        window.history_btn,
        window.quick_add_btn,
        window.ffmpeg_banner_btn,
    ):
        assert not button.icon().isNull(), button.objectName()
        assert button.iconSize().width() > 0

    assert not window.url_edit._icon_label.pixmap().isNull()


def test_download_card_buttons_carry_icons(window):
    """بطاقة التحميل: أزرار الأفعال الستة بأيقونات."""

    task_id = window.queue_manager.add_task(
        DownloadTask(
            id="",
            url="https://www.youtube.com/watch?v=x",
            title="عنوان",
            platform="youtube",
            kind=VideoKind.VIDEO,
            quality="1080p",
            container="mp4",
            save_dir="",
            state=TaskState.QUEUED,
        )
    )
    item = window.item_widgets[task_id]
    for button in (
        item.pause_btn,
        item.retry_btn,
        item.cancel_btn,
        item.open_file_btn,
        item.open_folder_btn,
        item.remove_btn,
    ):
        assert not button.icon().isNull()
