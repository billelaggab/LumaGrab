"""اختبارات بناء تنسيق yt-dlp."""

from pathlib import Path

import pytest

from app.core.engine import AnalysisResult, EngineHooks
from app.core.format_builder import (
    build_format,
    build_outtmpl,
    build_single_format,
    build_ytdlp_opts,
    quality_mismatch,
)
from app.i18n.translator import Translator
from app.models.app_settings import AppSettings
from app.models.download_task import DownloadTask, VideoKind
from app.ui.quality_warning import quality_warning


@pytest.mark.parametrize(
    "height,fps,container,expected",
    [
        (
            1080,
            None,
            "mp4",
            # تفضيل H.264 مشروط بالارتفاع المطلوب بالضبط (لا يُنزل الدقة)
            # + تفضيل بروتوكول m3u8 المجزّأ على الارترس الدقيق نفسه
            "bv*[height<=1080][height>=1080][ext=mp4][vcodec^=avc][protocol^=m3u8]+ba[ext=m4a]"
            "/bv*[height<=1080][height>=1080][ext=mp4][vcodec^=avc]+ba[ext=m4a]"
            "/bv*[height<=1080][ext=mp4]+ba[ext=m4a]"
            "/bv*[height<=1080]+ba"
            "/b[height<=1080][height>=1080][ext=mp4][vcodec^=avc]"
            "/b[height<=1080]",
        ),
        (
            720,
            30,
            "mp4",
            # 1) FPS عند الارتفاع المطلوب بالضبط فقط (مع تفضيل H.264)
            "bv*[height<=720][height>=720][fps<=30][ext=mp4][vcodec^=avc][protocol^=m3u8]+ba[ext=m4a]"
            "/bv*[height<=720][height>=720][fps<=30][ext=mp4][vcodec^=avc]+ba[ext=m4a]"
            "/bv*[height<=720][height>=720][fps<=30][ext=mp4][protocol^=m3u8]+ba[ext=m4a]"
            "/bv*[height<=720][height>=720][fps<=30][ext=mp4]+ba[ext=m4a]"
            "/bv*[height<=720][height>=720][fps<=30][protocol^=m3u8]+ba"
            "/bv*[height<=720][height>=720][fps<=30]+ba"
            # 2) الجودة أولاً بأي FPS — بديل H.264 عند الارتفاع نفسه
            "/bv*[height<=720][height>=720][ext=mp4][vcodec^=avc][protocol^=m3u8]+ba[ext=m4a]"
            "/bv*[height<=720][height>=720][ext=mp4][vcodec^=avc]+ba[ext=m4a]"
            "/bv*[height<=720][ext=mp4]+ba[ext=m4a]"
            "/bv*[height<=720]+ba"
            # 3) ملف واحد بنفس الترتيب (بلا تفضيل بروتوكول)
            "/b[height<=720][height>=720][fps<=30][ext=mp4][vcodec^=avc]"
            "/b[height<=720][height>=720][fps<=30]"
            "/b[height<=720][height>=720][ext=mp4][vcodec^=avc]"
            "/b[height<=720]",
        ),
        (None, None, "mp4", "bv*[ext=mp4]+ba[ext=m4a]/bv*+ba/b"),
        # Best: لا يوجد ارترس ارتفاع => لا فلتر FPS ولا فلتر كودك
        # (فلتر كودك بلا ارترس قد يُسقط الدقة من 4K إلى 1080p)
        (None, 30, "mp4", "bv*[ext=mp4]+ba[ext=m4a]/bv*+ba/b"),
        (2160, 60, "mp4",
            # مرساة الارتفاع الدقيقة تتقدّم ببروتوكول m3u8 المجزّأ
            "bv*[height<=2160][height>=2160][fps<=60][ext=mp4][vcodec^=avc][protocol^=m3u8]+ba[ext=m4a]"
            "/bv*[height<=2160][height>=2160][fps<=60][ext=mp4][vcodec^=avc]+ba[ext=m4a]"
            "/bv*[height<=2160][height>=2160][fps<=60][ext=mp4][protocol^=m3u8]+ba[ext=m4a]"
            "/bv*[height<=2160][height>=2160][fps<=60][ext=mp4]+ba[ext=m4a]"
            "/bv*[height<=2160][height>=2160][fps<=60][protocol^=m3u8]+ba"
            "/bv*[height<=2160][height>=2160][fps<=60]+ba"
            "/bv*[height<=2160][height>=2160][ext=mp4][vcodec^=avc][protocol^=m3u8]+ba[ext=m4a]"
            "/bv*[height<=2160][height>=2160][ext=mp4][vcodec^=avc]+ba[ext=m4a]"
            "/bv*[height<=2160][ext=mp4]+ba[ext=m4a]"
            "/bv*[height<=2160]+ba"
            "/b[height<=2160][height>=2160][fps<=60][ext=mp4][vcodec^=avc]"
            "/b[height<=2160][height>=2160][fps<=60]"
            "/b[height<=2160][height>=2160][ext=mp4][vcodec^=avc]"
            "/b[height<=2160]"),
        # mkv: بلا فلتر كودك ولا ارترس دقيق => بلا تفضيل بروتوكول أيضاً
        (1080, None, "mkv", "bv*[height<=1080]+ba/b[height<=1080]"),
        # انحدار مُوثّق: فيديو 1080p60 فقط + طلب FPS=24 كان يسقط إلى 144p
        # (تنسيق 602). الآن يبقى البديل الأول مقتصراً على ارترس 1080p بالضبط،
        # فيمرّ yt-dlp إلى بديل "الجودة أولاً" ويحصل على 1080p.
        (1080, 24, "mp4",
            "bv*[height<=1080][height>=1080][fps<=24][ext=mp4][vcodec^=avc][protocol^=m3u8]+ba[ext=m4a]"
            "/bv*[height<=1080][height>=1080][fps<=24][ext=mp4][vcodec^=avc]+ba[ext=m4a]"
            "/bv*[height<=1080][height>=1080][fps<=24][ext=mp4][protocol^=m3u8]+ba[ext=m4a]"
            "/bv*[height<=1080][height>=1080][fps<=24][ext=mp4]+ba[ext=m4a]"
            "/bv*[height<=1080][height>=1080][fps<=24][protocol^=m3u8]+ba"
            "/bv*[height<=1080][height>=1080][fps<=24]+ba"
            "/bv*[height<=1080][height>=1080][ext=mp4][vcodec^=avc][protocol^=m3u8]+ba[ext=m4a]"
            "/bv*[height<=1080][height>=1080][ext=mp4][vcodec^=avc]+ba[ext=m4a]"
            "/bv*[height<=1080][ext=mp4]+ba[ext=m4a]"
            "/bv*[height<=1080]+ba"
            "/b[height<=1080][height>=1080][fps<=24][ext=mp4][vcodec^=avc]"
            "/b[height<=1080][height>=1080][fps<=24]"
            "/b[height<=1080][height>=1080][ext=mp4][vcodec^=avc]"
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


def test_h264_alternatives_never_downgrade_resolution():
    """تفضيل H.264 مشروط دائماً بالارتفاع المطلوب بالضبط.

    على YouTube يوجد avc1 حتى 1080p غالباً (4K بصيغ AV1/VP9 فقط)، لذا لو
    ربطنا فلتر الكودك بـ `height<=H` وحده لاختار yt-dlp أدنى ارترس يحمل
    avc1 (مثل 360p) وحدث انحدار دقة. الارترس `[height>=H]` يمنع ذلك.
    """

    for height in (1080, 720, 1440):
        for fps in (None, 30):
            spec = build_format(height, fps, "mp4")
            h264_alternatives = [a for a in spec.split("/") if "vcodec^=avc" in a]
            assert h264_alternatives, f"لا يوجد بديل H.264 عند {height}p"
            for alt in h264_alternatives:
                assert f"[height>={height}]" in alt, alt
            # يجب أن يسبق البديل غير المشروط حتى يُمنح H.264 فرصة أولاً
            generic = [a for a in spec.split("/") if "[ext=mp4]" in a and "vcodec" not in a]
            first_h264 = spec.split("/").index(h264_alternatives[0])
            first_generic = spec.split("/").index(generic[0])
            assert first_h264 < first_generic


def test_m3u8_preference_only_on_exact_height_anchors():
    """تفضيل m3u8 يظهر فقط مع ارترس ارتفاع دقيق (لا يُنزل الدقة أبداً).

    البديل المجزّأ يجب أن يبقى مقتصراً على ``[height>=H]`` نفسه، وإلا
    لاختار yt-dlp أدنى ارترس متاح في m3u8 وحدث انحدار دقة.
    """

    for height in (1080, 720, 2160):
        spec = build_format(height, None, "mp4")
        m3u8_alternatives = [a for a in spec.split("/") if "protocol^=m3u8" in a]
        assert m3u8_alternatives, f"لا يوجد بديل m3u8 عند {height}p"
        for alt in m3u8_alternatives:
            # مرساة ارتفاع دقيقة مطلوبة في الفيديو قبل الصوت
            assert f"[height>={height}]" in alt.split("+ba")[0], alt
            # البديل غير المجزّأ محفوظ بعده مباشرة (Fallback آمن)
            original = alt.replace("[protocol^=m3u8]", "", 1)
            assert original in spec.split("/"), original
        # Best (بلا ارترس) و mkv لا يُفضَّل فيه m3u8 إطلاقاً
    assert "protocol^=m3u8" not in build_format(None, None, "mp4")
    assert "protocol^=m3u8" not in build_format(1080, None, "mkv")
    # الملف الواحد (b) لا يُمسّ بأبدال مجزّأة
    assert not any(
        "protocol^=m3u8" in a for a in build_single_format(1080, None, "mp4").split("/")
    )


def test_best_quality_has_no_codec_filter():
    """Best بلا ارترس ارتفاع => أي فلتر كودك قد يُسقط الدقة (AV1 بلا 1080p)."""

    for build in (build_format, build_single_format):
        assert "vcodec" not in build(None, None, "mp4")
        assert "vcodec" not in build(None, 30, "mp4")


def test_h264_preference_skipped_for_non_mp4():
    """الحاوية غير mp4 => لا يُحقن فلتر كودك (لأن avc يُفضَّل داخل mp4 فقط)."""

    assert build_format(1080, None, "mkv") == "bv*[height<=1080]+ba/b[height<=1080]"
    assert "vcodec" not in build_single_format(1080, None, "mkv")


@pytest.mark.parametrize(
    "height,fps,container,expected",
    [
        (
            1080,
            None,
            "mp4",
            "b[height<=1080][height>=1080][ext=mp4][vcodec^=avc]"
            "/b[height<=1080][ext=mp4]"
            "/b[height<=1080]",
        ),
        (
            720,
            30,
            "mp4",
            "b[height<=720][height>=720][fps<=30][ext=mp4][vcodec^=avc]"
            "/b[height<=720][height>=720][fps<=30][ext=mp4]"
            "/b[height<=720][height>=720][fps<=30]"
            "/b[height<=720][height>=720][ext=mp4][vcodec^=avc]"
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
        "bv*[height<=1080][height>=1080][ext=mp4][vcodec^=avc][protocol^=m3u8]+ba[ext=m4a]"
        "/bv*[height<=1080][height>=1080][ext=mp4][vcodec^=avc]+ba[ext=m4a]"
        "/bv*[height<=1080][ext=mp4]+ba[ext=m4a]"
        "/bv*[height<=1080]+ba"
        "/b[height<=1080][height>=1080][ext=mp4][vcodec^=avc]"
        "/b[height<=1080]"
    )
    # تنزيل شظايا متزامن = تجاوز تقييد الاتصال الواحد إلى يوتيوب
    assert opts["concurrent_fragment_downloads"] == 8
    assert opts["merge_output_format"] == "mp4"
    assert opts["ffmpeg_location"] == "C:/ffmpeg/bin/ffmpeg.exe"


def test_build_opts_without_ffmpeg_uses_single_file(tmp_path):
    opts = build_ytdlp_opts(
        task=_task(),
        settings=AppSettings(save_dir=str(tmp_path)),
        hooks=_hooks(),
        ffmpeg_location=None,
    )

    assert opts["format"] == (
        "b[height<=1080][height>=1080][ext=mp4][vcodec^=avc]"
        "/b[height<=1080][ext=mp4]"
        "/b[height<=1080]"
    )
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


# ---------------------------------------------------------------------------
# فحص التعارض قبل التحميل: الجودة أولاً مع تنبيه عند تعذّر FPS
# ---------------------------------------------------------------------------

AVAIL = {1080: [60], 720: [30, 60], 480: [30], 144: [15, 30]}


def test_mismatch_none_when_fps_available_at_height():
    assert quality_mismatch({720: [30, 60]}, 720, 30) is None


def test_mismatch_fps_unavailable_at_requested_height():
    """25fps غير متاح عند 1080p (متوفر 60 فقط) → تنبيه مع بقاء الجودة."""

    assert quality_mismatch(AVAIL, 1080, 25) == {
        "kind": "fps",
        "height": 1080,
        "fps": 25,
        "available": [60],
    }


def test_mismatch_lower_height_when_requested_missing():
    assert quality_mismatch(AVAIL, 1440, None) == {
        "kind": "height",
        "requested": 1440,
        "actual": 1080,
    }


def test_mismatch_no_format_at_or_below_requested():
    assert quality_mismatch({2160: [60]}, 480, None) == {
        "kind": "height",
        "requested": 480,
        "actual": None,
    }


def test_mismatch_best_ignores_fps_filter():
    """Best لا ارترس ارتفاع له → فلتر FPS يُتجاهل ويُنبَّه المستخدم."""

    assert quality_mismatch(AVAIL, None, 30) == {"kind": "ignored", "fps": 30}


def test_mismatch_best_without_fps_is_ok():
    assert quality_mismatch(AVAIL, None, None) is None


def test_mismatch_original_fps_is_ok():
    assert quality_mismatch(AVAIL, 1080, None) is None


def test_mismatch_unknown_without_data():
    """لا بيانات تنسيقات → لا نفترض تعارضًا."""

    assert quality_mismatch({}, 1080, 30) is None
    assert quality_mismatch(None, 1080, 30) is None


# ---------------------------------------------------------------------------
# نص التنبيه المترجم المعروض في الواجهة
# ---------------------------------------------------------------------------


@pytest.fixture
def translator():
    return Translator(Path(__file__).resolve().parents[1] / "app" / "i18n")


def _analysis(heights_fps=AVAIL) -> AnalysisResult:
    return AnalysisResult(
        url="https://example.com/v",
        title="Sample",
        platform="YouTube",
        kind=VideoKind.VIDEO,
        heights_fps=heights_fps,
    )


def test_quality_warning_fps_message(translator):
    w = quality_warning(_analysis(), "1080p", 25, translator, VideoKind.VIDEO)
    assert w is not None
    assert "25fps" in w and "1080p" in w


def test_quality_warning_height_message(translator):
    w = quality_warning(_analysis(), "4K", None, translator, VideoKind.VIDEO)
    assert w is not None
    assert "2160p" in w and "1080p" in w


def test_quality_warning_none_when_compatible(translator):
    assert quality_warning(_analysis(), "720p", 30, translator, VideoKind.VIDEO) is None
    assert quality_warning(_analysis(), "1080p", None, translator, VideoKind.VIDEO) is None


def test_quality_warning_skips_audio_only(translator):
    """الصوت فقط: فلتر FPS بلا معنى → لا تنبيه."""

    assert quality_warning(_analysis(), "audio", 30, translator, VideoKind.AUDIO) is None


def test_quality_warning_best_with_fps_warns(translator):
    w = quality_warning(_analysis(), "best", 30, translator, VideoKind.VIDEO)
    assert w is not None
    assert "30" in w


def test_quality_warning_without_analysis_is_none(translator):
    assert quality_warning(None, "1080p", 30, translator) is None


def test_task_warning_roundtrip():
    task = _task(warning="تنبيه تجريبي")
    restored = DownloadTask.from_dict(task.to_dict())
    assert restored.warning == "تنبيه تجريبي"
