# 08 — التخزين والإعدادات

## مسارات بيانات المستخدم

لا تُحفظ البيانات بجانب التطبيق، لأنه عند التثبيت في `Program Files` لن تتوفر صلاحية الكتابة. يُستخدم `QStandardPaths.AppDataLocation` (أو `platformdirs` كبديل).

***text
Windows: %APPDATA%/LumaGrab/
macOS:   ~/Library/Application Support/LumaGrab/
Linux:   ~/.local/share/LumaGrab/

├── settings.json
├── history.db            # history + queue + meta
├── archive.txt           # download_archive
├── cookies/              # cookies.txt المستوردة
├── cache/
│   └── thumbs/           # الصور المصغرة
├── logs/
│   └── lumagrab.log      # سجل دوّار
└── ytdlp_update/         # نسخة yt-dlp المحدّثة
***

## وضع Portable

- إذا وُجد ملف `portable.flag` بجانب الملف التنفيذي، تُحفظ كل البيانات في `./data/` بدل AppData.
- `paths.py` هو الوحيد الذي يقرر المسار، وباقي الكود يطلبه منه.
- يُنصح بوضع ffmpeg في `assets/bin/` ضمن نسخة Portable.

## مجلد التحميل الافتراضي

`QStandardPaths.DownloadLocation / "LumaGrab"`. يمكن للمستخدم تغييره عامًا أو لكل مهمة.

### التحقق قبل التحميل
- المجلد موجود أو يمكن إنشاؤه.
- صلاحية الكتابة.
- مساحة حرة كافية (تقدير تقريبي إن توفر الحجم)، وعند النقص تظهر رسالة `ErrorKind.DISK`.

## ملف الإعدادات `settings.json`

***json
{
  "schema_version": 1,
  "language": "en",
  "theme": "system",
  "save_dir": "C:/Users/me/Downloads/LumaGrab",
  "filename_template": "{platform} - {title} - {date}",
  "max_concurrent": 3,
  "speed_limit_kbps": 0,
  "max_retries": 3,
  "skip_duplicates": false,
  "default_quality": "1080p",
  "default_fps": null,
  "default_container": "mp4",
  "default_audio_format": "mp3",
  "default_audio_quality": "192",
  "download_subtitles": false,
  "subtitle_langs": ["en"],
  "subtitle_format": "srt",
  "embed_metadata": true,
  "embed_thumbnail": false,
  "proxy": "",
  "cookies_file": "",
  "cookies_from_browser": "",
  "watch_clipboard": true,
  "minimize_to_tray": true,
  "notify_on_complete": true,
  "sound_on_complete": true,
  "check_updates_on_start": true,
  "shutdown_when_done": false
}
***

### قواعد `settings_manager`
- **القراءة:** أي مفتاح مفقود يأخذ قيمته الافتراضية من `AppSettings`، وأي مفتاح مجهول يُتجاهل.
- **التحقق:** القيم خارج النطاق تُصحَّح (مثل `max_concurrent` بين 1 و10).
- **الكتابة الذرية:** تُكتب إلى ملف مؤقت ثم `os.replace` لتفادي تلف الملف عند الانقطاع.
- **التلف:** إن تعذر تحليل JSON يُنسخ الملف إلى `settings.json.bak` وتُستخدم الإعدادات الافتراضية مع إشعار.
- **الترحيل:** `schema_version` ودوال ترحيل متسلسلة.
- **الإشارات:** `settings_changed(key, value)` تُطلق عند التغيير لتتفاعل الأجزاء (اللغة، المظهر، الحد…).
- **الحفظ:** فورًا عند تغيير أي إعداد، دون زر "حفظ" عام (النوافذ المنبثقة لها OK/Cancel).

## الأسرار والخصوصية

- لا تُرسل بيانات للخارج عدا الطلبات اللازمة للتحميل وفحص التحديثات (ويمكن تعطيل الأخير).
- لا تليميتري (telemetry).
- الكوكيز وكلمات مرور الـ Proxy: تُخزن بصلاحيات مقيدة، ولا تظهر في السجلات (يُقنَّع الـ URL الحامل لبيانات اعتماد).
- زر "مسح البيانات": يحذف السجل والكاش والكوكيز بعد تأكيد.

## الصور المصغرة (الكاش)

- المفتاح: SHA-1 للرابط. المسار: `cache/thumbs/<hash>.jpg`.
- تحميل كسول عند الحاجة في خيط منفصل، مع حد أقصى لعدد الطلبات المتزامنة (4).
- حد أقصى لحجم الكاش (افتراضي 200MB) وتنظيف الأقدم (LRU).
- صورة مؤقتة (placeholder) أثناء التحميل وعند الفشل.
- تصغير الصورة لحجم العرض لتوفير الذاكرة.

## السجلات (Logging)

- `logging` مع `RotatingFileHandler` (1MB × 3 ملفات).
- المستوى الافتراضي INFO، وDEBUG من الإعدادات المتقدمة.
- زر "فتح مجلد السجلات" و"نسخ معلومات التشخيص" (إصدارات التطبيق وyt-dlp وffmpeg والنظام) لتسهيل الدعم.
```