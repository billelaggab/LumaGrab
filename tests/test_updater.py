"""اختبارات محدث yt-dlp."""

import hashlib
import tempfile
from pathlib import Path
from unittest.mock import MagicMock

import pytest

from app.core.updater import YtDlpUpdater


@pytest.fixture
def updater(tmp_path):
    return YtDlpUpdater(update_dir=tmp_path / "ytdlp_update")


def test_version_newer(updater):
    """مقارنة الإصدارات تعمل بشكل صحيح."""

    assert updater._version_newer("2025.2.1", "2025.1.1") is True
    assert updater._version_newer("2025.1.1", "2025.2.1") is False
    assert updater._version_newer("2025.1.1", "2025.1.1") is False
    assert updater._version_newer("2026.1.0", "2025.12.31") is True


def test_check_update_no_update(updater, monkeypatch):
    """عندما يكون الإصدار الحالي أحدث، لا يوجد تحديث."""

    fake_response = MagicMock()
    fake_response.raise_for_status = MagicMock()
    fake_response.json = MagicMock(
        return_value={"info": {"version": "2025.1.1", "package_url": "https://pypi.org/pypi/yt-dlp"}}
    )

    monkeypatch.setattr("app.core.updater.requests.get", lambda *a, **k: fake_response)

    available, version, url = updater.check_update("2025.1.1")
    assert available is False
    assert version is None


def test_check_update_available(updater, monkeypatch):
    """عندما يكون هناك إصدار أحدث، يُعاد الإصدار والرابط."""

    fake_response = MagicMock()
    fake_response.raise_for_status = MagicMock()
    fake_response.json = MagicMock(
        return_value={
            "info": {"version": "2025.2.1", "package_url": "https://pypi.org/pypi/yt-dlp/2025.2.1"}
        }
    )

    monkeypatch.setattr("app.core.updater.requests.get", lambda *a, **k: fake_response)

    available, version, url = updater.check_update("2025.1.1")
    assert available is True
    assert version == "2025.2.1"


def test_check_update_request_fails(updater, monkeypatch):
    """عند فشل طلب الشبكة، لا يوجد تحديث (لا يعطل التطبيق)."""

    import requests

    monkeypatch.setattr(
        "app.core.updater.requests.get",
        lambda *a, **k: (_ for _ in ()).throw(requests.RequestException("network")),
    )

    available, version, url = updater.check_update("2025.1.1")
    assert available is False
    assert version is None


def test_sha256_verification(updater, tmp_path):
    """التحقق من SHA-256 يتطابق مع المحتوى."""

    content = b"test content for hash"
    file_path = tmp_path / "test.whl"
    file_path.write_bytes(content)

    expected = hashlib.sha256(content).hexdigest()
    actual = updater._sha256(str(file_path))
    assert actual == expected


def test_sha256_mismatch(updater, tmp_path):
    """الهاش الخاطئ لا يتطابق."""

    file_path = tmp_path / "test.whl"
    file_path.write_bytes(b"content a")

    actual = updater._sha256(str(file_path))
    assert actual != "fakehash123"


def test_is_updated_available_false_when_empty(updater):
    """عندما لا يوجد مجلد محدّث، لا يوجد تحديث نشط."""

    assert updater.is_updated_available() is False


def test_revert_removes_update_dir(updater, tmp_path):
    """التراجع يحذف مجلد التحديث إذا وُجد."""

    update_dir = tmp_path / "ytdlp_update"
    live_dir = update_dir / "ytdlp_update"
    live_dir.mkdir(parents=True)
    (live_dir / "marker.txt").write_text("test")

    assert live_dir.exists()
    updater.revert()
    assert not live_dir.exists()


def test_revert_when_no_update_dir(updater):
    """التراجع عندما لا يوجد مجلد محدّث ينجح (لا شيء ليُحذف)."""

    assert updater.revert() is True