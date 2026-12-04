"""بناء خيارات تنسيق yt-dlp من اختيار الجودة ومعدل الإطارات."""

from __future__ import annotations

from typing import Optional

from app.models.download_task import VideoKind


QUALITY_HEIGHTS = {
    "best": None,
    "2160p": 2160,
    "1440p": 1440,
    "1080p": 1080,
    "720p": 720,
    "480p": 480,
    "360p": 360,
    "audio": None,
}


def build_format(height: Optional[int], fps: Optional[int]) -> str:
    """بناء سلسلة `format` لـ yt-dlp.

    يختار ستريم الفيديو بناءً على الارتفاع ومعدل الإطارات دون إعادة ترميز.
    الستريم الصوتي يُضاف تلقائياً (+ba) مع fallbacks متدرجة.
    """

    parts = ["bv*"]
    if height is not None:
        parts.append(f"[height<={height}]")
    if fps is not None:
        parts.append(f"[fps<={fps}]")
    parts.append("+ba")

    # fallbacks متدرجة
    fallback_parts = ["b"]
    if height is not None:
        fallback_parts.append(f"[height<={height}]")
    if fps is not None:
        fallback_parts.append(f"[fps<={fps}]")

    return "".join(parts) + "/" + "".join(fallback_parts) + "/b"


def build_outtmpl(template: str, save_dir: str) -> str:
    """بناء قالب اسم الإخراج (outtmpl) لملف التحميل.

    يحول المتغيرات البسيطة {platform}, {title}, إلخ إلى صيغة yt-dlp.
    """

    mapping = {
        "platform": "%(extractor_key)s",
        "title": "%(title).150B",
        "date": "%(upload_date>%Y-%m-%d)s",
        "uploader": "%(uploader)s",
        "id": "%(id)s",
        "quality": "%(height)sp",
        "index": "%(playlist_index)s",
    }

    result = template
    for var, ytdlp_var in mapping.items():
        result = result.replace("{" + var + "}", ytdlp_var)

    # إضافة امتداد الملف في النهاية
    if not result.endswith(".%(ext)s"):
        result = result + ".%(ext)s"

    # دمج مجلد الحفظ
    if save_dir:
        result = save_dir.replace("\\", "/") + "/" + result

    return result


def build_ytdlp_opts(
    task,
    settings,
    hooks,
    ffmpeg_location: Optional[str] = None,
    per_task_ratelimit: int = 0,
    archive_path: Optional[str] = None,
) -> dict:
    """بناء القاموس الكامل من خيارات yt-dlp لمهمة معينة."""

    opts: dict = {
        "outtmpl": build_outtmpl(settings.filename_template, task.save_dir),
        "continuedl": True,
        "retries": 5,
        "fragment_retries": 5,
        "noplaylist": True,
        "ffmpeg_location": ffmpeg_location,
        "progress_hooks": [hooks.progress],
        "postprocessor_hooks": [hooks.post],
        "quiet": True,
        "no_warnings": True,
    }

    if per_task_ratelimit > 0:
        opts["ratelimit"] = per_task_ratelimit

    if settings.proxy:
        opts["proxy"] = settings.proxy

    if settings.cookies_file:
        opts["cookiefile"] = settings.cookies_file

    if settings.cookies_from_browser:
        opts["cookiesfrombrowser"] = (settings.cookies_from_browser,)

    if settings.skip_duplicates and archive_path:
        opts["download_archive"] = archive_path

    # postprocessors
    postprocessors: list[dict] = []

    if task.kind == VideoKind.AUDIO:
        opts["format"] = "ba/b"
        postprocessors.append({
            "key": "FFmpegExtractAudio",
            "preferredcodec": task.audio_format or "mp3",
            "preferredquality": task.audio_quality,
        })
    else:
        height = QUALITY_HEIGHTS.get(task.quality)
        opts["format"] = build_format(height, task.fps)
        opts["merge_output_format"] = task.container

    if task.subtitles:
        opts.update(
            writesubtitles=True,
            writeautomaticsub=True,
            subtitleslangs=task.subtitles,
        )
        postprocessors.append({
            "key": "FFmpegSubtitlesConvertor",
            "format": task.subtitle_format,
        })

    if settings.embed_metadata:
        postprocessors.append({"key": "FFmpegMetadata"})

    if settings.embed_thumbnail:
        opts["writethumbnail"] = True
        postprocessors.append({"key": "EmbedThumbnail"})

    opts["postprocessors"] = postprocessors
    return opts