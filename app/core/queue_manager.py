"""مدير الطابور: الجدولة، التزامن، توزيع السرعة، المحاولات، الإيقاف والاستئناف."""

from __future__ import annotations

import atexit
import threading
import time
import uuid
from typing import Callable, Optional

from PySide6.QtCore import QObject, QThread, QTimer, Signal

from app.core.engine import BaseEngine, DownloadResult, EngineHooks
from app.core.history import HistoryDB
from app.core.settings_manager import SettingsManager
from app.models.app_settings import AppSettings
from app.models.download_task import (
    DownloadTask,
    ErrorInfo,
    ErrorKind,
    TaskState,
)
from app.utils.timeutil import utcnow


RETRY_DELAYS = [2, 5, 10, 30, 60]  # ثوانٍ


class WorkerSignals(QObject):
    """إشارات العامل (تُرسل من خيط العامل إلى واجهة المستخدم)."""

    progress = Signal(str, float, float, int, int, int)  # task_id, percent, speed, eta, downloaded, total
    state_changed = Signal(str, str)  # task_id, state
    finished = Signal(str, str)  # task_id, output_path
    failed = Signal(str, str, str)  # task_id, error_kind, error_message


class DownloadWorker(QThread):
    """خيط تنفيذي لمهمة تحميل واحدة."""

    def __init__(
        self,
        task: DownloadTask,
        engine: BaseEngine,
        settings: AppSettings,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.task = task
        self.engine = engine
        self.settings = settings
        self.signals = WorkerSignals()
        self._cancel_requested = False

    def run(self) -> None:
        """ينفذ التحميل في خيط منفصل."""

        task = self.task

        #uble: أرسل DOWNLOADING عندما يبدأ التحميل الفعلي
        _downloading_emitted = False

        def progress_hook(d: dict) -> None:
            nonlocal _downloading_emitted
            if d.get("status") == "downloading":
                if not _downloading_emitted:
                    _downloading_emitted = True
                    self.signals.state_changed.emit(task.id, TaskState.DOWNLOADING.value)
                percent = d.get("_percent")
                downloaded = int(d.get("downloaded_bytes") or 0)
                total = int(d.get("total_bytes") or 0)
                if percent is None:
                    # بعض المحركات لا ترسل النسبة؛ نحسبها من الحجمين
                    percent = (100.0 * downloaded / total) if total else 0.0
                speed = d.get("speed") or d.get("_speed") or 0.0
                eta = d.get("eta")
                self.signals.progress.emit(
                    task.id, float(percent), float(speed),
                    int(eta) if eta else 0, downloaded, total,
                )
            # عند "finished" لا نرسل state_changed؛ سينتقل إلى COMPLETED عبر إشارة finished

        def post_hook(d: dict) -> None:
            pass  # يمكن توسيعه لمعالجة ما بعد الانتهاء

        hooks = EngineHooks(progress=progress_hook, post=post_hook)

        try:
            result: DownloadResult = self.engine.download(task, hooks)
        except Exception as exc:  # pragma: no cover
            result = DownloadResult(
                task_id=task.id,
                output_path=None,
                success=False,
                error=ErrorInfo(
                    kind=ErrorKind.UNKNOWN,
                    message=str(exc),
                    detail=str(exc),
                    retryable=True,
                ),
            )

        if result.success:
            self.signals.state_changed.emit(task.id, TaskState.PROCESSING.value)
            self.signals.state_changed.emit(task.id, TaskState.COMPLETED.value)
            self.signals.finished.emit(task.id, result.output_path or "")
        else:
            err = result.error or ErrorInfo(
                kind=ErrorKind.UNKNOWN,
                message="خطأ غير معروف",
                detail="",
                retryable=True,
            )
            self.signals.failed.emit(task.id, err.kind.value, err.message)
            # _on_failed سيتولى الانتقال إلى FAILED

    def request_cancel(self) -> None:
        self._cancel_requested = True
        self.engine.cancel()


def _join_on_exit(workers: set[DownloadWorker]) -> None:
    """ينضم إلى عمال ما زالوا يعملين عند نهاية المفسّر قبل تدمير كائناتهم.

    تُسجَّل عبر atexit لأن مراجع الوحدات تُمسح بعد تشغيل مسجّلات atexit؛
    بدون هذا الانضمام قد يُدمَّر QThread وهو ما زال يعمل فتظهر رسالة
    «QThread: Destroyed while thread is still running».
    """

    def join_leftovers() -> None:
        for worker in workers:
            try:
                worker.wait(10000)
            except RuntimeError:
                pass

    atexit.register(join_leftovers)


class QueueManager(QObject):
    """يدير طابور التحميلات والتزامن والحالة."""

    task_added = Signal(str)  # task_id
    task_removed = Signal(str)  # task_id
    task_updated = Signal(str)  # task_id
    queue_empty = Signal()
    all_completed = Signal()

    def __init__(
        self,
        db: HistoryDB,
        settings_manager: SettingsManager,
        engine_factory: Callable[[], BaseEngine],
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.db = db
        self.settings_manager = settings_manager
        self.settings = settings_manager.settings
        self.engine_factory = engine_factory

        self._tasks: dict[str, DownloadTask] = {}
        # العامل الحالي لكل مهمة (لتمييز الإشارات القديمة)
        self._workers: dict[str, DownloadWorker] = {}
        # كل العوامل الحيّة (حتى القديمة التي استُبدلت) لتفادي تدمير QThread أثناء عمله
        self._live_workers: set[DownloadWorker] = set()
        # مهام تنتظر تأخير إعادة المحاولة؛ لا تُجدول قبل انتهاء التأخير
        self._retry_pending: set[str] = set()
        # آخر حفظ لتقدّم كل مهمة في القاعدة (تخفيف الكتابات المتكررة)
        self._last_persist: dict[str, float] = {}
        self._lock = threading.Lock()
        self._running = False
        self._shutdown = False

        # ربط الإعدادات
        settings_manager.add_listener(self._on_setting_changed)

    # ------------------------------------------------------------------
    # البدء والإيقاف
    # ------------------------------------------------------------------
    def start(self) -> None:
        self._running = True
        self._restore_from_db()
        self._schedule()

    def stop(self) -> None:
        if self._shutdown:
            return
        self._shutdown = True
        self._running = False
        self._retry_pending.clear()
        for worker in list(self._live_workers):
            worker.request_cancel()
        # مهلة قصيرة لإنهاء الخيوط قبل إغلاق قاعدة البيانات
        still_running: set[DownloadWorker] = set()
        for worker in list(self._live_workers):
            try:
                if not worker.wait(5000):
                    # نُبقي مرجعاً حيّاً حتى لا يُدمَّر QThread أثناء عمله
                    still_running.add(worker)
            except RuntimeError:
                pass
        self._live_workers = still_running
        if still_running:
            _join_on_exit(still_running)
        self._workers.clear()
        self.db.close()

    # ------------------------------------------------------------------
    # إضافة مهام
    # ------------------------------------------------------------------
    def add_task(self, task: DownloadTask) -> str:
        """إضافة مهمة إلى الطابور وإرجاع معرفها."""

        if not task.id:
            task.id = str(uuid.uuid4())

        position = self._next_position()
        self._tasks[task.id] = task
        self.db.add_to_queue(task, position)

        self.task_added.emit(task.id)
        self._schedule()
        return task.id

    def add_tasks(self, tasks: list[DownloadTask]) -> list[str]:
        """إضافة دفعات من المهام."""

        ids = []
        for task in tasks:
            ids.append(self.add_task(task))
        return ids

    def complete_analysis(self, task_id: str, **fields) -> bool:
        """يُنهي تحليلًا خارجيًا ناجحًا: يحدّث بيانات المهمة ثم يعيدها إلى
        الطابور ليبدأ التحميل. يُرجع False إن لم تكن المهمة قيد التحليل
        (حُذفت أو أُلغيت أثناء التحليل)."""

        task = self._get_task(task_id)
        if task is None or task.state != TaskState.ANALYZING:
            return False
        self._transition(task_id, TaskState.QUEUED, **fields)
        self._schedule()
        return True

    def fail_analysis(self, task_id: str, error: str) -> bool:
        """يُنهي تحليلًا خارجيًا فاشلًا بحالة FAILED (تظهر بطاقة حمراء)."""

        task = self._get_task(task_id)
        if task is None or task.state != TaskState.ANALYZING:
            return False
        self._transition(task_id, TaskState.FAILED, error=error)
        return True

    # ------------------------------------------------------------------
    # التحكم في المهام
    # ------------------------------------------------------------------
    def pause_task(self, task_id: str) -> None:
        task = self._get_task(task_id)
        if not task or task.state not in (TaskState.DOWNLOADING, TaskState.ANALYZING, TaskState.PROCESSING):
            return
        worker = self._workers.get(task_id)
        if worker:
            worker.request_cancel()
        self._transition(task_id, TaskState.PAUSED)

    def resume_task(self, task_id: str) -> None:
        task = self._get_task(task_id)
        if not task or task.state != TaskState.PAUSED:
            return
        task.state = TaskState.QUEUED
        task.retry_count = 0
        task.error = None
        task.speed = 0.0
        task.updated_at = utcnow()
        self._retry_pending.discard(task_id)
        self.db.add_to_queue(task, self._next_position())
        self.task_updated.emit(task_id)
        self._schedule()

    def cancel_task(self, task_id: str) -> None:
        task = self._get_task(task_id)
        if not task:
            return
        self._retry_pending.discard(task_id)
        # لا نُزيل العامل من _workers الآن: نتركه حتى ينتهي فعلياً في _worker_done
        # حتى تبقى الإشارات المتأخرة معروفة ومُتجاهلة بأمان.
        worker = self._workers.get(task_id)
        if worker:
            worker.request_cancel()
        self._transition(task_id, TaskState.CANCELED)
        self.db.remove_from_queue(task_id)
        # إزالة من الذاكرة حتى لا تتراكم المهام الملغاة
        self._tasks.pop(task_id, None)
        self._last_persist.pop(task_id, None)
        self.task_removed.emit(task_id)
        self._schedule()

    def pause_all(self) -> None:
        """إيقاف جميع المهام الجارية."""

        for task in list(self._tasks.values()):
            if task.state in (TaskState.DOWNLOADING, TaskState.ANALYZING, TaskState.PROCESSING):
                self.pause_task(task.id)

    def resume_all(self) -> None:
        """استئناف جميع المهام المتوقفة."""

        for task in list(self._tasks.values()):
            if task.state == TaskState.PAUSED:
                self.resume_task(task.id)

    def clear_completed(self) -> int:
        """مسح المهام المكتملة من الطابور والواجهة."""

        removed = [
            task_id
            for task_id, task in self._tasks.items()
            if task.state == TaskState.COMPLETED
        ]
        for task_id in removed:
            self._tasks.pop(task_id, None)
            self._last_persist.pop(task_id, None)
            self.db.remove_from_queue(task_id)
            self.task_removed.emit(task_id)
        self.db.clear_completed()
        return len(removed)

    def retry_task(self, task_id: str) -> None:
        task = self._get_task(task_id)
        if not task or task.state not in (TaskState.FAILED, TaskState.CANCELED):
            return
        task.state = TaskState.QUEUED
        task.retry_count = 0
        task.error = None
        task.speed = 0.0
        task.updated_at = utcnow()
        self._retry_pending.discard(task_id)
        self.db.add_to_queue(task, self._next_position())
        self.task_updated.emit(task_id)
        self._schedule()

    def remove_task(self, task_id: str) -> None:
        """يحذف مهمة من الطابور والواجهة (للمهام المنتهية أو الملغاة)."""

        task = self._get_task(task_id)
        if not task:
            return

        # مهمة ما زالت حيّة: نُلغيها أولًا (cancel_task تُزيلها وتُصدر task_removed)
        if task.state in (
            TaskState.QUEUED,
            TaskState.ANALYZING,
            TaskState.DOWNLOADING,
            TaskState.PROCESSING,
            TaskState.PAUSED,
        ):
            self.cancel_task(task_id)
            return

        self._tasks.pop(task_id, None)
        self._retry_pending.discard(task_id)
        self._last_persist.pop(task_id, None)
        self.db.remove_from_queue(task_id)
        self.task_removed.emit(task_id)
        self._schedule()

    # ------------------------------------------------------------------
    # الجدولة الداخلية
    # ------------------------------------------------------------------
    def _schedule(self) -> None:
        if self._shutdown or not self._running:
            return

        with self._lock:
            active = sum(
                1 for t in self._tasks.values()
                if t.state in (TaskState.ANALYZING, TaskState.DOWNLOADING, TaskState.PROCESSING)
            )
            max_conc = max(1, self.settings.max_concurrent)

            while active < max_conc:
                task = self._next_queued()
                if task is None:
                    break
                self._start_worker(task)
                active += 1

        if not any(
            t.state in (TaskState.QUEUED, TaskState.ANALYZING, TaskState.DOWNLOADING, TaskState.PROCESSING, TaskState.PAUSED)
            for t in self._tasks.values()
        ):
            self.queue_empty.emit()

    def _next_queued(self) -> Optional[DownloadTask]:
        queued = [
            t
            for t in self._tasks.values()
            if t.state == TaskState.QUEUED and t.id not in self._retry_pending
        ]
        if not queued:
            return None
        return min(queued, key=lambda t: t.created_at)

    def _next_position(self) -> int:
        existing = [t for t in self._tasks.values() if t.state == TaskState.QUEUED]
        return len(existing) + 1

    def _start_worker(self, task: DownloadTask) -> None:
        engine = self.engine_factory()
        # حقن الإعدادات في المحرك إن كان يدعمها (مثل YtDlpEngine)
        try:
            engine.settings = self.settings
        except AttributeError:
            pass
        # توزيع حد السرعة الإجمالي على التحميلات المتزامنة
        try:
            limit_kbps = max(0, int(self.settings.speed_limit_kbps))
            slots = max(1, int(self.settings.max_concurrent))
            engine.per_task_ratelimit = (limit_kbps * 1024) // slots if limit_kbps else 0
        except AttributeError:
            pass
        worker = DownloadWorker(task, engine, self.settings)
        # نمرّر هوية العامل مع كل إشارة لنتجاهل أحداث العامل القديم
        # (مثلاً بعد إيقاف مؤقت ثم استئناف سريع قبل انتهاء العامل الأول).
        worker.signals.progress.connect(
            lambda *args, w=worker: self._on_progress(*args, worker=w)
        )
        worker.signals.state_changed.connect(
            lambda *args, w=worker: self._on_state_changed(*args, worker=w)
        )
        worker.signals.finished.connect(
            lambda *args, w=worker: self._on_finished(*args, worker=w)
        )
        worker.signals.failed.connect(
            lambda *args, w=worker: self._on_failed(*args, worker=w)
        )
        worker.finished.connect(lambda w=worker: self._worker_done(task.id, w))

        self._live_workers.add(worker)
        self._workers[task.id] = worker
        self._transition(task.id, TaskState.ANALYZING)
        worker.start()

    def _worker_done(self, task_id: str, worker: DownloadWorker) -> None:
        # لا تحذف عاملاً أحدث بدأ بعد استئناف المهمة
        if self._workers.get(task_id) is worker:
            self._workers.pop(task_id, None)
        self._live_workers.discard(worker)
        self._schedule()

    # ------------------------------------------------------------------
    # معالجات الإشارات
    # ------------------------------------------------------------------
    def _is_stale(self, task_id: str, worker) -> bool:
        """يتحقق أن الإشارة صادرة من العامل الحالي للمهمة."""

        return worker is not None and self._workers.get(task_id) is not worker

    def _on_progress(
        self, task_id, percent, speed, eta, downloaded, total, worker=None
    ) -> None:
        if self._shutdown or self._is_stale(task_id, worker):
            return
        task = self._get_task(task_id)
        if not task:
            return
        # تجاهل تحديثات ما بعد الإيقاف/الإلغاء (قد تصل متأخرة من العامل)
        if task.state in (TaskState.PAUSED, TaskState.CANCELED, TaskState.COMPLETED):
            return
        task.progress = percent
        task.speed = speed
        task.eta = eta
        task.downloaded_bytes = downloaded
        task.total_bytes = total
        task.updated_at = utcnow()
        # حفظ مُخفَّض في القاعدة: كل حدث تقدّم (~50/ثانية) يستدعي الكتابة
        # فيُثقل الخيط الرئيسي بلا داعٍ. الكتابة الآن كل ~700ms أو عند
        # اكتمال النسبة؛ الواجهة تتحدّث عبر الإشارة في كل حدث (خفيفة)،
        # وانتقالات الحالة تُحفظ عبر _transition دائماً فلا يضيع شيء.
        now = time.monotonic()
        if percent >= 100 or now - self._last_persist.get(task_id, 0.0) >= 0.7:
            self._last_persist[task_id] = now
            self.db.update_task_state(
                task_id,
                task.state,
                progress=percent,
                speed=speed,
                eta=eta,
                downloaded_bytes=downloaded,
                total_bytes=total,
            )
        self.task_updated.emit(task_id)

    def _on_state_changed(self, task_id, state_str, worker=None) -> None:
        if self._shutdown or self._is_stale(task_id, worker):
            return
        task = self._get_task(task_id)
        if not task:
            return
        try:
            state = TaskState(state_str)
        except ValueError:
            return
        # تجاهل الأحداث المتأخرة بعد إيقاف/إلغاء المستخدم بدل رفع استثناء
        if task.state in (TaskState.PAUSED, TaskState.CANCELED) and state in (
            TaskState.ANALYZING,
            TaskState.DOWNLOADING,
            TaskState.PROCESSING,
        ):
            return
        try:
            self._transition(task_id, state)
        except ValueError:
            # انتقال غير مسموح من عامل قديم؛ لا نُسقط التطبيق
            return

    def _on_finished(self, task_id, output_path, worker=None) -> None:
        if self._shutdown or self._is_stale(task_id, worker):
            return
        task = self._get_task(task_id)
        if not task:
            return
        # إذا أوقف/ألغى المستخدم المهمة أثناء اكتمالها، احترم اختياره
        if task.state in (TaskState.PAUSED, TaskState.CANCELED):
            return
        task.state = TaskState.COMPLETED
        task.output_path = output_path
        task.progress = 100.0
        task.speed = 0.0
        task.eta = 0
        task.updated_at = utcnow()
        self.db.add_to_history(task)
        self.db.remove_from_queue(task_id)
        # نُبقي المهمة في القائمة لعرض أزرار فتح الملف/المجلد
        self.task_updated.emit(task_id)
        self._schedule()

        if self._all_terminal_completed():
            self.all_completed.emit()

    def _on_failed(self, task_id, error_kind_str, error_message, worker=None) -> None:
        if self._shutdown or self._is_stale(task_id, worker):
            return
        task = self._get_task(task_id)
        if not task:
            return
        # فشل ناتج عن إيقاف/إلغاء المستخدم: لا إعادة محاولة
        if task.state in (TaskState.PAUSED, TaskState.CANCELED):
            return
        try:
            error_kind = ErrorKind(error_kind_str)
        except ValueError:
            error_kind = ErrorKind.UNKNOWN

        task.error = error_message
        task.updated_at = utcnow()

        retryable = error_kind in (ErrorKind.NETWORK, ErrorKind.RATE_LIMITED, ErrorKind.UNKNOWN)
        if retryable and task.retry_count < self.settings.max_retries:
            task.retry_count += 1
            delay = RETRY_DELAYS[min(task.retry_count - 1, len(RETRY_DELAYS) - 1)]
            if error_kind == ErrorKind.RATE_LIMITED:
                delay *= 3
            # فقط إن أمكن إعادة المهمة إلى QUEUED (مباشرة أو عبر FAILED)
            if self._queue_for_retry(task_id, error_message):
                self.task_updated.emit(task_id)
                # احترام تأخير إعادة المحاولة: نمنع الجدولة حتى ينتهي التأخير
                self._retry_pending.add(task_id)
                QTimer.singleShot(
                    int(delay * 1000), lambda tid=task_id: self._retry_ready(tid)
                )
            else:
                self._transition(task_id, TaskState.FAILED, error=error_message)
        else:
            self._transition(task_id, TaskState.FAILED, error=error_message)

    def _queue_for_retry(self, task_id: str, error_message: str) -> bool:
        """يعيد المهمة إلى QUEUED إن كان ذلك ممكناً في آلة الحالات."""

        task = self._get_task(task_id)
        if task is None:
            return False
        # فشل أثناء التحليل: نمرّ عبر FAILED أولاً ليظهر الخطأ للمستخدم
        # (حتى مع سماح آلة الحالات بالانتقال المباشر إلى QUEUED)
        if task.state == TaskState.ANALYZING:
            try:
                self._transition(task_id, TaskState.FAILED, error=error_message)
                self._transition(task_id, TaskState.QUEUED, error=error_message)
            except ValueError:
                return False
            return True
        if TaskState.QUEUED not in self._ALLOWED_TRANSITIONS.get(task.state, set()):
            return False
        try:
            self._transition(task_id, TaskState.QUEUED, error=error_message)
        except ValueError:
            return False
        return True

    def _retry_ready(self, task_id: str) -> None:
        """ينتهي تأخير إعادة المحاولة فتُصبح المهمة قابلة للجدولة."""

        self._retry_pending.discard(task_id)
        if not self._shutdown:
            self._schedule()

    # ------------------------------------------------------------------
    # مساعدة
    # ------------------------------------------------------------------
    # الانتقالات المسموحة في آلة الحالات
    _ALLOWED_TRANSITIONS = {
        TaskState.QUEUED: {TaskState.ANALYZING, TaskState.CANCELED},
        TaskState.ANALYZING: {
            TaskState.QUEUED,  # انتهى تحليل خارجي ناجح → جاهزة للتحميل
            TaskState.DOWNLOADING,
            TaskState.FAILED,
            TaskState.CANCELED,
            TaskState.PAUSED,
        },
        TaskState.DOWNLOADING: {
            TaskState.PROCESSING,
            TaskState.PAUSED,
            TaskState.FAILED,
            TaskState.CANCELED,
            TaskState.QUEUED,  # إعادة محاولة
        },
        TaskState.PROCESSING: {
            TaskState.COMPLETED,
            TaskState.FAILED,
            TaskState.CANCELED,
            TaskState.PAUSED,
        },
        TaskState.PAUSED: {TaskState.QUEUED, TaskState.CANCELED},
        TaskState.FAILED: {TaskState.QUEUED},  # إعادة يدوية
        TaskState.COMPLETED: set(),  # حالة نهائية
        TaskState.CANCELED: set(),  # حالة نهائية
    }

    def _transition(self, task_id: str, state: TaskState, **fields) -> None:
        task = self._get_task(task_id)
        if not task:
            return
        current = task.state
        # CANCELED يمكن الوصول إليها من أي حالة غير نهائية
        if state != TaskState.CANCELED:
            allowed = self._ALLOWED_TRANSITIONS.get(current, set())
            if state not in allowed:
                raise ValueError(
                    f"انتقال غير مسموح من {current.value} إلى {state.value} للمهمة {task_id}"
                )
        task.state = state
        task.updated_at = utcnow()
        # نضمن حفظ عدّاد المحاولات في قاعدة البيانات ولو لم يُمرَّر صراحةً
        fields.setdefault("retry_count", task.retry_count)
        for key, value in fields.items():
            if hasattr(task, key):
                setattr(task, key, value)
        self.db.update_task_state(task_id, state, **fields)
        self.task_updated.emit(task_id)

    def _get_task(self, task_id: str) -> Optional[DownloadTask]:
        return self._tasks.get(task_id)

    def get_task(self, task_id: str) -> Optional[DownloadTask]:
        return self._get_task(task_id)

    def get_all_tasks(self) -> list[DownloadTask]:
        return list(self._tasks.values())

    def _restore_from_db(self) -> None:
        """استعادة المهام من قاعدة البيانات عند التشغيل."""

        # أولاً إعادة المهام الجارية (تحت الإغلاق السابق) إلى QUEUED
        self.db.reset_in_progress_tasks()
        # ثم جلب الحالة النهائية لكل المهام (بما فيها المستعادة)
        for task in self.db.get_queue():
            self._tasks[task.id] = task
            self.task_added.emit(task.id)

    def _on_setting_changed(self, key: str, value) -> None:
        if key == "max_concurrent":
            self._schedule()

    def _all_terminal_completed(self) -> bool:
        tasks = list(self._tasks.values())
        if not tasks:
            return False
        if not any(t.state == TaskState.COMPLETED for t in tasks):
            return False
        return all(t.state in (TaskState.COMPLETED, TaskState.CANCELED) for t in tasks)
