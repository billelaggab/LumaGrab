"""نقطة دخول تطبيق LumaGrab."""

from __future__ import annotations

import signal
import sys

from PySide6.QtCore import QTimer
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

# يجب إدخال نسخة yt-dlp المحدّثة في sys.path قبل أي استيراد لمحرك yt-dlp،
# وإلا استُخدمت النسخة المضمّنة دائماً وتصبح ميزة التحديث بلا أثر.
from app.utils.paths import ytdlp_update_dir

_update_dir = ytdlp_update_dir()
if (_update_dir / "ytdlp_update").exists():
    sys.path.insert(0, str(_update_dir / "ytdlp_update"))

from pathlib import Path

from app.core.history import HistoryDB
from app.core.settings_manager import SettingsManager
from app.config import APP_VERSION
from app.i18n.translator import Translator
from app.ui.main_window import MainWindow
from app.ui.theme_manager import ThemeManager
from app.utils.paths import app_data_dir, resource_path


def _load_app_fonts(app: QApplication) -> str | None:
    """يسجّل كل ملفات الخط في assets/fonts ويطبّق العائلة الأساسية على التطبيق.

    تُسجَّل كل الملفات دفعةً واحدة لأن الأوزان أجزاء من عائلة واحدة:
    Rubik-Regular وRubik-Bold وجهان لعائلة "Rubik"، ووجودهما معاً هو ما
    يتيح صراحةً وزني 400 و700 (يراجع ThemeManager._snap_weights).
    """

    try:
        from PySide6.QtGui import QFont, QFontDatabase
    except Exception:
        return None

    fonts_dir = resource_path("fonts")
    if not fonts_dir.is_dir():
        return None

    family: str | None = None
    files = sorted(fonts_dir.glob("*.ttf")) + sorted(fonts_dir.glob("*.otf"))
    for font_path in files:
        font_id = QFontDatabase.addApplicationFont(str(font_path))
        if font_id == -1:
            continue
        families = QFontDatabase.applicationFontFamilies(font_id)
        if families and family is None:
            family = families[0]
    if not family:
        return None

    font = QFont(family)
    font.setWeight(QFont.Weight.Normal)
    font.setPixelSize(14)  # يوافق typo_base
    font.setStyleStrategy(QFont.StyleStrategy.PreferAntialias)
    app.setFont(font)
    return family


# نُبقي مرجعاً حيّاً لكل مؤقّت كي لا يجمعه garbage collector قبل نهاية التطبيق
_sigint_pollers: list[QTimer] = []


def _install_sigint_handler(app: QApplication) -> None:
    """يحوّل إشارة Ctrl+C إلى إغلاق نظيف عبر حلقة الأحداث.

    بدون هذا المعامل تُرفع KeyboardInterrupt خارج app.exec() مباشرةً فتُهدر
    خطوات الإغلاق (إلغاء التنزيلات وإغلاق قاعدة البيانات) ويبقى مفكّر الخيوط
    الخاص بـ yt-dlp حيّاً حتى نهاية المفسّر، فتظهر أخطاء
    «Exception ignored on threading shutdown» و«QThread: Destroyed».
    """

    def _quit(_signum: int, _frame: object) -> None:
        app.quit()

    try:
        signal.signal(signal.SIGINT, _quit)
    except (ValueError, OSError):
        # ليست الخيط الرئيسي أو منصة لا تدعم التسجيل — يبقى السلوك الافتراضي
        pass


def _start_sigint_poller() -> None:
    """يضمن وصول مؤشّر الإشارة إلى كود بايثون أثناء خمول حلقة الأحداث.

    حلقة أحداث Qt الخاملة لا تنفّذ أي كود بايثون، فتبقى إشارة SIGINT
    معلّقة إلى أن يحدث شيء ما؛ مؤقّت مناوب كل 200 مللي ثانية يضمن فحص
    الإشارة دورياً فيُعالَج Ctrl+C خلال أجزاء من الثانية دائماً.
    """
    poller = QTimer()
    poller.setInterval(200)
    poller.timeout.connect(lambda: None)
    poller.start()
    _sigint_pollers.append(poller)


def run_app(app: QApplication, window: MainWindow) -> int:
    """يشغّل حلقة الأحداث وينهي التنزيلات بشكل نظيف في كل مسارات الخروج."""
    _install_sigint_handler(app)
    _start_sigint_poller()
    try:
        return app.exec()
    except KeyboardInterrupt:
        # احتياطي: إن وصل الاستثناء من مصدر آخر غير إشارة SIGINT المُعالَجة
        return 1
    finally:
        # استدعاء متكرّر آمن (idempotent): يُنفَّذ عبر aboutToQuit في الإغلاق
        # العادي، ويغطّي هنا الحالات التي لا تصل فيها الإشارة إلى الحلقة
        window.shutdown()


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("LumaGrab")
    app.setApplicationVersion(APP_VERSION)
    app.setStyle("Fusion")

    # أيقونة التطبيق (نافذة + شريط النظام)
    icon_path = resource_path("icons/app.svg")
    if icon_path.exists():
        app.setWindowIcon(QIcon(str(icon_path)))

    # تحميل خطوط assets/fonts (كل الأوزان) قبل أي بناء واجهة
    try:
        _load_app_fonts(app)
    except Exception:
        pass

    # تهيئة المجلدات
    app_data_dir()

    # المكونات الأساسية
    settings_manager = SettingsManager()

    # مسارات ملفات اللغة والأنماط (ليست تحت assets/)
    i18n_dir = Path(__file__).resolve().parent / "app" / "i18n"
    styles_template = Path(__file__).resolve().parent / "app" / "ui" / "styles" / "base.qss.tpl"

    translator = Translator(i18n_dir)
    db = HistoryDB()

    # المظهر
    theme_manager = ThemeManager(app, styles_template)
    # تطبيق اللغة المخزنة
    translator.load(settings_manager.settings.language)
    theme_manager.set_theme(settings_manager.settings.theme)

    # RTL للغة العربية
    from PySide6.QtCore import Qt
    if settings_manager.settings.language == "ar":
        app.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
    else:
        app.setLayoutDirection(Qt.LayoutDirection.LeftToRight)

    # النافذة الرئيسية
    window = MainWindow(
        app=app,
        settings_manager=settings_manager,
        translator=translator,
        db=db,
        theme_manager=theme_manager,
    )
    window.show()

    return run_app(app, window)


if __name__ == "__main__":
    sys.exit(main())