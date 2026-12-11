"""اختبارات الإغلاق النظيف في نقطة الدخول (main.py)."""

import signal
from typing import cast

from PySide6.QtWidgets import QApplication

import main
from app.ui.main_window import MainWindow


class _FakeApp:
    """بديل بسيط عن QApplication يحاكي exec() وquit()."""

    def __init__(self, interrupt: bool = False) -> None:
        self.interrupt = interrupt
        self.quit_called = False

    def exec(self) -> int:
        if self.interrupt:
            raise KeyboardInterrupt
        return 0

    def quit(self) -> None:
        self.quit_called = True


class _FakeWindow:
    """نافذة محاكاة تسجّل استدعاءات الإغلاق."""

    def __init__(self) -> None:
        self.shutdown_calls = 0

    def shutdown(self) -> None:
        self.shutdown_calls += 1


def test_run_app_shuts_down_on_normal_exit():
    app = _FakeApp()
    window = _FakeWindow()
    code = main.run_app(cast(QApplication, app), cast(MainWindow, window))
    assert code == 0
    # مسار الإغلاق العادي يمرّ بـ aboutToQuit، وهنا يكفي الاستدعاء في finally
    assert window.shutdown_calls == 1


def test_run_app_shuts_down_on_keyboard_interrupt():
    app = _FakeApp(interrupt=True)
    window = _FakeWindow()
    code = main.run_app(cast(QApplication, app), cast(MainWindow, window))
    # الاستثناء لا يتسرب من run_app، والإغلاق يبقى واجباً
    assert code == 1
    assert window.shutdown_calls == 1


def test_install_sigint_handler_wires_quit(monkeypatch):
    captured = {}

    def fake_signal(signum, handler):
        captured[signum] = handler
        return signal.SIG_DFL

    monkeypatch.setattr(signal, "signal", fake_signal)
    app = _FakeApp()
    main._install_sigint_handler(cast(QApplication, app))

    assert signal.SIGINT in captured
    # استدعاء المعامل مباشرةً يحاكي وصول Ctrl+C
    captured[signal.SIGINT](signal.SIGINT, None)
    assert app.quit_called


def test_run_app_starts_sigint_poller():
    before = len(main._sigint_pollers)
    main.run_app(cast(QApplication, _FakeApp()), cast(MainWindow, _FakeWindow()))
    # مؤقّت مناوب يضمن فحص الإشارة حتى أثناء خمول حلقة الأحداث
    assert len(main._sigint_pollers) == before + 1
    assert main._sigint_pollers[-1].interval() == 200
