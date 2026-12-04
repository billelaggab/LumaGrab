"""النافذة الرئيسية للتطبيق: شريط الأدوات، قائمة التحميلات، السحب والإفلات."""

from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QDragEnterEvent, QDropEvent, QIcon
from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from app.core.history import HistoryDB
from app.core.queue_manager import QueueManager
from app.core.settings_manager import SettingsManager
from app.core.thumbnail_cache import ThumbnailCache
from app.core.ytdlp_engine import YtDlpEngine
from app.i18n.translator import Translator
from app.models.download_task import DownloadTask, TaskState
from app.models.app_settings import AppSettings
from app.ui.add_dialog import AddDialog
from app.ui.download_item import DownloadItem
from app.ui.history_dialog import HistoryDialog
from app.ui.notification import NotificationManager
from app.ui.settings_dialog import SettingsDialog
from app.ui.theme_manager import ThemeManager
from app.ui.tray_icon import TrayIcon
from app.utils.paths import resource_path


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

        self.notification = NotificationManager(self._tray_icon(), translator)

        self.setWindowTitle("LumaGrab")
        self.resize(900, 600)
        self.setAcceptDrops(True)

        self._build_ui()
        self.queue_manager.start()

    # ------------------------------------------------------------------
    # واجهة المستخدم
    # ------------------------------------------------------------------
    def _build_ui(self) -> None:
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        # شريط الأدوات العلوي
        toolbar = QHBoxLayout()

        self.add_btn = QPushButton("+ إضافة")
        self.add_btn.clicked.connect(self._open_add_dialog)
        toolbar.addWidget(self.add_btn)

        self.pause_all_btn = QPushButton("⏸ الكل")
        self.pause_all_btn.clicked.connect(self._pause_all)
        toolbar.addWidget(self.pause_all_btn)

        self.resume_all_btn = QPushButton("▶ الكل")
        self.resume_all_btn.clicked.connect(self._resume_all)
        toolbar.addWidget(self.resume_all_btn)

        self.clear_btn = QPushButton("🗑 مسح المكتمل")
        self.clear_btn.clicked.connect(self._clear_completed)
        toolbar.addWidget(self.clear_btn)

        toolbar.addStretch()

        self.settings_btn = QPushButton("⚙")
        self.settings_btn.setFixedSize(32, 32)
        self.settings_btn.clicked.connect(self._open_settings)
        toolbar.addWidget(self.settings_btn)

        layout.addLayout(toolbar)

        # حقل إضافة سريع
        self.url_edit = QLineEdit()
        self.url_edit.setPlaceholderText("الصق الرابط هنا أو اسحبه…")
        self.url_edit.returnPressed.connect(self._quick_add)
        layout.addWidget(self.url_edit)

        # قائمة التحميلات (QListWidget لدعم QWidget كعناصر)
        self.list_widget = QListWidget()
        self.list_widget.setSpacing(6)
        self.list_widget.setAlternatingRowColors(True)
        layout.addWidget(self.list_widget, stretch=1)

        # شريط الحالة
        self.status_label = self._status_label("0 نشط · 0 في الانتظار · ↓ -- KB/s")
        layout.addWidget(self.status_label)

    def _status_label(self, text: str):
        from PySide6.QtWidgets import QLabel
        lbl = QLabel(text)
        lbl.setStyleSheet("color: #6B6B6B; font-size: 11px; padding: 4px;")
        return lbl

    def _tray_icon(self) -> TrayIcon:
        if not hasattr(self, "_tray"):
            icon_path = resource_path("icons/app.svg")
            icon = QIcon(str(icon_path)) if icon_path.exists() else QIcon()
            self._tray = TrayIcon(icon, self.translator, self)
        return self._tray

    # ------------------------------------------------------------------
    # الإجراءات
    # ------------------------------------------------------------------
    def _open_add_dialog(self) -> None:
        dlg = AddDialog(self.translator, self)
        if dlg.exec():
            result = dlg.result()
            self.queue_manager.add_tasks(result.tasks)

    def _quick_add(self) -> None:
        url = self.url_edit.text().strip()
        if not url:
            return
        self.url_edit.clear()
        from app.core.url_analyzer import analyze_url
        analysis = analyze_url(url)
        task = DownloadTask(
            id="",
            url=analysis.url,
            title=analysis.title or "غير معروف",
            platform=analysis.platform,
            kind=analysis.kind,
            thumbnail_url=analysis.thumbnail_url,
            quality=self.settings.default_quality,
            container=self.settings.default_container,
            state=TaskState.QUEUED,
        )
        self.queue_manager.add_task(task)

    def _open_settings(self) -> None:
        dlg = SettingsDialog(self.settings_manager, self.translator, self)
        dlg.exec()

    def _clear_completed(self) -> None:
        self.queue_manager.db.clear_completed()
        self._update_status()

    def _pause_all(self) -> None:
        for task in self.queue_manager.get_all_tasks():
            if task.state in (TaskState.DOWNLOADING, TaskState.ANALYZING, TaskState.PROCESSING):
                self.queue_manager.pause_task(task.id)

    def _resume_all(self) -> None:
        for task in self.queue_manager.get_all_tasks():
            if task.state == TaskState.PAUSED:
                self.queue_manager.resume_task(task.id)

    # ------------------------------------------------------------------
    # أحداث السحب والإفلات
    # ------------------------------------------------------------------
    def dragEnterEvent(self, event: QDragEnterEvent) -> None:
        if event.mimeData().hasUrls() or event.mimeData().hasText():
            event.acceptProposedAction()

    def dropEvent(self, event: QDropEvent) -> None:
        mime = event.mimeData()
        urls = []
        if mime.hasUrls():
            for u in mime.urls():
                urls.append(u.toString())
        if mime.hasText():
            urls.extend(mime.text().splitlines())
        from app.core.url_analyzer import analyze_url
        for url in urls:
            url = url.strip()
            if not url:
                continue
            analysis = analyze_url(url)
            task = DownloadTask(
                id="",
                url=analysis.url,
                title=analysis.title or "غير معروف",
                platform=analysis.platform,
                kind=analysis.kind,
                thumbnail_url=analysis.thumbnail_url,
                quality=self.settings.default_quality,
                container=self.settings.default_container,
                state=TaskState.QUEUED,
            )
            self.queue_manager.add_task(task)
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
        item_widget.open_file_clicked.connect(self._open_file)
        item_widget.open_folder_clicked.connect(self._open_folder)

        list_item = QListWidgetItem(self.list_widget)
        list_item.setSizeHint(item_widget.sizeHint())
        self.list_widget.addItem(list_item)
        self.list_widget.setItemWidget(list_item, item_widget)

        self.task_widgets[task_id] = list_item
        self._update_status()

    def _on_task_removed(self, task_id: str) -> None:
        list_item = self.task_widgets.pop(task_id, None)
        if list_item is not None:
            row = self.list_widget.row(list_item)
            if row >= 0:
                self.list_widget.takeItem(row)
        self._update_status()

    def _on_task_updated(self, task_id: str) -> None:
        self._update_status()

    def _on_queue_empty(self) -> None:
        self._update_status()

    def _on_all_completed(self) -> None:
        self.notification.show_queue_complete(
            enabled=self.settings.notify_on_complete
        )

    def _update_status(self) -> None:
        tasks = self.queue_manager.get_all_tasks()
        active = sum(1 for t in tasks if t.state.value in ("downloading", "processing"))
        queued = sum(1 for t in tasks if t.state.value == "queued")
        total_speed = sum(t.speed for t in tasks)
        from app.utils.helpers import format_speed
        self.status_label.setText(
            f"{active} نشط · {queued} في الانتظار · ↓ {format_speed(total_speed)}"
        )

    def _open_file(self, task_id: str) -> None:
        task = self.queue_manager.get_task(task_id)
        if task and task.output_path:
            from PySide6.QtCore import QUrl
            from PySide6.QtGui import QDesktopServices
            QDesktopServices.openUrl(QUrl.fromLocalFile(task.output_path))

    def _open_folder(self, task_id: str) -> None:
        task = self.queue_manager.get_task(task_id)
        if task and task.output_path:
            from PySide6.QtCore import QUrl
            from PySide6.QtGui import QDesktopServices
            from pathlib import Path as _Path
            folder = str(_Path(task.output_path).parent)
            QDesktopServices.openUrl(QUrl.fromLocalFile(folder))

    def _open_history(self) -> None:
        dlg = HistoryDialog(self.db, self.translator, self)
        dlg.exec()