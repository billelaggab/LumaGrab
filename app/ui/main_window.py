"""النافذة الرئيسية للتطبيق: شريط الأدوات، قائمة التحميلات، السحب والإفلات."""

from __future__ import annotations

import atexit
from pathlib import Path

from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QCloseEvent, QDragEnterEvent, QDropEvent, QIcon, QPixmap
from PySide6.QtWidgets import (
    QApplication,
    QAbstractItemView,
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QPushButton,
    QSystemTrayIcon,
    QVBoxLayout,
    QWidget,
)

from app.config import normalize_quality
from app.core.clipboard import ClipboardMonitor
from app.core.engine import AnalysisResult
from app.core.history import HistoryDB
from app.core.playlist import expand_playlist_tasks
from app.core.queue_manager import QueueManager
from app.core.settings_manager import SettingsManager
from app.core.thumbnail_cache import ThumbnailCache
from app.core.ytdlp_engine import YtDlpEngine
from app.i18n.translator import Translator
from app.models.download_task import DownloadTask, TaskState, VideoKind
from app.models.app_settings import AppSettings
from app.ui.add_dialog import AddDialog, AnalyzeThread, QUALITY_LABELS
from app.ui.download_item import DownloadItem
from app.ui.ffmpeg_install import FfmpegInstaller
from app.ui.history_dialog import HistoryDialog
from app.ui.icons import set_button_icon
from app.ui.notification import NotificationManager
from app.ui.playlist_header import PlaylistHeader
from app.ui.quality_warning import quality_warning
from app.ui.settings_dialog import SettingsDialog
from app.ui.styles.tokens import SPACING, RADIUS, TYPOGRAPHY
from app.ui.theme_manager import ThemeManager
from app.ui.tray_icon import TrayIcon
from app.ui.widgets.icon_line_edit import IconLineEdit
from app.utils.ffmpeg import ffmpeg_available
from app.utils.helpers import format_speed
from app.utils.paths import download_dir, resource_path

# خيوط التحليل الجارية (مرجع حيّ حتى لا تُحذف قبل انتهائها)
_LIVE_ANALYZE_THREADS: set[AnalyzeThread] = set()


def _join_analyze_threads_on_exit() -> None:
    """ينضم إلى خيوط التحليل الباقية عند نهاية المفسّر.

    تُسجَّل عبر atexit قبل مسح مراجع الوحدات؛ بدون هذا الانضمام قد يُدمَّر
    QThread وهو ما زال يعمل فتظهر رسالة
    «QThread: Destroyed while thread is still running».
    """
    for thread in list(_LIVE_ANALYZE_THREADS):
        try:
            thread.wait(10000)
        except RuntimeError:
            pass


atexit.register(_join_analyze_threads_on_exit)


class MainWindow(QMainWindow):
    """النافذة الرئيسية."""

    def __init__(
        self,
        app: QApplication,
        settings_manager: SettingsManager,
        translator: Translator,
        db: HistoryDB,
        theme_manager: ThemeManager,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.app = app
        self.settings_manager = settings_manager
        self.translator = translator
        self.db = db
        self.theme_manager = theme_manager

        self.settings: AppSettings = settings_manager.settings
        self.engine_factory = YtDlpEngine
        self.cache = ThumbnailCache()
        self.task_widgets: dict[str, QListWidgetItem] = {}
        self.item_widgets: dict[str, DownloadItem] = {}
        # بطاقات قوائم التشغيل: المعرّف ← صف القائمة/ودجت الرأس وأبناؤها
        self.playlist_headers: dict[str, QListWidgetItem] = {}
        self.playlist_widgets: dict[str, PlaylistHeader] = {}
        self.playlist_children: dict[str, list[str]] = {}
        self._task_playlist: dict[str, str] = {}  # مهمة ← قائمة التشغيل
        self._playlist_expanded: dict[str, bool] = {}
        self._analyze_threads: list[AnalyzeThread] = []
        self._notified_completed: set[str] = set()
        self._force_quit = False
        self._shut_down = False
        self._ffmpeg_installer: FfmpegInstaller | None = None

        self.queue_manager = QueueManager(
            db=db,
            settings_manager=settings_manager,
            engine_factory=self.engine_factory,
        )
        self.queue_manager.task_added.connect(self._on_task_added)
        self.queue_manager.task_removed.connect(self._on_task_removed)
        self.queue_manager.task_updated.connect(self._on_task_updated)
        self.queue_manager.queue_empty.connect(self._on_queue_empty)
        self.queue_manager.all_completed.connect(self._on_all_completed)

        self.notification = NotificationManager(
            self._tray_icon(), translator, self
        )

        self.clipboard = ClipboardMonitor(self)
        self.clipboard.url_detected.connect(self._on_clipboard_urls)
        self.clipboard.set_enabled(self.settings.watch_clipboard)

        self.settings_manager.add_listener(self._on_setting_changed)
        self.app.aboutToQuit.connect(self._shutdown_once)

        self.setWindowTitle("LumaGrab")
        self.resize(900, 600)
        self.setAcceptDrops(True)

        self._build_ui()
        self._retranslate()
        self.queue_manager.start()
        self._auto_install_ffmpeg()

    # ------------------------------------------------------------------
    # واجهة المستخدم
    # ------------------------------------------------------------------
    def _build_ui(self) -> None:
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # ── شريط الرأس: الهوية + الأزرار على سطح منفصل ──
        header = QFrame()
        header.setObjectName("headerBar")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(
            SPACING["lg"], SPACING["sm"], SPACING["lg"], SPACING["sm"]
        )
        header_layout.setSpacing(SPACING["sm"])

        self.brand_label = QLabel("LumaGrab")
        self.brand_label.setObjectName("brand")
        brand_icon = QLabel()
        logo_path = resource_path("icons/app.svg")
        if logo_path.exists():
            pixmap = QPixmap(str(logo_path))
            if not pixmap.isNull():
                brand_icon.setPixmap(
                    pixmap.scaled(
                        22,
                        22,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation,
                    )
                )
        header_layout.addWidget(brand_icon)
        header_layout.addWidget(self.brand_label)
        header_layout.addSpacing(SPACING["lg"])

        self.add_btn = QPushButton()
        self.add_btn.setObjectName("accent")
        self.add_btn.clicked.connect(self._open_add_dialog)
        set_button_icon(self.add_btn, "fa6s.plus", "on_accent")
        header_layout.addWidget(self.add_btn)

        self.pause_all_btn = QPushButton()
        self.pause_all_btn.setObjectName("quiet")
        self.pause_all_btn.clicked.connect(self._pause_all)
        set_button_icon(self.pause_all_btn, "fa6s.pause", "subtle")
        header_layout.addWidget(self.pause_all_btn)

        self.resume_all_btn = QPushButton()
        self.resume_all_btn.setObjectName("quiet")
        self.resume_all_btn.clicked.connect(self._resume_all)
        set_button_icon(self.resume_all_btn, "fa6s.play", "subtle")
        header_layout.addWidget(self.resume_all_btn)

        self.clear_btn = QPushButton()
        self.clear_btn.setObjectName("quiet")
        self.clear_btn.clicked.connect(self._clear_completed)
        set_button_icon(self.clear_btn, "fa6s.broom", "subtle")
        header_layout.addWidget(self.clear_btn)

        header_layout.addStretch()

        self.settings_btn = QPushButton()
        self.settings_btn.setObjectName("quiet")
        self.settings_btn.clicked.connect(self._open_settings)
        set_button_icon(self.settings_btn, "fa6s.gear", "subtle")
        header_layout.addWidget(self.settings_btn)

        layout.addWidget(header)

        # ── محتوى: أوامر + قائمة (هوامش داخلية) ──
        body = QWidget()
        body_layout = QVBoxLayout(body)
        body_layout.setContentsMargins(
            SPACING["lg"], SPACING["md"], SPACING["lg"], SPACING["md"]
        )
        body_layout.setSpacing(SPACING["md"])

        # صف إضافة سريع: حقل الرابط + الجودة + الفريمات + زر الإضافة
        url_row = QHBoxLayout()
        url_row.setSpacing(SPACING["sm"])
        self.url_edit = IconLineEdit("fa6s.link", "muted")
        self.url_edit.setPlaceholderText(self.translator.tr("add.url_placeholder"))
        self.url_edit.returnPressed.connect(self._quick_add)
        url_row.addWidget(self.url_edit, stretch=1)

        # خيار الجودة (نفس قيم نافذة الإعدادات — افتراضي منها)
        self.quality_combo = QComboBox()
        self.quality_combo.addItems(list(QUALITY_LABELS))
        self.quality_combo.setMaximumWidth(112)
        self.quality_combo.setToolTip(self.translator.tr("add.quality"))
        url_row.addWidget(self.quality_combo)

        # خيار معدل الإطارات (الأصلي أو قيمة ثابتة)
        self.fps_combo = QComboBox()
        self._rebuild_fps_combo()
        self.fps_combo.setMaximumWidth(112)
        self.fps_combo.setToolTip(self.translator.tr("add.fps"))
        url_row.addWidget(self.fps_combo)

        self._sync_quick_options()

        self.quick_add_btn = QPushButton()
        self.quick_add_btn.setObjectName("accent")
        self.quick_add_btn.clicked.connect(self._quick_add)
        set_button_icon(self.quick_add_btn, "fa6s.plus", "on_accent")
        url_row.addWidget(self.quick_add_btn)
        body_layout.addLayout(url_row)

        # تنبيه غياب ffmpeg (يظهر فقط عند الحاجة)
        self.ffmpeg_banner = QFrame()
        self.ffmpeg_banner.setObjectName("alertBanner")
        banner_layout = QHBoxLayout(self.ffmpeg_banner)
        banner_layout.setContentsMargins(SPACING["md"], SPACING["sm"], SPACING["sm"], SPACING["sm"])
        banner_layout.setSpacing(SPACING["sm"])
        self.ffmpeg_banner_label = QLabel()
        self.ffmpeg_banner_label.setWordWrap(True)
        self.ffmpeg_banner_label.setProperty("muted", True)
        banner_layout.addWidget(self.ffmpeg_banner_label, 1)
        self.ffmpeg_banner_btn = QPushButton()
        self.ffmpeg_banner_btn.clicked.connect(self._install_ffmpeg)
        set_button_icon(self.ffmpeg_banner_btn, "fa6s.download", "text")
        banner_layout.addWidget(self.ffmpeg_banner_btn)
        body_layout.addWidget(self.ffmpeg_banner)
        self.ffmpeg_banner.setVisible(not ffmpeg_available())

        # حالة "القائمة فارغة" + قائمة التحميلات
        self.empty_state = QWidget()
        empty_layout = QVBoxLayout(self.empty_state)
        empty_layout.setSpacing(SPACING["sm"])
        empty_layout.addStretch()
        empty_icon = QLabel()
        empty_logo = resource_path("icons/app.svg")
        if empty_logo.exists():
            pix = QPixmap(str(empty_logo))
            if not pix.isNull():
                empty_icon.setPixmap(
                    pix.scaled(
                        56,
                        56,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation,
                    )
                )
        empty_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.empty_title = QLabel()
        self.empty_title.setObjectName("emptyStateTitle")
        self.empty_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.empty_hint = QLabel()
        self.empty_hint.setObjectName("emptyState")
        self.empty_hint.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.empty_hint.setWordWrap(True)
        empty_layout.addWidget(empty_icon)
        empty_layout.addWidget(self.empty_title)
        empty_layout.addWidget(self.empty_hint)
        empty_layout.addStretch()
        body_layout.addWidget(self.empty_state, stretch=1)

        # قائمة التحميلات (QListWidget لدعم QWidget كعناصر)
        self.list_widget = QListWidget()
        self.list_widget.setSpacing(SPACING["sm"])
        self.list_widget.setAlternatingRowColors(False)
        self.list_widget.setSelectionMode(
            QAbstractItemView.SelectionMode.NoSelection
        )
        self.list_widget.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        body_layout.addWidget(self.list_widget, stretch=1)
        self.list_widget.setVisible(False)

        layout.addWidget(body, stretch=1)

        # ── شريط التذييل: الحالة + السجل ──
        footer = QFrame()
        footer.setObjectName("footerBar")
        status_row = QHBoxLayout(footer)
        status_row.setContentsMargins(
            SPACING["lg"], SPACING["xs"], SPACING["lg"], SPACING["xs"]
        )
        status_row.setSpacing(SPACING["sm"])
        self.status_label = self._status_label("")
        status_row.addWidget(self.status_label, stretch=1)
        self.history_btn = QPushButton()
        self.history_btn.setObjectName("quiet")
        self.history_btn.clicked.connect(self._open_history)
        set_button_icon(self.history_btn, "fa6s.clock-rotate-left", "subtle")
        status_row.addWidget(self.history_btn)
        layout.addWidget(footer)

    def _status_label(self, text: str):
        from PySide6.QtWidgets import QLabel
        lbl = QLabel(text)
        lbl.setObjectName("statusLabel")
        return lbl

    def _sync_empty_state(self) -> None:
        """يُبدّل بين حالة 'قائمة فارغة' والقائمة حسب وجود مهام."""

        has_items = bool(self.task_widgets)
        self.empty_state.setVisible(not has_items)
        self.list_widget.setVisible(has_items)

    def _tray_icon(self) -> TrayIcon:
        if not hasattr(self, "_tray"):
            icon_path = resource_path("icons/app.svg")
            icon = QIcon(str(icon_path)) if icon_path.exists() else QIcon()
            self._tray = TrayIcon(icon, self.translator, self)
            self._tray.show_action.triggered.connect(self._show_from_tray)
            self._tray.hide_action.triggered.connect(self.hide)
            self._tray.pause_all_action.triggered.connect(self._pause_all)
            self._tray.resume_all_action.triggered.connect(self._resume_all)
            self._tray.settings_action.triggered.connect(self._open_settings)
            self._tray.exit_action.triggered.connect(self._quit_app)
            self._tray.activated.connect(self._on_tray_activated)

            if QSystemTrayIcon.isSystemTrayAvailable():
                self._tray.show()
        return self._tray

    def _retranslate(self) -> None:
        """يحدّث نصوص الواجهة عند تغيير اللغة."""

        tr = self.translator.tr
        self.setWindowTitle(tr("app.name"))
        self.add_btn.setText(tr("queue.add"))
        self.pause_all_btn.setText(tr("queue.pause_all"))
        self.resume_all_btn.setText(tr("queue.resume_all"))
        self.clear_btn.setText(tr("queue.clear_completed"))
        self.history_btn.setText(tr("history.title"))
        self.settings_btn.setText(tr("queue.settings"))
        self.settings_btn.setToolTip(tr("queue.settings"))
        self.quick_add_btn.setText(tr("queue.add"))
        self.quick_add_btn.setToolTip(tr("queue.add"))
        self.url_edit.setPlaceholderText(tr("add.url_placeholder"))
        # نصوص معدل الإطارات تختلف بين اللغات
        self._rebuild_fps_combo()
        self.empty_title.setText(tr("queue.empty_title"))
        self.empty_hint.setText(tr("queue.empty_hint"))
        self.ffmpeg_banner_label.setText(tr("warn.ffmpeg_missing"))
        if self._ffmpeg_installer is None:
            self.ffmpeg_banner_btn.setVisible(True)
            self.ffmpeg_banner_btn.setText(tr("ffmpeg.install"))
            self.ffmpeg_banner.setVisible(not ffmpeg_available())
        # تحديث نصوص العناصر الموجودة عند تغيير اللغة
        for widget in self.item_widgets.values():
            widget.refresh()
        for playlist_id in list(self.playlist_widgets):
            self._refresh_playlist_header(playlist_id)
        tray = getattr(self, "_tray", None)
        if tray is not None:
            tray.retranslate()
        self._update_status()

    def _rebuild_fps_combo(self) -> None:
        """يبني عناصر قائمة الفريمات مترجمة مع الحفاظ على القيمة المختارة."""

        current = self.fps_combo.currentData() if hasattr(self, "fps_combo") else None
        self.fps_combo.blockSignals(True)
        self.fps_combo.clear()
        self.fps_combo.addItem(self.translator.tr("fps.original"), None)
        for fps in (24, 25, 30, 48, 50, 60, 120):
            self.fps_combo.addItem(self.translator.tr(f"fps.{fps}"), fps)
        index = self.fps_combo.findData(current)
        if index >= 0:
            self.fps_combo.setCurrentIndex(index)
        self.fps_combo.blockSignals(False)

    def _sync_quick_options(self) -> None:
        """يُطابق خيارات الشريط السريع مع الافتراضيات المحفوظة في الإعدادات."""

        target = normalize_quality(self.settings.default_quality)
        for i in range(self.quality_combo.count()):
            if normalize_quality(self.quality_combo.itemText(i)) == target:
                self.quality_combo.setCurrentIndex(i)
                break
        index = self.fps_combo.findData(self.settings.default_fps)
        if index >= 0:
            self.fps_combo.setCurrentIndex(index)

    # ------------------------------------------------------------------
    # الإجراءات
    # ------------------------------------------------------------------
    def _open_add_dialog(self) -> None:
        default_dir = self.settings.save_dir or str(download_dir())
        dlg = AddDialog(
            self.translator,
            default_dir,
            self.settings.default_quality,
            self.settings.default_fps,
            self,
        )
        if dlg.exec():
            result = dlg.result()
            self.queue_manager.add_tasks(result.tasks)

    def _auto_install_ffmpeg(self) -> None:
        """يجهّز ffmpeg تلقائياً عند الإقلاع إن كان غائباً."""

        if ffmpeg_available():
            self.ffmpeg_banner.setVisible(False)
            return
        self.ffmpeg_banner.setVisible(True)
        self.ffmpeg_banner_label.setText(
            self.translator.tr("status.ffmpeg_preparing")
        )
        self.ffmpeg_banner_btn.setVisible(False)
        self._start_ffmpeg_install()

    def _install_ffmpeg(self) -> None:
        """يعيد محاولة تثبيت ffmpeg يدوياً."""

        self.ffmpeg_banner.setVisible(True)
        self.ffmpeg_banner_label.setText(self.translator.tr("warn.ffmpeg_missing"))
        self.ffmpeg_banner_btn.setVisible(True)
        self.ffmpeg_banner_btn.setEnabled(False)
        self.ffmpeg_banner_btn.setText(self.translator.tr("ffmpeg.installing"))
        self._start_ffmpeg_install()

    def _start_ffmpeg_install(self) -> None:
        if self._ffmpeg_installer is not None:
            return
        installer = FfmpegInstaller()
        installer.finished.connect(self._on_ffmpeg_installed)
        self._ffmpeg_installer = installer
        installer.start()

    def _on_ffmpeg_installed(self, success: bool) -> None:
        self._ffmpeg_installer = None
        if success:
            self.ffmpeg_banner.setVisible(False)
            return
        self.ffmpeg_banner.setVisible(True)
        self.ffmpeg_banner_label.setText(self.translator.tr("ffmpeg.failed"))
        self.ffmpeg_banner_btn.setVisible(True)
        self.ffmpeg_banner_btn.setEnabled(True)
        self.ffmpeg_banner_btn.setText(self.translator.tr("ffmpeg.retry"))

    def _quick_add(self) -> None:
        url = self.url_edit.text().strip()
        if not url:
            return
        self.url_edit.clear()
        self._start_analysis([url])

    def _start_analysis(self, urls: list[str]) -> None:
        """يضبط بطاقة فورية لكل رابط ثم يحلّلها في الخلفية ويحدّثها.

        السبب في التأخير السابق: كانت المهمة تُضاف للطابور فقط بعد
        انتهاء تحليل الرابط (نداء شبكة بطيء) فلا يرى المستخدم أي بطاقة.
        """

        urls = [u.strip() for u in urls if u and u.strip()]
        if not urls:
            return

        quality = normalize_quality(self.quality_combo.currentText())
        fps = self.fps_combo.currentData()

        # 1) ظهور فوري: بطاقة لكل رابط بحالة "جارٍ التحليل" (بلا انتظار الشبكة)
        task_ids: list[str] = []
        for url in urls:
            task_ids.append(
                self.queue_manager.add_task(
                    DownloadTask(
                        id="",
                        url=url,
                        title=url,
                        platform="",
                        kind=VideoKind.VIDEO,
                        quality=quality,
                        fps=fps,
                        container=self.settings.default_container,
                        subtitles=list(self.settings.subtitle_langs)
                        if self.settings.download_subtitles
                        else [],
                        save_dir=self.settings.save_dir,
                        state=TaskState.ANALYZING,
                    )
                )
            )

        # 2) التحليل في الخلفية ثم تحديث البطاقات نفسها وجدولتها للتحميل
        thread = AnalyzeThread(urls, self)
        thread.finished_signal.connect(
            lambda results, ids=task_ids: self._on_analysis_done(results, ids)
        )
        thread.finished.connect(lambda t=thread: self._cleanup_analysis_thread(t))
        self._analyze_threads.append(thread)
        _LIVE_ANALYZE_THREADS.add(thread)
        thread.start()

    def _cleanup_analysis_thread(self, thread: AnalyzeThread) -> None:
        if thread in self._analyze_threads:
            self._analyze_threads.remove(thread)
        _LIVE_ANALYZE_THREADS.discard(thread)
        thread.deleteLater()

    def _on_analysis_done(
        self,
        results: list[AnalysisResult],
        task_ids: list[str] | None = None,
    ) -> None:
        if self._shut_down:
            return
        for index, result in enumerate(results):
            task_id = (
                task_ids[index]
                if task_ids is not None and index < len(task_ids)
                else None
            )

            # وجود بطاقات فورية يعني مسار "الظهور الفوري": نحدّث البطاقة
            # نفسها أو نُفشلها؛ إن اختفت (حذفها المستخدم) لا نعيد إضافتها
            if task_ids is not None:
                if task_id is None or self.queue_manager.get_task(task_id) is None:
                    if result.error and not result.title:
                        self.status_label.setText(result.error)
                    continue
                if not result.url:
                    self.queue_manager.remove_task(task_id)
                    continue
                if result.error and not result.title:
                    self.status_label.setText(result.error)
                    self.queue_manager.fail_analysis(task_id, result.error)
                    continue
                # قائمة تشغيل: نُوسّعها إلى مهمة لكل فيديو + بطاقة قابلة للطي
                if result.is_playlist and result.entries:
                    self._expand_playlist(result, task_id)
                    continue
                # تنبيه: هل ستُحترم الجودة وFPS المطلوبين معاً؟
                task = self.queue_manager.get_task(task_id)
                warning = (
                    quality_warning(
                        result, task.quality, task.fps, self.translator, task.kind
                    )
                    if task
                    else None
                )
                if warning:
                    self.status_label.setText(warning)
                self.queue_manager.complete_analysis(
                    task_id,
                    url=result.url,
                    title=result.title or result.url,
                    platform=result.platform,
                    kind=result.kind,
                    thumbnail_url=result.thumbnail_url,
                    warning=warning,
                )
                continue

            # مسار احتياطي (بدون بطاقة فورية): إضافة مهمة جديدة بعد التحليل
            if not result.url:
                continue
            if result.error and not result.title:
                self.status_label.setText(result.error)
                continue
            quality = normalize_quality(self.quality_combo.currentText())
            fps = self.fps_combo.currentData()
            if result.is_playlist and result.entries:
                self.queue_manager.add_tasks(
                    expand_playlist_tasks(
                        result,
                        quality=quality,
                        fps=fps,
                        container=self.settings.default_container,
                        save_dir=self.settings.save_dir,
                        subtitles=list(self.settings.subtitle_langs)
                        if self.settings.download_subtitles
                        else [],
                    )
                )
                continue
            warning = quality_warning(result, quality, fps, self.translator, result.kind)
            if warning:
                self.status_label.setText(warning)
            self.queue_manager.add_task(
                DownloadTask(
                    id="",
                    url=result.url,
                    title=result.title or result.url,
                    platform=result.platform,
                    kind=result.kind,
                    thumbnail_url=result.thumbnail_url,
                    quality=quality,
                    fps=fps,
                    warning=warning,
                    container=self.settings.default_container,
                    subtitles=list(self.settings.subtitle_langs)
                    if self.settings.download_subtitles
                    else [],
                    save_dir=self.settings.save_dir,
                    state=TaskState.QUEUED,
                )
            )

    # ------------------------------------------------------------------
    # قوائم التشغيل: التوسعة وبطاقة الرأس القابلة للطي
    # ------------------------------------------------------------------
    def _expand_playlist(self, result: AnalysisResult, placeholder_id: str) -> None:
        """يستبدل بطاقة التحليل الفورية بمهمة تحميل واحدة لكل فيديو في القائمة،
        تعلوها بطاقة قائمة قابلة للطي (فسيفساء صور + عدّاد + تقدم إجمالي)."""

        placeholder = self.queue_manager.get_task(placeholder_id)
        if placeholder is None:
            return

        tasks = expand_playlist_tasks(
            result,
            quality=placeholder.quality,
            fps=placeholder.fps,
            container=placeholder.container,
            save_dir=placeholder.save_dir,
            subtitles=placeholder.subtitles,
            audio_format=placeholder.audio_format,
        )
        if not tasks:
            # لا عناصر قابلة للتوسعة: نتعامل مع النتيجة كرابط عادي
            self.queue_manager.complete_analysis(
                placeholder_id,
                url=result.url,
                title=result.title or result.url,
                platform=result.platform,
                kind=result.kind,
                thumbnail_url=result.thumbnail_url,
            )
            return

        li = self.task_widgets.get(placeholder_id)
        row = self.list_widget.row(li) if li is not None else self.list_widget.count()

        # 1) بطاقة القائمة في موضع البطاقة الفورية (الأبناء يُدرجون بعدها تباعاً)
        self._create_playlist_header(tasks, row)
        # 2) مهمة لكل فيديو
        self.queue_manager.add_tasks(tasks)
        # 3) إخفاء بطاقة التحليل القديمة الآن صار لها بديل
        self.queue_manager.remove_task(placeholder_id)

    def _create_playlist_header(
        self, tasks: list[DownloadTask], row: int
    ) -> None:
        """ينشئ صف بطاقة قائمة التشغيل عند الصف المحدد ويملأ فسيفساء صورها."""

        first = tasks[0]
        pid = first.playlist_id
        if not pid or pid in self.playlist_widgets:
            return

        header = PlaylistHeader(
            pid,
            first.playlist_title or first.title or pid,
            self.translator,
            self.cache,
        )
        header.toggle_requested.connect(self._on_playlist_toggle)
        for t in tasks[:4]:
            header.add_thumbnail(t.thumbnail_url)
        header.set_state(
            total=len(tasks),
            done=0,
            failed=0,
            percent=0.0,
            expanded=self._playlist_expanded.get(pid, True),
        )

        list_item = QListWidgetItem()
        list_item.setSizeHint(header.sizeHint())
        if row < 0:
            row = self.list_widget.count()
        self.list_widget.insertItem(row, list_item)
        self.list_widget.setItemWidget(list_item, header)

        self.playlist_headers[pid] = list_item
        self.playlist_widgets[pid] = header
        self.playlist_children[pid] = []
        self._playlist_expanded.setdefault(pid, True)

    def _ensure_playlist_header(self, task: DownloadTask) -> None:
        """يضمن وجود بطاقة قائمة لمهمة فرعية (مثلاً بعد استعادة الطابور)."""

        pid = task.playlist_id
        if not pid or pid in self.playlist_widgets:
            return
        self._create_playlist_header([task], self.list_widget.count())

    def _playlist_child_row(self, playlist_id: str) -> int:
        """الصف الذي يُدرج عنده الطفل التالي: أسفل بطاقة القائمة وأبنائها."""

        list_item = self.playlist_headers.get(playlist_id)
        if list_item is None:
            return self.list_widget.count()
        row = self.list_widget.row(list_item)
        if row < 0:
            return self.list_widget.count()
        for child_id in self.playlist_children.get(playlist_id, []):
            child_item = self.task_widgets.get(child_id)
            if child_item is None:
                continue
            child_row = self.list_widget.row(child_item)
            if child_row > row:
                row = child_row
        return row + 1

    def _refresh_playlist_header(self, playlist_id: str) -> None:
        """يحدّث العدّاد والتقدم الإجمالي لبطاقة القائمة (أو يزيلها إن خلا)."""

        header = self.playlist_widgets.get(playlist_id)
        if header is None:
            return
        children = [
            t
            for cid in self.playlist_children.get(playlist_id, [])
            if (t := self.queue_manager.get_task(cid)) is not None
        ]
        if not children:
            self._remove_playlist_header(playlist_id)
            return
        total = len(children)
        done = sum(1 for t in children if t.state == TaskState.COMPLETED)
        failed = sum(1 for t in children if t.state == TaskState.FAILED)
        # المكتمل يُحتسب 100% مهما كان محفوظاً في حقل التقدم
        percent = sum(
            100.0 if t.state == TaskState.COMPLETED else float(t.progress)
            for t in children
        ) / total
        header.set_state(
            total=total,
            done=done,
            failed=failed,
            percent=percent,
            expanded=self._playlist_expanded.get(playlist_id, True),
        )

    def _remove_playlist_header(self, playlist_id: str) -> None:
        """يزيل صف بطاقة القائمة وكل حالاتها المرتبطة."""

        list_item = self.playlist_headers.pop(playlist_id, None)
        self.playlist_widgets.pop(playlist_id, None)
        self.playlist_children.pop(playlist_id, None)
        self._playlist_expanded.pop(playlist_id, None)
        if list_item is None:
            return
        self.list_widget.removeItemWidget(list_item)
        row = self.list_widget.row(list_item)
        if row >= 0:
            self.list_widget.takeItem(row)

    def _on_playlist_toggle(self, playlist_id: str) -> None:
        """طيّ أبناء القائمة أو كشفها عند النقر على زر الرأس."""

        expanded = not self._playlist_expanded.get(playlist_id, True)
        self._playlist_expanded[playlist_id] = expanded
        for child_id in self.playlist_children.get(playlist_id, []):
            child_item = self.task_widgets.get(child_id)
            if child_item is not None:
                child_item.setHidden(not expanded)
        self._refresh_playlist_header(playlist_id)

    def _open_settings(self) -> None:
        dlg = SettingsDialog(self.settings_manager, self.translator, self)
        if dlg.exec():
            # الافتراضيات الجديدة تنعكس فورًا على خيارات الشريط السريع
            self._sync_quick_options()

    def _clear_completed(self) -> None:
        self.queue_manager.clear_completed()
        self._update_status()

    def _pause_all(self) -> None:
        self.queue_manager.pause_all()

    def _resume_all(self) -> None:
        self.queue_manager.resume_all()

    # ------------------------------------------------------------------
    # أحداث السحب والإفلات
    # ------------------------------------------------------------------
    def dragEnterEvent(self, event: QDragEnterEvent) -> None:
        if event.mimeData().hasUrls() or event.mimeData().hasText():
            event.acceptProposedAction()

    def dropEvent(self, event: QDropEvent) -> None:
        mime = event.mimeData()
        urls: list[str] = []
        if mime.hasUrls():
            for u in mime.urls():
                urls.append(u.toString())
        if mime.hasText():
            urls.extend(mime.text().splitlines())
        # نتعامل فقط مع روابط الويب، لا بمسارات الملفات المحلية
        urls = [
            u.strip()
            for u in urls
            if u.strip().lower().startswith(("http://", "https://"))
        ]
        self._start_analysis(urls)
        event.acceptProposedAction()

    # ------------------------------------------------------------------
    # معالجات الطابور
    # ------------------------------------------------------------------
    def _on_task_added(self, task_id: str) -> None:
        task = self.queue_manager.get_task(task_id)
        if not task:
            return
        item_widget = DownloadItem(task, self.cache, self.translator)
        item_widget.pause_clicked.connect(self.queue_manager.pause_task)
        item_widget.resume_clicked.connect(self.queue_manager.resume_task)
        item_widget.cancel_clicked.connect(self.queue_manager.cancel_task)
        item_widget.retry_clicked.connect(self.queue_manager.retry_task)
        item_widget.remove_clicked.connect(self.queue_manager.remove_task)
        item_widget.open_file_clicked.connect(self._open_file)
        item_widget.open_folder_clicked.connect(self._open_folder)

        list_item = QListWidgetItem()
        list_item.setSizeHint(item_widget.sizeHint())

        # طفل قائمة تشغيل: يُدرج تحت بطاقة رأس قابلة للطي (نشئها إن لزم)
        if task.playlist_id:
            self._ensure_playlist_header(task)
            row = self._playlist_child_row(task.playlist_id)
        else:
            row = self.list_widget.count()

        self.list_widget.insertItem(row, list_item)
        self.list_widget.setItemWidget(list_item, item_widget)

        self.task_widgets[task_id] = list_item
        self.item_widgets[task_id] = item_widget

        if task.playlist_id:
            pid = task.playlist_id
            self._task_playlist[task_id] = pid
            self.playlist_children.setdefault(pid, []).append(task_id)
            header = self.playlist_widgets.get(pid)
            if header is not None:
                header.add_thumbnail(task.thumbnail_url)
                # بطاقة مطوية: الأطفال الجدد يبقون مخفيين
                if not self._playlist_expanded.get(pid, True):
                    list_item.setHidden(True)
            self._refresh_playlist_header(pid)

        self._sync_empty_state()
        self._update_status()

    def _on_task_removed(self, task_id: str) -> None:
        list_item = self.task_widgets.pop(task_id, None)
        if list_item is not None:
            # removeItemWidget يحذف الودجت المضمّن ثم نزيل الصف نفسه
            self.list_widget.removeItemWidget(list_item)
            row = self.list_widget.row(list_item)
            if row >= 0:
                self.list_widget.takeItem(row)
        self.item_widgets.pop(task_id, None)
        self._notified_completed.discard(task_id)

        # أخيراً: تحديث/إزالة بطاقة قائمة التشغيل إن كانت المهمة فرداً منها
        pid = self._task_playlist.pop(task_id, None)
        if pid:
            children = self.playlist_children.get(pid)
            if children and task_id in children:
                children.remove(task_id)
            if children:
                self._refresh_playlist_header(pid)
            else:
                self._remove_playlist_header(pid)

        self._sync_empty_state()
        self._update_status()

    def _on_task_updated(self, task_id: str) -> None:
        widget = self.item_widgets.get(task_id)
        if widget is not None:
            widget.refresh()

        # بطاقة قائمة التشغيل: تحديث العدّاد والتقدم الإجمالي
        pid = self._task_playlist.get(task_id)
        if pid:
            self._refresh_playlist_header(pid)

        # إشعار مرة واحدة عند اكتمال كل مهمة
        task = self.queue_manager.get_task(task_id)
        if (
            task is not None
            and task.state == TaskState.COMPLETED
            and task_id not in self._notified_completed
        ):
            self._notified_completed.add(task_id)
            self.notification.show_complete(
                task.title,
                task.output_path,
                enabled=self.settings.notify_on_complete,
                sound=self.settings.sound_on_complete,
            )
        self._update_status()

    def _on_queue_empty(self) -> None:
        self._update_status()

    def _on_all_completed(self) -> None:
        self.notification.show_queue_complete(
            enabled=self.settings.notify_on_complete
        )
        if self.settings.shutdown_when_done:
            self._schedule_shutdown()

    def _schedule_shutdown(self) -> None:
        """يطلب إطفاء الجهاز بعد دقيقة عند اكتمال التحميلات (إن فُعّل الخيار)."""

        tasks = self.queue_manager.get_all_tasks()
        # لا نُطفئ الجهاز إن لم يكتمل أي شيء فعلياً (مثلاً أُلغي كل شيء)
        if not any(t.state == TaskState.COMPLETED for t in tasks):
            return

        self.status_label.setText(self.translator.tr("status.shutdown_pending"))
        try:
            import subprocess
            import sys

            if sys.platform == "win32":
                subprocess.Popen(
                    ["shutdown", "/s", "/t", "60"],
                    creationflags=0x08000000,  # CREATE_NO_WINDOW
                )
            elif sys.platform == "darwin":
                subprocess.Popen(
                    [
                        "osascript",
                        "-e",
                        'tell application "System Events" to shut down',
                    ]
                )
            else:
                subprocess.Popen(["shutdown", "-h", "+1"])
        except OSError:
            self.status_label.setText(self.translator.tr("status.shutdown_failed"))

    def _update_status(self) -> None:
        tasks = self.queue_manager.get_all_tasks()
        active = sum(
            1
            for t in tasks
            if t.state.value in ("analyzing", "downloading", "processing")
        )
        queued = sum(1 for t in tasks if t.state.value == "queued")
        total_speed = sum(t.speed for t in tasks if t.state.value == "downloading")

        active_text = self.translator.tr("status.active", n=active)
        queued_text = self.translator.tr("status.queued", n=queued)
        speed_text = self.translator.tr("status.speed", speed=format_speed(total_speed))
        self.status_label.setText(f"{active_text} · {queued_text} · {speed_text}")

        tray = getattr(self, "_tray", None)
        if tray is not None:
            tray.update_tooltip(active, queued, format_speed(total_speed))

    def _open_file(self, task_id: str) -> None:
        task = self.queue_manager.get_task(task_id)
        if task and task.output_path:
            from PySide6.QtGui import QDesktopServices
            QDesktopServices.openUrl(QUrl.fromLocalFile(task.output_path))

    def _open_folder(self, task_id: str) -> None:
        task = self.queue_manager.get_task(task_id)
        if task and task.output_path:
            from PySide6.QtGui import QDesktopServices
            folder = str(Path(task.output_path).parent)
            QDesktopServices.openUrl(QUrl.fromLocalFile(folder))

    def _open_history(self) -> None:
        dlg = HistoryDialog(self.db, self.translator, self)
        dlg.exec()

    # ------------------------------------------------------------------
    # شريط النظام / الحافظة / الإعدادات الحيّة
    # ------------------------------------------------------------------
    def _show_from_tray(self) -> None:
        self.showNormal()
        self.raise_()
        self.activateWindow()

    def _on_tray_activated(self, reason) -> None:
        if reason in (
            QSystemTrayIcon.ActivationReason.Trigger,
            QSystemTrayIcon.ActivationReason.DoubleClick,
        ):
            self._show_from_tray()

    def _quit_app(self) -> None:
        self._force_quit = True
        self.close()

    def _on_clipboard_urls(self, urls: list[str]) -> None:
        """يكتشف رابطاً في الحافظة ويضعه في الحقل دون إضافة تلقائية."""

        if self._shut_down or not urls:
            return
        if self.url_edit.text().strip():
            return
        self.url_edit.setText(urls[0])
        self.url_edit.setFocus()
        self.url_edit.selectAll()

    def _on_setting_changed(self, key: str, value) -> None:
        if key == "theme":
            self.theme_manager.set_theme(str(value))
        elif key == "language":
            self.translator.load(str(value))
            direction = (
                Qt.LayoutDirection.RightToLeft
                if str(value) == "ar"
                else Qt.LayoutDirection.LeftToRight
            )
            self.app.setLayoutDirection(direction)
            self._retranslate()
        elif key == "watch_clipboard":
            self.clipboard.set_enabled(bool(value))
        self._update_status()

    def closeEvent(self, event: QCloseEvent) -> None:
        if (
            not self._force_quit
            and self.settings.minimize_to_tray
            and QSystemTrayIcon.isSystemTrayAvailable()
        ):
            self.hide()
            event.ignore()
            return
        self._shutdown_once()
        super().closeEvent(event)

    def shutdown(self) -> None:
        """إنهاء نظيف قابل للاستدعاء من نقطة الدخول (مثل Ctrl+C)."""
        self._shutdown_once()

    def _shutdown_once(self) -> None:
        if self._shut_down:
            return
        self._shut_down = True
        # فصل خيوط التحليل التي لم تنتهِ بعد عن النافذة حتى لا تُحذف معها
        for thread in list(self._analyze_threads):
            try:
                if not thread.wait(1200):
                    thread.setParent(None)
            except RuntimeError:
                pass
        try:
            self.queue_manager.stop()
        except Exception:
            pass
