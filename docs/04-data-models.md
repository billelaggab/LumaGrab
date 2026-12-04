# 04 — نماذج البيانات

## التعدادات (Enums)

***python
class TaskState(Enum):
    QUEUED = "queued"
    ANALYZING = "analyzing"
    DOWNLOADING = "downloading"
    PROCESSING = "processing"     # دمج / تحويل / استخراج صوت
    PAUSED = "paused"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELED = "canceled"

class VideoKind(Enum):
    VIDEO = "video"
    REEL = "reel"                 # Reels / Shorts / TikTok
    AUDIO = "audio"
    DIRECT = "direct"
***

## نموذج المهمة

***python
@dataclass
class DownloadTask:
    id: str                       # UUID4
    url: str
    title: str
    platform: str
    kind: VideoKind
    thumbnail_url: str | None
    quality: str                  # "best" | "2160p" | "1080p" | ... | "audio"
    fps: int | None               # None = Original
    convert_fps: bool             # تحويل فعلي بعد التحميل
    container: str                # mp4 / mkv
    audio_format: str | None      # mp3 / m4a / wav / flac
    audio_quality: str            # "192" (kbps)
    save_dir: str
    subtitles: list[str]          # ["ar", "en"]
    subtitle_format: str          # srt / vtt
    state: TaskState
    progress: float               # 0..100 (مجمّع)
    speed: float                  # bytes/s
    eta: int | None               # seconds
    downloaded_bytes: int
    total_bytes: int | None
    retry_count: int
    error: str | None
    output_path: str | None
    playlist_id: str | None
    playlist_index: int | None
    created_at: datetime
    updated_at: datetime
***

## آلة الحالات

***text
                 ┌──────────────┐
      ┌─────────►   QUEUED     ◄──────────┐
      │          └──────┬───────┘          │
      │                 │ بدء              │ retry
      │          ┌──────▼───────┐          │
      │          │  ANALYZING   │          │
      │          └──────┬───────┘          │
      │                 │                  │
      │          ┌──────▼───────┐   خطأ    │
 resume          │ DOWNLOADING  ├──────────┤
      │          └──┬────────┬──┘          │
      │      pause  │        │ انتهى       │
┌─────┴─────┐       │  ┌─────▼──────┐      │
│  PAUSED   ◄───────┘  │ PROCESSING │      │
└───────────┘          └─────┬──────┘      │
                             │             │
                      ┌──────▼──────┐  ┌───┴────┐
                      │  COMPLETED  │  │ FAILED │
                      └─────────────┘  └────────┘

CANCELED: يمكن الوصول إليها من أي حالة غير نهائية.
***

### الانتقالات المسموحة

| من | إلى |
|---|---|
| QUEUED | ANALYZING, CANCELED |
| ANALYZING | DOWNLOADING, FAILED, CANCELED |
| DOWNLOADING | PROCESSING, PAUSED, FAILED, CANCELED, QUEUED (إعادة محاولة) |
| PROCESSING | COMPLETED, FAILED, CANCELED |
| PAUSED | QUEUED, CANCELED |
| FAILED | QUEUED (إعادة يدوية) |
| COMPLETED / CANCELED | حالات نهائية |

تُفرض هذه القواعد في دالة واحدة `QueueManager._transition()` ويُرفع استثناء عند أي انتقال غير مسموح.

## أخطاء المهام

***python
class ErrorKind(Enum):
    NETWORK = "network"           # قابل لإعادة المحاولة
    RATE_LIMITED = "rate_limited" # قابل مع تأخير أطول
    DISK = "disk"                 # لا مساحة / لا صلاحيات
    UNAVAILABLE = "unavailable"   # محذوف / خاص / محجوب جغرافيًا
    AUTH_REQUIRED = "auth"        # يحتاج كوكيز
    DRM = "drm"
    UNSUPPORTED = "unsupported"
    FFMPEG = "ffmpeg"
    UNKNOWN = "unknown"

@dataclass
class ErrorInfo:
    kind: ErrorKind
    message: str                  # للمستخدم (مترجمة)
    detail: str                   # للسجل (أصلية)
    retryable: bool
***

## قاعدة بيانات SQLite

الملف: `history.db` في مجلد بيانات المستخدم. يُفعَّل `PRAGMA journal_mode=WAL` و`PRAGMA foreign_keys=ON`.

### جدول `history`

***sql
CREATE TABLE IF NOT EXISTS history (
    id            TEXT PRIMARY KEY,
    url           TEXT NOT NULL,
    title         TEXT NOT NULL,
    platform      TEXT NOT NULL,
    kind          TEXT NOT NULL,
    quality       TEXT,
    container     TEXT,
    file_path     TEXT,
    file_size     INTEGER,
    duration      INTEGER,
    thumbnail_url TEXT,
    completed_at  TEXT NOT NULL      -- ISO 8601 UTC
);

CREATE INDEX IF NOT EXISTS idx_history_title    ON history(title COLLATE NOCASE);
CREATE INDEX IF NOT EXISTS idx_history_platform ON history(platform);
CREATE INDEX IF NOT EXISTS idx_history_date     ON history(completed_at DESC);
***

### جدول `queue`

***sql
CREATE TABLE IF NOT EXISTS queue (
    id          TEXT PRIMARY KEY,
    payload     TEXT NOT NULL,       -- JSON كامل لـ DownloadTask
    state       TEXT NOT NULL,
    position    INTEGER NOT NULL,    -- ترتيب الانتظار
    retry_count INTEGER NOT NULL DEFAULT 0,
    created_at  TEXT NOT NULL,
    updated_at  TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_queue_state_pos ON queue(state, position);
***

### جدول `meta`

***sql
CREATE TABLE IF NOT EXISTS meta (
    key   TEXT PRIMARY KEY,
    value TEXT
);
-- schema_version لإدارة الترحيل
***

### سياسات التخزين

- **الطابور:** يُكتب عند كل تغيير حالة جوهري. تقدّم التحميل (النسبة والسرعة) لا يُكتب باستمرار، بل كل 5 ثوانٍ أو عند الإيقاف.
- **عند الإقلاع:** المهام ذات الحالة `DOWNLOADING` أو `ANALYZING` أو `PROCESSING` تُعاد إلى `QUEUED` (آثار انهيار سابق)، وتستأنف من ملفات `.part`.
- **السجل:** عند اكتمال المهمة، تُنقل من `queue` إلى `history` داخل معاملة (transaction) واحدة.
- **البحث:** `LIKE` على العنوان والمنصة والرابط مع فهرس. عند تضخم البيانات يمكن الترقية إلى FTS5.
- **الترحيل:** رقم `schema_version` في `meta` وسكربتات ترحيل متسلسلة.
- **الاتصالات:** اتصال مستقل لكل خيط، أو قفل `threading.Lock` على اتصال مشترك مع `check_same_thread=False`.

## نموذج الإعدادات

***python
@dataclass
class AppSettings:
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
    default_fps: int | None = None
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
***