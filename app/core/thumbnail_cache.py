"""كاش الصور المصغرة: تحميل كسول مع تخزين على القرص وحد أقصى للحجم."""

from __future__ import annotations

import hashlib
import os
from pathlib import Path
from typing import Optional

import requests

from app.utils.paths import cache_dir as _cache_dir


class ThumbnailCache:
    """إدارة تحميل وتخزين الصور المصغرة."""

    MAX_CACHE_MB = 200
    PLACEHOLDER_COLOR = "#333333"

    def __init__(self, cache_dir: Optional[Path] = None) -> None:
        self.cache_dir = cache_dir if cache_dir is not None else _cache_dir()
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def _key(self, url: str) -> str:
        return hashlib.sha1(url.encode("utf-8")).hexdigest() + ".jpg"

    def _path(self, url: str) -> Path:
        return self.cache_dir / self._key(url)

    def get(self, url: str) -> Optional[Path]:
        """يعيد مسار الصورة المخزنة إن وجدت، وإلا None."""

        p = self._path(url)
        return p if p.exists() else None

    def download(self, url: str, timeout: int = 10) -> Optional[Path]:
        """ينزّل الصورة ويخزنها، ويعيد المسار أو None عند الفشل."""

        p = self._path(url)
        if p.exists():
            return p

        try:
            resp = requests.get(url, timeout=timeout)
            resp.raise_for_status()
            p.write_bytes(resp.content)
            self._enforce_limit()
            return p
        except (requests.RequestException, OSError):
            return None

    def _enforce_limit(self) -> None:
        """يحذف أقدم الملفات إن تجاوز الكاش الحد المسموح."""

        total = sum(f.stat().st_size for f in self.cache_dir.iterdir() if f.is_file())
        limit = self.MAX_CACHE_MB * 1024 * 1024
        if total <= limit:
            return

        files = sorted(
            (f for f in self.cache_dir.iterdir() if f.is_file()),
            key=lambda f: f.stat().st_mtime,
        )
        for f in files:
            if total <= limit:
                break
            try:
                total -= f.stat().st_size
                f.unlink()
            except OSError:
                continue