"""نقطة دخول تطبيق LumaGrab."""

from __future__ import annotations

import sys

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
from app.i18n.translator import Translator
from app.ui.main_window import MainWindow
from app.ui.theme_manager import ThemeManager
from app.utils.paths import app_data_dir, resource_path


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("LumaGrab")
    app.setApplicationVersion("0.1.0")
    app.setStyle("Fusion")

    # أيقونة التطبيق (نافذة + شريط النظام)
    icon_path = resource_path("icons/app.svg")
    if icon_path.exists():
        app.setWindowIcon(QIcon(str(icon_path)))

    # تحميل خط Tajawal بكل أوزانه وتطبيقه على واجهة التطبيق
    try:
        from PySide6.QtGui import QFont, QFontDatabase

        arabic_fonts = [
            resource_path("fonts/Tajawal-Regular.ttf"),
            resource_path("fonts/Tajawal-Medium.ttf"),
            resource_path("fonts/Tajawal-Bold.ttf"),
            resource_path("fonts/Tajawal-Black.ttf"),
            resource_path("fonts/Cairo-Regular.ttf"),
        ]
        family: str | None = None
        # نُسجّل كل الأوزان (لا نتوقف عند أول ملف) حتى يعمل Medium/Bold/Black
        for font_path in arabic_fonts:
            if not font_path.exists():
                continue
            font_id = QFontDatabase.addApplicationFont(str(font_path))
            if font_id == -1:
                continue
            families = QFontDatabase.applicationFontFamilies(font_id)
            if families and family is None:
                family = families[0]
        if family:
            font = QFont(family, 11)
            font.setStyleStrategy(QFont.StyleStrategy.PreferAntialias)
            app.setFont(font)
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

    return app.exec()


if __name__ == "__main__":
    sys.exit(main())