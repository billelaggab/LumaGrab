# 11 — البناء والإصدار

## بيئة التطوير

***bash
git clone <repo> LumaGrab && cd LumaGrab
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
python main.py
***

### `requirements.txt`

***text
# Core
yt-dlp>=2025.1.1

# UI
PySide6>=6.6.0

# Media tagging
mutagen>=1.47.0

# Direct downloads
requests>=2.31.0

# Dev
pytest>=8.0
pytest-qt>=4.4
ruff
pyinstaller>=6.0
***

ffmpeg ليس حزمة pip، وهو ملف تنفيذي يوضع في PATH أو في `assets/bin/`. يستخرج التطبيق الأرشيف المرفق تلقائياً باستخدام `assets/bin/7zr.exe` المضمّن (Public Domain).

## التحزيم بـ PyInstaller

### الإعداد الأساسي
- النمط: **`--onedir`** (وليس `--onefile`): إقلاع أسرع، وإنذارات أقل من مضادات الفيروسات، وتحديث yt-dlp أسهل.
- ملف `build/lumagrab.spec` يحدد: نقطة الدخول، الأيقونة، الموارد، الاستبعادات.

***bash
pyinstaller build/lumagrab.spec --noconfirm
***

### نقاط مهمة في `.spec`
- إضافة `assets/` (أيقونات، خطوط، أصوات) و`app/i18n/*.json` و`app/ui/styles/*` إلى `datas`.
- `hiddenimports` لوحدات yt-dlp الديناميكية: `collect_submodules("yt_dlp")`، وخصوصًا الـ extractors.
- استبعاد وحدات Qt غير المستخدمة (`QtWebEngine`، `QtQuick`، `Qt3D`…) لتقليل الحجم.
- `console=False` للإصدار النهائي، و`True` لبناء التصحيح.
- الوصول للموارد عبر `paths.resource_path()` الذي يعالج `sys._MEIPASS`.
- وضع ffmpeg في `assets/bin/` ضمن الحزمة (انظر الترخيص)، مع `assets/bin/7zr.exe` لفكّ الأرشيف المرفق.

### الحجم المتوقع
حوالي 190MB بعد التحزيم (معظمها Qt)، وقرابة 104MB كملف ZIP. يُخفَّض بالاستبعاد وضغط المثبّت. لا تُضمَّن `ffmpeg.exe` مباشرة في الحزمة؛ يُضمَّن فقط `assets/bin/7zr.exe` مع `files/ffmpeg-git-essentials.7z` ليُستخرج ffmpeg عند أول تشغيل.

### التحقق قبل النشر
```powershell
# شغّل الاختبارات
python -m pytest tests/ -q

# ابنِ النسخة
python -m PyInstaller build/lumagrab.spec --noconfirm --clean

# اختبر أن ffmpeg يُستخرج دون إنترنت: أنشئ portable.flag بجانب LumaGrab.exe
New-Item -ItemType File dist\LumaGrab\portable.flag
# شغّل dist\LumaGrab\LumaGrab.exe ثم تحقق من dist\LumaGrab\data\bin\ffmpeg.exe
```

### نشر الإصدار على GitHub
```powershell
# إنشاء الأرشيف
Compress-Archive -Path dist\LumaGrab\* -DestinationPath dist\LumaGrab-0.1.0-win64.zip
# ثم أنشئ Release (أو أضف الأصل إلى إصدار موجود) وارفع الملف كـ Asset
gh release create v0.1.0 dist\LumaGrab-0.1.0-win64.zip --title "LumaGrab v0.1.0" --notes-file RELEASE_NOTES.md
```

## المثبّت

| النظام | الأداة | المخرج |
|---|---|---|
| Windows | Inno Setup | `LumaGrab-Setup-x.y.z.exe` + نسخة `portable.zip` |
| macOS | `create-dmg` / `py2app` | `LumaGrab-x.y.z.dmg` (يتطلب توقيعًا وnotarization) |
| Linux | AppImage | `LumaGrab-x.y.z.AppImage` |

### Inno Setup (Windows)
- مسار التثبيت: `{autopf}\LumaGrab`.
- اختيار اللغة (إنجليزي / عربي) في المثبّت نفسه.
- اختصارات: سطح المكتب وقائمة ابدأ (اختياري).
- ملف `Setup` لا يكتب في مجلد التثبيت عند التشغيل، فكل البيانات في AppData.
- إلغاء التثبيت لا يحذف بيانات المستخدم إلا بتأكيد صريح.

### Portable
- ملف zip يحتوي مجلد التطبيق + `portable.flag`.
- لا يكتب خارج مجلده.

## الإصدارات

- **الترقيم الدلالي (SemVer):** `MAJOR.MINOR.PATCH`.
- مصدر الحقيقة الوحيد للنسخة: `app/config.py` (`APP_VERSION`) ويُقرأ في `pyproject.toml` والمثبّت.
- `CHANGELOG.md` بصيغة Keep a Changelog.
- وسوم Git: `v1.0.0`.

### خطوات الإصدار
1. تحديث `APP_VERSION` و`CHANGELOG.md`.
2. تشغيل كل الاختبارات وقائمة الفحص اليدوية (`10-testing.md`).
3. تحديث yt-dlp المضمّن لآخر إصدار مستقر وإعادة الاختبار.
4. بناء الحزم لكل نظام.
5. توقيع الملفات التنفيذية والمثبّتات.
6. فحص على VirusTotal.
7. حساب SHA-256 لكل ملف ونشره مع الإصدار.
8. إنشاء وسم Git وإصدار على GitHub مع ملاحظات الإصدار.

## التوقيع الرقمي

- Windows: شهادة Code Signing (OV أو EV) لتقليل تحذيرات SmartScreen.
- macOS: Apple Developer ID + notarization (إلزامي لتشغيل سلس).
- بدون توقيع: يُوثَّق في README سبب التحذير وطريقة التحقق من الـ hash.

## مضادات الفيروسات

PyInstaller يسبب إنذارات كاذبة أحيانًا. التخفيف:
- استخدام `--onedir`.
- بناء PyInstaller من المصدر (bootloader مخصص) إذا لزم.
- التوقيع الرقمي.
- تقديم الملفات الإيجابية الكاذبة لشركات المضادات.
- نشر الـ hash وكود المصدر.

## CI/CD للإصدار

سير عمل GitHub Actions عند دفع وسم `v*`:
1. بناء على Windows / macOS / Linux.
2. تشغيل الاختبارات.
3. إنتاج الحزم والمثبّتات.
4. رفعها كـ artifacts ثم إلى صفحة الإصدار (Draft).

## الترخيص والتوزيع

| المكوّن | الترخيص | ملاحظة |
|---|---|---|
| yt-dlp | Unlicense (نطاق عام) | لا قيود تُذكر |
| PySide6 | LGPLv3 | الربط الديناميكي مسموح، ويلزم توثيق الترخيص وإتاحة إعادة الربط |
| ffmpeg | LGPL أو GPL حسب البناء | يُفضّل بناء LGPL، وإلا يلزم الالتزام بـ GPL |
| mutagen | GPLv2+ | ⚠️ يتطلب مراجعة قانونية قبل التوزيع المغلق |
| requests | Apache 2.0 | — |
| خط Cairo / Tajawal | OFL | يمكن تضمينه |

كل ذلك يُوثَّق في `THIRD_PARTY_NOTICES.md` مع روابط المصدر.

> ⚠️ **mutagen** بترخيص GPL، فإن كان المشروع سيُوزَّع كبرنامج مغلق المصدر فاستبدله بـ ffmpeg لوسم الصوت (عبر `FFmpegMetadata`)، أو اجعل المشروع نفسه متوافقًا مع GPL.
```