"""تنفيذ yt-dlp كمحرك تحميل وتحليل (كمكتبة Python وليس CLI)."""

from __future__ import annotations

import threading
from typing import Optional

import yt_dlp

from app.core.engine import (
    AnalysisResult,
    BaseEngine,
    DownloadResult,
    EngineHooks,
)
from app.core.playlist import entry_thumbnail, entry_url, is_playlist_url
from app.core.progress_tracker import ProgressTracker
from app.models.app_settings import AppSettings
from app.models.download_task import (
    DownloadTask,
    ErrorInfo,
    ErrorKind,
    VideoKind,
)
from app.utils.platform_detect import (
    detect_kind_from_url,
    detect_platform_from_extractor_key,
)


class _Cancel(Exception):
    """استثناء داخلي للإيقاف المؤقت أو الإلغاء."""


class YtDlpEngine(BaseEngine):
    """محرك تحميل basado على yt_dlp.YoutubeDL."""

    def __init__(self) -> None:
        self._cancel_flag = threading.Event()
        self._current_task_id: Optional[str] = None
        self._progress = ProgressTracker()
        # حد السرعة لهذه المهمة بالبايت/ثانية (يُحقن من QueueManager)
        self.per_task_ratelimit: int = 0
        # تُحقن من QueueManager قبل التحميل؛ القيم الافتراضية تسمح بالاستخدام المستقل.
        self.settings: AppSettings = AppSettings()

    # ------------------------------------------------------------------
    # تحليل
    # ------------------------------------------------------------------
    def analyze(self, opts) -> AnalysisResult:  # type: ignore[override]
        """تحليل الرابط واستخراج الميتاداتا."""

        self._cancel_flag.clear()
        # قوائم التشغيل تُحلَّل مسطّحاً (extract_flat): بيانات الفيديوهات
        # كلها دون تنزيل ميتاداتا كل حلقة — فارق عملي: 3 ثوانٍ بدل دقيقتين.
        flat = is_playlist_url(opts.url) or opts.extract_flat_playlist
        ydl_opts = {
            "quiet": True,
            "no_warnings": True,
            "extract_flat": "in_playlist" if flat else False,
            "writethumbnail": False,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(opts.url, download=False)
        except Exception as exc:  # pragma: no cover - depends on network
            return AnalysisResult(
                url=opts.url,
                title="",
                platform="غير معروفة",
                kind=VideoKind.VIDEO,
                error=str(exc),
            )

        return self._info_to_analysis(info, opts)

    def _info_to_analysis(self, info: dict, opts) -> AnalysisResult:
        """تحويل معلومات yt-dlp إلى AnalysisResult."""

        raw_entries = info.get("entries") or []
        # قد تكون العناصر مُولِّدة (LazyList/Generator) → نحوّلها إلى قائمة
        entries = list(raw_entries)
        is_playlist = info.get("_type") == "playlist" or len(entries) > 1

        heights: list[int] = []
        fps_values: list[int] = []
        heights_fps: dict[int, list[int]] = {}
        for f in info.get("formats", []) or []:
            h = f.get("height")
            if h and h not in heights:
                heights.append(h)
            fr = f.get("fps")
            if fr and fr not in fps_values:
                fps_values.append(fr)
            # خريطة دقة ← معدلات إطاراتها (تنسيقات الفيديو فقط)
            if h and f.get("vcodec") not in (None, "none") and fr:
                bucket = heights_fps.setdefault(int(h), [])
                if int(fr) not in bucket:
                    bucket.append(int(fr))
        heights.sort(reverse=True)
        fps_values.sort(reverse=True)
        for bucket in heights_fps.values():
            bucket.sort()

        thumbnail_url = info.get("thumbnail")
        duration = info.get("duration")

        extractor = info.get("extractor_key", "") or ""
        platform = detect_platform_from_extractor_key(extractor) if extractor else "غير معروفة"
        try:
            kind = VideoKind(detect_kind_from_url(opts.url))
        except ValueError:
            kind = VideoKind.VIDEO

        return AnalysisResult(
            url=opts.url,
            title=info.get("title", ""),
            platform=platform,
            kind=kind,
            duration=duration,
            thumbnail_url=thumbnail_url,
            available_heights=heights,
            available_fps=fps_values,
            heights_fps=heights_fps,
            playlist_id=(
                info.get("id") if info.get("_type") == "playlist" else None
            ),
            is_playlist=is_playlist,
            playlist_count=len(entries) if entries else None,
            entries=[
                {
                    "title": e.get("title", ""),
                    "id": e.get("id", ""),
                    "url": entry_url(e),
                    "thumbnail": entry_thumbnail(e),
                }
                for e in entries
                if isinstance(e, dict)
            ],
        )

    # ------------------------------------------------------------------
    # تحميل
    # ------------------------------------------------------------------
    def download(self, task: DownloadTask, hooks: EngineHooks) -> DownloadResult:  # type: ignore[override]
        """تنفيذ تحميل مهمة باستخدام yt-dlp."""

        self._cancel_flag.clear()
        self._current_task_id = task.id
        self._progress.reset()

        from app.core.format_builder import build_ytdlp_opts
        from app.utils.ffmpeg import ensure_ffmpeg
        from app.utils.paths import archive_path

        # تثبيت تلقائي صامت من الأرشيف المرفق عند غياب ffmpeg.
        ffmpeg = ensure_ffmpeg()
        ffmpeg_location = str(ffmpeg) if ffmpeg else None

        ydl_opts = build_ytdlp_opts(
            task=task,
            settings=self.settings,
            hooks=hooks,
            ffmpeg_location=ffmpeg_location,
            per_task_ratelimit=self.per_task_ratelimit,
            archive_path=str(archive_path()),
        )

        # ربط progress hook مع تتبع التقدم المجمّع
        original_progress = ydl_opts["progress_hooks"][0]

        def progress_hook(d: dict) -> None:
            if self._cancel_flag.is_set():
                raise _Cancel()
            # نُجمّع تقدم الفيديو والصوت في نسبة واحدة مستقرة قبل تمريره للواجهة
            info = self._progress.update(d)
            if info is not None:
                percent, speed, eta, downloaded, total = info
                d["_percent"] = percent
                d["_speed"] = speed
                d["speed"] = speed
                d["eta"] = eta
                d["downloaded_bytes"] = downloaded
                d["total_bytes"] = total
            original_progress(d)

        ydl_opts["progress_hooks"] = [progress_hook]

        output_path: Optional[str] = None
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(task.url, download=True)
                output_path = self._extract_output_path(ydl, info)
        except _Cancel:
            # الإيقاف المؤقت: إبقاء .part، الإلغاء: حذف الملفات المؤقتة
            # يتم التمييز من قبل QueueManager عبر حالة المهمة
            return DownloadResult(
                task_id=task.id,
                output_path=None,
                success=False,
                error=ErrorInfo(
                    kind=ErrorKind.UNKNOWN,
                    message="تم إيقاف التحميل",
                    detail="تم الإلغاء من قبل المستخدم",
                    retryable=False,
                ),
            )
        except yt_dlp.utils.DownloadError as exc:
            return DownloadResult(
                task_id=task.id,
                output_path=None,
                success=False,
                error=self._classify_error(str(exc)),
            )
        except Exception as exc:  # pragma: no cover
            return DownloadResult(
                task_id=task.id,
                output_path=None,
                success=False,
                error=ErrorInfo(
                    kind=ErrorKind.UNKNOWN,
                    message=str(exc),
                    detail=str(exc),
                    retryable=True,
                ),
            )

        if output_path:
            task.output_path = output_path

        return DownloadResult(
            task_id=task.id,
            output_path=output_path,
            success=True,
        )

    @staticmethod
    def _extract_output_path(ydl, info) -> Optional[str]:
        """يستخرج مسار الملف النهائي من نتيجة yt-dlp بعد المعالجة اللاحقة."""

        if not isinstance(info, dict):
            return None

        path = info.get("filepath")
        if not path:
            requested = info.get("requested_downloads") or []
            if requested and isinstance(requested[0], dict):
                path = requested[0].get("filepath")
        if not path:
            try:
                path = ydl.prepare_filename(info)
            except Exception:  # pragma: no cover - defensive
                path = None
        return path or None

    def cancel(self) -> None:
        """يطلب إلغاء التحميل الحالي (يُرفع استثناء في progress_hook)."""

        self._cancel_flag.set()

    # ------------------------------------------------------------------
    # مساعدة داخلية
    # ------------------------------------------------------------------
    @staticmethod
    def _classify_error(message: str) -> ErrorInfo:
        """يصنف رسالة خطأ yt-dlp إلى ErrorKind."""

        msg = message.lower()

        if "drm" in msg or "protected" in msg:
            kind = ErrorKind.DRM
            retryable = False
        elif "geo-restricted" in msg or "not available in your country" in msg:
            kind = ErrorKind.UNAVAILABLE
            retryable = False
        elif "sign in" in msg or "login required" in msg:
            kind = ErrorKind.AUTH_REQUIRED
            retryable = False
        elif "unavailable" in msg or "removed" in msg or "deleted" in msg or "private" in msg:
            kind = ErrorKind.UNAVAILABLE
            retryable = False
        elif "unsupported" in msg or "no video found" in msg:
            kind = ErrorKind.UNSUPPORTED
            retryable = False
        elif "429" in msg or "rate limit" in msg or "too many requests" in msg:
            kind = ErrorKind.RATE_LIMITED
            retryable = True
        elif "no space" in msg or "permission" in msg or "disk" in msg:
            kind = ErrorKind.DISK
            retryable = False
        elif "ffmpeg" in msg or "postprocess" in msg:
            kind = ErrorKind.FFMPEG
            retryable = False
        elif "network" in msg or "timeout" in msg or "connection" in msg or "5xx" in msg or any(f" {code} " in f" {msg} " for code in range(500, 600)):
            kind = ErrorKind.NETWORK
            retryable = True
        else:
            kind = ErrorKind.UNKNOWN
            retryable = True

        return ErrorInfo(
            kind=kind,
            message=message,
            detail=message,
            retryable=retryable,
        )
