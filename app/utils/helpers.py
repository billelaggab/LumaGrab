"""دوال مساعدة لتنسيق الحجم والوقت والسرعة وتنظيف أسماء الملفات."""

from __future__ import annotations

import re
import unicodedata
from typing import Optional


def format_bytes(num_bytes: Optional[int], suffix: str = "B") -> str:
    """تنسيق حجم بايت إلى مقروء بالبشر."""

    if num_bytes is None or num_bytes < 0:
        return "غير معروف"
    if num_bytes == 0:
        return "0 " + suffix

    for unit in ["", "K", "M", "G", "T"]:
        if abs(num_bytes) < 1024.0:
            return f"{num_bytes:3.1f} {unit}{suffix}"
        num_bytes /= 1024.0
    return f"{num_bytes:.1f} P{suffix}"


def format_seconds(seconds: Optional[int]) -> str:
    """تنسيق الثواني إلى HH:MM:SS أو MM:SS."""

    if seconds is None or seconds < 0:
        return "--:--"
    seconds = int(seconds)
    hours, remainder = divmod(seconds, 3600)
    minutes, secs = divmod(remainder, 60)
    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"


def format_speed(bytes_per_sec: Optional[float]) -> str:
    """تنسيق سرعة التحميل."""

    if bytes_per_sec is None or bytes_per_sec <= 0:
        return "-- KB/s"
    return f"{format_bytes(int(bytes_per_sec), suffix='')}/s"


def sanitize_filename(name: str, max_length: int = 150) -> str:
    """تنظيف اسم ملف من المحارف الممنوعة على Windows مع دعم العناوين العربية."""

    # محارف ممنوعة في أسماء ملفات Windows
    forbidden = r'<>:"/\\|?*'
    name = "".join("_" if ch in forbidden else ch for ch in name)

    # إزالة المحارف التحكمية
    name = "".join(
        ch for ch in name if unicodedata.category(ch)[0] != "C"
    ).strip()

    # تقطيع الطول
    if len(name) > max_length:
        name = name[:max_length].rstrip()

    return name or "file"


def parse_template_variables(template: str) -> list[str]:
    """استخراج المتغيرات {var} من قالب التسمية."""

    return re.findall(r"\{(\w+)\}", template)


KNOWN_TEMPLATE_VARS = {
    "platform", "title", "date", "uploader", "id", "quality", "index",
}