"""نموذج مهمة التحميل وآلة الحالات."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional

from app.utils.timeutil import utcnow


class TaskState(str, Enum):
    """حالات مهمة التحميل."""

    QUEUED = "queued"
    ANALYZING = "analyzing"
    DOWNLOADING = "downloading"
    PROCESSING = "processing"  # دمج / تحويل / استخراج صوت
    PAUSED = "paused"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELED = "canceled"


class VideoKind(str, Enum):
    """نوع المحتوى."""

    VIDEO = "video"      # فيديو عادي
    REEL = "reel"        # Reels / Shorts / TikTok
    AUDIO = "audio"      # صوت فقط
    DIRECT = "direct"    # رابط مباشر


class ErrorKind(str, Enum):
    """تصنيف أخطاء التحميل."""

    NETWORK = "network"          # قابل لإعادة المحاولة
    RATE_LIMITED = "rate_limited"  # قابل مع تأخير أطول
    DISK = "disk"                # لا مساحة / لا صلاحيات
    UNAVAILABLE = "unavailable"  # محذوف / خاص / محجوب جغرافيًا
    AUTH_REQUIRED = "auth"       # يحتاج كوكيز
    DRM = "drm"
    UNSUPPORTED = "unsupported"
    FFMPEG = "ffmpeg"
    UNKNOWN = "unknown"


@dataclass
class ErrorInfo:
    """معلومات الخطأ."""

    kind: ErrorKind
    message: str  # للمستخدم (مترجمة)
    detail: str  # للسجل (أصلية)
    retryable: bool = False


@dataclass
class DownloadTask:
    """بيانات مهمة التحميل."""

    id: str  # UUID4
    url: str
    title: str
    platform: str
    kind: VideoKind
    thumbnail_url: Optional[str] = None
    quality: str = "best"  # "best" | "2160p" | "1080p" | ... | "audio"
    fps: Optional[int] = None  # None = Original
    convert_fps: bool = False  # تحويل فعلي بعد التحميل
    container: str = "mp4"  # mp4 / mkv
    audio_format: Optional[str] = None  # mp3 / m4a / wav / flac
    audio_quality: str = "192"  # kbps
    save_dir: str = ""
    subtitles: list[str] = field(default_factory=list)
    subtitle_format: str = "srt"
    state: TaskState = TaskState.QUEUED
    progress: float = 0.0  # 0..100 (مجمّع)
    speed: float = 0.0  # bytes/s
    eta: Optional[int] = None  # seconds
    downloaded_bytes: int = 0
    total_bytes: Optional[int] = None
    retry_count: int = 0
    error: Optional[str] = None
    warning: Optional[str] = None  # تنبيه غير قاتل (مثال: FPS المطلوب غير متاح)
    output_path: Optional[str] = None
    playlist_id: Optional[str] = None
    playlist_index: Optional[int] = None
    playlist_title: Optional[str] = None  # عنوان قائمة التشغيل الأم
    created_at: datetime = field(default_factory=utcnow)
    updated_at: datetime = field(default_factory=utcnow)

    def to_dict(self) -> dict:
        """تحويل إلى قواموس للتخزين في SQLite."""

        return {
            "id": self.id,
            "url": self.url,
            "title": self.title,
            "platform": self.platform,
            "kind": self.kind.value,
            "thumbnail_url": self.thumbnail_url,
            "quality": self.quality,
            "fps": self.fps,
            "convert_fps": self.convert_fps,
            "container": self.container,
            "audio_format": self.audio_format,
            "audio_quality": self.audio_quality,
            "save_dir": self.save_dir,
            "subtitles": self.subtitles,
            "subtitle_format": self.subtitle_format,
            "state": self.state.value,
            "progress": self.progress,
            "speed": self.speed,
            "eta": self.eta,
            "downloaded_bytes": self.downloaded_bytes,
            "total_bytes": self.total_bytes,
            "retry_count": self.retry_count,
            "error": self.error,
            "warning": self.warning,
            "output_path": self.output_path,
            "playlist_id": self.playlist_id,
            "playlist_index": self.playlist_index,
            "playlist_title": self.playlist_title,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }

    @classmethod
    def from_dict(cls, data: dict) -> "DownloadTask":
        """إنشاء كائن من قواموس."""

        return cls(
            id=data["id"],
            url=data["url"],
            title=data["title"],
            platform=data["platform"],
            kind=VideoKind(data["kind"]),
            thumbnail_url=data.get("thumbnail_url"),
            quality=data.get("quality", "best"),
            fps=data.get("fps"),
            convert_fps=data.get("convert_fps", False),
            container=data.get("container", "mp4"),
            audio_format=data.get("audio_format"),
            audio_quality=data.get("audio_quality", "192"),
            save_dir=data.get("save_dir", ""),
            subtitles=data.get("subtitles", []),
            subtitle_format=data.get("subtitle_format", "srt"),
            state=TaskState(data.get("state", TaskState.QUEUED.value)),
            progress=data.get("progress", 0.0),
            speed=data.get("speed", 0.0),
            eta=data.get("eta"),
            downloaded_bytes=data.get("downloaded_bytes", 0),
            total_bytes=data.get("total_bytes"),
            retry_count=data.get("retry_count", 0),
            error=data.get("error"),
            warning=data.get("warning"),
            output_path=data.get("output_path"),
            playlist_id=data.get("playlist_id"),
            playlist_index=data.get("playlist_index"),
            playlist_title=data.get("playlist_title"),
            created_at=datetime.fromisoformat(data["created_at"]),
            updated_at=datetime.fromisoformat(data["updated_at"]),
        )