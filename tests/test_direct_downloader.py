"""اختبارات محمل الروابط المباشرة."""

import tempfile
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from threading import Thread

import pytest

from app.core.direct_downloader import DirectDownloader


class RangeHandler(BaseHTTPRequestHandler):
    """معالج HTTP بسيط يدعم HEAD و Range للاستئناف."""

    def do_HEAD(self):
        self.send_response(200)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(len(self.server.content)))
        self.send_header("Content-Type", "application/octet-stream")
        self.end_headers()

    def do_GET(self):
        start = 0
        status = 200

        if "Range" in self.headers:
            rng = self.headers["Range"]
            if rng.startswith("bytes="):
                try:
                    spec = rng.split("=")[1]
                    if "-" in spec:
                        start_str = spec.split("-")[0]
                        start = int(start_str) if start_str else 0
                except (ValueError, IndexError):
                    start = 0
            status = 206

        self.send_response(status)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(len(self.server.content) - start))
        self.send_header("Content-Type", "application/octet-stream")
        self.end_headers()

        self.wfile.write(self.server.content[start:])

    def log_message(self, format, *args):
        pass


@pytest.fixture
def http_server(tmp_path):
    """خادم HTTP محلي يخدم ملفاً وهمياً."""

    content = b"X" * 10000  # 10 كيلوبايت
    server = HTTPServer(("127.0.0.1", 0), RangeHandler)
    server.content = content
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield server, server.server_address[1]
    server.shutdown()


def test_download_full_file(http_server, tmp_path):
    """تنزيل ملف كامل بنجاح."""

    server, port = http_server
    url = f"http://127.0.0.1:{port}/file.bin"
    output = tmp_path / "output.bin"

    downloader = DirectDownloader(url, str(output))
    result = downloader.download(max_retries=1)

    assert result.success is True
    assert output.exists()
    assert output.read_bytes() == b"X" * 10000


def test_download_resume(http_server, tmp_path):
    """استئناف التحميل من ملف جزئي موجود."""

    server, port = http_server
    url = f"http://127.0.0.1:{port}/file.bin"
    output = tmp_path / "output.bin"
    part = tmp_path / "output.bin.part"

    # إنشاء جزء موجود بحجم 5000 بايت
    part.write_bytes(b"Y" * 5000)

    downloader = DirectDownloader(url, str(output))
    result = downloader.download(max_retries=1)

    assert result.success is True
    assert output.exists()
    data = output.read_bytes()
    assert len(data) == 10000
    assert data[:5000] == b"Y" * 5000
    assert data[5000:] == b"X" * 5000


def test_download_nonexistent_url_fails(tmp_path):
    """فشل التحميل من رابط غير موجود."""

    url = "http://127.0.0.1:1/nonexistent.bin"
    output = tmp_path / "output.bin"

    downloader = DirectDownloader(url, str(output))
    result = downloader.download(max_retries=1)

    assert result.success is False
    assert result.error is not None