"""منطق قوائم التشغيل: التعرّف السريع عليها وتوسيعها إلى مهام فردية.

يُوسَّع ناتج التحليل المسطّح (extract_flat) إلى مهمة تحميل واحدة لكل
فيديو، فتظهر كل حلقة بطاقة مستقلة في الطابور بتقدمها وإعادة محاولتها،
مع بطاقة قائمة قابلة للطي تجمعها في الأعلى.
"""

from __future__ import annotations

import re
from typing import Optional, Sequence

from app.core.engine import AnalysisResult
from app.models.download_task import DownloadTask, TaskState, VideoKind
from app.utils.platform_detect import detect_platform_from_url

# روابط قوائم التشغيل الخالصة فقط: /playlist?list=...
# لا تشمل المزيج watch?v=X&list=Y (يُحمَّل فيها فيديو واحد حسب noplaylist).
PURE_PLAYLIST_RE = re.compile(r"^https?://[^/?#]+/playlist[/?]", re.IGNORECASE)


def is_playlist_url(url: str) -> bool:
    """True إن كان الرابط قائمة تشغيل خالصة (لا مزيج فيديو + قائمة)."""

    return bool(url) and bool(PURE_PLAYLIST_RE.match(url.strip()))


def entry_url(entry: dict) -> str:
    """رابط الفيديو من عنصر قائمة تشغيل (مسطّح أو مُحلّى)."""

    return str(
        entry.get("webpage_url")
        or entry.get("original_url")
        or entry.get("url")
        or ""
    ).strip()


def entry_thumbnail(entry: dict) -> Optional[str]:
    """أول صورة مصغرة متاحة لعنصر قائمة التشغيل."""

    thumb = entry.get("thumbnail")
    if thumb:
        return thumb
    thumbs = entry.get("thumbnails") or []
    if thumbs:
        last = thumbs[-1] or {}
        return last.get("url")
    return None


def expand_playlist_tasks(
    analysis: AnalysisResult,
    *,
    quality: str,
    fps: Optional[int],
    container: str,
    save_dir: str,
    subtitles: Sequence[str] = (),
    audio_format: Optional[str] = None,
    state: TaskState = TaskState.QUEUED,
) -> list[DownloadTask]:
    """يحوّل نتيجة تحليل قائمة تشغيل إلى مهمة واحدة لكل فيديو.

    تحمل كل مهمة: ``playlist_id`` و``playlist_index`` و``playlist_title``
    لتمكّن الواجهة من تجميعها تحت بطاقة قائمة قابلة للطي.
    """

    if not analysis.is_playlist:
        return []

    entries = analysis.entries or []
    if not entries:
        return []

    playlist_id = analysis.playlist_id or analysis.url
    kind = VideoKind.AUDIO if quality == "audio" else VideoKind.VIDEO

    tasks: list[DownloadTask] = []
    for index, entry in enumerate(entries, start=1):
        if not isinstance(entry, dict):
            continue
        url = entry_url(entry)
        if not url:
            continue
        platform = detect_platform_from_url(url) or analysis.platform
        tasks.append(
            DownloadTask(
                id="",  # يُولَّد من QueueManager
                url=url,
                title=entry.get("title") or url,
                platform=platform,
                kind=kind,
                thumbnail_url=entry_thumbnail(entry),
                quality=quality,
                fps=fps,
                container=container,
                audio_format=audio_format if kind == VideoKind.AUDIO else None,
                subtitles=list(subtitles),
                save_dir=save_dir,
                playlist_id=playlist_id,
                playlist_index=index,
                playlist_title=analysis.title or "",
                state=state,
            )
        )
    return tasks
