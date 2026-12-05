"""الإشعارات والصوت عند اكتمال أو فشل التحميل."""

from __future__ import annotations

from PySide6.QtCore import QUrl
from PySide6.QtMultimedia import QSoundEffect
from PySide6.QtWidgets import QSystemTrayIcon

from app.i18n.translator import Translator
from app.utils.paths import resource_path


class NotificationManager:
    """إدارة إشعارات سطح المكتب والصوت."""

    def __init__(
        self, tray: QSystemTrayIcon, translator: Translator, parent=None
    ) -> None:
        self.tray = tray
        self.translator = translator
        self.sound = QSoundEffect(parent)
        sound_path = resource_path("sounds/complete.wav")
        if sound_path.exists():
            self.sound.setSource(QUrl.fromLocalFile(str(sound_path)))

    def show_complete(
        self,
        title: str,
        output_path: str | None = None,
        enabled: bool = True,
        sound: bool = True,
    ) -> None:
        """إشعار عند اكتمال تحميل."""

        if not enabled:
            return
        if self.tray.isSystemTrayAvailable():
            self.tray.showMessage(
                "LumaGrab",
                self.translator.tr("notify.complete", title=title),
                QSystemTrayIcon.MessageIcon.Information,
                5000,
            )
        if sound:
            self._play_sound()

    def show_failed(self, title: str, enabled: bool = True) -> None:
        """إشعار عند فشل التحميل."""

        if not enabled:
            return
        if self.tray.isSystemTrayAvailable():
            self.tray.showMessage(
                "LumaGrab",
                self.translator.tr("notify.failed", title=title),
                QSystemTrayIcon.MessageIcon.Warning,
                5000,
            )

    def show_queue_complete(self, enabled: bool = True) -> None:
        """إشعار عند اكتمال الطابور بأكمله."""

        if not enabled:
            return
        if self.tray.isSystemTrayAvailable():
            self.tray.showMessage(
                "LumaGrab",
                self.translator.tr("notify.queue_complete"),
                QSystemTrayIcon.MessageIcon.Information,
                5000,
            )

    def _play_sound(self) -> None:
        self.sound.play()