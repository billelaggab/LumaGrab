"""إعدادات التطبيق العالمية والثوابت."""

from __future__ import annotations

from pathlib import Path

APP_NAME = "LumaGrab"
APP_VERSION = "0.1.0"
APP_TAGLINE = "Grab the Light. Keep the Moment."

ROOT_DIR = Path(__file__).resolve().parents[1]
ASSETS_DIR = ROOT_DIR / "assets"

DEFAULT_MAX_CONCURRENT = 3
DEFAULT_MAX_RETRIES = 3
RETRY_DELAYS = [2, 5, 10, 30, 60]  # ثوانٍ

SUPPORTED_QUALITIES = ["best", "2160p", "1440p", "1080p", "720p", "480p", "360p", "audio"]
SUPPORTED_CONTAINERS = ["mp4", "mkv"]
SUPPORTED_AUDIO_FORMATS = ["mp3", "m4a", "wav", "flac"]
SUPPORTED_SUBTITLE_FORMATS = ["srt", "vtt"]

LANGUAGES = {"en": "English", "ar": "العربية"}
THEMES = {"system": "حسب النظام", "light": "فاتح", "dark": "داكن"}