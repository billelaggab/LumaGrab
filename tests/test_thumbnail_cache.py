"""اختبارات كاش الصور المصغرة."""

import tempfile
from pathlib import Path
from unittest.mock import patch

import pytest

from app.core.thumbnail_cache import ThumbnailCache


@pytest.fixture
def cache_dir(tmp_path):
    return tmp_path / "thumbs"


def test_key_and_path_deterministic(cache_dir):
    """مفتاح الكاش ومسار الملف محدديان لنفس الرابط."""

    cache = ThumbnailCache(cache_dir)
    url = "https://example.com/thumbnail.jpg"

    key1 = cache._key(url)
    key2 = cache._key(url)
    assert key1 == key2
    assert key1.endswith(".jpg")

    path1 = cache._path(url)
    path2 = cache._path(url)
    assert path1 == path2


def test_get_returns_none_when_missing(cache_dir):
    """يُعيد get() قيمة None للصورة غير المخزنة."""

    cache = ThumbnailCache(cache_dir)
    assert cache.get("https://example.com/missing.jpg") is None


def test_download_nonexistent_url_returns_none(cache_dir):
    """يُعيد download() قيمة None عند فشل التحميل."""

    cache = ThumbnailCache(cache_dir)
    result = cache.download("https://nonexistent.invalid/image.jpg", timeout=2)
    assert result is None


def test_enforce_limit_removes_oldest(cache_dir):
    """يحذف أقدم الملفات عند تجاوز الحد الأقصى لحجم الكاش."""

    cache = ThumbnailCache(cache_dir)
    cache.MAX_CACHE_MB = 0  # कोई ملف غير مسموح

    url1 = "https://example.com/1.jpg"
    url2 = "https://example.com/2.jpg"

    # إنشاء ملفين وهميين مباشرة
    p1 = cache._path(url1)
    p2 = cache._path(url2)
    p1.write_bytes(b"a" * 1000)
    p2.write_bytes(b"b" * 1000)

    cache._enforce_limit()

    # يجب أن يُحذف كل الملفات لأن الحد 0
    remaining = list(cache_dir.iterdir())
    assert len(remaining) == 0


def test_cache_dir_creation(cache_dir):
    """يُنشأ مجلد الكاش إن لم يكن موجوداً."""

    assert not cache_dir.exists()
    ThumbnailCache(cache_dir)
    assert cache_dir.exists()