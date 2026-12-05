"""مدير الإعدادات: قراءة/كتابة JSON مع التحقق والترحيل والإشارات."""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Callable, Optional

from app.models.app_settings import AppSettings
from app.utils.paths import settings_path as _default_settings_path


class SettingsManager:
    """إدارة إعدادات التطبيق المخزنة في settings.json."""

    def __init__(self, settings_path: Optional[Path] = None) -> None:
        self.path = settings_path if settings_path is not None else _default_settings_path()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._settings = AppSettings()
        self._listeners: list[Callable[[str, object], None]] = []
        self.load()

    # ------------------------------------------------------------------
    # تحميل وحفظ
    # ------------------------------------------------------------------
    def load(self) -> AppSettings:
        """تحميل الإعدادات من القرص، مع القيم الافتراضية للناقصة والتعافي من التلف."""

        if not self.path.exists():
            self._settings = AppSettings()
            self.save()
            return self._settings

        try:
            text = self.path.read_text(encoding="utf-8")
            data = json.loads(text)
            if not isinstance(data, dict):
                raise ValueError("جذر الإعدادات ليس كائناً")
            self._settings = AppSettings.from_dict(data).clamp()
        except (json.JSONDecodeError, ValueError, OSError) as exc:
            # تعافي من التلف: نسخ احتياطي واستخدام القيم الافتراضية
            backup = self.path.with_suffix(".json.bak")
            try:
                self.path.replace(backup)
            except OSError:
                pass
            self._settings = AppSettings()
            self.save()
            # يتم إشعار caller عبر الاستماع إن وجد
        return self._settings

    def save(self) -> None:
        """حفظ ذري: كتابة إلى ملف مؤقت ثم استبدال."""

        data = self._settings.to_dict()
        tmp = tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", suffix=".json", delete=False
        )
        try:
            json.dump(data, tmp, ensure_ascii=False, indent=2)
            tmp.close()
            os.replace(tmp.name, self.path)
        except Exception:
            try:
                os.unlink(tmp.name)
            except OSError:
                pass
            raise

    # ------------------------------------------------------------------
    # الوصول والتعديل
    # ------------------------------------------------------------------
    @property
    def settings(self) -> AppSettings:
        return self._settings

    def get(self, key: str, default=None):
        return getattr(self._settings, key, default)

    def set(self, key: str, value) -> None:
        """تعديل إعداد وحفظ فوراً وإطلاق الإشارات."""

        if not hasattr(self._settings, key):
            return  # تجاهل المفاتيح غير المعروفة
        setattr(self._settings, key, value)
        self._settings.clamp()
        self.save()
        self._notify(key, value)

    def _notify(self, key: str, value) -> None:
        for listener in list(self._listeners):
            try:
                listener(key, value)
            except Exception:
                pass  # لا يُتوقع أن يسقط مستمع الإعدادات التطبيق

    def update(self, values: dict) -> None:
        """تعديل عدة إعدادات دفعة واحدة: حفظ واحد وإشعار المستمعين بالتغييرات فقط."""

        changed: dict[str, object] = {}
        for key, value in values.items():
            if not hasattr(self._settings, key):
                continue
            if getattr(self._settings, key) == value:
                continue
            setattr(self._settings, key, value)
            changed[key] = value

        if not changed:
            return

        self._settings.clamp()
        self.save()
        for key, value in changed.items():
            self._notify(key, value)

    def add_listener(self, listener: Callable[[str, object], None]) -> None:
        self._listeners.append(listener)

    def remove_listener(self, listener: Callable[[str, object], None]) -> None:
        self._listeners = [l for l in self._listeners if l is not listener]