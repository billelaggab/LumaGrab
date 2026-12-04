"""نافذة اختيار عناصر قائمة التشغيل."""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QCheckBox,
    QDialog,
    QDialogButtonBox,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QVBoxLayout,
)

from app.i18n.translator import Translator


class PlaylistDialog(QDialog):
    """نافذة عرض عناصر قائمة التشغيل واختيار المطلوب تحميله."""

    def __init__(
        self,
        entries: list[dict],
        translator: Translator,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.translator = translator
        self.setWindowTitle("اختيار عناصر القائمة")
        self.setMinimumSize(500, 400)

        self._build_ui(entries)

    def _build_ui(self, entries: list[dict]) -> None:
        layout = QVBoxLayout(self)

        layout.addWidget(QLabel("اختر العناصر المراد تحميلها:"))

        # أزرار تحديد الكل / عكس
        sel_row = QHBoxLayout()
        self.select_all_btn = QPushButton("تحديد الكل")
        self.select_none_btn = QPushButton("إلغاء الكل")
        self.invert_btn = QPushButton("عكس التحديد")
        self.select_all_btn.clicked.connect(self._select_all)
        self.select_none_btn.clicked.connect(self._select_none)
        self.invert_btn.clicked.connect(self._invert)
        sel_row.addWidget(self.select_all_btn)
        sel_row.addWidget(self.select_none_btn)
        sel_row.addWidget(self.invert_btn)
        sel_row.addStretch()
        layout.addLayout(sel_row)

        # قائمة العناصر
        self.list_widget = QListWidget()
        for entry in entries:
            item = QListWidgetItem(entry.get("title", "بدون عنوان"))
            item.setCheckState(Qt.CheckState.Checked)
            item.setData(Qt.ItemDataRole.UserRole, entry)
            self.list_widget.addItem(item)
        layout.addWidget(self.list_widget)

        # أزرار الحوار
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.button(QDialogButtonBox.StandardButton.Ok).setText("موافق")
        buttons.button(QDialogButtonBox.StandardButton.Cancel).setText("إلغاء")
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

    def _select_all(self) -> None:
        for i in range(self.list_widget.count()):
            self.list_widget.item(i).setCheckState(Qt.CheckState.Checked)

    def _select_none(self) -> None:
        for i in range(self.list_widget.count()):
            self.list_widget.item(i).setCheckState(Qt.CheckState.Unchecked)

    def _invert(self) -> None:
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            state = item.checkState()
            item.setCheckState(
                Qt.CheckState.Unchecked if state == Qt.CheckState.Checked else Qt.CheckState.Checked
            )

    def selected_entries(self) -> list[dict]:
        """يعيد قائمة العناصر المحددة."""

        selected = []
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            if item.checkState() == Qt.CheckState.Checked:
                selected.append(item.data(Qt.ItemDataRole.UserRole))
        return selected