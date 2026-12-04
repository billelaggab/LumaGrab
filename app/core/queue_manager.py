"""مدير الطابور: الجدولة، التزامن، توزيع السرعة، المحاولات، الإيقاف والاستئناف."""

from __future__ import annotations

import threading
import uuid
from typing import Callable, Optional

from PySide6.QtCore import QObject, QThread, Signal

from app.core.engine import BaseEngine, DownloadResult, EngineHooks
from app.core.history import HistoryDB
from app.core.settings_manager import SettingsManager
from app.models.download_task import (
    DownloadTask,
    ErrorInfo,
    ErrorKind,
    TaskState,
    VideoKind,
)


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
                percent = d.get("_percent", 0.0)
                speed = d.get("_speed", 0.0)
                eta = d.get("eta")
                downloaded = d.get("downloaded_bytes", 0)
                total = d.get("total_bytes") or d.get("total_bytes_estimate") or 0
                self.signals.progress.emit(
                    task.id, float(percent), float(speed),
                    int(eta) if eta else 0, int(downloaded), int(total),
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
        self._workers: dict[str, DownloadWorker] = {}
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
        self._shutdown = True
        self._running = False
        for worker in list(self._workers.values()):
            worker.request_cancel()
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
        self.db.add_to_queue(task, self._next_position())
        self.task_updated.emit(task_id)
        self._schedule()

    def cancel_task(self, task_id: str) -> None:
        task = self._get_task(task_id)
        if not task:
            return
        worker = self._workers.pop(task_id, None)
        if worker:
            worker.request_cancel()
        self._transition(task_id, TaskState.CANCELED)
        self.db.remove_from_queue(task_id)
        self.task_removed.emit(task_id)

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
        """مسح المهام المكتملة من الطابور."""

        return self.db.clear_completed()

    def retry_task(self, task_id: str) -> None:
        task = self._get_task(task_id)
        if not task or task.state not in (TaskState.FAILED, TaskState.CANCELED):
            return
        task.state = TaskState.QUEUED
        task.retry_count = 0
        task.error = None
        self.db.add_to_queue(task, self._next_position())
        self.task_updated.emit(task_id)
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
        queued = [t for t in self._tasks.values() if t.state == TaskState.QUEUED]
        if not queued:
            return None
        return min(queued, key=lambda t: t.created_at)

    def _next_position(self) -> int:
        existing = [t for t in self._tasks.values() if t.state == TaskState.QUEUED]
        return len(existing) + 1

    def _start_worker(self, task: DownloadTask) -> None:
        engine = self.engine_factory()
        worker = DownloadWorker(task, engine, self.settings)
        worker.signals.progress.connect(self._on_progress)
        worker.signals.state_changed.connect(self._on_state_changed)
        worker.signals.finished.connect(self._on_finished)
        worker.signals.failed.connect(self._on_failed)
        worker.finished.connect(lambda: self._worker_done(task.id))

        self._workers[task.id] = worker
        self._transition(task.id, TaskState.ANALYZING)
        worker.start()

    def _worker_done(self, task_id: str) -> None:
        self._workers.pop(task_id, None)
        self._schedule()

    # ------------------------------------------------------------------
    # معالجات الإشارات
    # ------------------------------------------------------------------
    def _on_progress(self, task_id, percent, speed, eta, downloaded, total) -> None:
        if self._shutdown:
            return
        task = self._get_task(task_id)
        if not task:
            return
        task.progress = percent
        task.speed = speed
        task.eta = eta
        task.downloaded_bytes = downloaded
        task.total_bytes = total
        task.updated_at = __import__("datetime").datetime.utcnow()
        self.db.update_task_state(task_id, task.state, progress=percent, speed=speed, eta=eta, downloaded_bytes=downloaded, total_bytes=total)
        self.task_updated.emit(task_id)

    def _on_state_changed(self, task_id, state_str) -> None:
        if self._shutdown:
            return
        task = self._get_task(task_id)
        if not task:
            return
        try:
            state = TaskState(state_str)
        except ValueError:
            return
        self._transition(task_id, state)

    def _on_finished(self, task_id, output_path) -> None:
        if self._shutdown:
            return
        task = self._get_task(task_id)
        if not task:
            return
        task.state = TaskState.COMPLETED
        task.output_path = output_path
        task.progress = 100.0
        task.updated_at = __import__("datetime").datetime.utcnow()
        self.db.add_to_history(task)
        self.db.remove_from_queue(task_id)
        self.task_removed.emit(task_id)
        self._schedule()

        if self._all_terminal_completed():
            self.all_completed.emit()

    def _on_failed(self, task_id, error_kind_str, error_message) -> None:
        if self._shutdown:
            return
        task = self._get_task(task_id)
        if not task:
            return
        try:
            error_kind = ErrorKind(error_kind_str)
        except ValueError:
            error_kind = ErrorKind.UNKNOWN

        task.error = error_message
        task.updated_at = __import__("datetime").datetime.utcnow()

        retryable = error_kind in (ErrorKind.NETWORK, ErrorKind.RATE_LIMITED, ErrorKind.UNKNOWN)
        if retryable and task.retry_count < self.settings.max_retries:
            task.retry_count += 1
            delay = RETRY_DELAYS[min(task.retry_count - 1, len(RETRY_DELAYS) - 1)]
            if error_kind == ErrorKind.RATE_LIMITED:
                delay *= 3
            # إعادة إلى الطابور بعد تأخير (يُستخدم QTimer في الواجهة للإيقاف المؤقت)
            # فقط إن كان الانتقال إلى QUEUED مسموح من الحالة الحالية
            if TaskState.QUEUED in self._ALLOWED_TRANSITIONS.get(task.state, set()):
                self._transition(task_id, TaskState.QUEUED, error=error_message)
                self.task_updated.emit(task_id)
            else:
                # لا يمكن إعادة الجدولة من هذه الحالة (مثلاً ANALYZING)، الانتقال مباشرة إلى FAILED
                self._transition(task_id, TaskState.FAILED, error=error_message)
        else:
            self._transition(task_id, TaskState.FAILED, error=error_message)

    # ------------------------------------------------------------------
    # مساعدة
    # ------------------------------------------------------------------
    # الانتقالات المسموحة في آلة الحالات
    _ALLOWED_TRANSITIONS = {
        TaskState.QUEUED: {TaskState.ANALYZING, TaskState.CANCELED},
        TaskState.ANALYZING: {TaskState.DOWNLOADING, TaskState.FAILED, TaskState.CANCELED},
        TaskState.DOWNLOADING: {
            TaskState.PROCESSING,
            TaskState.PAUSED,
            TaskState.FAILED,
            TaskState.CANCELED,
            TaskState.QUEUED,  # إعادة محاولة
        },
        TaskState.PROCESSING: {TaskState.COMPLETED, TaskState.FAILED, TaskState.CANCELED},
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
        task.updated_at = __import__("datetime").datetime.utcnow()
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

        tasks = self.db.get_queue()
        for task in tasks:
            self._tasks[task.id] = task
        # إعادة المهام التي كانت جارية إلى الانتظار
        restored = self.db.reset_in_progress_tasks()
        for task in restored:
            self._tasks[task.id] = task
            self.task_added.emit(task.id)

    def _on_setting_changed(self, key: str, value) -> None:
        if key == "max_concurrent":
            self._schedule()

    def _all_terminal_completed(self) -> bool:
        tasks = list(self._tasks.values())
        if not tasks:
            return False
        return all(t.state in (TaskState.COMPLETED, TaskState.CANCELED) for t in tasks)