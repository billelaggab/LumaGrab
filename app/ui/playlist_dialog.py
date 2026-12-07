"""نافذة اختيار عناصر قائمة التشغيل."""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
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
from app.ui.icons import set_button_icon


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
        sel_row.setSpacing(4)
        self.select_all_btn = QPushButton("تحديد الكل")
        self.select_none_btn = QPushButton("إلغاء الكل")
        self.invert_btn = QPushButton("عكس التحديد")
        set_button_icon(self.select_all_btn, "fa6s.check-double", "text")
        set_button_icon(self.select_none_btn, "fa6s.xmark", "text")
        set_button_icon(self.invert_btn, "fa6s.right-left", "text")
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
        set_button_icon(
            buttons.button(QDialogButtonBox.StandardButton.Ok), "fa6s.check", "text"
        )
        set_button_icon(
            buttons.button(QDialogButtonBox.StandardButton.Cancel), "fa6s.xmark", "text"
        )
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