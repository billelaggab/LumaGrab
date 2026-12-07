"""نافذة الإعدادات بتبويباتها."""

from __future__ import annotations

from typing import Optional

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QCheckBox,
    QColorDialog,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QPushButton,
    QSizePolicy,
    QSpinBox,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from app.config import normalize_quality
from app.core.settings_manager import SettingsManager
from app.i18n.translator import Translator
from app.ui.icons import set_button_icon, set_tab_icon
from app.ui.styles.tokens import SPACING, RADIUS, TYPOGRAPHY
from app.ui.widgets.icon_line_edit import IconLineEdit


class SettingsDialog(QDialog):
    """نافذة الإعدادات."""

    def __init__(
        self,
        settings_manager: SettingsManager,
        translator: Translator,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.settings_manager = settings_manager
        self.translator = translator
        self.settings = settings_manager.settings
        self.setWindowTitle(self.translator.tr("settings.title"))
        self.setMinimumSize(600, 460)

        self._build_ui()
        self._load_values()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(SPACING["md"], SPACING["md"], SPACING["md"], SPACING["md"])
        layout.setSpacing(SPACING["md"])

        tabs = QTabWidget()

        # التبويب العام
        general = QWidget()
        general_layout = QFormLayout(general)
        general_layout.setVerticalSpacing(SPACING["md"])
        general_layout.setHorizontalSpacing(SPACING["lg"])

        self.lang_combo = self._combo(["en", "ar"], self.settings.language)
        general_layout.addRow(self.translator.tr("settings.language"), self.lang_combo)

        self.theme_combo = self._combo(["system", "light", "dark"], self.settings.theme)
        general_layout.addRow(self.translator.tr("settings.theme"), self.theme_combo)

        save_dir_row = QWidget()
        save_dir_layout = QHBoxLayout(save_dir_row)
        save_dir_layout.setContentsMargins(0, 0, 0, 0)
        self.save_dir_edit = IconLineEdit("fa6s.folder", "muted", self.settings.save_dir)
        self.save_dir_edit.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self._constrain_field(self.save_dir_edit, 420)
        save_dir_layout.addWidget(self.save_dir_edit)
        self.save_dir_browse_btn = QPushButton(self.translator.tr("common.browse"))
        self.save_dir_browse_btn.clicked.connect(self._browse_save_dir)
        set_button_icon(self.save_dir_browse_btn, "fa6s.folder-open", "text")
        save_dir_layout.addWidget(self.save_dir_browse_btn)
        save_dir_layout.addStretch()
        general_layout.addRow(self.translator.tr("settings.save_dir"), save_dir_row)

        self.filename_edit = IconLineEdit(
            "fa6s.file-lines", "muted", self.settings.filename_template
        )
        self._constrain_field(self.filename_edit, 420)
        general_layout.addRow(
            self.translator.tr("settings.filename_template"), self.filename_edit
        )

        # مراقبة الحافظة
        self.clipboard_check = QCheckBox()
        self.clipboard_check.setFixedSize(26, 26)
        self.clipboard_check.setChecked(self.settings.watch_clipboard)
        general_layout.addRow(self.translator.tr("settings.watch_clipboard"), self.clipboard_check)

        # تصغير إلى شريط النظام
        self.tray_check = QCheckBox()
        self.tray_check.setFixedSize(26, 26)
        self.tray_check.setChecked(self.settings.minimize_to_tray)
        general_layout.addRow(self.translator.tr("settings.minimize_to_tray"), self.tray_check)

        # اختيار اللون المميز
        accent_row = QWidget()
        accent_layout = QHBoxLayout(accent_row)
        accent_layout.setContentsMargins(0, 0, 0, 0)
        self.accent_color_preview = QPushButton()
        self.accent_color_preview.setFixedSize(26, 26)  # 24 محتوى + حدّان = 26
        self.accent_color_preview.setCursor(Qt.CursorShape.PointingHandCursor)
        self._update_accent_preview(self.settings.accent_color)
        self.accent_color_preview.clicked.connect(self._pick_accent_color)
        accent_layout.addWidget(self.accent_color_preview)
        accent_layout.addStretch()
        general_layout.addRow(self.translator.tr("settings.accent_color"), accent_row)

        tabs.addTab(general, self.translator.tr("settings.general"))
        set_tab_icon(tabs, 0, "fa6s.palette", "subtle")

        # التبويب التحميل
        download = QWidget()
        download_layout = QFormLayout(download)
        download_layout.setVerticalSpacing(SPACING["md"])
        download_layout.setHorizontalSpacing(SPACING["lg"])

        self.concurrent_spin = QSpinBox()
        self.concurrent_spin.setRange(1, 10)
        self.concurrent_spin.setValue(self.settings.max_concurrent)
        download_layout.addRow(self.translator.tr("settings.max_concurrent"), self.concurrent_spin)

        self.speed_spin = QSpinBox()
        self.speed_spin.setRange(0, 100000)
        self.speed_spin.setValue(self.settings.speed_limit_kbps)
        download_layout.addRow(self.translator.tr("settings.speed_limit"), self.speed_spin)

        self.retries_spin = QSpinBox()
        self.retries_spin.setRange(0, 10)
        self.retries_spin.setValue(self.settings.max_retries)
        download_layout.addRow(self.translator.tr("settings.max_retries"), self.retries_spin)

        self.quality_combo = self._combo(
            ["Best", "4K", "1440p", "1080p", "720p", "480p", "360p", "Audio Only"],
            "",
        )
        target_quality = normalize_quality(self.settings.default_quality)
        for i in range(self.quality_combo.count()):
            if normalize_quality(self.quality_combo.itemText(i)) == target_quality:
                self.quality_combo.setCurrentIndex(i)
                break
        download_layout.addRow(self.translator.tr("settings.default_quality"), self.quality_combo)

        self.fps_combo = self._fps_combo(self.settings.default_fps)
        download_layout.addRow(self.translator.tr("settings.default_fps"), self.fps_combo)

        self.container_combo = self._combo(
            ["MP4", "MKV"], (self.settings.default_container or "mp4").upper()
        )
        download_layout.addRow(self.translator.tr("add.container"), self.container_combo)

        tabs.addTab(download, self.translator.tr("settings.download"))
        set_tab_icon(tabs, 1, "fa6s.download", "subtle")

        # التبويب السلوك
        behavior = QWidget()
        behavior_layout = QFormLayout(behavior)
        behavior_layout.setVerticalSpacing(SPACING["md"])
        behavior_layout.setHorizontalSpacing(SPACING["lg"])

        self.notify_check = QCheckBox(self.translator.tr("settings.notify_complete"))
        self.notify_check.setChecked(self.settings.notify_on_complete)
        behavior_layout.addRow(self.translator.tr("settings.notify_complete"), self.notify_check)

        self.sound_check = QCheckBox(self.translator.tr("settings.sound_complete"))
        self.sound_check.setChecked(self.settings.sound_on_complete)
        behavior_layout.addRow(self.translator.tr("settings.sound_complete"), self.sound_check)

        self.updates_check = QCheckBox(self.translator.tr("settings.check_updates"))
        self.updates_check.setChecked(self.settings.check_updates_on_start)
        behavior_layout.addRow(self.translator.tr("settings.check_updates"), self.updates_check)

        self.shutdown_check = QCheckBox(self.translator.tr("settings.shutdown_when_done"))
        self.shutdown_check.setChecked(self.settings.shutdown_when_done)
        behavior_layout.addRow(self.translator.tr("settings.shutdown_when_done"), self.shutdown_check)

        tabs.addTab(behavior, self.translator.tr("settings.behavior"))
        set_tab_icon(tabs, 2, "fa6s.bolt", "subtle")

        layout.addWidget(tabs, stretch=1)

        # الأزرار
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        ok_btn = buttons.button(QDialogButtonBox.StandardButton.Ok)
        ok_btn.setText(self.translator.tr("common.ok"))
        ok_btn.setObjectName("accent")
        set_button_icon(ok_btn, "fa6s.check", "on_accent")
        cancel_btn = buttons.button(QDialogButtonBox.StandardButton.Cancel)
        cancel_btn.setText(self.translator.tr("common.cancel"))
        cancel_btn.setObjectName("quiet")
        set_button_icon(cancel_btn, "fa6s.xmark", "subtle")
        buttons.accepted.connect(self._save_and_accept)
        buttons.rejected.connect(self.reject)
        btn_row = QHBoxLayout()
        btn_row.addStretch()
        btn_row.addWidget(buttons)
        layout.addLayout(btn_row)

    def _update_accent_preview(self, color: str) -> None:
        """تحديث زر معاينة اللون — 24px محتوى + حدّ 1px ×2 = 26px إجمالي."""
        self.accent_color_preview.setStyleSheet(
            "QPushButton {"
            f"background-color: {color};"
            "border: 1px solid rgba(0,0,0,0.15);"
            "border-radius: 4px;"
            "padding: 0px;"
            "min-width: 24px;"
            "max-width: 24px;"
            "min-height: 24px;"
            "max-height: 24px;"
            "}"
        )

    def _pick_accent_color(self) -> None:
        """فتح مربع حوار اختيار اللون."""
        current_color = QColor(self.settings.accent_color)
        color = QColorDialog.getColor(current_color, self, self.translator.tr("settings.accent_color"))
        if color.isValid():
            hex_color = color.name(QColor.NameFormat.HexRgb)
            self.settings.accent_color = hex_color
            self._update_accent_preview(hex_color)
            # تحديث الثيم فوراً
            from app.ui.theme_manager import ThemeManager
            ThemeManager.instance().set_accent_color(hex_color)

    def _combo(self, items: list[str], current: str):
        cb = QComboBox()
        cb.addItems(items)
        if current in items:
            cb.setCurrentText(current)
        cb.setMaximumWidth(320)
        return cb

    @staticmethod
    def _constrain_field(widget: QWidget, width: int = 400) -> None:
        """يقيّد أقصى عرض لحقل داخل نموذج حتى لا يمتد بعرض النافذة كاملة."""
        widget.setMaximumWidth(width)

    def _fps_combo(self, current: Optional[int]):
        cb = QComboBox()
        cb.addItem(self.translator.tr("fps.original"), None)
        for fps in (24, 25, 30, 48, 50, 60, 120):
            cb.addItem(self.translator.tr(f"fps.{fps}"), fps)
        for index in range(cb.count()):
            if cb.itemData(index) == current:
                cb.setCurrentIndex(index)
                break
        return cb

    def _load_values(self) -> None:
        pass  # القيم تُحمّل في _build_ui من self.settings

    def _browse_save_dir(self) -> None:
        folder = QFileDialog.getExistingDirectory(
            self,
            self.translator.tr("settings.save_dir"),
            self.save_dir_edit.text() or "",
        )
        if folder:
            self.save_dir_edit.setText(folder)

    def _save_and_accept(self) -> None:
        # استخدام update يضمن الحفظ مرة واحدة وإشعار المستمعين فوراً
        self.settings_manager.update(
            {
                "language": self.lang_combo.currentText(),
                "theme": self.theme_combo.currentText(),
                "save_dir": self.save_dir_edit.text(),
                "filename_template": self.filename_edit.text(),
                "watch_clipboard": self.clipboard_check.isChecked(),
                "minimize_to_tray": self.tray_check.isChecked(),
                "max_concurrent": self.concurrent_spin.value(),
                "speed_limit_kbps": self.speed_spin.value(),
                "max_retries": self.retries_spin.value(),
                "default_quality": normalize_quality(self.quality_combo.currentText()),
                "default_fps": self.fps_combo.currentData(),
                "default_container": self.container_combo.currentText().lower(),
                "notify_on_complete": self.notify_check.isChecked(),
                "sound_on_complete": self.sound_check.isChecked(),
                "check_updates_on_start": self.updates_check.isChecked(),
                "shutdown_when_done": self.shutdown_check.isChecked(),
                "accent_color": self.settings.accent_color,
            }
        )
        self.accept()