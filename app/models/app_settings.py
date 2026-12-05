"""نموذج إعدادات التطبيق."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class AppSettings:
    """إعدادات التطبيق كاملة مع القيم الافتراضية."""

    # عام
    language: str = "en"              # en | ar
    theme: str = "system"             # light | dark | system
    save_dir: str = ""                # الافتراضي: مجلد Downloads/LumaGrab
    filename_template: str = "{platform} - {title} - {date}"

    # التحميل
    max_concurrent: int = 3           # 1..10
    speed_limit_kbps: int = 0         # 0 = بلا حد (مجموع كل التحميلات)
    max_retries: int = 3              # 0..10
    skip_duplicates: bool = False

    # الجودة الافتراضية
    default_quality: str = "1080p"
    default_fps: Optional[int] = None
    default_container: str = "mp4"
    default_audio_format: str = "mp3"
    default_audio_quality: str = "192"

    # الترجمات والميتاداتا
    download_subtitles: bool = False
    subtitle_langs: list[str] = field(default_factory=lambda: ["en"])
    subtitle_format: str = "srt"
    embed_metadata: bool = True
    embed_thumbnail: bool = False

    # الشبكة والحسابات
    proxy: str = ""
    cookies_file: str = ""
    cookies_from_browser: str = ""    # firefox | chrome | edge ... أو فارغ

    # السلوك
    watch_clipboard: bool = True
    minimize_to_tray: bool = True
    notify_on_complete: bool = True
    sound_on_complete: bool = True
    check_updates_on_start: bool = True
    shutdown_when_done: bool = False

    # المظهر
    accent_color: str = "#F5B700"  # اللون المميز (Hex)

    def clamp(self) -> "AppSettings":
        """تصحيح القيم خارج النطاق المسموح."""

        self.max_concurrent = max(1, min(10, self.max_concurrent))
        self.max_retries = max(0, min(10, self.max_retries))
        self.speed_limit_kbps = max(0, self.speed_limit_kbps)
        return self

    def to_dict(self) -> dict:
        """تحويل إلى قواموس للتخزين في JSON."""

        return {
            "schema_version": 1,
            "language": self.language,
            "theme": self.theme,
            "save_dir": self.save_dir,
            "filename_template": self.filename_template,
            "max_concurrent": self.max_concurrent,
            "speed_limit_kbps": self.speed_limit_kbps,
            "max_retries": self.max_retries,
            "skip_duplicates": self.skip_duplicates,
            "default_quality": self.default_quality,
            "default_fps": self.default_fps,
            "default_container": self.default_container,
            "default_audio_format": self.default_audio_format,
            "default_audio_quality": self.default_audio_quality,
            "download_subtitles": self.download_subtitles,
            "subtitle_langs": self.subtitle_langs,
            "subtitle_format": self.subtitle_format,
            "embed_metadata": self.embed_metadata,
            "embed_thumbnail": self.embed_thumbnail,
            "proxy": self.proxy,
            "cookies_file": self.cookies_file,
            "cookies_from_browser": self.cookies_from_browser,
            "watch_clipboard": self.watch_clipboard,
            "minimize_to_tray": self.minimize_to_tray,
            "notify_on_complete": self.notify_on_complete,
            "sound_on_complete": self.sound_on_complete,
            "check_updates_on_start": self.check_updates_on_start,
            "shutdown_when_done": self.shutdown_when_done,
            "accent_color": self.accent_color,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "AppSettings":
        """إنشاء كائن من قواموس، مع تجاهل المفاتيح غير المعروفة واستخدام القيم الافتراضية للناقصة."""

        defaults = cls()
        return cls(
            language=data.get("language", defaults.language),
            theme=data.get("theme", defaults.theme),
            save_dir=data.get("save_dir", defaults.save_dir),
            filename_template=data.get("filename_template", defaults.filename_template),
            max_concurrent=data.get("max_concurrent", defaults.max_concurrent),
            speed_limit_kbps=data.get("speed_limit_kbps", defaults.speed_limit_kbps),
            max_retries=data.get("max_retries", defaults.max_retries),
            skip_duplicates=data.get("skip_duplicates", defaults.skip_duplicates),
            default_quality=data.get("default_quality", defaults.default_quality),
            default_fps=data.get("default_fps", defaults.default_fps),
            default_container=data.get("default_container", defaults.default_container),
            default_audio_format=data.get("default_audio_format", defaults.default_audio_format),
            default_audio_quality=data.get("default_audio_quality", defaults.default_audio_quality),
            download_subtitles=data.get("download_subtitles", defaults.download_subtitles),
            subtitle_langs=data.get("subtitle_langs", defaults.subtitle_langs),
            subtitle_format=data.get("subtitle_format", defaults.subtitle_format),
            embed_metadata=data.get("embed_metadata", defaults.embed_metadata),
            embed_thumbnail=data.get("embed_thumbnail", defaults.embed_thumbnail),
            proxy=data.get("proxy", defaults.proxy),
            cookies_file=data.get("cookies_file", defaults.cookies_file),
            cookies_from_browser=data.get("cookies_from_browser", defaults.cookies_from_browser),
            watch_clipboard=data.get("watch_clipboard", defaults.watch_clipboard),
            minimize_to_tray=data.get("minimize_to_tray", defaults.minimize_to_tray),
            notify_on_complete=data.get("notify_on_complete", defaults.notify_on_complete),
            sound_on_complete=data.get("sound_on_complete", defaults.sound_on_complete),
            check_updates_on_start=data.get("check_updates_on_start", defaults.check_updates_on_start),
            shutdown_when_done=data.get("shutdown_when_done", defaults.shutdown_when_done),
            accent_color=data.get("accent_color", defaults.accent_color),
        )