"""استنتاج اسم المنصة من الرابط أو من extractor_key."""

from __future__ import annotations

import re
from typing import Optional

# أنماط المنصات المعروفة
PLATFORM_PATTERNS = [
    (r"youtube\.com|youtu\.be", "YouTube"),
    (r"instagram\.com", "Instagram"),
    (r"tiktok\.com", "TikTok"),
    (r"facebook\.com|fb\.watch", "Facebook"),
    (r"twitter\.com|x\.com", "Twitter/X"),
    (r"vimeo\.com", "Vimeo"),
    (r"dailymotion\.com", "Dailymotion"),
    (r"twitch\.tv", "Twitch"),
    (r"reddit\.com", "Reddit"),
    (r"soundcloud\.com", "SoundCloud"),
    (r"bilibili\.com", "Bilibili"),
]


def detect_platform_from_url(url: str) -> str:
    """استنتاج اسم المنصة من الرابط."""

    for pattern, name in PLATFORM_PATTERNS:
        if re.search(pattern, url, re.IGNORECASE):
            return name
    return "غير معروفة"


def detect_platform_from_extractor_key(extractor_key: str) -> str:
    """تحويل extractor_key من yt-dlp إلى اسم منصّة مقروء."""

    mapping = {
        "youtube": "YouTube",
        "instagram": "Instagram",
        "tiktok": "TikTok",
        "facebook": "Facebook",
        "twitter": "Twitter/X",
        "vimeo": "Vimeo",
        "dailymotion": "Dailymotion",
        "twitch": "Twitch",
        "reddit": "Reddit",
        "soundcloud": "SoundCloud",
        "bilibili": "Bilibili",
    }
    return mapping.get(extractor_key.lower(), extractor_key)


def detect_kind_from_url(url: str) -> str:
    """تصنيف نوع المحتوى من نمط الرابط (فيديو عادي / ريلز / إلخ)."""

    reel_patterns = [
        r"/reel/",
        r"/reels/",
        r"/shorts/",
        r"tiktok\.com",
    ]
    for pattern in reel_patterns:
        if re.search(pattern, url, re.IGNORECASE):
            return "reel"
    return "video"