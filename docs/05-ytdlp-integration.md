# 05 — التكامل مع yt-dlp وffmpeg

> yt-dlp يُستخدم **كمكتبة Python** عبر `yt_dlp.YoutubeDL`، وليس كأمر CLI. أسماء الخيارات تختلف عن أسماء الأوامر.

## جدول مطابقة CLI إلى المكتبة

| الميزة | CLI | المكتبة |
|---|---|---|
| الاستئناف | `--continue` | `continuedl: True` |
| حد السرعة | `--limit-rate 2M` | `ratelimit: 2097152` (بايت/ث) |
| المحاولات | `--retries 5` | `retries: 5` |
| محاولات المقاطع | `--fragment-retries 5` | `fragment_retries: 5` |
| استخراج الصوت | `-x --audio-format mp3` | postprocessor `FFmpegExtractAudio` |
| الترجمات اليدوية | `--write-subs` | `writesubtitles: True` |
| الترجمات التلقائية | `--write-auto-subs` | `writeautomaticsub: True` |
| لغات الترجمة | `--sub-langs ar,en` | `subtitleslangs: ["ar","en"]` |
| دمج الصيغة | `--merge-output-format mp4` | `merge_output_format: "mp4"` |
| بلا قوائم | `--no-playlist` | `noplaylist: True` |
| الأرشيف | `--download-archive f` | `download_archive: "f"` |
| الكوكيز (ملف) | `--cookies f` | `cookiefile: "f"` |
| الكوكيز (متصفح) | `--cookies-from-browser firefox` | `cookiesfrombrowser: ("firefox",)` |
| Proxy | `--proxy URL` | `proxy: "URL"` |
| مسار ffmpeg | `--ffmpeg-location` | `ffmpeg_location: "path"` |
| الميتاداتا | `--embed-metadata` | postprocessor `FFmpegMetadata` |
| الصورة المصغرة | `--embed-thumbnail` | `writethumbnail: True` + `EmbedThumbnail` |

## اختيار الجودة ومعدل الإطارات

### المبدأ
معدل الإطارات يُختار **على مستوى الستريم** عبر فلتر `[fps<=N]` دون أي إعادة ترميز. هذا سريع ولا يضر بالجودة.

***python
def build_format(height: int | None, fps: int | None, container: str = "mp4") -> str:
    f = ""
    if height:
        f += f"[height<={height}]"
    if fps:
        f += f"[fps<={fps}]"
    merged = f"bv*{f}+ba"
    if container == "mp4":                     # توافق أفضل مع MP4
        merged = f"bv*{f}[ext=mp4]+ba[ext=m4a]/{merged}"
    return f"{merged}/b{f}"                    # fallback لملف واحد
***

### جدول الجودات

| الاختيار | height |
|---|---|
| Best | `None` |
| 4K | 2160 |
| 1440p | 1440 |
| 1080p | 1080 |
| 720p | 720 |
| 480p | 480 |
| 360p | 360 |
| Audio only | لا ينطبق |

### نقاط مهمة
- `[fps<=N]` يعني "أقصى N". إن لم يوجد ستريم مناسب يعود لـ fallback، وتُعرض للمستخدم الجودة الفعلية المحمّلة.
- **بدون ffmpeg** لا يمكن دمج الفيديو مع الصوت؛ أفضل ستريم تدريجي على YouTube غالبًا 360p/720p، لذلك يثبّت التطبيق ffmpeg تلقائياً من `files/` باستخدام `7zr` المرفق (أو ينزّله كخيار أخير).
- بعض المنصات لا تعطي معلومة `fps`، والفلتر قد يستبعد ستريمات صالحة. لذلك الـ fallback الأخير `/b` ضروري.
- **4K غالبًا VP9 أو AV1**، وهذه لا تتوافق دائمًا مع MP4 في كل المشغلات. تُعرض تنبيهًا عند اختيار 4K مع MP4، ويُقترح MKV.

## تحويل FPS الفعلي (اختياري)

عندما يريد المستخدم معدلًا غير متوفر في الستريمات (مثل رفع 30 إلى 60):

***bash
ffmpeg -i input.mp4 -vf fps=60 -c:v libx264 -crf 18 -preset medium -c:a copy output.mp4
***

- مرحلة منفصلة **بعد** انتهاء التحميل، وتظهر بحالة `PROCESSING`.
- بطيئة لأنها إعادة ترميز كاملة، ويظهر تحذير قبل التفعيل.
- رفع المعدل **لا يحسّن الحركة**، فهو يكرر الإطارات فقط. يُوضَّح ذلك في الواجهة.
- ❌ لا يُستخدم `-r` كخيار إخراج لأنه يعطي نتائج غير متوقعة.
- تُحسب نسبة التقدم من خرج `ffmpeg -progress pipe:1` مقارنة بمدة الفيديو.

## الصوت فقط

***python
opts["format"] = "ba/b"
opts["postprocessors"].append({
    "key": "FFmpegExtractAudio",
    "preferredcodec": "mp3",          # mp3 | m4a | wav | flac
    "preferredquality": "192",        # يُهمل مع wav/flac (lossless)
})
***

## الترجمات

***python
opts.update(
    writesubtitles=True,
    writeautomaticsub=True,
    subtitleslangs=["ar", "en"],
)
opts["postprocessors"].append({"key": "FFmpegSubtitlesConvertor", "format": "srt"})
***

- `vtt` و`srt` مدعومان. بعض المنصات تعطي الترجمات بصيغة `vtt` أصلًا.
- الترجمة التلقائية قد لا تتوفر لكل اللغات.
- الترجمات تُحفظ كملف منفصل بجانب الفيديو، ويمكن تضمينها اختياريًا (`FFmpegEmbedSubtitle`).

## قالب التسمية

يكتب المستخدم قالبًا بسيطًا ويحوّله التطبيق إلى قالب yt-dlp:

| المتغير | المقابل في yt-dlp |
|---|---|
| `{platform}` | `%(extractor_key)s` |
| `{title}` | `%(title).150B` |
| `{date}` | `%(upload_date>%Y-%m-%d)s` |
| `{uploader}` | `%(uploader)s` |
| `{id}` | `%(id)s` |
| `{quality}` | `%(height)sp` |
| `{index}` | `%(playlist_index)s` |

مثال: `{platform} - {title} - {date}` ينتج `%(extractor_key)s - %(title).150B - %(upload_date>%Y-%m-%d)s.%(ext)s`.

### القواعد
- **الاستئناف يحتاج اسمًا ثابتًا:** يُمنع استخدام متغيرات عشوائية (وقت التنفيذ، أرقام عشوائية).
- يُقيَّد طول العنوان بـ `.150B` لتفادي حد 255 بايت للمسارات.
- `restrictfilenames` يبقى `False` لدعم العناوين العربية، ويُفعَّل `windowsfilenames: True` على Windows لتنظيف المحارف الممنوعة.
- يُتحقق من القالب قبل الحفظ (متغيرات مجهولة، أقواس غير متطابقة).

## كشف النوع (فيديو عادي / ريلز)

yt-dlp لا يعطي علامة جاهزة، فيُستنتج بالترتيب:

1. **نمط الرابط:** `/reel/` أو `/reels/` أو `/shorts/` أو نطاق `tiktok.com`.
2. **الأبعاد والمدة** (احتياطي): الارتفاع أكبر من العرض والمدة ≤ 90 ثانية.
3. غير ذلك فهو `VIDEO`.

## تقدم مجمّع (فيديو + صوت)

عند دمج ستريمين يُحمَّلان كملفين، فيقفز `progress_hook` من 100% إلى 0%. الحل:

- من `requested_formats` يُحسب مجموع الأحجام المتوقعة.
- يُتتبع كل ملف (حسب `info_dict['format_id']` أو `filename`) في قاموس `downloaded[filename]`.
- النسبة الكلية = مجموع المحمّل ÷ المجموع المتوقع.
- عند `status == "finished"` لآخر ملف تنتقل الحالة إلى `PROCESSING` ("جارٍ الدمج…")، وتُتابع عبر `postprocessor_hooks`.
- عندما لا يتوفر الحجم (`total_bytes` و`total_bytes_estimate` غائبان) يُعرض شريط غير محدد (indeterminate).

## الإلغاء والإيقاف المؤقت

لا توجد دالة `cancel()` في المكتبة. الحل:

***python
class _Cancel(Exception): ...

def _progress_hook(self, d):
    if self._cancel_flag.is_set():
        raise _Cancel()
    ...
***

| الإجراء | التنفيذ |
|---|---|
| إيقاف مؤقت | رفع `_Cancel` مع **الإبقاء** على `.part`، وحالة `PAUSED` |
| استئناف | إعادة تشغيل المهمة بنفس الاسم، و`continuedl` يكمل من `.part` |
| إلغاء | رفع `_Cancel` ثم **حذف** ملفات `.part` و`.ytdl` |
| أثناء التحليل | لا يمكن المقاطعة، فيُتجاهل الناتج عند وصوله |

## كشف ffmpeg

ترتيب البحث:
1. المسار المحدد في الإعدادات.
2. `assets/bin/ffmpeg(.exe)`.
3. `shutil.which("ffmpeg")` (PATH).

- يُفحص الإصدار بـ `ffmpeg -version`.
- عند عدم وجوده: تحذير واضح، وتبقى الجودات التي لا تحتاج دمجًا متاحة (ستريم واحد جاهز).

## بيئة JavaScript لـ YouTube

إصدارات yt-dlp الحديثة قد تحتاج بيئة JS خارجية (مثل Deno) لدعم YouTube بالكامل.

- يُراجع التوثيق الرسمي لـ yt-dlp عند بدء المرحلة 1.
- يُضاف فحص في الإعدادات: "JS runtime: موجود / غير موجود".
- يُعرض إرشاد للمستخدم عند ظهور أخطاء مرتبطة بذلك.

## الرابط المباشر (Direct Link)

`direct_downloader.py` مستقل عن yt-dlp للملفات العادية (zip، mp4 مباشر، pdf…):

- طلب `HEAD` لمعرفة الحجم ودعم `Accept-Ranges`.
- كتابة إلى `name.ext.part`، والاستئناف بـ `Range: bytes=N-`.
- التحقق من `ETag` أو `Last-Modified` عند الاستئناف لتفادي ملف تغيّر.
- إعادة المحاولة مع backoff، ودعم Proxy والكوكيز وحد السرعة (throttle يدوي بالقراءة على دفعات).
- عند فشل الكشف التلقائي يمكن توجيه الرابط إلى yt-dlp (generic extractor) كبديل.

## القوائم الكبيرة

- التحليل الأول بـ `extract_flat="in_playlist"` لعرض سريع (عنوان ومعرف فقط).
- الصور المصغرة تُحمَّل كسولًا عند ظهور العنصر في الشاشة.
- التحليل الكامل لكل عنصر يتم عند بدء تحميله فقط.
- المهمة الواحدة لكل عنصر، و`noplaylist: True` أثناء التحميل الفعلي.

## ملفات الكوكيز

- الاستيراد من `cookies.txt` (صيغة Netscape)، أو `cookiesfrombrowser`.
- ضروري غالبًا لـ Instagram وFacebook وبعض فيديوهات YouTube.
- ⚠️ ملف الكوكيز حساس: يُنسخ إلى AppData بصلاحيات مقيدة، ولا يُسجَّل محتواه في اللوغ.

## تصنيف الأخطاء

| الاستثناء / الرسالة | `ErrorKind` | قابل لإعادة المحاولة |
|---|---|---|
| `URLError`، timeout، `HTTP 5xx` | NETWORK | ✅ |
| `HTTP 429` | RATE_LIMITED | ✅ (تأخير أطول) |
| `Video unavailable`، private، removed | UNAVAILABLE | ❌ |
| `Sign in to confirm`، login required | AUTH_REQUIRED | ❌ (اقتراح الكوكيز) |
| geo-restricted | UNAVAILABLE | ❌ |
| DRM protected | DRM | ❌ |
| `No space left`، `PermissionError` | DISK | ❌ |
| `Unsupported URL` | UNSUPPORTED | ❌ |
| فشل postprocessor | FFMPEG | ❌ (إلا بعد تحقق) |
| غير ذلك | UNKNOWN | ✅ مرة واحدة |

تُترجم رسائل الأخطاء للمستخدم عبر مفاتيح i18n، وتُحفظ الرسالة الأصلية في السجل.

## الخيارات الكاملة (مثال)

***python
def build_opts(task, settings, hooks) -> dict:
    opts = {
        "outtmpl": build_outtmpl(settings.filename_template, task.save_dir),
        "continuedl": True,
        "retries": 5,
        "fragment_retries": 5,
        "ratelimit": per_task_limit,
        "noplaylist": True,
        "ffmpeg_location": ffmpeg_path,
        "progress_hooks": [hooks.progress],
        "postprocessor_hooks": [hooks.post],
        "proxy": settings.proxy or None,
        "cookiefile": settings.cookies_file or None,
        "quiet": True,
        "no_warnings": True,
    }
    if settings.skip_duplicates:
        opts["download_archive"] = archive_path
    pps = []
    if task.kind == VideoKind.AUDIO:
        opts["format"] = "ba/b"
        pps.append({"key": "FFmpegExtractAudio",
                    "preferredcodec": task.audio_format,
                    "preferredquality": task.audio_quality})
    else:
        opts["format"] = build_format(height, task.fps, task.container)
        opts["merge_output_format"] = task.container
    if task.subtitles:
        opts.update(writesubtitles=True, writeautomaticsub=True,
                    subtitleslangs=task.subtitles)
        pps.append({"key": "FFmpegSubtitlesConvertor",
                    "format": task.subtitle_format})
    if settings.embed_metadata:
        pps.append({"key": "FFmpegMetadata"})
    if settings.embed_thumbnail:
        opts["writethumbnail"] = True
        pps.append({"key": "EmbedThumbnail"})
    opts["postprocessors"] = pps
    return opts
***
```