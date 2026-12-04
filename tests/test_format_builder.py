"""اختبارات بناء تنسيق yt-dlp."""

import pytest

from app.core.format_builder import build_format, build_outtmpl


@pytest.mark.parametrize(
    "height,fps,expected",
    [
        (1080, None, "bv*[height<=1080]+ba/b[height<=1080]/b"),
        (720, 30, "bv*[height<=720][fps<=30]+ba/b[height<=720][fps<=30]/b"),
        (None, None, "bv*+ba/b/b"),
        (2160, 60, "bv*[height<=2160][fps<=60]+ba/b[height<=2160][fps<=60]/b"),
    ],
)
def test_build_format(height, fps, expected):
    assert build_format(height, fps) == expected


def test_build_outtmpl():
    result = build_outtmpl("{platform} - {title} - {date}", "/downloads")
    assert "%(extractor_key)s" in result
    assert "%(title).150B" in result
    assert "%(upload_date>%Y-%m-%d)s" in result
    assert result.endswith(".%(ext)s")
    assert result.startswith("/downloads/")


def test_build_outtmpl_no_dir():
    result = build_outtmpl("{title}", "")
    assert result.startswith("%(title).150B.%(ext)s")