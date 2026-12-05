"""مراقب الحافظة: كشف الروابط عبر QClipboard.dataChanged دون إضافة تلقائية."""

from __future__ import annotations

import re
from typing import Optional

from PySide6.QtCore import QObject, QTimer, Signal
from PySide6.QtGui import QGuiApplication


class ClipboardMonitor(QObject):
    """يراقب الحافظة ويطلق إشارة عند اكتشاف رابط جديد."""

    url_detected = Signal(list)  # قائمة الروابط المكتشفة

    URL_REGEX = re.compile(
        r"https?://[^\s<>\"']+",
        re.IGNORECASE,
    )

    def __init__(self, parent: Optional[QObject] = None) -> None:
        super().__init__(parent)
        # QClipboard لا يمكن إنشاؤه مباشرة؛ يجب الحصول على نسخة التطبيق.
        # قد يعيد None إن لم يكن QApplication قد أُنشئ بعد، لذا نتحمّل ذلك.
        self._clipboard = QGuiApplication.clipboard()
        self._last_text: Optional[str] = None
        self._enabled = True
        self._debounce_timer = QTimer(self)
        self._debounce_timer.setSingleShot(True)
        self._debounce_timer.setInterval(300)
        self._debounce_timer.timeout.connect(self._check_clipboard)

        # ربط إشارة التغيّر
        if self._clipboard is not None:
            self._clipboard.dataChanged.connect(self._on_changed)

    def _on_changed(self) -> None:
        if not self._enabled:
            return
        self._debounce_timer.start()

    def _check_clipboard(self) -> None:
        if self._clipboard is None:
            return
        text = self._clipboard.text()
        if not text or text == self._last_text:
            return
        self._last_text = text

        urls = self.URL_REGEX.findall(text)
        # فلترة الروابط الواضحة غير المدعومة (مثلاً بيانات base64)
        urls = [u for u in urls if len(u) > 10]

        if urls:
            self.url_detected.emit(urls)

    def set_enabled(self, enabled: bool) -> None:
        self._enabled = enabled

    def is_enabled(self) -> bool:
        return self._enabled