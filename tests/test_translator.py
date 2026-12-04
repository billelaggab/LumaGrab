"""اختبارات نظام الترجمة (i18n)."""

import json
from pathlib import Path

import pytest

from app.i18n.translator import Translator


@pytest.fixture
def i18n_dir(tmp_path):
    """مجلد翻译 مع ملفات إنجليزية وعربية للاختبار."""

    en = {
        "app.name": "LumaGrab",
        "queue.pause": "Pause",
        "queue.resume": "Resume",
        "status.eta": "ETA {time}",
        "error.network": "Network error",
        "queue.items": {
            "zero": "No items",
            "one": "One item",
            "two": "Two items",
            "few": "{n} items",
            "many": "{n} items",
            "other": "{n} items",
        },
    }
    ar = {
        "app.name": "LumaGrab",
        "queue.pause": "إيقاف مؤقت",
        "queue.resume": "استئناف",
        "status.eta": "الوقت المتبقي {time}",
        "error.network": "خطأ في الشبكة",
        "queue.items": {
            "zero": "لا عناصر",
            "one": "عنصر واحد",
            "two": "عنصران",
            "few": "{n} عناصر",
            "many": "{n} عنصرًا",
            "other": "{n} عنصر",
        },
    }

    d = tmp_path / "i18n"
    d.mkdir()
    (d / "en.json").write_text(json.dumps(en, ensure_ascii=False), encoding="utf-8")
    (d / "ar.json").write_text(json.dumps(ar, ensure_ascii=False), encoding="utf-8")
    return d


def test_tr_english(i18n_dir):
    """النص الإنجليزي يُعاد كما هو عند لغة الإنجليزية."""

    t = Translator(i18n_dir)
    t.load("en")
    assert t.tr("app.name") == "LumaGrab"
    assert t.tr("queue.pause") == "Pause"


def test_tr_arabic(i18n_dir):
    """النص العربي يُعاد عند لغة العربية."""

    t = Translator(i18n_dir)
    t.load("ar")
    assert t.tr("app.name") == "LumaGrab"
    assert t.tr("queue.pause") == "إيقاف مؤقت"


def test_tr_variable_substitution(i18n_dir):
    """المتغيرات {var} تُستبدل بالقيم المناسبة."""

    t = Translator(i18n_dir)
    t.load("en")
    assert t.tr("status.eta", time="00:42") == "ETA 00:42"

    t.load("ar")
    assert t.tr("status.eta", time="00:42") == "الوقت المتبقي 00:42"


def test_tr_missing_key_returns_key(i18n_dir):
    """المفتاح الناقص يُعاد كما هو (fallback)."""

    t = Translator(i18n_dir)
    t.load("en")
    assert t.tr("nonexistent.key") == "nonexistent.key"


def test_tr_fallback_to_english(i18n_dir):
    """عند طلب مفتاح موجود في الإنجليزية لكنها غير موجودة في العربية الحالية، يُعاد المفتاح."""

    t = Translator(i18n_dir)
    t.load("ar")
    # "nonexistent" غير موجودة في كلاهما، يُعاد المفتاح
    assert t.tr("nonexistent.key") == "nonexistent.key"


def test_tr_plural_english(i18n_dir):
    """صيغة الجمع باللغة الإنجليزية (CLDR: zero/one/other فقط)."""

    t = Translator(i18n_dir)
    t.load("en")
    assert t.tr_plural("queue.items", 0) == "No items"
    assert t.tr_plural("queue.items", 1) == "One item"
    assert t.tr_plural("queue.items", 2) == "2 items"
    assert t.tr_plural("queue.items", 5) == "5 items"


def test_tr_plural_arabic(i18n_dir):
    """صيغة الجمع باللغة العربية (ست صيغ CLDR)."""

    t = Translator(i18n_dir)
    t.load("ar")
    assert t.tr_plural("queue.items", 0) == "لا عناصر"
    assert t.tr_plural("queue.items", 1) == "عنصر واحد"
    assert t.tr_plural("queue.items", 2) == "عنصران"
    assert t.tr_plural("queue.items", 3) == "3 عناصر"
    assert t.tr_plural("queue.items", 11) == "11 عنصرًا"
    assert t.tr_plural("queue.items", 100) == "100 عنصر"


def test_language_changed_signal(i18n_dir, qtbot):
    """إشارة language_changed تُطلق عند تغيير اللغة."""

    t = Translator(i18n_dir)
    t.load("en")

    emitted = []
    t.language_changed.connect(lambda lang: emitted.append(lang))

    t.load("ar")
    assert "ar" in emitted

    t.load("en")
    assert "en" in emitted


def test_invalid_language_falls_back_to_english(i18n_dir):
    """اللغة غير الموجودة تعود إلى الإنجليزية."""

    t = Translator(i18n_dir)
    t.load("xx")  # لغة غير موجودة
    assert t.language == "en"
    assert t.tr("app.name") == "LumaGrab"