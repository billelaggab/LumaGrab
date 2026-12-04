"""مترجم التطبيق: تحميل ملفات JSON، استبدال المتغيرات، دعم الجمع، التبديل الفوري للغة."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

from PySide6.QtCore import QObject, Signal


class Translator(QObject):
    """إدارة النصوص المترجمة باللغتين الإنجليزية والعربية."""

    language_changed = Signal(str)  # رمز اللغة الجديد

    def __init__(self, i18n_dir: Path, parent=None) -> None:
        super().__init__(parent)
        self.i18n_dir = i18n_dir
        self._language = "en"
        self._strings: dict[str, dict] = {}
        self._plurals: dict[str, dict] = {}
        self.load("en")

    @property
    def language(self) -> str:
        return self._language

    def load(self, lang_code: str) -> None:
        """تحميل ملف لغة معين."""

        path = self.i18n_dir / f"{lang_code}.json"
        resolved_lang = lang_code
        if not path.exists():
            # العودة إلى الإنجليزية افتراضياً
            path = self.i18n_dir / "en.json"
            resolved_lang = "en"

        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            data = {}

        self._strings = {}
        self._plurals = {}
        for key, value in data.items():
            if isinstance(value, dict) and any(k in value for k in ("zero", "one", "two", "few", "many", "other")):
                self._plurals[key] = value
            else:
                self._strings[key] = value

        self._language = resolved_lang
        self.language_changed.emit(resolved_lang)

    def set_language(self, lang_code: str) -> None:
        self.load(lang_code)

    def tr(self, key: str, **kwargs) -> str:
        """إرجاع النص المترجم للمفتاح، مع استبدال المتغيرات {var}."""

        text = self._strings.get(key)
        if text is None:
            # العودة إلى الإنجليزية إذا كانت اللغة الحالية غير إنجليزية
            if self._language != "en":
                en_path = self.i18n_dir / "en.json"
                try:
                    en_data = json.loads(en_path.read_text(encoding="utf-8"))
                    text = en_data.get(key)
                except (OSError, ValueError):
                    text = None
            if text is None:
                return key  # إرجاع المفتاح نفسه إذا لم يوجد نص

        if kwargs:
            for k, v in kwargs.items():
                text = text.replace("{" + k + "}", str(v))
        return text

    def tr_plural(self, key: str, count: int, **kwargs) -> str:
        """إرجاع صيغة الجمع المناسبة حسب عدد العناصر (قواعد CLDR للعربية)."""

        forms = self._plurals.get(key)
        if not forms:
            return self.tr(key, **kwargs)

        form_key = self._plural_form(count, self._language)
        text = forms.get(form_key, forms.get("other", ""))

        if "{n}" in text:
            text = text.replace("{n}", str(count))
        if kwargs:
            for k, v in kwargs.items():
                text = text.replace("{" + k + "}", str(v))
        return text

    @staticmethod
    def _plural_form(count: int, lang: str) -> str:
        """تحديد صيغة الجمع حسب اللغة (CLDR).

        الإنجليزية: one / other
        العربية: zero / one / two / few / many / other
        """

        if lang == "ar":
            n = count
            if n == 0:
                return "zero"
            if n == 1:
                return "one"
            if n == 2:
                return "two"
            if 3 <= n <= 10:
                return "few"
            if 11 <= n <= 99:
                return "many"
            return "other"
        else:
            if count == 0:
                return "zero"
            return "one" if count == 1 else "other"


# مثال على الاستعمال:
# from app.i18n import translator
# label.setText(tr("queue.pause"))
# count.setText(tr_plural("queue.items", n))