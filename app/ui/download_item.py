"""عنصر تحميل واحد في القائمة: صورة، عنوان، شارة، تقدم، أزرار."""

from __future__ import annotations

from PySide6.QtCore import QEvent, QSize, Qt, Signal
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QPushButton,
    QStyle,
    QVBoxLayout,
    QWidget,
)

from app.core.thumbnail_cache import ThumbnailCache
from app.i18n.translator import Translator
from app.models.download_task import DownloadTask, TaskState
from app.ui.styles.tokens import SPACING, RADIUS, TYPOGRAPHY, STATE_COLORS, ICON_SIZE

# تعيين توكن الحالة → اسم النبرة الذي يفهمه QSS [tone="..."]
_TONE_FROM_TOKEN: dict[str, str] = {
    "success": "success",
    "error": "error",
    "warning": "warning",
    "text.muted": "muted",
    "accent.primary": "accent",
}
from app.ui.widgets.kind_badge import KindBadge
from app.ui.widgets.speed_progress_bar import SpeedProgressBar
from app.ui.widgets.thumbnail_label import ThumbnailLabel


class DownloadItem(QWidget):
    """واجهة عنصر تحميل واحد."""

    pause_clicked = Signal(str)   # task_id
    resume_clicked = Signal(str)  # task_id
    cancel_clicked = Signal(str)  # task_id
    retry_clicked = Signal(str)   # task_id
    remove_clicked = Signal(str)  # task_id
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
        self.setMinimumHeight(96)
        self.setObjectName("downloadItem")
        # ضروري ليرسم QSS الخلفية والحدود على QWidget مخصص
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self._build_ui()
        self.refresh()

    # ------------------------------------------------------------------
    # البناء
    # ------------------------------------------------------------------
    def _build_ui(self) -> None:
        main = QHBoxLayout(self)
        main.setContentsMargins(SPACING["md"], SPACING["sm"], SPACING["md"], SPACING["sm"])
        main.setSpacing(SPACING["md"])

        # الصورة المصغرة - مع نسبة عرض لارتفاع حسب نوع المحتوى
        self.thumb = ThumbnailLabel(self.cache, kind=self.task.kind, base_size=160)
        main.addWidget(self.thumb, 0, Qt.AlignmentFlag.AlignVCenter)

        # جسم البطاقة: رأس (شارة + عنوان + أزرار) ثم الإحصاءات ثم شريط التقدم
        body = QVBoxLayout()
        body.setSpacing(SPACING["xs"])

        header = QHBoxLayout()
        header.setSpacing(SPACING["sm"])

        self.kind_badge = KindBadge(self.task.kind)
        header.addWidget(self.kind_badge)

        self.title_label = QLabel()
        self.title_label.setObjectName("itemTitle")
        self.title_label.setWordWrap(False)
        header.addWidget(self.title_label, 1)

        actions = QHBoxLayout()
        actions.setSpacing(SPACING["xs"])

        self.pause_btn = self._icon_button(
            QStyle.StandardPixmap.SP_MediaPause,
            self.translator.tr("queue.pause"),
            self._on_pause_clicked,
        )
        actions.addWidget(self.pause_btn)

        self.retry_btn = self._icon_button(
            QStyle.StandardPixmap.SP_BrowserReload,
            self.translator.tr("queue.retry"),
            lambda: self.retry_clicked.emit(self.task.id),
        )
        actions.addWidget(self.retry_btn)

        self.cancel_btn = self._icon_button(
            QStyle.StandardPixmap.SP_DialogCancelButton,
            self.translator.tr("queue.cancel"),
            lambda: self.cancel_clicked.emit(self.task.id),
        )
        actions.addWidget(self.cancel_btn)

        self.open_file_btn = self._icon_button(
            QStyle.StandardPixmap.SP_FileIcon,
            self.translator.tr("queue.open_file"),
            lambda: self.open_file_clicked.emit(self.task.id),
        )
        actions.addWidget(self.open_file_btn)

        self.open_folder_btn = self._icon_button(
            QStyle.StandardPixmap.SP_DirOpenIcon,
            self.translator.tr("queue.open_folder"),
            lambda: self.open_folder_clicked.emit(self.task.id),
        )
        actions.addWidget(self.open_folder_btn)

        self.remove_btn = self._icon_button(
            QStyle.StandardPixmap.SP_TrashIcon,
            self.translator.tr("queue.remove"),
            lambda: self.remove_clicked.emit(self.task.id),
        )
        actions.addWidget(self.remove_btn)

        header.addLayout(actions)
        body.addLayout(header)

        self.meta_label = QLabel()
        self.meta_label.setObjectName("itemMeta")
        body.addWidget(self.meta_label)

        self.progress = SpeedProgressBar()
        body.addWidget(self.progress)

        main.addLayout(body, 1)
        self._apply_direction()

    def _apply_direction(self) -> None:
        """يحاذي النصوص مع اتجاه الواجهة (RTL/LTR)."""

        rtl = self.layoutDirection() == Qt.LayoutDirection.RightToLeft
        alignment = (
            (Qt.AlignmentFlag.AlignRight if rtl else Qt.AlignmentFlag.AlignLeft)
            | Qt.AlignmentFlag.AlignVCenter
        )
        self.title_label.setAlignment(alignment)
        self.meta_label.setAlignment(alignment)

    def changeEvent(self, event: QEvent) -> None:
        if event.type() == QEvent.Type.LayoutDirectionChange:
            self._apply_direction()
        super().changeEvent(event)

    def _icon_button(self, pixmap: QStyle.StandardPixmap, tooltip: str, slot) -> QPushButton:
        """زر أيقونة واضح مع تلميح واسم وصول - يستخدم توكنز التصميم."""

        btn = QPushButton()
        btn.setIcon(self.style().standardIcon(pixmap))
        btn.setIconSize(QSize(ICON_SIZE["md"], ICON_SIZE["md"]))
        btn.setFixedSize(26, 26)
        btn.setObjectName("iconButton")
        btn.setToolTip(tooltip)
        btn.setAccessibleName(tooltip)
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.clicked.connect(slot)
        return btn

    # ------------------------------------------------------------------
    # التحديث
    # ------------------------------------------------------------------
    def _on_pause_clicked(self) -> None:
        """زر واحد يتبدّل بين الإيقاف والاستئناف حسب الحالة."""

        if self.task.state == TaskState.PAUSED:
            self.resume_clicked.emit(self.task.id)
        else:
            self.pause_clicked.emit(self.task.id)

    def _show_actions(self, *buttons: QPushButton) -> None:
        for btn in (
            self.pause_btn,
            self.retry_btn,
            self.cancel_btn,
            self.open_file_btn,
            self.open_folder_btn,
            self.remove_btn,
        ):
            btn.setVisible(btn in buttons)

    def refresh(self) -> None:
        """يُحدث واجهة العنصر من حالة المهمة الحالية."""

        task = self.task

        # العنوان والصورة
        self._full_title = task.title
        self._apply_title_text()
        self.title_label.setToolTip(
            f"{task.title}\n{task.error}" if task.error else task.title
        )
        kind_key = f"kind.{task.kind.value}"
        kind_text = self.translator.tr(kind_key)
        if kind_text == kind_key:  # مفتاح غير مترجم → نعرض القيمة الخام
            kind_text = task.kind.value
        # نعرض المنصة فقط في meta_label (الشاشة فوق الصورة تعرض النوع)
        meta = task.platform
        if task.warning:
            meta = f"{meta}  ⚠ {task.warning}"
        self.meta_label.setText(meta)
        self.meta_label.setToolTip(task.warning or "")
        self.kind_badge.set_kind(task.kind, kind_text)
        # أثناء التحليل لا معنى لنوع المحتوى بعد → نُخفي الشارة
        self.kind_badge.setVisible(task.state != TaskState.ANALYZING)
        # قد يتغيّر النوع بعد التحليل (مثال: فيديو ← صوت) فنُحدّث نسبة الصورة
        self.thumb.set_kind(task.kind)
        if getattr(self, "_thumb_url", None) != task.thumbnail_url:
            self._thumb_url = task.thumbnail_url
            self.thumb.set_url(task.thumbnail_url)

        state = task.state
        self._set_state_color(state)

        if state == TaskState.DOWNLOADING:
            self.progress.set_info(
                task.progress,
                task.speed,
                task.downloaded_bytes,
                task.total_bytes or 0,
                task.eta or 0,
            )
            self.pause_btn.setIcon(
                self.style().standardIcon(QStyle.StandardPixmap.SP_MediaPause)
            )
            self.pause_btn.setToolTip(self.translator.tr("queue.pause"))
            self._show_actions(self.pause_btn, self.cancel_btn)
        elif state == TaskState.PROCESSING:
            self.progress.set_indeterminate(self.translator.tr("state.processing"))
            self._show_actions(self.cancel_btn)
        elif state == TaskState.ANALYZING:
            # بطاقة فورية: تحليل الرابط في الخلفية قبل بدء التحميل
            self.progress.set_indeterminate(self.translator.tr("state.analyzing"))
            self._show_actions(self.cancel_btn)
        elif state == TaskState.PAUSED:
            self.progress.set_info(
                task.progress, 0, task.downloaded_bytes, task.total_bytes or 0
            )
            self.pause_btn.setIcon(
                self.style().standardIcon(QStyle.StandardPixmap.SP_MediaPlay)
            )
            self.pause_btn.setToolTip(self.translator.tr("queue.resume"))
            self._show_actions(self.pause_btn, self.cancel_btn)
        elif state == TaskState.COMPLETED:
            self.progress.set_value(100.0)
            self._show_actions(
                self.open_file_btn, self.open_folder_btn, self.remove_btn
            )
        elif state == TaskState.FAILED:
            self.progress.set_value(task.progress)
            self.progress.set_message(self.translator.tr("state.failed"))
            self._show_actions(self.retry_btn, self.remove_btn)
        elif state == TaskState.CANCELED:
            self.progress.set_value(task.progress)
            self.progress.set_message(self.translator.tr("state.canceled"))
            self._show_actions(self.retry_btn, self.remove_btn)
        else:  # QUEUED / ANALYZING
            self.progress.set_indeterminate(self.translator.tr("state.queued"))
            self._show_actions(self.cancel_btn)

    def _apply_title_text(self) -> None:
        """يقطع العنوان الطويل بنقاط مع إبقاء النص الكامل في التلميح."""

        full = getattr(self, "_full_title", "") or ""
        width = self.title_label.width()
        if width <= 0:
            self.title_label.setText(full)
            return
        metrics = self.title_label.fontMetrics()
        self.title_label.setText(
            metrics.elidedText(
                full, Qt.TextElideMode.ElideRight, max(80, width - 4)
            )
        )

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self._apply_title_text()

    def _set_state_color(self, state: TaskState) -> None:
        """يضبط لون العنوان وشريط التقدم عبر خاصية ديناميكية (QSS)."""

        state_name = state.value
        if self.title_label.property("state") != state_name:
            self.title_label.setProperty("state", state_name)
            self._repolish(self.title_label)

        # التوكن → اسم النبرة الذي يفهمه QSS ([tone="..."]) — لا hex
        token = STATE_COLORS.get(state.value, "accent")
        tone = _TONE_FROM_TOKEN.get(token, "accent")
        bar = self.progress.bar
        if bar.property("tone") != tone:
            bar.setProperty("tone", tone)
            self._repolish(bar)

    @staticmethod
    def _repolish(widget: QWidget) -> None:
        style = widget.style()
        style.unpolish(widget)
        style.polish(widget)
        widget.update()
