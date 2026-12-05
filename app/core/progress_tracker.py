"""تجميع تقدم yt-dlp عبر ملفات الفيديو والصوت لإنتاج نسبة وسرعة مستقرتين."""

from __future__ import annotations

import time
from typing import Callable, Optional

# مدة الاحتفاظ بآخر سرعة معروفة عندما يغيب `speed` من yt-dlp (ثوانٍ)
SPEED_MEMORY_SECONDS = 3.0
# أقل فاصل زمني بين عينتي سرعة محسوبتين محليًا (ثوانٍ)
SPEED_SAMPLE_SECONDS = 0.2


class ProgressTracker:
    """يحوّل تحديثات yt-dlp الخام إلى نسبة/سرعة/حجم مجمّعة ومستقرة.

    yt-dlp يُبلّغ عن كل ملف على حدة (مسار فيديو ثم مسار صوت)، ويُرسل
    ``total_bytes`` أو ``total_bytes_estimate`` قد يتغيّر بين التحديثات.
    لذلك نجمع كل الملفات في نسبة واحدة، ونفضّل الحجم الكلي المتوقع من
    الميتاداتا (``requested_formats``) كي لا يتغيّر المقام كلما بدأ ملف
    جديد. كما نحسب السرعة محليًا عند غيابها بدل عرض ``0 KB/s``.
    """

    def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
        self._clock = clock
        self.reset()

    def reset(self) -> None:
        """يمسح كل الحالة استعدادًا لتحميل جديد."""

        self._files: dict[str, dict[str, Optional[int]]] = {}
        self._expected_total: Optional[int] = None
        self._last_speed = 0.0
        self._last_speed_at = 0.0
        self._last_bytes = 0
        self._last_time: Optional[float] = None

    # ------------------------------------------------------------------
    # التحديث
    # ------------------------------------------------------------------
    def update(self, d: dict) -> Optional[tuple[float, float, int, int, int]]:
        """يعيد ``(percent, speed, eta, downloaded, total)`` أو ``None``.

        ``None`` يعني أن التحديث لا يحمل معلومات تقدم قابلة للعرض.
        """

        status = d.get("status")
        if status not in ("downloading", "finished"):
            return None

        key = d.get("filename") or d.get("tmpfilename") or "current"
        downloaded = int(d.get("downloaded_bytes") or 0)
        final_total = d.get("total_bytes")
        estimate_total = d.get("total_bytes_estimate")
        total = final_total or estimate_total

        entry = self._files.setdefault(key, {"downloaded": 0, "total": None})
        # الحجم المُحمّل لا يتراجع أبدًا (قد يعيد yt-dlp قيمة أصغر بعد استئناف)
        if downloaded >= int(entry["downloaded"] or 0):
            entry["downloaded"] = downloaded

        if total:
            total = int(total)
            if final_total:
                # الحجم النهائي أدق من التقدير: نعتمده مباشرة
                entry["total"] = total
            else:
                # التقدير قد يتقلّب صعودًا وهبوطًا؛ نُبقي الأكبر لتفادي التراجع
                entry["total"] = max(int(entry["total"] or 0), total)

        if status == "finished":
            final = int(final_total or downloaded)
            entry["downloaded"] = final
            entry["total"] = final

        expected = self._expected_from_info(d.get("info_dict"))
        if expected:
            self._expected_total = expected

        agg_downloaded = sum(int(e["downloaded"] or 0) for e in self._files.values())
        agg_total = sum(int(e["total"] or 0) for e in self._files.values())
        if self._expected_total:
            agg_total = max(agg_total, self._expected_total)

        percent = 0.0
        if agg_total > 0:
            percent = min(100.0, 100.0 * agg_downloaded / agg_total)

        speed = self._resolve_speed(d.get("speed"), agg_downloaded)

        eta = d.get("eta")
        if eta is None and speed > 0 and agg_total > agg_downloaded:
            eta = int((agg_total - agg_downloaded) / speed)

        if status == "finished" and agg_downloaded >= agg_total:
            percent = 100.0
            speed = 0.0
            eta = 0

        return percent, float(speed), int(eta or 0), agg_downloaded, agg_total

    # ------------------------------------------------------------------
    # مساعدة داخلية
    # ------------------------------------------------------------------
    @staticmethod
    def _expected_from_info(info: Optional[dict]) -> Optional[int]:
        """يستخرج الحجم الكلي المتوقع من ميتاداتا yt-dlp إن توفّر."""

        if not isinstance(info, dict):
            return None

        total = 0
        for fmt in info.get("requested_formats") or []:
            if not isinstance(fmt, dict):
                continue
            size = fmt.get("filesize") or fmt.get("filesize_approx")
            if size:
                total += int(size)
        if total:
            return total

        size = info.get("filesize") or info.get("filesize_approx")
        return int(size) if size else None

    def _resolve_speed(self, reported, agg_downloaded: int) -> float:
        """يعيد السرعة المبلّغ عنها أو يحسبها/يحتفظ بها عند غيابها."""

        now = self._clock()
        speed = float(reported) if reported else 0.0

        if speed <= 0:
            last_time = self._last_time
            if (
                last_time is not None
                and now - last_time >= SPEED_SAMPLE_SECONDS
                and agg_downloaded >= self._last_bytes
            ):
                instant = (agg_downloaded - self._last_bytes) / (now - last_time)
                if instant > 0:
                    if self._last_speed > 0:
                        # تنعيم بسيط لتفادي التذبذب بين التحديثات
                        speed = 0.6 * self._last_speed + 0.4 * instant
                    else:
                        speed = instant

            if speed <= 0 and (now - self._last_speed_at) < SPEED_MEMORY_SECONDS:
                # لا نُظهر 0 KB/s بينما التحميل مستمر
                speed = self._last_speed

        if speed > 0:
            self._last_speed = speed
            self._last_speed_at = now

        self._last_bytes = agg_downloaded
        self._last_time = now
        return speed
