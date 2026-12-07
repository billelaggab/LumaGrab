"""واجهة المحرك المجردة وأنواع الإدخال/الإخراج المشتركة."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Callable, Optional

from app.models.download_task import DownloadTask, ErrorInfo, VideoKind


@dataclass
class AnalyzeOptions:
    """خيارات تحليل الرابط."""

    url: str
    extract_thumbnail: bool = True
    extract_flat_playlist: bool = False


@dataclass
class AnalysisResult:
    """نتيجة تحليل الرابط."""

    url: str
    title: str
    platform: str
    kind: VideoKind
    duration: Optional[int] = None  # seconds
    thumbnail_url: Optional[str] = None
    available_heights: Optional[list[int]] = None
    available_fps: Optional[list[int]] = None
    # خريطة الدقة ← معدلات الإطارات المتاحة عندها (لرصد تعارض الجودة/FPS)
    heights_fps: Optional[dict[int, list[int]]] = None
    # معرّف قائمة التشغيل حين يكون الرابط قائمة (لربط المهام الفرعية)
    playlist_id: Optional[str] = None
    is_playlist: bool = False
    playlist_count: Optional[int] = None
    entries: Optional[list[dict]] = None  # عناصر القائمة (مختصر)
    error: Optional[str] = None  # رسالة خطأ التحليل إن فشل

    def __post_init__(self) -> None:
        if self.available_heights is None:
            self.available_heights = []
        if self.available_fps is None:
            self.available_fps = []
        if self.heights_fps is None:
            self.heights_fps = {}
        if self.entries is None:
            self.entries = []


@dataclass
class EngineHooks:
    """خطوط التعرف (hooks) للتقدم والمعالجة بعد الانتهاء."""

    progress: Callable[[dict], None]
    post: Callable[[dict], None]


@dataclass
class DownloadResult:
    """نتيجة التحميل."""

    task_id: str
    output_path: Optional[str]
    success: bool
    error: Optional[ErrorInfo] = None


class BaseEngine(ABC):
    """الواجهة المجردة لجميع محركات التحميل."""

    @abstractmethod
    def analyze(self, opts: AnalyzeOptions) -> AnalysisResult:
        """تحليل الرابط واستخراج الميتاداتا."""

    @abstractmethod
    def download(self, task: DownloadTask, hooks: EngineHooks) -> DownloadResult:
        """تنفيذ تحميل مهمة."""

    @abstractmethod
    def cancel(self) -> None:
        """إلغاء التحميل الحالي."""