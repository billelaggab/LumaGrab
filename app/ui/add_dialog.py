"""نافذة إضافة تحميل جديد: لصق روابط، معاينة، اختيار الإعدادات."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from PySide6.QtCore import QThread, Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from app.config import normalize_quality
from app.core.engine import AnalysisResult
from app.core.playlist import expand_playlist_tasks
from app.core.ytdlp_engine import YtDlpEngine
from app.i18n.translator import Translator
from app.models.download_task import DownloadTask, TaskState, VideoKind
from app.ui.ffmpeg_install import FfmpegInstaller
from app.ui.icons import set_button_icon
from app.ui.quality_warning import quality_warning
from app.ui.styles.tokens import SPACING, RADIUS, TYPOGRAPHY
from app.ui.widgets.icon_line_edit import IconLineEdit
from app.utils.ffmpeg import ffmpeg_available
from app.utils.helpers import format_seconds
from app.utils.timeutil import utcnow

# خرائط نصوص قائمة الجودة إلى القيم الداخلية
QUALITY_LABELS = {
    "Best": "best",
    "4K": "2160p",
    "1440p": "1440p",
    "1080p": "1080p",
    "720p": "720p",
    "480p": "480p",
    "360p": "360p",
    "Audio Only": "audio",
}
QUALITY_TO_LABEL = {value: label for label, value in QUALITY_LABELS.items()}


@dataclass
class AddResult:
    """نتيجة نافذة الإضافة."""

    tasks: list[DownloadTask]
    accepted: bool


class AnalyzeThread(QThread):
    """خيط تحليل الروابط دون تجميد الواجهة."""

    finished_signal = Signal(list)  # قائمة النتائج (AnalysisResult)

    def __init__(self, urls: list[str], parent=None) -> None:
        super().__init__(parent)
        self.urls = urls
        self.engine = YtDlpEngine()

    def run(self) -> None:
        results: list[AnalysisResult] = []
        for url in self.urls:
            try:
                from app.core.engine import AnalyzeOptions

                result = self.engine.analyze(AnalyzeOptions(url=url))
                results.append(result)
            except Exception as exc:
                # في حال الفشل، ننشئ نتيجة أساسية تحمل سبب الخطأ
                results.append(
                    AnalysisResult(
                        url=url,
                        title="",
                        platform="غير معروفة",
                        kind=VideoKind.VIDEO,
                        error=str(exc),
                    )
                )
        self.finished_signal.emit(results)


class AddDialog(QDialog):
    """نافذة إضافة روابط للتحميل."""

    def __init__(
        self,
        translator: Translator,
        default_save_dir: str = "",
        default_quality: str = "1080p",
        default_fps: Optional[int] = None,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.translator = translator
        self._default_save_dir = default_save_dir
        self._default_quality = default_quality
        self._default_fps = default_fps
        self.setWindowTitle(self.translator.tr("add.title"))
        self.setMinimumWidth(600)
        self._analyses: list[AnalysisResult] = []
        self._ffmpeg_installer: FfmpegInstaller | None = None

        self._build_ui()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(SPACING["md"], SPACING["md"], SPACING["md"], SPACING["md"])
        layout.setSpacing(SPACING["md"])

        # حقل الروابط
        layout.addWidget(self._label(self.translator.tr("add.url_placeholder"), bold=True))
        self.url_edit = QTextEdit()
        self.url_edit.setPlaceholderText("https://example.com/video\nhttps://example.com/playlist")
        self.url_edit.setFixedHeight(100)
        layout.addWidget(self.url_edit)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(SPACING["sm"])
        self.analyze_btn = QPushButton(self.translator.tr("add.analyze"))
        self.analyze_btn.setObjectName("accent")
        self.analyze_btn.clicked.connect(self._analyze)
        set_button_icon(self.analyze_btn, "fa6s.magnifying-glass", "on_accent")
        btn_row.addWidget(self.analyze_btn)
        btn_row.addStretch()
        layout.addLayout(btn_row)

        # نتائج المعاينة (تُملأ بعد التحليل)
        self.preview_group = QGroupBox(self.translator.tr("add.title"))
        self.preview_group.setVisible(False)
        preview_layout = QVBoxLayout(self.preview_group)
        preview_layout.setSpacing(SPACING["sm"])

        self.preview_list = QVBoxLayout()
        self.preview_list.setSpacing(SPACING["xs"])
        preview_layout.addLayout(self.preview_list)
        layout.addWidget(self.preview_group)

        # خيارات عامة
        opts = QGroupBox(self.translator.tr("settings.download"))
        opts_layout = QFormLayout(opts)
        opts_layout.setVerticalSpacing(SPACING["md"])
        opts_layout.setHorizontalSpacing(SPACING["lg"])

        self.quality_combo = self._combo(
            list(QUALITY_LABELS),
            QUALITY_TO_LABEL.get(normalize_quality(self._default_quality), "1080p"),
        )
        opts_layout.addRow(self.translator.tr("add.quality"), self.quality_combo)

        self.fps_combo = self._fps_combo(self._default_fps)
        opts_layout.addRow(self.translator.tr("add.fps"), self.fps_combo)

        self.container_combo = self._combo(["MP4", "MKV"], "MP4")
        opts_layout.addRow(self.translator.tr("add.container"), self.container_combo)

        self.audio_combo = self._combo(["MP3", "M4A", "WAV", "FLAC"], "MP3")
        opts_layout.addRow(self.translator.tr("add.audio_format"), self.audio_combo)

        self.subtitles_check = QCheckBox(self.translator.tr("add.subtitles"))
        opts_layout.addRow(self.translator.tr("add.subtitles"), self.subtitles_check)

        # تنبيه ffmpeg + زر تثبيت (يظهر فقط عند غيابه)
        self.ffmpeg_row = QWidget()
        ffmpeg_layout = QHBoxLayout(self.ffmpeg_row)
        ffmpeg_layout.setContentsMargins(0, 0, 0, 0)
        self.ffmpeg_warning = QLabel(self.translator.tr("warn.ffmpeg_missing"))
        self.ffmpeg_warning.setWordWrap(True)
        self.ffmpeg_warning.setStyleSheet("color: #D64545;")
        ffmpeg_layout.addWidget(self.ffmpeg_warning, 1)
        self.install_ffmpeg_btn = QPushButton(self.translator.tr("ffmpeg.install"))
        self.install_ffmpeg_btn.clicked.connect(self._install_ffmpeg)
        set_button_icon(self.install_ffmpeg_btn, "fa6s.download", "text")
        ffmpeg_layout.addWidget(self.install_ffmpeg_btn)
        opts_layout.addRow("", self.ffmpeg_row)
        self.ffmpeg_row.setVisible(not ffmpeg_available())

        layout.addWidget(opts)

        # مجلد الحفظ
        save_row = QHBoxLayout()
        save_row.setSpacing(SPACING["sm"])
        save_row.addWidget(self._label(self.translator.tr("add.save_dir")))
        self.save_dir_edit = IconLineEdit(
            "fa6s.folder", "muted", self._default_save_dir
        )
        self.save_dir_edit.setPlaceholderText("مجلد الحفظ...")
        save_row.addWidget(self.save_dir_edit)
        self.browse_btn = QPushButton(self.translator.tr("common.browse"))
        self.browse_btn.clicked.connect(self._browse_folder)
        set_button_icon(self.browse_btn, "fa6s.folder-open", "text")
        save_row.addWidget(self.browse_btn)
        layout.addLayout(save_row)

        # أزرار الحوار
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        ok_btn = buttons.button(QDialogButtonBox.StandardButton.Ok)
        ok_btn.setText(self.translator.tr("add.add"))
        ok_btn.setObjectName("accent")
        set_button_icon(ok_btn, "fa6s.check", "on_accent")
        cancel_btn = buttons.button(QDialogButtonBox.StandardButton.Cancel)
        cancel_btn.setText(self.translator.tr("common.cancel"))
        set_button_icon(cancel_btn, "fa6s.xmark", "text")
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

    def _label(self, text: str, bold: bool = False) -> QLabel:
        lbl = QLabel(text)
        if bold:
            f = lbl.font()
            f.setBold(True)
            lbl.setFont(f)
        lbl.setStyleSheet(f"font-size: {TYPOGRAPHY['size']['base']}px;")
        return lbl

    def _combo(self, items: list[str], current: str):
        from PySide6.QtWidgets import QComboBox
        cb = QComboBox()
        cb.addItems(items)
        if current in items:
            cb.setCurrentText(current)
        cb.setStyleSheet(f"font-size: {TYPOGRAPHY['size']['base']}px; padding: {SPACING['xs']}px {SPACING['sm']}px;")
        return cb

    def _fps_combo(self, current: Optional[int]):
        """قائمة معدل الإطارات؛ القيمة المخزنة عدد صحيح أو None للأصلي."""

        from PySide6.QtWidgets import QComboBox
        cb = QComboBox()
        cb.addItem(self.translator.tr("fps.original"), None)
        for fps in (24, 25, 30, 48, 50, 60, 120):
            cb.addItem(self.translator.tr(f"fps.{fps}"), fps)
        for index in range(cb.count()):
            if cb.itemData(index) == current:
                cb.setCurrentIndex(index)
                break
        return cb

    def _analyze(self) -> None:
        text = self.url_edit.toPlainText().strip()
        if not text:
            return
        urls = [u.strip() for u in text.splitlines() if u.strip()]

        self.analyze_btn.setEnabled(False)
        self.analyze_btn.setText(self.translator.tr("state.analyzing"))

        # نُبقي الخيط حياً حتى لو أُغلقت النافذة أثناء التحليل، ونحرّره بعد انتهائه
        from PySide6.QtWidgets import QApplication

        thread = AnalyzeThread(urls, QApplication.instance())
        thread.finished_signal.connect(self._on_analyzed)
        thread.finished.connect(thread.deleteLater)
        self._thread = thread
        thread.start()

    def _browse_folder(self) -> None:
        from PySide6.QtWidgets import QFileDialog
        folder = QFileDialog.getExistingDirectory(
            self,
            self.translator.tr("add.save_dir"),
            self.save_dir_edit.text() or "",
        )
        if folder:
            self.save_dir_edit.setText(folder)

    def _install_ffmpeg(self) -> None:
        """يبدأ تنزيل ffmpeg في الخلفية."""

        if self._ffmpeg_installer is not None:
            return
        self.install_ffmpeg_btn.setEnabled(False)
        self.install_ffmpeg_btn.setText(self.translator.tr("ffmpeg.installing"))

        installer = FfmpegInstaller()
        installer.finished.connect(self._on_ffmpeg_installed)
        self._ffmpeg_installer = installer
        installer.start()

    def _on_ffmpeg_installed(self, success: bool) -> None:
        self._ffmpeg_installer = None
        if success:
            self.ffmpeg_row.setVisible(False)
            return
        self.install_ffmpeg_btn.setEnabled(True)
        self.install_ffmpeg_btn.setText(self.translator.tr("ffmpeg.retry"))
        self.ffmpeg_warning.setText(self.translator.tr("ffmpeg.failed"))

    def _on_analyzed(self, analyses: list[AnalysisResult]) -> None:
        self._analyses = analyses
        self.analyze_btn.setEnabled(True)
        self.analyze_btn.setText(self.translator.tr("add.analyze"))

        # مسح المعاينة السابقة
        while self.preview_list.count():
            child = self.preview_list.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

        self.preview_group.setVisible(True)

        for analysis in analyses:
            row = self._preview_row(analysis)
            self.preview_list.addLayout(row)

    def _preview_row(self, analysis: AnalysisResult) -> QHBoxLayout:
        row = QHBoxLayout()

        # النوع
        kind_lbl = QLabel()
        kind_lbl.setFixedWidth(100)
        kind_key = f"kind.{analysis.kind.value}"
        kind_text = self.translator.tr(kind_key)
        if kind_text == kind_key:
            kind_text = analysis.kind.value
        kind_lbl.setText(kind_text)
        row.addWidget(kind_lbl)

        # العنوان
        if analysis.error and not analysis.title:
            title_lbl = QLabel(f"⚠ {analysis.error}")
            title_lbl.setWordWrap(True)
            title_lbl.setStyleSheet("color: #D64545;")
        else:
            title_lbl = QLabel(analysis.title or self.translator.tr("state.analyzing"))
        row.addWidget(title_lbl, stretch=1)

        # المنصة
        plat_lbl = QLabel(analysis.platform)
        plat_lbl.setFixedWidth(120)
        row.addWidget(plat_lbl)

        # المدة إن كانت معروفة
        if analysis.duration:
            dur_lbl = QLabel(format_seconds(analysis.duration))
            dur_lbl.setFixedWidth(70)
            row.addWidget(dur_lbl)

        return row

    def result(self) -> AddResult:
        """يبني قائمة المهام من التحليل والخيارات المختارة."""

        tasks: list[DownloadTask] = []
        import uuid

        for analysis in self._analyses:
            # تجاهل الروابط التي فشل تحليلها كلياً
            if analysis.error and not analysis.title:
                continue
            quality = normalize_quality(self.quality_combo.currentText())
            kind = VideoKind.AUDIO if quality == "audio" else analysis.kind
            fps = self.fps_combo.currentData()
            container = self.container_combo.currentText().lower()
            save_dir = self.save_dir_edit.text().strip()
            subtitles = ["en"] if self.subtitles_check.isChecked() else []
            audio_format = (
                self.audio_combo.currentText().lower()
                if kind == VideoKind.AUDIO
                else None
            )

            # قائمة تشغيل: مهمة واحدة لكل فيديو (يُجمَّعها رأس قابل للطي)
            if analysis.is_playlist and analysis.entries:
                tasks.extend(
                    expand_playlist_tasks(
                        analysis,
                        quality=quality,
                        fps=fps,
                        container=container,
                        save_dir=save_dir,
                        subtitles=subtitles,
                        audio_format=audio_format,
                    )
                )
                continue

            warning = quality_warning(analysis, quality, fps, self.translator, kind)
            task = DownloadTask(
                id=str(uuid.uuid4()),
                url=analysis.url,
                title=analysis.title or analysis.url or "غير معروف",
                platform=analysis.platform,
                kind=kind,
                thumbnail_url=analysis.thumbnail_url,
                quality=quality,
                fps=fps,
                warning=warning,
                container=container,
                audio_format=audio_format,
                subtitles=subtitles,
                save_dir=save_dir,
                state=TaskState.QUEUED,
                created_at=utcnow(),
                updated_at=utcnow(),
            )
            tasks.append(task)

        return AddResult(tasks=tasks, accepted=True)