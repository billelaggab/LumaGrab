"""اختبارات كشف/تثبيت ffmpeg دون شبكة."""

import shutil
import sys
import zipfile

from app.utils import ffmpeg as ffmpeg_mod
from app.utils import paths


def _member(name: str) -> str:
    return ffmpeg_mod._exe(name)


def _make_zip(path, names=("ffmpeg", "ffprobe")) -> None:
    with zipfile.ZipFile(path, "w") as zf:
        for name in names:
            zf.writestr(f"build/bin/{_member(name)}", b"binary")


def test_ffmpeg_path_prefers_app_data(tmp_path, monkeypatch):
    appdata = tmp_path / "appdata"
    bin_dir = appdata / "bin"
    bin_dir.mkdir(parents=True)
    expected = bin_dir / ffmpeg_mod._exe("ffmpeg")
    expected.write_bytes(b"x")

    monkeypatch.setattr(paths, "bin_path", lambda name: tmp_path / "missing" / name)
    monkeypatch.setattr(paths, "app_data_dir", lambda: appdata)

    assert paths.ffmpeg_path() == expected


def test_ffmpeg_path_falls_back_to_path(tmp_path, monkeypatch):
    fallback = tmp_path / ffmpeg_mod._exe("ffmpeg")

    monkeypatch.setattr(paths, "bin_path", lambda name: tmp_path / "missing" / name)
    monkeypatch.setattr(paths, "app_data_dir", lambda: tmp_path / "appdata")
    monkeypatch.setattr(shutil, "which", lambda name: str(fallback))

    assert paths.ffmpeg_path() == fallback


def test_extract_zip_finds_nested_binaries(tmp_path):
    archive = tmp_path / "ffmpeg.zip"
    _make_zip(archive)
    destination = tmp_path / "dest"
    destination.mkdir()

    copied = ffmpeg_mod._extract_zip(archive, destination)

    assert sorted(p.name for p in copied) == sorted(
        ffmpeg_mod._exe(name) for name in ("ffmpeg", "ffprobe")
    )
    assert all(p.exists() for p in copied)


def test_install_bundled_ffmpeg_uses_archive(tmp_path, monkeypatch):
    archives = tmp_path / "files"
    archives.mkdir()
    _make_zip(archives / "ffmpeg-build.zip")
    destination = tmp_path / "bin"
    destination.mkdir()

    monkeypatch.setattr(ffmpeg_mod, "_archive_locations", lambda: [archives])
    monkeypatch.setattr(ffmpeg_mod, "ffmpeg_bin_dir", lambda: destination)

    installed = ffmpeg_mod.install_bundled_ffmpeg()

    assert installed is not None
    assert installed.name == ffmpeg_mod._exe("ffmpeg")
    assert installed.exists()


def test_install_bundled_ffmpeg_without_archive(tmp_path, monkeypatch):
    monkeypatch.setattr(ffmpeg_mod, "_archive_locations", lambda: [tmp_path])
    monkeypatch.setattr(ffmpeg_mod, "ffmpeg_bin_dir", lambda: tmp_path)

    assert ffmpeg_mod.install_bundled_ffmpeg() is None


def test_seven_zip_prefers_bundled(tmp_path, monkeypatch):
    bundled = tmp_path / ffmpeg_mod._exe("7zr")
    bundled.write_bytes(b"binary")

    monkeypatch.setattr(paths, "bin_path", lambda name: bundled)
    monkeypatch.setattr(shutil, "which", lambda name: "C:/tools/7z.exe")

    assert ffmpeg_mod._seven_zip() == str(bundled)


def test_seven_zip_falls_back_to_path(tmp_path, monkeypatch):
    monkeypatch.setattr(paths, "bin_path", lambda name: tmp_path / "missing" / name)
    monkeypatch.setattr(
        shutil, "which", lambda name: "C:/tools/7z.exe" if name == "7z" else None
    )

    assert ffmpeg_mod._seven_zip() == "C:/tools/7z.exe"


def test_archive_locations_include_meipass_files(tmp_path, monkeypatch):
    meipass = tmp_path / "_internal"
    archive_dir = meipass / "files"
    archive_dir.mkdir(parents=True)

    monkeypatch.setattr(paths, "resource_path", lambda rel: tmp_path / "assets" / rel)
    monkeypatch.setattr(paths, "_app_base_dir", lambda: tmp_path)
    monkeypatch.setattr(sys, "_MEIPASS", str(meipass), raising=False)

    assert archive_dir in ffmpeg_mod._archive_locations()


def test_bad_zip_is_ignored(tmp_path):
    archive = tmp_path / "ffmpeg.zip"
    archive.write_bytes(b"not a zip")
    destination = tmp_path / "dest"
    destination.mkdir()

    assert ffmpeg_mod._extract_zip(archive, destination) == []
