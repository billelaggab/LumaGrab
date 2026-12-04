"""نقطة دخول تطبيق LumaGrab."""

from __future__ import annotations

import sys

from PySide6.QtWidgets import QApplication

# تحديث yt-dlp المضمّن قبل أي استيراد للوحدة (يجب أن يكون أول شيء)
from app.core.updater import YtDlpUpdater
from app.utils.paths import ytdlp_update_dir

from app.core.history import HistoryDB
from app.core.settings_manager import SettingsManager
from app.core.thumbnail_cache import ThumbnailCache
from app.i18n.translator import Translator
from app.ui.theme_manager import ThemeManager
from app.ui.main_window import MainWindow
from app.utils.paths import app_data_dir, resource_path
from pathlib import Path


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("LumaGrab")
    app.setApplicationVersion("0.1.0")
    app.setStyle("Fusion")

    # تحميل الخط العربي وتطبيقه على واجهة التطبيق
    try:
        from PySide6.QtGui import QFontDatabase, QFont
        # تحميل أي خط عربي متاح (أولوية لـ Tajawal، بديل Cairo)
        arabic_fonts = [
            resource_path("fonts/Tajawal-Regular.ttf"),
            resource_path("fonts/Tajawal-Medium.ttf"),
            resource_path("fonts/Tajawal-Bold.ttf"),
            resource_path("fonts/Tajawal-Black.ttf"),
            resource_path("fonts/Cairo-Regular.ttf"),
        ]
        for font_path in arabic_fonts:
            if font_path.exists():
                font_id = QFontDatabase.addApplicationFont(str(font_path))
                if font_id != -1:
                    families = QFontDatabase.applicationFontFamilies(font_id)
                    if families:
                        # تطبيق الخط على التطبيق بالكامل
                        app.setFont(QFont(families[0], 10))
                        break
    except Exception:
        pass

    # تهيئة المجلدات
    app_data_dir()

    # تحديث yt-dlp المضمّن قبل أي استيراد للوحدة (يُعطى الأولوية على المضمّن)
    update_dir = ytdlp_update_dir()
    if (update_dir / "ytdlp_update").exists():
        sys.path.insert(0, str(update_dir / "ytdlp_update"))

    # المكونات الأساسية
    settings_manager = SettingsManager()

    # مسارات ملفات اللغة والأنماط (ليست تحت assets/)
    i18n_dir = Path(__file__).resolve().parent / "app" / "i18n"
    styles_template = Path(__file__).resolve().parent / "app" / "ui" / "styles" / "base.qss.tpl"

    translator = Translator(i18n_dir)
    db = HistoryDB()
    cache = ThumbnailCache()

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