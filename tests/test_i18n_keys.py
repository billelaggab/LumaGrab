"""اختبار تطابق مفاتيح الترجمة بين الإنجليزية والعربية."""

import json
from pathlib import Path

import pytest

I18N_DIR = Path(__file__).resolve().parent.parent / "app" / "i18n"


def _load(lang: str) -> dict:
    return json.loads((I18N_DIR / f"{lang}.json").read_text(encoding="utf-8"))


def test_keys_match():
    """المفاتيح يجب أن تتطابق تمامًا بين en و ar."""

    en = _load("en")
    ar = _load("ar")

    en_keys = set(en.keys())
    ar_keys = set(ar.keys())

    assert en_keys == ar_keys, f"""
    مفاتيح ناقصة في العربية: {en_keys - ar_keys}
    مفاتيح زائدة في العربية: {ar_keys - en_keys}
    """


def test_variables_match():
    """المتغيرات {var} يجب أن تتطابق بين اللغتين لكل مفتاح."""

    en = _load("en")
    ar = _load("ar")

    import re
    var_re = re.compile(r"\{(\w+)\}")

    for key in en:
        en_vars = set(var_re.findall(str(en[key])))
        ar_val = ar.get(key)
        if ar_val is None:
            continue
        ar_vars = set(var_re.findall(str(ar_val)))
        assert en_vars == ar_vars, f"""
        متغير mismatched في المفتاح "{key}":
        en: {en_vars}, ar: {ar_vars}
        """