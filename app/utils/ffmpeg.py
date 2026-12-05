"""كشف ffmpeg وتثبيته تلقائياً.

الأولوية:
1. نسخة مرفقة داخل التطبيق (``assets/bin``).
2. نسخة مثبتة سابقاً في مجلد بيانات التطبيق (``<data>/bin``).
3. نسخة موجودة في متغير ``PATH``.

إن لم يوجد ffmpeg نحاول استخراجه من الأرشيف المرفق في ``files/`` (باستخدام
7-Zip إن توفّر)، ثم يمكن تنزيل بناء Windows رسمي عند طلب المستخدم فقط.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import threading
import zipfile
from pathlib import Path
from typing import Callable, Optional

# بناءات Windows تحتوي ffmpeg و ffprobe معاً.
WINDOWS_DOWNLOAD_URLS = (
    "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip",
    "https://github.com/yt-dlp/FFmpeg-Builds/releases/latest/download/ffmpeg-master-latest-win64-gpl.zip",
)

_BINARIES = ("ffmpeg", "ffprobe")
_lock = threading.Lock()
_download_failed = False

ProgressCallback = Callable[[int, int], None]


def _exe(name: str) -> str:
    """اسم الملف التنفيذي حسب النظام."""

    return f"{name}.exe" if os.name == "nt" else name


def ffmpeg_bin_dir() -> Path:
    """مجلد تثبيت ffmpeg داخل بيانات التطبيق."""

    from app.utils.paths import app_data_dir

    directory = app_data_dir() / "bin"
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def find_ffmpeg() -> Optional[Path]:
    """يبحث عن ffmpeg في كل الأماكن المدعومة."""

    from app.utils.paths import ffmpeg_path

    return ffmpeg_path()


def ffmpeg_available() -> bool:
    """هل ffmpeg متاح للاستخدام الآن؟"""

    return find_ffmpeg() is not None


def _archive_locations() -> list[Path]:
    """المجلدات التي قد تحتوي أرشيف ffmpeg مرفقاً."""

    from app.utils.paths import _app_base_dir, resource_path

    locations = [resource_path("bin"), _app_base_dir() / "files"]
    # داخل حزم PyInstaller تذهب datas إلى مجلد _MEIPASS (عادة _internal).
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        locations.append(Path(meipass) / "files")
    locations.append(_app_base_dir() / "_internal" / "files")

    unique: list[Path] = []
    for location in locations:
        if location.exists() and location not in unique:
            unique.append(location)
    return unique


def _find_installed(directory: Path) -> Optional[Path]:
    candidate = directory / _exe("ffmpeg")
    return candidate if candidate.exists() else None


def _seven_zip() -> Optional[str]:
    """يبحث عن أداة 7-Zip: النسخة المرفقة ثم PATH ثم مسارات التثبيت."""

    from app.utils.paths import bin_path

    bundled = bin_path(_exe("7zr"))
    if bundled.exists():
        return str(bundled)

    for name in ("7z", "7za", "7zr"):
        found = shutil.which(name)
        if found:
            return found

    if os.name == "nt":
        for raw in (
            r"C:\Program Files\7-Zip\7z.exe",
            r"C:\Program Files (x86)\7-Zip\7z.exe",
        ):
            if Path(raw).exists():
                return raw
    return None


def _run_hidden(args: list[str]) -> bool:
    """يشغّل أداة خارجية دون فتح نافذة كونسول على Windows."""

    kwargs: dict = {}
    if os.name == "nt":
        kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    try:
        proc = subprocess.run(args, capture_output=True, timeout=300, **kwargs)
        return proc.returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def _copy_binaries(source: Path, destination: Path) -> list[Path]:
    """ينسخ ffmpeg و ffprobe من مجلد مؤقت إلى مجلد التثبيت."""

    copied: list[Path] = []
    for name in _BINARIES:
        filename = _exe(name)
        match = next((p for p in source.rglob(filename) if p.is_file()), None)
        if match is None:
            continue
        target = destination / filename
        shutil.copy2(match, target)
        if os.name != "nt":
            target.chmod(0o755)
        copied.append(target)
    return copied


def _extract_7z(archive: Path, destination: Path) -> list[Path]:
    """يستخرج ffmpeg/ffprobe من أرشيف .7z باستخدام أداة 7-Zip."""

    tool = _seven_zip()
    if not tool:
        return []

    with tempfile.TemporaryDirectory(prefix="lumagrab-ffmpeg-") as tmp:
        # -ir! يطابق الأسماء داخل المسارات المتداخلة في الأرشيف.
        patterns = [f"-ir!{_exe(name)}" for name in _BINARIES]
        args = [tool, "e", str(archive), f"-o{tmp}", "-y", *patterns]
        if not _run_hidden(args):
            return []
        return _copy_binaries(Path(tmp), destination)


def _extract_zip(archive: Path, destination: Path) -> list[Path]:
    """يستخرج ffmpeg/ffprobe من أرشيف .zip (مكتبة Python القياسية)."""

    copied: list[Path] = []
    try:
        with zipfile.ZipFile(archive) as zf:
            for info in zf.infolist():
                base = info.filename.rsplit("/", 1)[-1].lower()
                for name in _BINARIES:
                    if base != _exe(name).lower():
                        continue
                    target = destination / _exe(name)
                    with zf.open(info) as src, open(target, "wb") as out:
                        shutil.copyfileobj(src, out)
                    if os.name != "nt":
                        target.chmod(0o755)
                    copied.append(target)
                    break
    except (OSError, zipfile.BadZipFile):
        return []
    return copied


def install_bundled_ffmpeg() -> Optional[Path]:
    """يستخرج ffmpeg من أرشيف مرفق إن وُجد، ويعيد مساره."""

    destination = ffmpeg_bin_dir()
    for directory in _archive_locations():
        archives = sorted(directory.glob("ffmpeg*.7z")) + sorted(directory.glob("ffmpeg*.zip"))
        for archive in archives:
            if archive.suffix.lower() == ".7z":
                _extract_7z(archive, destination)
            else:
                _extract_zip(archive, destination)
            installed = _find_installed(destination)
            if installed:
                return installed
    return None


def _fetch(url: str, target: Path, progress: Optional[ProgressCallback]) -> bool:
    """ينزّل ملفاً مع الإبلاغ عن التقدم إلى مسار مؤقت ثم ينقله."""

    import requests

    temp = target.with_suffix(target.suffix + ".part")
    try:
        with requests.get(url, stream=True, timeout=(15, 120), allow_redirects=True) as response:
            response.raise_for_status()
            total = int(response.headers.get("content-length") or 0)
            downloaded = 0
            with open(temp, "wb") as out:
                for chunk in response.iter_content(chunk_size=256 * 1024):
                    if not chunk:
                        continue
                    out.write(chunk)
                    downloaded += len(chunk)
                    if progress:
                        progress(downloaded, total)
        temp.replace(target)
        return True
    except Exception:
        try:
            temp.unlink(missing_ok=True)
        except OSError:
            pass
        return False


def download_ffmpeg(
    progress: Optional[ProgressCallback] = None,
    force: bool = False,
) -> Optional[Path]:
    """ينزّل بناء ffmpeg رسمياً (Windows فقط) ويثبّته."""

    global _download_failed

    if os.name != "nt" or (_download_failed and not force):
        return None
    _download_failed = False

    from app.utils.paths import app_data_dir

    cache = app_data_dir() / "cache" / "ffmpeg"
    cache.mkdir(parents=True, exist_ok=True)
    archive = cache / "ffmpeg.zip"

    fetched = any(_fetch(url, archive, progress) for url in WINDOWS_DOWNLOAD_URLS)
    if not fetched or not zipfile.is_zipfile(archive):
        _download_failed = True
        try:
            archive.unlink(missing_ok=True)
        except OSError:
            pass
        return None

    _extract_zip(archive, ffmpeg_bin_dir())
    installed = _find_installed(ffmpeg_bin_dir())
    if installed:
        try:
            archive.unlink(missing_ok=True)
        except OSError:
            pass
    else:
        _download_failed = True
    return installed


def ensure_ffmpeg(
    download: bool = False,
    progress: Optional[ProgressCallback] = None,
    force_download: bool = False,
) -> Optional[Path]:
    """يضمن توفّر ffmpeg: كشف ثم استخراج من الأرشيف ثم تنزيل عند الطلب."""

    found = find_ffmpeg()
    if found:
        return found

    with _lock:
        found = find_ffmpeg()
        if found:
            return found

        found = install_bundled_ffmpeg()
        if found is None and download:
            found = download_ffmpeg(progress, force=force_download)
        return found
