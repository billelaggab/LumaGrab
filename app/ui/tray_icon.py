"""أيقونة شريط النظام وقائمتها."""

from __future__ import annotations

from PySide6.QtGui import QAction, QIcon
from PySide6.QtWidgets import QSystemTrayIcon, QMenu

from app.i18n.translator import Translator
from app.ui import icons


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

        icons.set_action_icon(self.show_action, "fa6s.eye", "text")
        icons.set_action_icon(self.hide_action, "fa6s.eye-slash", "muted")
        icons.set_action_icon(self.pause_all_action, "fa6s.pause", "text")
        icons.set_action_icon(self.resume_all_action, "fa6s.play", "text")
        icons.set_action_icon(self.settings_action, "fa6s.gear", "text")
        icons.set_action_icon(self.exit_action, "fa6s.right-from-bracket", "error")

        self._menu.addAction(self.show_action)
        self._menu.addAction(self.hide_action)
        self._menu.addSeparator()
        self._menu.addAction(self.pause_all_action)
        self._menu.addAction(self.resume_all_action)
        self._menu.addSeparator()
        self._menu.addAction(self.settings_action)
        self._menu.addSeparator()
        self._menu.addAction(self.exit_action)

    def retranslate(self) -> None:
        """يحدّث نصوص قائمة شريط النظام عند تغيير اللغة."""

        tr = self.translator.tr
        self.show_action.setText(tr("tray.show"))
        self.hide_action.setText(tr("tray.hide"))
        self.pause_all_action.setText(tr("tray.pause_all"))
        self.resume_all_action.setText(tr("tray.resume_all"))
        self.settings_action.setText(tr("tray.settings"))
        self.exit_action.setText(tr("tray.exit"))

    def update_tooltip(self, active: int, queued: int, speed: str) -> None:
        """يُحدث تلميح أيقونة النظام."""

        tr = self.translator.tr
        self.setToolTip(
            "LumaGrab\n"
            f"{tr('status.active', n=active)} · "
            f"{tr('status.queued', n=queued)} · "
            f"{tr('status.speed', speed=speed)}"
        )