"""تصنيف الروابط واستخراج الميتاداتا (فيديو، قائمة، مباشر، ريلز)."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Optional

from app.core.engine import AnalysisResult, VideoKind
from app.utils.platform_detect import detect_kind_from_url, detect_platform_from_url


@dataclass
class URLAnalysis:
    """نتيجة تصنيف الرابط."""

    url: str
    platform: str
    kind: VideoKind  # "video" | "reel" | "audio" | "direct"
    is_playlist: bool = False
    playlist_id: Optional[str] = None
    confidence: float = 1.0


PLAYLIST_PATTERNS = [
    r"list=[a-zA-Z0-9_-]+",          # YouTube قائمة تشغيل
    r"/playlist/",                    # منصات عامة
]


DIRECT_FILE_PATTERNS = [
    r"\.(mp4|mkv|avi|mov|mp3|wav|flac|m4a|zip|pdf)($|\?)",
]


def analyze_url(url: str) -> URLAnalysis:
    """يصنف الرابط دون استدعاء yt-dlp (تحليل أولي سريع)."""

    is_playlist = any(re.search(p, url, re.IGNORECASE) for p in PLAYLIST_PATTERNS)
    is_direct = any(re.search(p, url, re.IGNORECASE) for p in DIRECT_FILE_PATTERNS)

    platform = detect_platform_from_url(url)

    if is_direct:
        kind = VideoKind.DIRECT
    else:
        kind_str = detect_kind_from_url(url)
        kind = VideoKind(kind_str)

    return URLAnalysis(
        url=url,
        platform=platform,
        kind=kind,
        is_playlist=is_playlist,
        playlist_id=_extract_playlist_id(url) if is_playlist else None,
    )


def _extract_playlist_id(url: str) -> Optional[str]:
    """يستخرج معرف القائمة من الرابط إذا وجد."""

    match = re.search(r"[?&]list=([a-zA-Z0-9_-]+)", url)
    if match:
        return match.group(1)
    return None


def analysis_to_result(analysis: URLAnalysis) -> AnalysisResult:
    """يحوّل URLAnalysis إلى AnalysisResult (للاستخدام مع المحرك المجرد)."""

    return AnalysisResult(
        url=analysis.url,
        title="",  # يُملأ لاحقاً من yt-dlp
        platform=analysis.platform,
        kind=analysis.kind,
        is_playlist=analysis.is_playlist,
        playlist_count=None,
        entries=[],
    )