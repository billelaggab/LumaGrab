# 02 — البنية المعمارية

## التدفق العام

***text
        ┌───────────────────────────────────────────┐
        │              المستخدم (User)               │
        │  لصق (واحد/متعدد) │ سحب وإفلات │ الحافظة  │
        └─────────────────────┬─────────────────────┘
                              │
              ┌───────────────▼────────────────┐
              │  Clipboard Monitor             │
              │  (QClipboard.dataChanged)      │
              │  → نافذة معاينة وليس إضافة تلقائية│
              └───────────────┬────────────────┘
                              │
              ┌───────────────▼────────────────┐
              │  URL Analyzer                  │
              │  extract_info (QThread منفصل)  │
              │  فيديو │ قائمة │ مباشر │ ريلز  │
              │  + صور مصغرة (كسولة + كاش)     │
              └───────────────┬────────────────┘
                              │
              ┌───────────────▼────────────────┐
              │  Add Dialog / Playlist Dialog  │
              │  جودة │ FPS │ صيغة │ ترجمات    │
              └───────────────┬────────────────┘
                              │
              ┌───────────────▼────────────────┐
              │  Queue Manager  ◄──► SQLite    │
              │  • max_concurrent              │
              │  • حد السرعة ÷ النشطة          │
              │  • retry (max N) + backoff     │
              │  • pause / resume / cancel     │
              └───────────────┬────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
 ┌──────▼───────┐      ┌──────▼───────┐      ┌──────▼───────┐
 │ Worker       │      │ Worker       │      │ Worker       │
 │ QThread      │      │ QThread      │      │ QThread      │
 │ YtDlpEngine  │      │ YtDlpEngine  │      │ DirectDL     │
 └──────┬───────┘      └──────┬───────┘      └──────┬───────┘
        │   progress_hooks / postprocessor_hooks     │
        └─────────────────────┼─────────────────────┘
                              │ Signals (progress, state)
              ┌───────────────▼────────────────┐
              │  FFmpeg (عبر yt-dlp PP)        │
              │  دمج │ استخراج صوت │ ترجمات     │
              │  + تحويل FPS (اختياري، بطيء)   │
              └───────────────┬────────────────┘
                              │
              ┌───────────────▼────────────────┐
              │  Finish: History + Notify      │
              │  Tray message + Sound          │
              └────────────────────────────────┘
***

## الطبقات

| الطبقة | المجلد | المسؤولية | تعتمد على |
|---|---|---|---|
| العرض | `app/ui/` | النوافذ والعناصر والمظاهر | core, models, i18n |
| المنطق | `app/core/` | المحركات والطابور والتخزين | models, utils |
| النماذج | `app/models/` | هياكل البيانات فقط | لا شيء |
| الترجمة | `app/i18n/` | النصوص واللغات | لا شيء |
| المساعدات | `app/utils/` | دوال عامة | لا شيء |

**قاعدة التبعية:** الاتجاه دائمًا من `ui` إلى `core` إلى `models`. ممنوع أن يستورد `core` أي شيء من `ui`. التواصل العكسي يتم عبر **Signals** فقط.

## نموذج الخيوط (Threading)

📌 **كل مهمة تحميل = Worker QObject منقول إلى QThread مستقل** (`moveToThread`).

| الخيط | الاستخدام |
|---|---|
| Main (GUI) | الواجهة فقط. ممنوع أي عمل شبكي أو I/O ثقيل |
| Analyzer Thread | `extract_info` للروابط والقوائم |
| Download Worker × N | تحميل واحد لكل خيط، حتى `max_concurrent` |
| Thumbnail Loader | تحميل الصور المصغرة بشكل غير متزامن |
| Updater Thread | فحص وتنزيل تحديثات yt-dlp |

### قواعد الخيوط
1. لا يُعدَّل أي Widget إلا من خيط GUI.
2. الـ Worker يرسل التقدم بـ `Signal` فقط، ولا يحمل مرجعًا للواجهة.
3. الإشارات بين الخيوط تستخدم `Qt.QueuedConnection` تلقائيًا.
4. `progress_hook` يُستدعى داخل خيط الـ Worker، ويُحدّ معدل إرسال الإشارات بنحو 4 إلى 10 مرات في الثانية لتجنب إغراق الواجهة.
5. إيقاف الخيط يتم بـ flag تُفحص في الـ hook، لا بـ `terminate()`.

## واجهة المحرك المجردة

***python
class BaseEngine(ABC):
    @abstractmethod
    def analyze(self, url: str, opts: AnalyzeOptions) -> AnalysisResult: ...

    @abstractmethod
    def download(self, task: DownloadTask, hooks: EngineHooks) -> DownloadResult: ...

    @abstractmethod
    def cancel(self) -> None: ...
***

التنفيذات:
- `YtDlpEngine`: يستخدم `yt_dlp.YoutubeDL` مباشرة.
- `DirectDownloader`: HTTP مع `Range`.
- (مستقبلًا) `SubprocessEngine`: تشغيل yt-dlp كعملية منفصلة إذا لزم العزل.

## الإشارات الرئيسية

| المصدر | الإشارة | المعاملات |
|---|---|---|
| Worker | `progress` | `task_id, percent, speed, eta, downloaded, total` |
| Worker | `state_changed` | `task_id, TaskState` |
| Worker | `finished` | `task_id, output_path` |
| Worker | `failed` | `task_id, ErrorInfo` |
| QueueManager | `task_added / task_removed / task_updated` | `task_id` |
| QueueManager | `queue_empty` | لا شيء |
| ClipboardMonitor | `url_detected` | `list[str]` |
| Translator | `language_changed` | `lang_code` |
| ThemeManager | `theme_changed` | `theme_name` |

## تدفق مهمة نموذجية

1. المستخدم يلصق رابطًا، فتستقبله `ClipboardMonitor` أو `AddDialog`.
2. `UrlAnalyzer` يحدد النوع (فيديو، قائمة، مباشر) ويجلب الميتاداتا في خيط منفصل.
3. تظهر المعاينة (عنوان، صورة، جودات متاحة).
4. المستخدم يختار الجودة والإعدادات، فيُنشأ `DownloadTask` أو أكثر.
5. `QueueManager` يحفظها في SQLite ويضعها في الانتظار.
6. عند توفر خانة، يُنشأ Worker ويبدأ التحميل.
7. تتحدث الواجهة عبر الإشارات (تقدم، حالة).
8. عند النجاح: حفظ في `history`، حذف من `queue`، إشعار.
9. عند الفشل: تصنيف الخطأ، ثم إعادة محاولة أو وسم `FAILED`.