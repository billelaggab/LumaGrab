"""أدوات وقت موحّدة (UTC بدون منطقة زمنية) لتجنب تحذيرات utcnow المهجورة."""

from __future__ import annotations

from datetime import datetime, timezone


def utcnow() -> datetime:
    """يعيد الوقت الحالي بتوقيت UTC ككائن naive (متوافق مع التخزين الحالي)."""

    return datetime.now(timezone.utc).replace(tzinfo=None)
