"""اختبارات تصنيف أخطاء yt-dlp."""

import pytest

from app.core.ytdlp_engine import YtDlpEngine
from app.models.download_task import ErrorKind


@pytest.fixture
def engine():
    return YtDlpEngine()


@pytest.mark.parametrize(
    "message,expected_kind,retryable",
    [
        ("URLError: network timeout", ErrorKind.NETWORK, True),
        ("HTTP 500 Internal Server Error", ErrorKind.NETWORK, True),
        ("HTTP 429 Too Many Requests", ErrorKind.RATE_LIMITED, True),
        ("rate limit exceeded", ErrorKind.RATE_LIMITED, True),
        ("No space left on device", ErrorKind.DISK, False),
        ("Permission denied", ErrorKind.DISK, False),
        ("Video unavailable", ErrorKind.UNAVAILABLE, False),
        ("private video", ErrorKind.UNAVAILABLE, False),
        ("removed", ErrorKind.UNAVAILABLE, False),
        ("Sign in to confirm you are not a bot", ErrorKind.AUTH_REQUIRED, False),
        ("login required", ErrorKind.AUTH_REQUIRED, False),
        ("DRM protected", ErrorKind.DRM, False),
        ("Unsupported URL", ErrorKind.UNSUPPORTED, False),
        ("ffmpeg error", ErrorKind.FFMPEG, False),
        ("unknown error happened", ErrorKind.UNKNOWN, True),
    ],
)
def test_classify_error(engine, message, expected_kind, retryable):
    """يُصنف كل رسالة خطأ إلى ErrorKind الصحيح مع تحديد قابلية إعادة المحاولة."""

    info = engine._classify_error(message)
    assert info.kind == expected_kind, f"للرابط '{message}': المتوقع {expected_kind.value}، حصل {info.kind.value}"
    assert info.retryable == retryable, f"للرابط '{message}': المتوقع retryable={retryable}، حصل {info.retryable}"
    assert info.detail == message
    assert info.message == message