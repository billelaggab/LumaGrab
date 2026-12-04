"""أدوات ffmpeg: كشف المسار، فحص الإصدار، تحويل FPS الفعلي."""

from __future__ import annotations

import shutil
import subprocess
from dataclasses import dataclass
from typing import Optional

from app.utils.paths import ffmpeg_path as _ffmpeg_path


@dataclass
class FFmpegInfo:
    """معلومات ffmpeg المكتشفة."""

    path: Optional[str]
    version: Optional[str]
    available: bool


def detect_ffmpeg() -> FFmpegInfo:
    """يكشف مسار ffmpeg ويفحص إصداره."""

    path = _ffmpeg_path()
    if path is None:
        return FFmpegInfo(path=None, version=None, available=False)

    try:
        result = subprocess.run(
            [str(path), "-version"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        if result.returncode == 0:
            first_line = result.stdout.splitlines()[0] if result.stdout else ""
            # استخراج رقم الإصدار من السطر الأول: ffmpeg version 6.0 ...
            version = None
            for part in first_line.split():
                if part.replace(".", "").isdigit():
                    version = part
                    break
            return FFmpegInfo(path=str(path), version=version, available=True)
    except (subprocess.TimeoutExpired, OSError, FileNotFoundError):
        pass

    return FFmpegInfo(path=str(path), version=None, available=False)


def convert_fps(
    input_path: str,
    output_path: str,
    target_fps: int,
    progress_callback=None,
) -> bool:
    """تحويل معدل الإطارات باستخدام ffmpeg (إعادة ترميز الفيديو فقط، نسخ الصوت).

    يعيد True عند النجاح، False عند الفشل.
    """

    cmd = [
        "ffmpeg",
        "-y",
        "-i", input_path,
        "-vf", f"fps={target_fps}",
        "-c:v", "libx264",
        "-crf", "18",
        "-preset", "medium",
        "-c:a", "copy",
        output_path,
    ]

    if progress_callback:
        # استخدام -progress pipe:1 لمراقبة التقدم
        cmd.insert(3, "-progress")
        cmd.insert(4, "pipe:1")
        cmd.insert(5, "-nostats")

    try:
        if progress_callback:
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            )
            # قراءة التقدم من stdout
            assert process.stdout is not None
            for line in process.stdout:
                line = line.strip()
                if line.startswith("out_time_ms="):
                    try:
                        ms = int(line.split("=", 1)[1])
                        seconds = ms / 1_000_000
                        progress_callback(seconds)
                    except (ValueError, IndexError):
                        continue
            process.wait()
            return process.returncode == 0
        else:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=3600)
            return result.returncode == 0
    except (subprocess.TimeoutExpired, OSError, FileNotFoundError):
        return False