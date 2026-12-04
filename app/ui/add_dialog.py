"""نافذة إضافة تحميل جديد: لصق روابط، معاينة، اختيار الإعدادات."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
)

from app.core.engine import AnalysisResult, EngineHooks
from app.core.ytdlp_engine import YtDlpEngine
from app.i18n.translator import Translator
from app.models.download_task import DownloadTask, TaskState, VideoKind
from app.utils.helpers import format_seconds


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
            except Exception:
                # في حال الفشل، ننشئ نتيجة أساسية
                results.append(
                    AnalysisResult(
                        url=url,
                        title="",
                        platform="غير معروفة",
                        kind=VideoKind.VIDEO,
                    )
                )
        self.finished_signal.emit(results)


class AddDialog(QDialog):
    """نافذة إضافة روابط للتحميل."""

    def __init__(self, translator: Translator, parent=None) -> None:
        super().__init__(parent)
        self.translator = translator
        self.setWindowTitle(self.translator.tr("add.title"))
        self.setMinimumWidth(600)
        self._analyses: list[AnalysisResult] = []

        self._build_ui()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)

        # حقل الروابط
        layout.addWidget(self._label(self.translator.tr("add.url_placeholder"), bold=True))
        self.url_edit = QTextEdit()
        self.url_edit.setPlaceholderText("https://example.com/video\nhttps://example.com/playlist")
        self.url_edit.setFixedHeight(100)
        layout.addWidget(self.url_edit)

        btn_row = QHBoxLayout()
        self.analyze_btn = QPushButton(self.translator.tr("add.analyze"))
        self.analyze_btn.clicked.connect(self._analyze)
        btn_row.addWidget(self.analyze_btn)
        btn_row.addStretch()
        layout.addLayout(btn_row)

        # نتائج المعاينة (تُملأ بعد التحليل)
        self.preview_group = QGroupBox(self.translator.tr("add.title"))
        self.preview_group.setVisible(False)
        preview_layout = QVBoxLayout(self.preview_group)

        self.preview_list = QVBoxLayout()
        preview_layout.addLayout(self.preview_list)
        layout.addWidget(self.preview_group)

        # خيارات عامة
        opts = QGroupBox(self.translator.tr("settings.download"))
        opts_layout = QFormLayout(opts)

        self.quality_combo = self._combo(
            ["Best", "4K", "1440p", "1080p", "720p", "480p", "360p", "Audio Only"],
            "1080p",
        )
        opts_layout.addRow(self.translator.tr("add.quality"), self.quality_combo)

        self.container_combo = self._combo(["MP4", "MKV"], "MP4")
        opts_layout.addRow(self.translator.tr("add.container"), self.container_combo)

        self.audio_combo = self._combo(["MP3", "M4A", "WAV", "FLAC"], "MP3")
        opts_layout.addRow(self.translator.tr("add.audio_format"), self.audio_combo)

        self.subtitles_check = QCheckBox(self.translator.tr("add.subtitles"))
        opts_layout.addRow(self.translator.tr("add.subtitles"), self.subtitles_check)

        layout.addWidget(opts)

        # مجلد الحفظ
        save_row = QHBoxLayout()
        save_row.addWidget(self._label(self.translator.tr("add.save_dir")))
        self.save_dir_edit = QLineEdit()
        self.save_dir_edit.setPlaceholderText("مجلد الحفظ...")
        save_row.addWidget(self.save_dir_edit)
        self.browse_btn = QPushButton(self.translator.tr("common.browse"))
        self.browse_btn.clicked.connect(self._browse_folder)
        save_row.addWidget(self.browse_btn)
        layout.addLayout(save_row)

        # أزرار الحوار
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.button(QDialogButtonBox.StandardButton.Ok).setText(self.translator.tr("add.add"))
        buttons.button(QDialogButtonBox.StandardButton.Cancel).setText(self.translator.tr("common.cancel"))
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

    def _label(self, text: str, bold: bool = False) -> QLabel:
        lbl = QLabel(text)
        if bold:
            f = lbl.font()
            f.setBold(True)
            lbl.setFont(f)
        return lbl

    def _combo(self, items: list[str], current: str):
        from PySide6.QtWidgets import QComboBox
        cb = QComboBox()
        cb.addItems(items)
        if current in items:
            cb.setCurrentText(current)
        return cb

    def _analyze(self) -> None:
        text = self.url_edit.toPlainText().strip()
        if not text:
            return
        urls = [u.strip() for u in text.splitlines() if u.strip()]

        self.analyze_btn.setEnabled(False)
        self.analyze_btn.setText("جارٍ التحليل…")

        self._thread = AnalyzeThread(urls)
        self._thread.finished_signal.connect(self._on_analyzed)
        self._thread.start()

    def _browse_folder(self) -> None:
        from PySide6.QtWidgets import QFileDialog
        folder = QFileDialog.getExistingDirectory(
            self,
            self.translator.tr("add.save_dir"),
            self.save_dir_edit.text() or "",
        )
        if folder:
            self.save_dir_edit.setText(folder)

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

        # الأيقونة / النوع
        kind_lbl = QLabel()
        kind_lbl.setFixedWidth(100)
        emoji = {"video": "🎬", "reel": "📱", "audio": "🎵", "direct": "🔗"}.get(
            analysis.kind.value, "🎬"
        )
        kind_lbl.setText(f"{emoji} {analysis.kind.value}")
        row.addWidget(kind_lbl)

        # العنوان
        title_lbl = QLabel(analysis.title or "جارٍ التحليل…")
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
        from datetime import datetime

        for analysis in self._analyses:
            quality = "audio" if self.quality_combo.currentText() == "Audio Only" else self.quality_combo.currentText()
            kind = VideoKind.AUDIO if quality == "audio" else analysis.kind
            task = DownloadTask(
                id=str(uuid.uuid4()),
                url=analysis.url,
                title=analysis.title or "غير معروف",
                platform=analysis.platform,
                kind=kind,
                thumbnail_url=analysis.thumbnail_url,
                quality=quality,
                container=self.container_combo.currentText().lower(),
                audio_format=self.audio_combo.currentText().lower() if kind == VideoKind.AUDIO else None,
                subtitles=["en"] if self.subtitles_check.isChecked() else [],
                save_dir=self.save_dir_edit.text() or "",
                state=TaskState.QUEUED,
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow(),
            )
            tasks.append(task)

        return AddResult(tasks=tasks, accepted=True)