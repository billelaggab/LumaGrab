"""مُحدّث yt-dlp: فحص، تنزيل، التحقق من الهاش، التفعيل، التراجع."""

from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from typing import Optional, Tuple

import requests

from app.utils.paths import ytdlp_update_dir


class YtDlpUpdater:
    """إدارة تحديث مكتبة yt-dlp بشكل مستقل عن التطبيق."""

    PYPI_URL = "https://pypi.org/pypi/yt-dlp/json"

    def __init__(self, update_dir: Optional[Path] = None) -> None:
        self.update_dir = update_dir or ytdlp_update_dir()

    def check_update(self, current_version: str) -> Tuple[bool, Optional[str], Optional[str]]:
        """يتحقق من توفر تحديث.

        يعيد (متوفر, الإصدار_الجديد, رابط_الإصدارات).
        """

        try:
            resp = requests.get(self.PYPI_URL, timeout=15)
            resp.raise_for_status()
            data = resp.json()
            latest = data["info"]["version"]
            if self._version_newer(latest, current_version):
                return True, latest, data["info"].get("package_url")
        except (requests.RequestException, ValueError, KeyError):
            pass
        return False, None, None

    @staticmethod
    def _version_newer(a: str, b: str) -> bool:
        """مقارنة إصدارية بسيطة."""

        def parts(v: str):
            return [int(x) for x in v.split(".") if x.isdigit()]

        pa, pb = parts(a), parts(b)
        for x, y in zip(pa, pb):
            if x > y:
                return True
            if x < y:
                return False
        return len(pa) > len(pb)

    def download_update(self, version: str, progress_callback=None) -> Optional[Path]:
        """ينزّل Wheel من PyPI ويتحقق من SHA-256."""

        try:
            resp = requests.get(self.PYPI_URL, timeout=15)
            resp.raise_for_status()
            data = resp.json()
            releases = data.get("releases", {}).get(version, [])
            wheel = next(
                (r for r in releases if r.get("packagetype") == "bdist_wheel"),
                None,
            )
            if not wheel:
                return None

            url = wheel["url"]
            expected_hash = wheel.get("digests", {}).get("sha256")

            with requests.get(url, stream=True, timeout=60) as r:
                r.raise_for_status()
                tmp = tempfile.NamedTemporaryFile(suffix=".whl", delete=False)
                total = int(r.headers.get("content-length", 0))
                read = 0
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk:
                        tmp.write(chunk)
                        read += len(chunk)
                        if progress_callback:
                            progress_callback(read, total)
                tmp.close()

            # التحقق من الهاش
            if expected_hash:
                actual = self._sha256(tmp.name)
                if actual != expected_hash:
                    os.unlink(tmp.name)
                    return None

            return Path(tmp.name)
        except (requests.RequestException, OSError, ValueError):
            return None

    @staticmethod
    def _sha256(path: str) -> str:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                h.update(chunk)
        return h.hexdigest()

    def install_update(self, wheel_path: Path) -> bool:
        """يفك wheel ويستبدل النسخة الحالية بشكل ذري."""

        new_dir = self.update_dir / "ytdlp_update.new"
        old_dir = self.update_dir / "ytdlp_update.old"
        live_dir = self.update_dir / "ytdlp_update"

        # تنظيف محاولات سابقة
        shutil.rmtree(new_dir, ignore_errors=True)
        shutil.rmtree(old_dir, ignore_errors=True)

        try:
            with zipfile.ZipFile(wheel_path, "r") as z:
                z.extractall(new_dir)
        except (zipfile.BadZipFile, OSError):
            shutil.rmtree(new_dir, ignore_errors=True)
            return False

        # اختبار سريع: استيراد المجلد الجديد والتحقق من الإصدار
        if not self._smoke_test(new_dir):
            shutil.rmtree(new_dir, ignore_errors=True)
            return False

        # استبدال ذري مع إمكانية التراجع إن فشل النقل
        replaced = False
        try:
            if live_dir.exists():
                live_dir.rename(old_dir)
                replaced = True
            new_dir.rename(live_dir)
        except OSError:
            # استعادة النسخة القديمة إن أُزيلت بالفعل
            if replaced and old_dir.exists() and not live_dir.exists():
                try:
                    old_dir.rename(live_dir)
                except OSError:
                    pass
            shutil.rmtree(new_dir, ignore_errors=True)
            return False
        shutil.rmtree(old_dir, ignore_errors=True)
        return True

    def _smoke_test(self, dir_path: Path) -> bool:
        """يشغّل عملية فرعية تستورد المجلد الجديد وتطبع الإصدار."""

        try:
            result = subprocess.run(
                [sys.executable, "-c", "import sys; sys.path.insert(0, r'%s'); import yt_dlp; print(yt_dlp.version.__version__)" % str(dir_path)],
                capture_output=True,
                text=True,
                timeout=30,
            )
            return result.returncode == 0 and bool(result.stdout.strip())
        except (subprocess.TimeoutExpired, OSError):
            return False

    def is_updated_available(self) -> bool:
        """يتحقق إذا كان هناك إصدار محدّث مفعّل حالياً."""

        return (self.update_dir / "ytdlp_update").exists()

    def revert(self) -> bool:
        """العودة إلى الإصدار المضمّن (حذف المجلد المحدّث)."""

        live_dir = self.update_dir / "ytdlp_update"
        if live_dir.exists():
            try:
                shutil.rmtree(live_dir)
                return True
            except OSError:
                return False
        return True