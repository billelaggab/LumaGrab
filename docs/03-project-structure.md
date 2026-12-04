# 03 — هيكل المشروع

## الشجرة الكاملة

***text
LumaGrab/
├── main.py
├── requirements.txt
├── pyproject.toml
├── README.md
├── LICENSE
├── THIRD_PARTY_NOTICES.md
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   │
│   ├── models/
│   │   ├── download_task.py
│   │   └── app_settings.py
│   │
│   ├── core/
│   │   ├── engine.py
│   │   ├── ytdlp_engine.py
│   │   ├── direct_downloader.py
│   │   ├── url_analyzer.py
│   │   ├── format_builder.py
│   │   ├── ffmpeg_utils.py
│   │   ├── queue_manager.py
│   │   ├── history.py
│   │   ├── settings_manager.py
│   │   ├── clipboard.py
│   │   ├── thumbnail_cache.py
│   │   └── updater.py
│   │
│   ├── ui/
│   │   ├── main_window.py
│   │   ├── add_dialog.py
│   │   ├── playlist_dialog.py
│   │   ├── download_item.py
│   │   ├── settings_dialog.py
│   │   ├── history_dialog.py
│   │   ├── tray_icon.py
│   │   ├── notification.py
│   │   ├── theme_manager.py
│   │   ├── widgets/
│   │   │   ├── thumbnail_label.py
│   │   │   ├── kind_badge.py
│   │   │   └── speed_progress_bar.py
│   │   └── styles/
│   │       ├── base.qss.tpl
│   │       └── tokens.py
│   │
│   ├── i18n/
│   │   ├── translator.py
│   │   ├── en.json
│   │   └── ar.json
│   │
│   └── utils/
│       ├── helpers.py
│       ├── platform_detect.py
│       └── paths.py
│
├── assets/
│   ├── icons/
│   ├── fonts/
│   ├── sounds/
│   └── bin/
│
├── tests/
├── docs/
└── build/
***

(ملفات `__init__.py` موجودة في كل حزمة ولم تُكرر في الشجرة للاختصار.)

## مسؤولية كل ملف

### `app/core/`

| الملف | المسؤولية |
|---|---|
| `engine.py` | الواجهة المجردة `BaseEngine` وأنواع الإدخال/الإخراج المشتركة |
| `ytdlp_engine.py` | تنفيذ yt-dlp: التحليل، التحميل، الإلغاء، ربط الـ hooks |
| `direct_downloader.py` | تحميل الملفات العادية بـ HTTP مع `Range` واستئناف `.part` |
| `url_analyzer.py` | تصنيف الرابط (فيديو، قائمة، مباشر، ريلز) واستخراج الميتاداتا |
| `format_builder.py` | تحويل (جودة، FPS، حاوية، صوت) إلى `format` وخيارات yt-dlp |
| `ffmpeg_utils.py` | كشف مسار ffmpeg، فحص الإصدار، تحويل FPS الفعلي |
| `queue_manager.py` | الطابور، التزامن، توزيع السرعة، المحاولات، الإيقاف/الإلغاء |
| `history.py` | SQLite: جدولا `history` و`queue`، البحث والفلترة |
| `settings_manager.py` | قراءة/كتابة JSON، الإعدادات الافتراضية، الترحيل بين الإصدارات |
| `clipboard.py` | الاستماع إلى `dataChanged` وفلترة الروابط وتجنب التكرار |
| `thumbnail_cache.py` | تنزيل الصور المصغرة بشكل كسول وتخزينها على القرص |
| `updater.py` | فحص وتنزيل وتفعيل تحديثات yt-dlp |

### `app/ui/`

| الملف | المسؤولية |
|---|---|
| `main_window.py` | النافذة الرئيسية: شريط الأدوات، قائمة التحميلات، السحب والإفلات |
| `add_dialog.py` | لصق روابط، معاينة، اختيار الجودة والإعدادات |
| `playlist_dialog.py` | عرض عناصر القائمة واختيار المطلوب منها |
| `download_item.py` | عنصر تحميل واحد: صورة، عنوان، شارة، تقدم، أزرار |
| `settings_dialog.py` | نافذة الإعدادات بتبويباتها |
| `history_dialog.py` | سجل التحميلات مع البحث |
| `tray_icon.py` | أيقونة شريط النظام وقائمتها |
| `notification.py` | الإشعارات والصوت |
| `theme_manager.py` | توليد QSS من القالب والألوان وتطبيقه |
| `widgets/` | مكونات صغيرة قابلة لإعادة الاستخدام |

### `app/utils/`

| الملف | المسؤولية |
|---|---|
| `helpers.py` | تنسيق الحجم والوقت والسرعة، تنظيف أسماء الملفات |
| `platform_detect.py` | استنتاج اسم المنصة من الرابط أو من `extractor_key` |
| `paths.py` | مسارات AppData وPortable والموارد (تعمل في التطوير وبعد PyInstaller) |

> ⚠️ لا يُسمى أي ملف `platform.py` لأنه يتعارض مع مكتبة `platform` القياسية.

## اصطلاحات الكود

- **التنسيق:** `ruff format` و`ruff check`.
- **الأنواع:** Type hints إلزامية في `core/` و`models/`.
- **الأسماء:** `snake_case` للدوال والملفات، `PascalCase` للأصناف، `UPPER_CASE` للثوابت.
- **النصوص الظاهرة للمستخدم:** تمر دائمًا عبر `tr("key")`، ولا نصوص ثابتة في الواجهة.
- **الاستثناءات:** لا `except:` مجردة. تُلتقط الاستثناءات المحددة وتُسجَّل.
- **السجلات:** `logging` بدل `print`، مع ملف سجل دوّار في AppData.
- **الحزم:** كل مجلد فيه `__init__.py`.

## الاستيراد المسموح

***text
ui      → core, models, i18n, utils     ✅
core    → models, utils                 ✅
core    → ui                            ❌ ممنوع
models  → (لا شيء من app)               ✅
***

## مسار الموارد

الوصول إلى `assets/` يتم دائمًا عبر `paths.resource_path("icons/x.svg")` لأن المسار يختلف بعد التحزيم (`sys._MEIPASS`).