"""ترجمة تعارضات الجودة/معدل الإطارات إلى تنبيه يُعرض للمستخدم.

القاعدة المعتمدة في التطبيق: **الجودة أولاً، وFPS مراعاة لا قيد** —
أي أن التنبيه هنا يشرح للمستخدم مسبقاً ما سيحصل عليه فعلاً عندما
لا يتوفر الطلبان (الدقة + FPS) معاً في المصدر.
"""

from __future__ import annotations

from typing import Optional

from app.config import normalize_quality
from app.core.engine import AnalysisResult
from app.core.format_builder import QUALITY_HEIGHTS, quality_mismatch
from app.i18n.translator import Translator
from app.models.download_task import VideoKind


def quality_warning(
    analysis: Optional[AnalysisResult],
    quality: str,
    fps: Optional[int],
    translator: Translator,
    kind: Optional[VideoKind] = None,
) -> Optional[str]:
    """يُرجع نص تنبيه حين لا يتوفر الجودة وFPS المطلوبين معاً، أو None.

    * ``analysis`` — نتيجة التحليل (تحمل خريطة الدقة ← معدلات الإطارات).
    * ``quality`` — قيمة داخلية الجودة ("1080p"، "best"، "audio"...).
    * ``fps`` — المطلوب أو None (Original).
    """

    if analysis is None or kind == VideoKind.AUDIO:
        return None  # صوت فقط: لا معنى لفلتر FPS

    # يقبل نصوص الواجهة ("4K"، "Audio Only") أو القيم الداخلية
    quality = normalize_quality(quality)
    if quality == "audio":
        return None

    available = getattr(analysis, "heights_fps", None) or {}
    mismatch = quality_mismatch(available, QUALITY_HEIGHTS.get(quality), fps)
    if mismatch is None:
        return None

    if mismatch["kind"] == "fps":
        actual = max(mismatch["available"])
        return translator.tr(
            "warn.fps",
            fps=mismatch["fps"],
            height=mismatch["height"],
            actual=actual,
        )

    if mismatch["kind"] == "height":
        if mismatch["actual"] is None:
            return translator.tr("warn.height_none", requested=mismatch["requested"])
        return translator.tr(
            "warn.height",
            requested=mismatch["requested"],
            actual=mismatch["actual"],
        )

    # kind == "ignored": فلتر FPS مع جودة Best
    return translator.tr("warn.fps_ignored", fps=mismatch["fps"])
