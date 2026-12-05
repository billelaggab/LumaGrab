"""تثبيت ffmpeg في خيط خلفي آمن (لا يعتمد على دورة حياة النوافذ)."""

from __future__ import annotations

import threading

from PySide6.QtCore import QObject, Signal

# مراجع حيّة حتى لا يُدمّر الكائن قبل انتهاء الخيط
_ACTIVE: set["FfmpegInstaller"] = set()


class FfmpegInstaller(QObject):
    """يشغّل تثبيت ffmpeg في خيط daemon ويُبلغ عند الانتهاء."""

    finished = Signal(bool)

    def __init__(self) -> None:
        super().__init__()
        self._thread: threading.Thread | None = None

    def start(self) -> None:
        """يبدأ التثبيت مرة واحدة فقط."""

        if self._thread is not None and self._thread.is_alive():
            return
        self._thread = threading.Thread(
            target=self._run,
            name="lumagrab-ffmpeg-install",
            daemon=True,
        )
        _ACTIVE.add(self)
        self._thread.start()

    def _run(self) -> None:
        from app.utils.ffmpeg import ensure_ffmpeg

        try:
            success = bool(ensure_ffmpeg(download=True, force_download=True))
        except Exception:
            success = False

        try:
            self.finished.emit(success)
        except RuntimeError:
            # قد تكون الواجهة أُغلقت قبل اكتمال التثبيت.
            pass
        finally:
            _ACTIVE.discard(self)
