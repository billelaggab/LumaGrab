"""بناء خيارات تنسيق yt-dlp من اختيار الجودة ومعدل الإطارات والكودك."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

from app.config import normalize_quality
from app.models.download_task import VideoKind
from app.utils.paths import download_dir

# تفضيل كودك H.264 داخل حاوية mp4: المستكشف (ويندوز) لا يولّد مصغّرات
# لـ AV1/VP9 بلا إضافات، وavc1/avc3 هما اسمي H.264 في يوتيوب وYT-DLP.
_H264 = "[vcodec^=avc]"


QUALITY_HEIGHTS = {
    "best": None,
    "2160p": 2160,
    "1440p": 1440,
    "1080p": 1080,
    "720p": 720,
    "480p": 480,
    "360p": 360,
    "audio": None,
}


def _cap(height: Optional[int]) -> str:
    """حدّ أقصى للارتفاع: الجودة التي طلبها المستخدم."""

    return f"[height<={height}]" if height is not None else ""


def _exact(height: Optional[int]) -> str:
    """مطابقة الارتفاع المختار بالضبط.

    تُستخدم لتطبيق فلتر FPS **دون** أن يُفرمل اختيار الجودة: نقبل مراعاة
    FPS فقط إذا توفّر عند الارتفاع المطلوب نفسه، وإلا نتجاهل الفلتر ونأخذ
    أفضل ما يتوفّر من الجودة. هكذا لا يخفض FPS الدقة أبداً.
    """

    if height is None:
        return ""
    return f"[height<={height}][height>={height}]"


def _strict_fps(height: Optional[int], fps: Optional[int]) -> str:
    """مرشح دمج (ارتفاع محدد + FPS) — فارغ إن لم يصح تطبيقه."""

    if height is None or fps is None:
        # لا يوجد ارترس لربط فلتر FPS به (Best/Audio): تجاهله حفاظاً على الجودة.
        return ""
    return f"{_exact(height)}[fps<={fps}]"


def _prefer_fragmented(alt: str) -> list[str]:
    """يضع قبل البديل بديلاً مطابقاً لكن ببروتوكول مجزّأ (m3u8/HLS).

    التنزيل عبر m3u8 يفتح اتصالاً مستقلاً لكل شظية، ومع
    ``concurrent_fragment_downloads`` تتوازى هذه الاتصالات فيتجاوز
    التطبيق تقييد الاتصال الواحد (يُقيَّد اتصال يوتيوب الواحد بنحو
    0.75 MB/s بينما 8 اتصالات تصل لسرعة السطر الكاملة).

    شرطان للسلامة:
    * ارترس الارتفاع يجب أن يكون دقيقاً (``height>=``) — بديل بحده
      الأعلى ``height<=H`` قد يختار أدنى ارترس متاح في m3u8 فتنخفض
      الدقة، والقاعدة عدم خفض الدقة مطلقاً.
    * البديل يجب أن يجمع فيديو+صوت (``bv+ba``)؛ أبدال الملف الواحد
      ``b[...]`` لا تُمسّ.

    يعيد ``[البديل المجزّأ، البديل الأصلي]`` أو ``[البديل]`` حين لا
    يتحقق الشرطان (يبقى الترتيب كما هو تماماً).
    """

    if "+ba" not in alt:
        return [alt]
    if "height>=" not in alt.split("+ba", 1)[0]:
        return [alt]
    return [alt.replace("+ba", "[protocol^=m3u8]+ba", 1), alt]


def build_format(height: Optional[int], fps: Optional[int], container: str = "mp4") -> str:
    """بناء سلسلة `format` لـ yt-dlp (فيديو + صوت ثم دمج — يتطلب ffmpeg).

    القاعدة: **الجودة أولاً، وFPS مراعاة لا قيد، وتفضيل H.264 ما لم يُخفِّض
    الدقة**.

    1. تطبيق FPS عند الارتفاع المختار بالضبط (لا يخفض الدقة أبداً).
    2. تفضيل كودك H.264 داخل mp4 عند توفّره **عند الارتفاع المطلوب نفسه**:
       بديل مشروط بارترس الارتفاع المطلوب فلا يُنزل الدقة أبداً؛ فإن لم يوجد
       H.264 عند هذا الارتفاع يمرّ إلى البديل العام (أي كودك — الجودة أولاً).
       يُتجاهل التفضيل في Best لعدم وجود ارترس ارتفاع يُربط به (شرطه قد
       يُسقط الدقة من 4K إلى 1080p مثلاً).
       السبب: المستكشف لا يولّد مصغّرات لـ AV1/VP9 بلا إضافات، وavc1/avc3
       هما اسمي H.264 في yt-dlp.
    3. تجاهل FPS والرجوع لأفضل ما يحقق الارتفاع المختار.
    4. ملف واحد عند تعذّر فصل الصوت عن الفيديو (بنفس الترتيب).
    5. تفضيل البروتوكول المجزّأ m3u8 داخل كل بديل مرساة بارتفاع دقيق
       (انظر ``_prefer_fragmented``): نفس الدقة ونفس الكودك لكن باتصالات
       متوازية أسرع.
    """

    is_mp4 = (container or "").strip().lower() == "mp4"
    cap = _cap(height)
    exact = _exact(height)
    strict = _strict_fps(height, fps)

    alternatives: list[str] = []

    # 1) مراعاة FPS — فقط عند الارتفاع المطلوب بالضبط.
    if strict:
        if is_mp4:
            # تفضيل H.264 داخل القيود نفسها (نفس الارتفاع ونفس FPS).
            alternatives.append(f"bv*{strict}[ext=mp4]{_H264}+ba[ext=m4a]")
            alternatives.append(f"bv*{strict}[ext=mp4]+ba[ext=m4a]")
        alternatives.append(f"bv*{strict}+ba")

    # 2) الجودة أولاً: أفضل ما يطابق الارتفاع بأي معدل إطارات — مع بديل
    #    H.264 مشروط بالارتفاع المطلوب بالضبط فلا يُنزل الدقة أبداً.
    if is_mp4 and exact:
        alternatives.append(f"bv*{exact}[ext=mp4]{_H264}+ba[ext=m4a]")
    if is_mp4:
        alternatives.append(f"bv*{cap}[ext=mp4]+ba[ext=m4a]")
    alternatives.append(f"bv*{cap}+ba")

    # 3) ملف واحد (تنسيقات مدمجة) بنفس الأولويات.
    if strict:
        if is_mp4:
            alternatives.append(f"b{strict}[ext=mp4]{_H264}")
        alternatives.append(f"b{strict}")
    if is_mp4 and exact:
        alternatives.append(f"b{exact}[ext=mp4]{_H264}")
    alternatives.append(f"b{cap}")

    # 5) تفضيل m3u8 للأبدال المرساة بارتفاع دقيق (انظر _prefer_fragmented).
    return "/".join(a for alt in alternatives for a in _prefer_fragmented(alt))


def quality_mismatch(
    available: Optional[dict[int, list[int]]],
    height: Optional[int],
    fps: Optional[int],
) -> Optional[dict]:
    """يفحص قبل التحميل: هل سيحترم التطبيق الجودة وFPS المطلوبين معاً؟

    يُرجع ``None`` عند التوافق التام، أو قاموس وصف التعارض:
    * ``{"kind": "fps", ...}`` — الدقة متوفرة لكن لا يوجد فيها FPS
      ضمن الحد المطلوب (سيُحمَّل أعلى FPS متاح — تنبيه المستخدم).
    * ``{"kind": "height", ...}`` — الدقة المطلوبة غير متوفرة
      (سيُحمَّل أقرب ما يقل عنها).
    * ``{"kind": "ignored", ...}`` — فلتر FPS مطلوب مع جودة Best
      ولا يمكن تطبيقه (لا يوجد ارترس ارتفاع يُربط به).

    ``available``: خريطة دقة ← معدلات الإطارات المتاحة عندها
    (من ``AnalysisResult.heights_fps``).
    """

    # Best: لا يوجد ارترس ارتفاع → فلتر FPS يُتجاهل كلياً حفاظاً على الجودة.
    if height is None:
        if fps is not None:
            return {"kind": "ignored", "fps": fps}
        return None

    if not available:
        return None  # لا توجد بيانات تنسيقات → لا نعلم

    fps_at_height = available.get(int(height))
    if fps_at_height is None:
        # الدقة المطلوبة غير متاحة تماماً → سننزل لأقرب ما يليها
        lower = [h for h in available if h <= height]
        actual = max(lower) if lower else None
        return {"kind": "height", "requested": int(height), "actual": actual}

    if fps is not None and not any(f <= fps for f in fps_at_height):
        # الدقة صحيحة لكن لا يوجد فيها FPS ضمن الحد → نفضّل الجودة
        return {
            "kind": "fps",
            "height": int(height),
            "fps": int(fps),
            "available": [int(f) for f in fps_at_height],
        }

    return None


def build_single_format(
    height: Optional[int], fps: Optional[int], container: str = "mp4"
) -> str:
    """صيغة ملف واحد (بدون دمج) تُستخدم عند غياب ffmpeg.

    الدمج بين مسار فيديو ومسار صوت يتطلب ffmpeg، لذا نختار أفضل ملف
    واحد متاح يحتوي على الصوت والصورة معاً — بنفس قاعدة "الجودة أولاً":
    نحاول FPS عند الارتفاع المطلوب بالضبط ثم نتجاهله بدل خفض الدقة.
    تفضيل H.264 يُضاف داخل mp4 مشروطاً بالارتفاع المطلوب نفسه فلا يُنزل
    الدقة (وينفع لإظهار المصغّرات في المستكشف).
    """

    is_mp4 = (container or "").strip().lower() == "mp4"
    cap = _cap(height)
    exact = _exact(height)
    strict = _strict_fps(height, fps)

    alternatives: list[str] = []

    if strict:
        if is_mp4:
            alternatives.append(f"b{strict}[ext=mp4]{_H264}")
            alternatives.append(f"b{strict}[ext=mp4]")
        alternatives.append(f"b{strict}")

    if is_mp4 and exact:
        alternatives.append(f"b{exact}[ext=mp4]{_H264}")
    if is_mp4:
        alternatives.append(f"b{cap}[ext=mp4]")
    alternatives.append(f"b{cap}")

    return "/".join(alternatives)


def build_outtmpl(template: str, save_dir: str) -> str:
    """بناء قالب اسم الإخراج (outtmpl) لملف التحميل.

    يحول المتغيرات البسيطة {platform}, {title}, إلخ إلى صيغة yt-dlp.
    """

    mapping = {
        "platform": "%(extractor_key)s",
        "title": "%(title).150B",
        "date": "%(upload_date>%Y-%m-%d)s",
        "uploader": "%(uploader)s",
        "id": "%(id)s",
        "quality": "%(height)sp",
        "index": "%(playlist_index)s",
    }

    result = template
    for var, ytdlp_var in mapping.items():
        result = result.replace("{" + var + "}", ytdlp_var)

    # إضافة امتداد الملف في النهاية
    if not result.endswith(".%(ext)s"):
        result = result + ".%(ext)s"

    # دمج مجلد الحفظ
    if save_dir:
        result = save_dir.replace("\\", "/") + "/" + result

    return result


def build_ytdlp_opts(
    task,
    settings,
    hooks,
    ffmpeg_location: Optional[str] = None,
    per_task_ratelimit: int = 0,
    archive_path: Optional[str] = None,
) -> dict:
    """بناء القاموس الكامل من خيارات yt-dlp لمهمة معينة."""

    # مجلد الحفظ: مهمة → إعدادات → مجلد Downloads الافتراضي (بدل cwd)
    save_dir = (task.save_dir or getattr(settings, "save_dir", "") or "").strip()
    if not save_dir:
        save_dir = str(download_dir())
    try:
        Path(save_dir).mkdir(parents=True, exist_ok=True)
    except OSError:
        pass

    template = getattr(settings, "filename_template", "{platform} - {title} - {date}")

    ffmpeg_available = bool(ffmpeg_location)

    opts: dict = {
        "outtmpl": build_outtmpl(template, save_dir),
        "continuedl": True,
        "retries": 5,
        "fragment_retries": 5,
        # تزامن تنزيل الشظايا: الافتراضي شظية واحدة في كل مرة، وهو ما
        # يبطئ روابط HLS/DASH كثيراً؛ 8 شظايا توازية تعوض تقييد
        # الاتصال الواحد وتقترب من سرعة السطر.
        "concurrent_fragment_downloads": 8,
        "noplaylist": True,
        "progress_hooks": [hooks.progress],
        "postprocessor_hooks": [hooks.post],
        "quiet": True,
        "no_warnings": True,
    }

    if ffmpeg_location:
        opts["ffmpeg_location"] = ffmpeg_location

    if per_task_ratelimit > 0:
        opts["ratelimit"] = per_task_ratelimit

    if settings.proxy:
        opts["proxy"] = settings.proxy

    if settings.cookies_file:
        opts["cookiefile"] = settings.cookies_file

    if settings.cookies_from_browser:
        opts["cookiesfrombrowser"] = (settings.cookies_from_browser,)

    if settings.skip_duplicates and archive_path:
        opts["download_archive"] = archive_path

    # postprocessors
    postprocessors: list[dict] = []

    if task.kind == VideoKind.AUDIO:
        # بدون ffmpeg لا يمكن استخراج/تحويل الصوت: نُبقي الصوت الأصلي.
        opts["format"] = "ba/b"
        if ffmpeg_available:
            postprocessors.append({
                "key": "FFmpegExtractAudio",
                "preferredcodec": task.audio_format or "mp3",
                "preferredquality": task.audio_quality,
            })
    else:
        quality = normalize_quality(task.quality)
        height = QUALITY_HEIGHTS.get(quality)
        container = (task.container or "mp4").strip().lower()
        if ffmpeg_available:
            opts["format"] = build_format(height, task.fps, container)
            opts["merge_output_format"] = container
        else:
            # بدون ffmpeg نختار ملفاً واحداً يحتوي الصوت والصورة.
            opts["format"] = build_single_format(height, task.fps, container)

    if task.subtitles:
        opts.update(
            writesubtitles=True,
            writeautomaticsub=True,
            subtitleslangs=task.subtitles,
        )
        if ffmpeg_available:
            postprocessors.append({
                "key": "FFmpegSubtitlesConvertor",
                "format": task.subtitle_format,
            })
        else:
            opts["subtitlesformat"] = task.subtitle_format

    if ffmpeg_available:
        if settings.embed_metadata:
            postprocessors.append({"key": "FFmpegMetadata"})

        if settings.embed_thumbnail:
            opts["writethumbnail"] = True
            postprocessors.append({"key": "EmbedThumbnail"})

    opts["postprocessors"] = postprocessors
    return opts
