"""اختبارات مجمّع تقدم التحميل (ProgressTracker)."""

from __future__ import annotations

import pytest

from app.core.progress_tracker import ProgressTracker


class FakeClock:
    """ساعة وهمية لاختبار حساب السرعة دون انتظار حقيقي."""

    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        self.now += seconds


def test_uses_reported_speed_and_percent():
    tracker = ProgressTracker()
    result = tracker.update(
        {
            "status": "downloading",
            "filename": "v.mp4",
            "downloaded_bytes": 1024,
            "total_bytes": 2048,
            "speed": 512.0,
        }
    )
    assert result is not None
    percent, speed, _eta, downloaded, total = result
    assert percent == 50.0
    assert speed == 512.0
    assert downloaded == 1024
    assert total == 2048


def test_total_uses_expected_size_from_metadata():
    """الفيديو ثم الصوت: الحجم الكلي يجب أن يكون مجموعهما لا حجم الملف الحالي."""

    tracker = ProgressTracker()
    info = {"requested_formats": [{"filesize": 1000}, {"filesize": 500}]}

    tracker.update(
        {
            "status": "downloading",
            "filename": "v.mp4",
            "downloaded_bytes": 1000,
            "total_bytes": 1000,
            "info_dict": info,
        }
    )
    result = tracker.update(
        {
            "status": "downloading",
            "filename": "a.m4a",
            "downloaded_bytes": 100,
            "total_bytes": 500,
            "info_dict": info,
        }
    )

    assert result is not None
    percent, _speed, _eta, downloaded, total = result
    assert total == 1500
    assert downloaded == 1100
    assert percent == pytest.approx(73.33, abs=0.01)


def test_estimated_total_does_not_shrink():
    tracker = ProgressTracker()
    tracker.update(
        {
            "status": "downloading",
            "filename": "v.mp4",
            "downloaded_bytes": 100,
            "total_bytes_estimate": 1000,
        }
    )
    result = tracker.update(
        {
            "status": "downloading",
            "filename": "v.mp4",
            "downloaded_bytes": 200,
            "total_bytes_estimate": 800,
        }
    )
    assert result is not None
    assert result[4] == 1000


def test_speed_is_computed_when_missing():
    clock = FakeClock()
    tracker = ProgressTracker(clock=clock)
    tracker.update(
        {
            "status": "downloading",
            "filename": "v.mp4",
            "downloaded_bytes": 0,
            "total_bytes": 10000,
        }
    )
    clock.advance(1.0)
    result = tracker.update(
        {
            "status": "downloading",
            "filename": "v.mp4",
            "downloaded_bytes": 1000,
            "total_bytes": 10000,
            "speed": None,
        }
    )
    assert result is not None
    assert result[1] == pytest.approx(1000.0)


def test_speed_is_kept_briefly_when_missing():
    """لا نعرض 0 KB/s بينما التحميل مستمر وyt-dlp لم يُرسل سرعة."""

    clock = FakeClock()
    tracker = ProgressTracker(clock=clock)
    tracker.update(
        {
            "status": "downloading",
            "filename": "v.mp4",
            "downloaded_bytes": 100,
            "total_bytes": 1000,
            "speed": 500.0,
        }
    )
    clock.advance(0.5)
    result = tracker.update(
        {
            "status": "downloading",
            "filename": "v.mp4",
            "downloaded_bytes": 100,
            "total_bytes": 1000,
            "speed": None,
        }
    )
    assert result is not None
    assert result[1] == pytest.approx(500.0)


def test_unknown_total_gives_zero_percent_not_error():
    tracker = ProgressTracker()
    result = tracker.update(
        {
            "status": "downloading",
            "filename": "v.mp4",
            "downloaded_bytes": 0,
            "total_bytes": None,
            "total_bytes_estimate": None,
        }
    )
    assert result is not None
    assert result[0] == 0.0
    assert result[4] == 0


def test_finished_marks_full_progress():
    tracker = ProgressTracker()
    result = tracker.update(
        {
            "status": "finished",
            "filename": "v.mp4",
            "downloaded_bytes": 2048,
            "total_bytes": 2048,
        }
    )
    assert result is not None
    percent, speed, eta, downloaded, total = result
    assert percent == 100.0
    assert speed == 0.0
    assert eta == 0
    assert downloaded == total == 2048
