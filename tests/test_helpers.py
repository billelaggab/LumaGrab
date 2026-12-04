"""اختبارات دوال المساعدة."""

import pytest

from app.utils.helpers import format_bytes, format_seconds, format_speed, sanitize_filename


def test_format_bytes():
    assert format_bytes(0) == "0 B"
    assert format_bytes(1024) == "1.0 KB"
    assert format_bytes(1048576) == "1.0 MB"
    assert format_bytes(None) == "غير معروف"


def test_format_seconds():
    assert format_seconds(None) == "--:--"
    assert format_seconds(0) == "00:00"
    assert format_seconds(65) == "01:05"
    assert format_seconds(3661) == "01:01:01"


def test_format_speed():
    assert format_speed(None) == "-- KB/s"
    assert format_speed(0) == "-- KB/s"
    assert "K/s" in format_speed(1024)


def test_sanitize_filename():
    assert sanitize_filename('file<>:"/\\|?*.txt') == "file_________.txt"
    assert sanitize_filename("") == "file"
    assert sanitize_filename("عربي") == "عربي"