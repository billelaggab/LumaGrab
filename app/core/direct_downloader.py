"""محمل الروابط المباشرة (مستقل عن yt-dlp) مع دعم Range والاستئناف."""

from __future__ import annotations

import os
import shutil
import time
from dataclasses import dataclass
from typing import Callable, Optional

import requests


@dataclass
class DirectDownloadResult:
    """نتيجة التحميل المباشر."""

    success: bool
    output_path: Optional[str] = None
    error: Optional[str] = None
    downloaded_bytes: int = 0


class DirectDownloader:
    """تحميل الملفات العادية عبر HTTP مع دعم الاستئناف وحد السرعة."""

    # 256 KiB: شرائح صغيرة (8 KiB) تفرض استدعاء نظام لكل قطعة وتبطئ
    # التنزيل المباشر؛ القطعة الكبيرة تقلل الاستدعاءات وتبقى مرونة
    # الاستئناف والإلغاء ضمن حد معقول.
    CHUNK_SIZE = 262144

    def __init__(
        self,
        url: str,
        output_path: str,
        proxy: Optional[str] = None,
        cookies_file: Optional[str] = None,
        speed_limit_bps: int = 0,
        progress_callback: Optional[Callable[[int, int, float], None]] = None,
        cancel_flag=None,
    ):
        self.url = url
        self.output_path = output_path
        self.part_path = output_path + ".part"
        self.proxy = proxy
        self.cookies_file = cookies_file
        self.speed_limit_bps = speed_limit_bps
        self.progress_callback = progress_callback
        self.cancel_flag = cancel_flag
        self._session: Optional[requests.Session] = None

    def _is_canceled(self) -> bool:
        return self.cancel_flag is not None and self.cancel_flag.is_set()

    def _throttle(self, bytes_read: int, start_time: float) -> None:
        """تقييد السرعة بسيط (تأخير ديناميكي)."""

        if self.speed_limit_bps <= 0:
            return
        elapsed = time.time() - start_time
        if elapsed <= 0:
            return
        current_bps = bytes_read / elapsed
        if current_bps > self.speed_limit_bps:
            sleep_time = (bytes_read / self.speed_limit_bps) - elapsed
            if sleep_time > 0:
                time.sleep(min(sleep_time, 0.5))

    def _resumable(self) -> bool:
        """يتحقق إذا كان الخادم يدعم استئناف التحميل."""

        try:
            resp = requests.head(
                self.url,
                proxies={"http": self.proxy, "https": self.proxy} if self.proxy else None,
                allow_redirects=True,
                timeout=10,
            )
            accept_ranges = resp.headers.get("Accept-Ranges", "").lower()
            content_length = resp.headers.get("Content-Length")
            return accept_ranges == "bytes" and content_length is not None
        except requests.RequestException:
            return False

    def _remote_size(self) -> Optional[int]:
        """يعيد حجم الملف البعيد إن توفّر."""

        try:
            resp = requests.head(
                self.url,
                proxies={"http": self.proxy, "https": self.proxy} if self.proxy else None,
                allow_redirects=True,
                timeout=10,
            )
            length = resp.headers.get("Content-Length")
            return int(length) if length else None
        except (requests.RequestException, ValueError):
            return None

    def download(self, max_retries: int = 3) -> DirectDownloadResult:
        """ينفذ التحميل مع دعم الاستئناف وإعادة المحاولة."""

        remote_size = self._remote_size()
        supports_range = self._resumable()

        # تحديد نقطة البدء من الملف الجزئي الموجود
        start_byte = 0
        if os.path.exists(self.part_path):
            start_byte = os.path.getsize(self.part_path)
            if remote_size is not None and start_byte >= remote_size:
                # الملف مكتمل بالفعل، إعادة تسمية
                try:
                    shutil.move(self.part_path, self.output_path)
                    return DirectDownloadResult(
                        success=True,
                        output_path=self.output_path,
                        downloaded_bytes=start_byte,
                    )
                except OSError:
                    pass

        # إذا لم يدعم الاستئناف ولدينا جزء موجود، نبدأ من البداية
        if not supports_range and start_byte > 0:
            try:
                os.remove(self.part_path)
            except OSError:
                pass
            start_byte = 0

        headers: dict = {}
        if start_byte > 0 and supports_range:
            headers["Range"] = f"bytes={start_byte}-"

        attempt = 0
        while attempt < max_retries:
            attempt += 1
            if self._is_canceled():
                return DirectDownloadResult(
                    success=False,
                    error="تم الإلغاء",
                    downloaded_bytes=start_byte,
                )

            try:
                mode = "ab" if start_byte > 0 else "wb"
                with requests.get(
                    self.url,
                    headers=headers,
                    stream=True,
                    proxies={"http": self.proxy, "https": self.proxy} if self.proxy else None,
                    timeout=30,
                ) as resp:
                    resp.raise_for_status()

                    # التحقق من أن الخادم احترم Range
                    if start_byte > 0 and resp.status_code not in (200, 206):
                        # بدأ من البداية
                        start_byte = 0
                        headers = {}
                        mode = "wb"

                    total = remote_size or 0
                    bytes_read = start_byte
                    start_time = time.time()

                    with open(self.part_path, mode) as f:
                        for chunk in resp.iter_content(chunk_size=self.CHUNK_SIZE):
                            if self._is_canceled():
                                return DirectDownloadResult(
                                    success=False,
                                    error="تم الإلغاء",
                                    downloaded_bytes=bytes_read,
                                )
                            if chunk:
                                # بلا flush لكل قطعة: الإغلاق عند الخروج يكفي،
                                # وflush المتكرر مع8KiB كان يبطئ التنزيل.
                                f.write(chunk)
                                bytes_read += len(chunk)
                                self._throttle(bytes_read, start_time)

                                if self.progress_callback:
                                    self.progress_callback(bytes_read, total, len(chunk))

                    # نجاح: إعادة تسمية الملف الجزئي إلى النهائي
                    shutil.move(self.part_path, self.output_path)
                    return DirectDownloadResult(
                        success=True,
                        output_path=self.output_path,
                        downloaded_bytes=bytes_read,
                    )

            except (requests.RequestException, OSError) as exc:
                if attempt >= max_retries:
                    return DirectDownloadResult(
                        success=False,
                        error=str(exc),
                        downloaded_bytes=start_byte,
                    )
                # انتظار قصير قبل إعادة المحاولة
                time.sleep(2 ** attempt)

        return DirectDownloadResult(
            success=False,
            error="فشل بعد استنفاد المحاولات",
            downloaded_bytes=start_byte,
        )