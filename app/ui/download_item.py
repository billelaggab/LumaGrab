"""عنصر تحميل واحد في القائمة: صورة، عنوان، شارة، تقدم، أزرار."""

from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QHBoxLayout,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from app.core.thumbnail_cache import ThumbnailCache
from app.i18n.translator import Translator
from app.models.download_task import DownloadTask, TaskState
from app.ui.widgets.kind_badge import KindBadge
from app.ui.widgets.speed_progress_bar import SpeedProgressBar
from app.ui.widgets.thumbnail_label import ThumbnailLabel


class DownloadItem(QWidget):
    """واجهة عنصر تحميل واحد."""

    pause_clicked = Signal(str)   # task_id
    resume_clicked = Signal(str)  # task_id
    cancel_clicked = Signal(str)  # task_id
    retry_clicked = Signal(str)   # task_id
    open_file_clicked = Signal(str)  # task_id
    open_folder_clicked = Signal(str)  # task_id

    def __init__(
        self,
        task: DownloadTask,
        cache: ThumbnailCache,
        translator: Translator,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.task = task
        self.translator = translator
        self.cache = cache
        self.setFixedHeight(96)
        self.setObjectName("downloadItem")

        self._build_ui()
        self.refresh()

    def _build_ui(self) -> None:
        main = QHBoxLayout(self)
        main.setContentsMargins(12, 8, 12, 8)
        main.setSpacing(12)

        # الصورة
        self.thumb = ThumbnailLabel(self.cache, size=72)
        main.addWidget(self.thumb)

        # المعلومات اليسرى (عنوان + شارة)
        info = QVBoxLayout()
        info.setSpacing(4)

        top = QHBoxLayout()
        self.kind_badge = KindBadge(self.task.kind)
        top.addWidget(self.kind_badge)
        top.addStretch()
        self.pause_btn = QPushButton("⏸")
        self.pause_btn.setFixedSize(32, 32)
        self.pause_btn.clicked.connect(self._on_pause_clicked)
        top.addWidget(self.pause_btn)
        self.cancel_btn = QPushButton("✕")
        self.cancel_btn.setFixedSize(32, 32)
        self.cancel_btn.setToolTip(self.translator.tr("queue.cancel"))
        self.cancel_btn.clicked.connect(lambda: self.cancel_clicked.emit(self.task.id))
        top.addWidget(self.cancel_btn)
        info.addLayout(top)

        self.title_label = self._label(self.task.title, bold=True)
        self.title_label.setWordWrap(True)
        self.title_label.setMaximumHeight(32)
        info.addWidget(self.title_label)

        self.platform_label = self._label(self.task.platform, muted=True)
        info.addWidget(self.platform_label)

        main.addLayout(info, stretch=1)

        # التقدم والسرعة
        self.progress = SpeedProgressBar()
        main.addWidget(self.progress, stretch=1)

        # الأزرار اليمنى
        actions = QVBoxLayout()
        actions.setSpacing(6)

        self.retry_btn = QPushButton("⟳")
        self.retry_btn.setFixedSize(32, 32)
        self.retry_btn.setToolTip(self.translator.tr("queue.retry"))
        self.retry_btn.clicked.connect(lambda: self.retry_clicked.emit(self.task.id))
        self.retry_btn.hide()
        actions.addWidget(self.retry_btn)

        self.open_file_btn = QPushButton("📄")
        self.open_file_btn.setFixedSize(32, 32)
        self.open_file_btn.setToolTip(self.translator.tr("queue.open_file"))
        self.open_file_btn.clicked.connect(lambda: self.open_file_clicked.emit(self.task.id))
        self.open_file_btn.hide()
        actions.addWidget(self.open_file_btn)

        self.open_folder_btn = QPushButton("📁")
        self.open_folder_btn.setFixedSize(32, 32)
        self.open_folder_btn.setToolTip(self.translator.tr("queue.open_folder"))
        self.open_folder_btn.clicked.connect(lambda: self.open_folder_clicked.emit(self.task.id))
        self.open_folder_btn.hide()
        actions.addWidget(self.open_folder_btn)

        actions.addStretch()
        main.addLayout(actions)

    def _label(self, text: str, bold: bool = False, muted: bool = False):
        from PySide6.QtWidgets import QLabel
        lbl = QLabel(text)
        if bold:
            f = lbl.font()
            f.setBold(True)
            lbl.setFont(f)
        if muted:
            lbl.setStyleSheet("color: #6B6B6B; font-size: 11px;")
        return lbl

    def _on_pause_clicked(self) -> None:
        """زر واحد يتبدّل بين الإيقاف والاستئناف حسب الحالة."""

        if self.task.state == TaskState.PAUSED:
            self.resume_clicked.emit(self.task.id)
        else:
            self.pause_clicked.emit(self.task.id)

    def refresh(self) -> None:
        """يُحدث واجهة العنصر من حالة المهمة الحالية."""

        task = self.task

        # العنوان والصورة
        self.title_label.setText(task.title)
        self.title_label.setToolTip(
            f"{task.title}\n{task.error}" if task.error else task.title
        )
        kind_key = f"kind.{task.kind.value}"
        kind_text = self.translator.tr(kind_key)
        if kind_text == kind_key:  # مفتاح غير مترجم → نعرض القيمة الخام
            kind_text = task.kind.value
        self.platform_label.setText(f"{task.platform} · {kind_text}")
        self.kind_badge.set_kind(task.kind)
        if getattr(self, "_thumb_url", None) != task.thumbnail_url:
            self._thumb_url = task.thumbnail_url
            self.thumb.set_url(task.thumbnail_url)

        # الحالة والتقدم
        state = task.state
        if state == TaskState.DOWNLOADING:
            self.progress.set_info(task.progress, task.speed, task.downloaded_bytes, task.total_bytes or 0)
            self.pause_btn.setText("⏸")
            self.pause_btn.setToolTip(self.translator.tr("queue.pause"))
            self.pause_btn.show()
            self.cancel_btn.show()
            self.retry_btn.hide()
            self.open_file_btn.hide()
            self.open_folder_btn.hide()
        elif state == TaskState.PROCESSING:
            self.progress.set_indeterminate(self.translator.tr("state.processing"))
            self.pause_btn.hide()
            self.cancel_btn.show()
            self.retry_btn.hide()
            self.open_file_btn.hide()
            self.open_folder_btn.hide()
        elif state == TaskState.PAUSED:
            self.progress.set_value(task.progress)
            self.pause_btn.setText("▶")
            self.pause_btn.setToolTip(self.translator.tr("queue.resume"))
            self.pause_btn.show()
            self.cancel_btn.show()
            self.retry_btn.hide()
            self.open_file_btn.hide()
            self.open_folder_btn.hide()
        elif state == TaskState.COMPLETED:
            self.progress.set_value(100.0)
            self.pause_btn.hide()
            self.cancel_btn.hide()
            self.retry_btn.hide()
            self.open_file_btn.show()
            self.open_folder_btn.show()
        elif state == TaskState.FAILED:
            self.progress.set_value(task.progress)
            self.pause_btn.hide()
            self.cancel_btn.hide()
            self.retry_btn.show()
            self.open_file_btn.hide()
            self.open_folder_btn.hide()
        elif state == TaskState.CANCELED:
            self.progress.set_value(task.progress)
            self.pause_btn.hide()
            self.cancel_btn.hide()
            self.retry_btn.show()
            self.open_file_btn.hide()
            self.open_folder_btn.hide()
        else:  # QUEUED
            self.progress.set_indeterminate(self.translator.tr("state.queued"))
            self.pause_btn.hide()
            self.cancel_btn.show()
            self.retry_btn.hide()
            self.open_file_btn.hide()
            self.open_folder_btn.hide()

        # لون الحالة
        self._set_state_color(state)

    def _set_state_color(self, state: TaskState) -> None:
        colors = {
            TaskState.DOWNLOADING: "#F5B700",
            TaskState.PROCESSING: "#F5B700",
            TaskState.PAUSED: "#E08A00",
            TaskState.COMPLETED: "#2E9E5B",
            TaskState.FAILED: "#D64545",
            TaskState.CANCELED: "#9A9A9A",
            TaskState.QUEUED: "#9A9A9A",
        }
        color = colors.get(state, "#1B1B1B")
        self.title_label.setStyleSheet(f"color: {color}; font-weight: bold;")