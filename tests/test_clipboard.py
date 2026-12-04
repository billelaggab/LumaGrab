"""اختبارات مراقب الحافظة."""

from unittest.mock import MagicMock

import pytest
from PySide6.QtWidgets import QApplication

from app.core.clipboard import ClipboardMonitor

# Sicherstellen dass QApplication existiert
_app = QApplication.instance() or QApplication([])


def test_url_regex_matches_valid_urls():
    """التعبير النمطي يكتشف الروابط الصالحة."""

    monitor = ClipboardMonitor.__new__(ClipboardMonitor)  # تجنب __init__ الذي يحتاج Qt

    texts = [
        "https://www.youtube.com/watch?v=abc123",
        "http://example.com/video",
        "https://instagram.com/reel/xyz/",
        "رابط https://youtu.be/abc ونص آخر",
    ]

    for text in texts:
        urls = ClipboardMonitor.URL_REGEX.findall(text)
        assert len(urls) >= 1, f"يجب اكتشاف رابط في: {text}"


def test_url_regex_ignores_invalid():
    """يُتجاهل النص الذي ليس رابطاً صالحاً."""

    monitor = ClipboardMonitor.__new__(ClipboardMonitor)

    texts = [
        "just some text",
        "ftp://old-protocol.com",
        "",
        "not a url at all",
    ]

    for text in texts:
        urls = ClipboardMonitor.URL_REGEX.findall(text)
        assert len(urls) == 0, f"لا يجب اكتشاف روابط في: {text}"