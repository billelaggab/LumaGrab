"""اختبارات تحليل الروابط."""

import pytest

from app.core.url_analyzer import analyze_url
from app.models.download_task import VideoKind


@pytest.mark.parametrize(
    "url,kind",
    [
        ("https://www.youtube.com/shorts/abc123", VideoKind.REEL),
        ("https://www.instagram.com/reel/xyz/", VideoKind.REEL),
        ("https://www.tiktok.com/@user/video/123", VideoKind.REEL),
        ("https://www.youtube.com/watch?v=abc", VideoKind.VIDEO),
        ("https://vimeo.com/123456", VideoKind.VIDEO),
    ],
)
def test_detect_kind(url, kind):
    result = analyze_url(url)
    assert result.kind == kind


def test_playlist_detection():
    result = analyze_url("https://www.youtube.com/playlist?list=PLabc123")
    assert result.is_playlist is True
    assert result.playlist_id == "PLabc123"


def test_direct_link():
    result = analyze_url("https://example.com/file.zip")
    assert result.kind == VideoKind.DIRECT