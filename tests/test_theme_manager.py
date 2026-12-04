"""اختبارات مدير المظاهر."""

import tempfile
from pathlib import Path
from unittest.mock import MagicMock

import pytest
from PySide6.QtWidgets import QApplication

from app.ui.theme_manager import ThemeManager
from app.ui.styles.tokens import DARK, LIGHT

_app = QApplication.instance() or QApplication([])


@pytest.fixture
def qss_template(tmp_path):
    """قالب QSS بسيط للاختبار."""

    content = (
        "QMainWindow {{ background: {{bg}}; color: {{text}}; }}\n"
        "QPushButton {{ background: {{accent}}; }}\n"
    )
    p = tmp_path / "base.qss.tpl"
    p.write_text(content, encoding="utf-8")
    return p


def test_theme_tokens_light(qss_template):
    """رموز المظهر الفاتح صحيحة."""

    app = QApplication.instance()
    tm = ThemeManager(app, qss_template)
    tm.set_theme("light")

    tokens = tm.tokens("light")
    assert tokens == LIGHT
    assert tokens["accent"] == "#F5B700"


def test_theme_tokens_dark(qss_template):
    """رموز المظهر الداكن صحيحة."""

    app = QApplication.instance()
    tm = ThemeManager(app, qss_template)
    tm.set_theme("dark")

    tokens = tm.tokens("dark")
    assert tokens == DARK
    assert tokens["accent"] == "#FFC933"


def test_theme_system_falls_back_to_light_or_dark(qss_template):
    """المظهر "حسب النظام" يعود إلى فاتح أو داكن."""

    app = QApplication.instance()
    tm = ThemeManager(app, qss_template)
    tm.set_theme("system")

    tokens = tm.tokens("system")
    assert tokens in (LIGHT, DARK)


def test_qss_generation_replaces_tokens(qss_template):
    """يتم استبدال {{token}} بالقيم الصحيحة في QSS المولّد."""

    app = QApplication.instance()
    tm = ThemeManager(app, qss_template)
    tm.set_theme("light")

    tokens = tm.tokens()
    qss = tm._template
    for key, value in tokens.items():
        qss = qss.replace("{{" + key + "}}", value)

    assert "{{bg}}" not in qss
    assert "{{text}}" not in qss
    assert "#F5B700" in qss  # accent الفاتح


def test_theme_changed_signal(qss_template, qtbot):
    """إشارة theme_changed تُطلق عند تغيير المظهر."""

    app = QApplication.instance()
    tm = ThemeManager(app, qss_template)

    emitted = []
    tm.theme_changed.connect(lambda theme: emitted.append(theme))

    tm.set_theme("dark")
    assert "dark" in emitted

    tm.set_theme("light")
    assert "light" in emitted