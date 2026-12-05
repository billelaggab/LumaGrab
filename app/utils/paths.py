"""مسارات البيانات والموارد (تعمل في التطوير وبعد PyInstaller)."""

from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Optional

try:
    from platformdirs import user_data_dir
except ImportError:  # pragma: no cover - fallback if platformdirs missing
    user_data_dir = None  # type: ignore[assignment]

APP_NAME = "LumaGrab"
APP_AUTHOR = "BillelAggab"


def _app_base_dir() -> Path:
    """جذر التطبيق: مجلد الملف التنفيذي بعد التجميد، وجذر المشروع في التطوير."""

    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parents[2]


def is_portable() -> bool:
    """يتحقق من وجود ملف portable.flag بجانب الملف التنفيذي."""

    return (_app_base_dir() / "portable.flag").exists()


def app_data_dir() -> Path:
    """يعيد مجلد بيانات التطبيق (AppData أو ./data في وضع Portable)."""

    if is_portable():
        data_dir = _app_base_dir() / "data"
    else:
        if user_data_dir is not None:
            data_dir = Path(user_data_dir(APP_NAME, APP_AUTHOR))
        else:
            # Fallback حسب النظام
            if sys.platform == "win32":
                data_dir = Path(os.environ.get("APPDATA", Path.home())) / APP_NAME
            elif sys.platform == "darwin":
                data_dir = Path.home() / "Library" / "Application Support" / APP_NAME
            else:
                data_dir = Path.home() / ".local" / "share" / APP_NAME
    data_dir.mkdir(parents=True, exist_ok=True)
    return data_dir


def resource_path(relative_path: str) -> Path:
    """يعيد مسار المورد في assets/، يعمل في التطوير وبعد التجميد (PyInstaller sys._MEIPASS)."""

    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        base = Path(sys._MEIPASS)  # type: ignore[attr-defined]
    else:
        base = _app_base_dir()
    return base / "assets" / relative_path


def bin_path(name: str) -> Path:
    """مسار أداة تنفيذية في assets/bin/."""

    return resource_path(f"bin/{name}")


def ffmpeg_path() -> Optional[Path]:
    """يكشف مسار ffmpeg: assets/bin → بيانات التطبيق → PATH."""

    filename = "ffmpeg.exe" if os.name == "nt" else "ffmpeg"
    candidates = [
        bin_path(filename),                 # نسخة مرفقة مع التطبيق
        app_data_dir() / "bin" / filename,  # نسخة استُخرجت/ثُبّتت لاحقاً
    ]
    for candidate in candidates:
        if candidate.exists():
            return candidate

    import shutil

    found = shutil.which("ffmpeg")
    return Path(found) if found else None


def download_dir() -> Path:
    """مجلد التحميل الافتراضي (~/Downloads/LumaGrab)."""

    d = Path.home() / "Downloads" / APP_NAME
    try:
        d.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    return d


def database_path() -> Path:
    """مسار قاعدة بيانات SQLite."""

    return app_data_dir() / "history.db"


def archive_path() -> Path:
    """مسار ملف الأرشيف (download_archive)."""

    return app_data_dir() / "archive.txt"


def settings_path() -> Path:
    """مسار ملف الإعدادات JSON."""

    return app_data_dir() / "settings.json"


def cookies_dir() -> Path:
    """مجلد ملفات الكوكيز المستوردة."""

    d = app_data_dir() / "cookies"
    d.mkdir(parents=True, exist_ok=True)
    return d


def cache_dir() -> Path:
    """مجلد الكاش (الصور المصغرة إلخ)."""

    d = app_data_dir() / "cache" / "thumbs"
    d.mkdir(parents=True, exist_ok=True)
    return d


def logs_dir() -> Path:
    """مجلد السجلات."""

    d = app_data_dir() / "logs"
    d.mkdir(parents=True, exist_ok=True)
    return d


def log_path() -> Path:
    """مسار ملف السجل الرئيسي."""

    return logs_dir() / "lumagrab.log"


def ytdlp_update_dir() -> Path:
    """مجلد نسخة yt-dlp المحدّثة."""

    d = app_data_dir() / "ytdlp_update"
    d.mkdir(parents=True, exist_ok=True)
    return d