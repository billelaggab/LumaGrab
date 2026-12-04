"""أيقونة شريط النظام وقائمتها."""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QIcon
from PySide6.QtWidgets import QSystemTrayIcon, QMenu

from app.i18n.translator import Translator


class TrayIcon(QSystemTrayIcon):
    """أيقونة في شريط النظام مع قائمة تحكم."""

    def __init__(
        self,
        icon: QIcon,
        translator: Translator,
        parent=None,
    ) -> None:
        super().__init__(icon, parent)
        self.translator = translator
        self._menu = QMenu(parent)
        self._build_menu()
        self.setContextMenu(self._menu)

    def _build_menu(self) -> None:
        self.show_action = QAction(self.translator.tr("tray.show"), self)
        self.hide_action = QAction(self.translator.tr("tray.hide"), self)
        self.pause_all_action = QAction(self.translator.tr("tray.pause_all"), self)
        self.resume_all_action = QAction(self.translator.tr("tray.resume_all"), self)
        self.settings_action = QAction(self.translator.tr("tray.settings"), self)
        self.exit_action = QAction(self.translator.tr("tray.exit"), self)

        self._menu.addAction(self.show_action)
        self._menu.addAction(self.hide_action)
        self._menu.addSeparator()
        self._menu.addAction(self.pause_all_action)
        self._menu.addAction(self.resume_all_action)
        self._menu.addSeparator()
        self._menu.addAction(self.settings_action)
        self._menu.addSeparator()
        self._menu.addAction(self.exit_action)

    def update_tooltip(self, active: int, queued: int, speed: str) -> None:
        """يُحدث تلميح أيقونة النظام."""

        self.setToolTip(
            f"LumaGrab\n{active} نشط · {queued} في الانتظار · ↓ {speed}"
        )