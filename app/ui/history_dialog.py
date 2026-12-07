"""نافذة سجل التحميلات مع البحث والفلترة."""

from __future__ import annotations

from PySide6.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QHBoxLayout,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
)

from app.core.history import HistoryDB
from app.i18n.translator import Translator
from app.ui.icons import set_button_icon
from app.ui.styles.tokens import SPACING
from app.ui.widgets.icon_line_edit import IconLineEdit
from app.utils.helpers import format_bytes, format_seconds


class HistoryDialog(QDialog):
    """نافذة عرض سجل التحميلات."""

    def __init__(
        self,
        db: HistoryDB,
        translator: Translator,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.db = db
        self.translator = translator
        self.setWindowTitle(self.translator.tr("history.title"))
        self.setMinimumSize(700, 400)

        self._build_ui()
        self._load_history()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)

        # شريط البحث
        search_row = QHBoxLayout()
        search_row.setSpacing(SPACING["sm"])
        self.search_edit = IconLineEdit("fa6s.magnifying-glass", "muted")
        self.search_edit.setPlaceholderText(self.translator.tr("history.search"))
        self.search_edit.textChanged.connect(self._load_history)
        search_row.addWidget(self.search_edit)

        self.clear_btn = QPushButton(self.translator.tr("history.clear"))
        self.clear_btn.clicked.connect(self._clear_history)
        set_button_icon(self.clear_btn, "fa6s.trash", "text")
        search_row.addWidget(self.clear_btn)
        layout.addLayout(search_row)

        # الجدول
        self.table = QTableWidget(0, 7)
        self.table.setHorizontalHeaderLabels(
            [
                self.translator.tr("history.col.title"),
                self.translator.tr("history.col.platform"),
                self.translator.tr("history.col.quality"),
                self.translator.tr("history.col.size"),
                self.translator.tr("history.col.duration"),
                self.translator.tr("history.col.completed"),
                self.translator.tr("history.col.path"),
            ]
        )
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)

        # أزرار
        btn_row = QHBoxLayout()
        btn_row.addStretch()
        close_btn = QPushButton(self.translator.tr("common.close"))
        close_btn.clicked.connect(self.accept)
        set_button_icon(close_btn, "fa6s.xmark", "text")
        btn_row.addWidget(close_btn)
        layout.addLayout(btn_row)

    def _load_history(self) -> None:
        query = self.search_edit.text()
        rows = self.db.search_history(query=query, limit=200)

        self.table.setRowCount(len(rows))
        for i, row in enumerate(rows):
            self.table.setItem(i, 0, QTableWidgetItem(row.get("title", "")))
            self.table.setItem(i, 1, QTableWidgetItem(row.get("platform", "")))
            self.table.setItem(i, 2, QTableWidgetItem(row.get("quality") or ""))
            size = row.get("file_size")
            self.table.setItem(i, 3, QTableWidgetItem(format_bytes(size) if size else "-"))
            duration = row.get("duration")
            self.table.setItem(i, 4, QTableWidgetItem(format_seconds(duration) if duration else "-"))
            self.table.setItem(i, 5, QTableWidgetItem(row.get("completed_at", "")))
            self.table.setItem(i, 6, QTableWidgetItem(row.get("file_path") or ""))

    def _clear_history(self) -> None:
        from PySide6.QtWidgets import QMessageBox

        answer = QMessageBox.question(
            self,
            self.translator.tr("history.clear"),
            self.translator.tr("history.clear_confirm"),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if answer != QMessageBox.StandardButton.Yes:
            return
        self.db.clear_history()
        self._load_history()