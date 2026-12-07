"""اختبارات بناء تنسيق yt-dlp."""

import pytest

from app.core.engine import EngineHooks
from app.core.format_builder import (
    build_format,
    build_outtmpl,
    build_single_format,
    build_ytdlp_opts,
)
from app.models.app_settings import AppSettings
from app.models.download_task import DownloadTask, VideoKind


@pytest.mark.parametrize(
    "height,fps,container,expected",
    [
        (
            1080,
            None,
            "mp4",
            "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/bv*[height<=1080]+ba/b[height<=1080]",
        ),
        (
            720,
            30,
            "mp4",
            # 1) FPS عند الارتفاع المطلوب بالضبط فقط
            "bv*[height<=720][height>=720][fps<=30][ext=mp4]+ba[ext=m4a]"
            "/bv*[height<=720][height>=720][fps<=30]+ba"
            # 2) الجودة أولاً بأي FPS
            "/bv*[height<=720][ext=mp4]+ba[ext=m4a]"
            "/bv*[height<=720]+ba"
            # 3) ملف واحد بنفس الترتيب
            "/b[height<=720][height>=720][fps<=30]"
            "/b[height<=720]",
        ),
        (None, None, "mp4", "bv*[ext=mp4]+ba[ext=m4a]/bv*+ba/b"),
        # Best: لا يوجد ارترس لفلتر FPS => يُتجاهل حفاظاً على أعلى جودة
        (None, 30, "mp4", "bv*[ext=mp4]+ba[ext=m4a]/bv*+ba/b"),
        (2160, 60, "mp4",
            "bv*[height<=2160][height>=2160][fps<=60][ext=mp4]+ba[ext=m4a]"
            "/bv*[height<=2160][height>=2160][fps<=60]+ba"
            "/bv*[height<=2160][ext=mp4]+ba[ext=m4a]"
            "/bv*[height<=2160]+ba"
            "/b[height<=2160][height>=2160][fps<=60]"
            "/b[height<=2160]"),
        (1080, None, "mkv", "bv*[height<=1080]+ba/b[height<=1080]"),
        # انحدار مُوثّق: فيديو 1080p60 فقط + طلب FPS=24 كان يسقط إلى 144p
        # (تنسيق 602). الآن يبقى البديل الأول مقتصراً على ارترس 1080p بالضبط،
        # فيمرّ yt-dlp إلى بديل "الجودة أولاً" ويحصل على 1080p.
        (1080, 24, "mp4",
            "bv*[height<=1080][height>=1080][fps<=24][ext=mp4]+ba[ext=m4a]"
            "/bv*[height<=1080][height>=1080][fps<=24]+ba"
            "/bv*[height<=1080][ext=mp4]+ba[ext=m4a]"
            "/bv*[height<=1080]+ba"
            "/b[height<=1080][height>=1080][fps<=24]"
            "/b[height<=1080]"),
    ],
)
def test_build_format(height, fps, container, expected):
    assert build_format(height, fps, container) == expected


def test_fps_filter_never_reaches_below_requested_height():
    """فلتر FPS لا يُملأ أبداً ببديل يقل عن الارتفاع المطلوب."""

    spec = build_format(1080, 24, "mp4")
    first_alternative = spec.split("/")[0]
    # البديل الأول (الأولوية القصوى) يجب أن يشترط الارتفاع المطلوب بالضبط
    # حتى لا يطابق تنسيقات جدّاً منخفضة الدقة مثل 144p@15fps.
    assert "[height>=1080]" in first_alternative
    assert "[fps<=24]" in first_alternative


@pytest.mark.parametrize(
    "height,fps,container,expected",
    [
        (1080, None, "mp4", "b[height<=1080][ext=mp4]/b[height<=1080]"),
        (
            720,
            30,
            "mp4",
            "b[height<=720][height>=720][fps<=30][ext=mp4]"
            "/b[height<=720][height>=720][fps<=30]"
            "/b[height<=720][ext=mp4]"
            "/b[height<=720]",
        ),
        # Best: فلتر FPS يُتجاهل (لا ارترس ارتفاع)
        (None, 30, "mp4", "b[ext=mp4]/b"),
        (1080, None, "mkv", "b[height<=1080]"),
        (None, None, "mp4", "b[ext=mp4]/b"),
    ],
)
def test_build_single_format(height, fps, container, expected):
    assert build_single_format(height, fps, container) == expected


def _task(**overrides) -> DownloadTask:
    data = {
        "id": "task-1",
        "url": "https://example.com/video",
        "title": "Sample",
        "platform": "YouTube",
        "kind": VideoKind.VIDEO,
        "quality": "1080p",
    }
    data.update(overrides)
    return DownloadTask(**data)


def _hooks() -> EngineHooks:
    return EngineHooks(progress=lambda _d: None, post=lambda _d: None)


def test_build_opts_merges_video_and_audio_with_ffmpeg(tmp_path):
    opts = build_ytdlp_opts(
        task=_task(),
        settings=AppSettings(save_dir=str(tmp_path)),
        hooks=_hooks(),
        ffmpeg_location="C:/ffmpeg/bin/ffmpeg.exe",
    )

    assert opts["format"] == (
        "bv*[height<=1080][ext=mp4]+ba[ext=m4a]"
        "/bv*[height<=1080]+ba/b[height<=1080]"
    )
    assert opts["merge_output_format"] == "mp4"
    assert opts["ffmpeg_location"] == "C:/ffmpeg/bin/ffmpeg.exe"


def test_build_opts_without_ffmpeg_uses_single_file(tmp_path):
    opts = build_ytdlp_opts(
        task=_task(),
        settings=AppSettings(save_dir=str(tmp_path)),
        hooks=_hooks(),
        ffmpeg_location=None,
    )

    assert opts["format"] == "b[height<=1080][ext=mp4]/b[height<=1080]"
    assert "merge_output_format" not in opts


def test_build_opts_normalizes_display_quality(tmp_path):
    opts = build_ytdlp_opts(
        task=_task(quality="4K", container="MKV"),
        settings=AppSettings(save_dir=str(tmp_path)),
        hooks=_hooks(),
        ffmpeg_location="C:/ffmpeg/bin/ffmpeg.exe",
    )

    assert "[height<=2160]" in opts["format"]
    assert opts["merge_output_format"] == "mkv"


def test_build_opts_audio_only_keeps_audio_stream(tmp_path):
    opts = build_ytdlp_opts(
        task=_task(kind=VideoKind.AUDIO, quality="audio", audio_format="mp3"),
        settings=AppSettings(save_dir=str(tmp_path)),
        hooks=_hooks(),
        ffmpeg_location="C:/ffmpeg/bin/ffmpeg.exe",
    )

    assert opts["format"] == "ba/b"
    assert opts["postprocessors"][0]["key"] == "FFmpegExtractAudio"


def test_build_outtmpl():
    result = build_outtmpl("{platform} - {title} - {date}", "/downloads")
    assert "%(extractor_key)s" in result
    assert "%(title).150B" in result
    assert "%(upload_date>%Y-%m-%d)s" in result
    assert result.endswith(".%(ext)s")
    assert result.startswith("/downloads/")


def test_build_outtmpl_no_dir():
    result = build_outtmpl("{title}", "")
    assert result.startswith("%(title).150B.%(ext)s")
