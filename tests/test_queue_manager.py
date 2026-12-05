"""اختبارات مدير الطابور باستخدام محرك مزيّف (FakeEngine)."""

from __future__ import annotations

from unittest.mock import MagicMock

import pytest
from PySide6.QtWidgets import QApplication

from app.core.queue_manager import QueueManager
from app.core.settings_manager import SettingsManager
from app.models.download_task import DownloadTask, TaskState, VideoKind

# ضمان وجود QApplication لإشارات Qt
_app = QApplication.instance() or QApplication([])


class FakeEngine:
    """محرك مزيّف يحاكي التقدم والفشل والإيقاف دون شبكة."""

    def __init__(self) -> None:
        self.cancelled = False
        self.download_called = False
        self.should_fail = False
        self.should_pause = False

    def analyze(self, opts):  # type: ignore[no-untyped-def]
        from app.core.engine import AnalysisResult
        from app.models.download_task import VideoKind

        return AnalysisResult(
            url=opts.url,
            title="Fake Video",
            platform="Fake",
            kind=VideoKind.VIDEO,
        )

    def download(self, task, hooks):  # type: ignore[no-untyped-def]
        from app.core.engine import DownloadResult, EngineHooks

        self.download_called = True
        if self.should_fail:
            from app.models.download_task import ErrorInfo, ErrorKind

            return DownloadResult(
                task_id=task.id,
                output_path=None,
                success=False,
                error=ErrorInfo(
                    kind=ErrorKind.NETWORK,
                    message="شبكة غير متاحة",
                    detail="timeout",
                    retryable=True,
                ),
            )
        # إشارات التقدم الوهمي
        hooks.progress({"status": "downloading", "_percent": 100.0, "_speed": 1024, "eta": 0,
                        "downloaded_bytes": 1024, "total_bytes": 1024})
        hooks.progress({"status": "finished"})
        return DownloadResult(
            task_id=task.id,
            output_path="/fake/output.mp4",
            success=True,
        )

    def cancel(self) -> None:
        self.cancelled = True


def make_task(task_id: str, state: TaskState = TaskState.QUEUED) -> DownloadTask:
    return DownloadTask(
        id=task_id,
        url="https://example.com/video",
        title="Test",
        platform="Test",
        kind=VideoKind.VIDEO,
        state=state,
    )


def test_max_concurrent_not_exceeded():
    """لا يتجاوز عدد المهام النشطة max_concurrent أبدًا."""

    settings = SettingsManager()
    settings.settings.max_concurrent = 2
    settings.save()

    # استخدام قاعدة بيانات مؤقتة
    import tempfile
    from pathlib import Path
    from app.core.history import HistoryDB

    tmp = Path(tempfile.mkdtemp()) / "test.db"
    db = HistoryDB(tmp)

    engine_factory = lambda: FakeEngine()
    qm = QueueManager(db=db, settings_manager=settings, engine_factory=engine_factory)
    qm.start()

    # إضافة 5 مهام
    for i in range(5):
        qm.add_task(make_task(f"task-{i}"))

    # الانتظار قليلاً لبدء الجدولة
    import time
    time.sleep(0.5)

    active = sum(
        1 for t in qm.get_all_tasks()
        if t.state in (TaskState.ANALYZING, TaskState.DOWNLOADING, TaskState.PROCESSING)
    )
    assert active <= 2, f"عدد المهام النشطة ({active}) يتجاوز الحد (2)"

    qm.stop()
    db.close()


def test_transition_invalid_raises():
    """الانتقالات غير المسموحة ترفع استثناءً."""

    import tempfile
    from pathlib import Path
    from app.core.history import HistoryDB

    tmp = Path(tempfile.mkdtemp()) / "test.db"
    db = HistoryDB(tmp)
    settings = SettingsManager()
    qm = QueueManager(db=db, settings_manager=settings, engine_factory=lambda: FakeEngine())

    task = make_task("task-1")
    qm.add_task(task)

    # محاولة نقل من COMPLETED إلى DOWNLOADING (غير مسموح)
    task.state = TaskState.COMPLETED
    qm._tasks["task-1"] = task
    with pytest.raises(Exception):
        qm._transition("task-1", TaskState.DOWNLOADING)

    db.close()


def test_retry_stops_at_max_retries():
    """المحاولات تتوقف عند max_retries."""

    import tempfile
    from pathlib import Path
    from app.core.history import HistoryDB

    tmp = Path(tempfile.mkdtemp()) / "test.db"
    db = HistoryDB(tmp)
    settings = SettingsManager()
    settings.settings.max_retries = 2
    settings.save()

    # محرك يفشل دائماً
    failing_engine = FakeEngine()
    failing_engine.should_fail = True

    engine_factory = lambda: failing_engine
    qm = QueueManager(db=db, settings_manager=settings, engine_factory=engine_factory)
    qm.start()

    task = make_task("task-retry")
    qm.add_task(task)
    import time
    # معالجة أحداث Qt: محاولة أولى ثم إعادة بعد 2ث ثم إعادة بعد 5ث
    for _ in range(85):
        QApplication.processEvents()
        time.sleep(0.1)

    # بعد استنفاد المحاولات، يجب أن تكون الحالة FAILED
    final_task = qm.get_task("task-retry")
    assert final_task is not None
    assert final_task.state == TaskState.FAILED, f"الحالة المتوقعة: FAILED، الفعلية: {final_task.state}"
    # محاولتان معادتان (max_retries=2) بعد المحاولة الأولى
    assert final_task.retry_count == 2, f"عدد المحاولات المتوقع: 2، الفعلي: {final_task.retry_count}"

    qm.stop()
    db.close()


def test_remove_failed_task():
    """المهمة الفاشلة يمكن حذفها من الطابور والواجهة."""

    import tempfile
    from pathlib import Path
    from app.core.history import HistoryDB

    tmp = Path(tempfile.mkdtemp()) / "test.db"
    db = HistoryDB(tmp)
    settings = SettingsManager()
    qm = QueueManager(db=db, settings_manager=settings, engine_factory=lambda: FakeEngine())

    task = make_task("task-remove")
    qm.add_task(task)
    task.state = TaskState.FAILED
    task.error = "boom"

    removed: list[str] = []
    qm.task_removed.connect(removed.append)

    qm.remove_task("task-remove")

    assert qm.get_task("task-remove") is None
    assert removed == ["task-remove"]

    db.close()


def test_restore_in_progress_tasks():
    """استعادة المهام التي كانت جارية وقت الإغلاق إلى QUEUED."""

    import tempfile
    from pathlib import Path
    from app.core.history import HistoryDB

    tmp = Path(tempfile.mkdtemp()) / "test.db"
    db = HistoryDB(tmp)

    # إضافة مهمة بحالة DOWNLOADING
    task = make_task("task-crash", state=TaskState.DOWNLOADING)
    db.add_to_queue(task, position=1)

    # إعادة التشغيل (بدون start لتجنب الاستدعاء المزدوج لـ _restore_from_db)
    settings = SettingsManager()
    qm = QueueManager(db=db, settings_manager=settings, engine_factory=lambda: FakeEngine())
    qm._restore_from_db()
    QApplication.processEvents()
    QApplication.processEvents()

    # التحقق من خلال قاعدة البيانات مباشرة
    rows = db.get_queue()
    restored = None
    for row in rows:
        if row.id == "task-crash":
            restored = row
            break

    assert restored is not None, "المهمة غير موجودة في الطابور"
    assert restored.state == TaskState.QUEUED, f"الحالة المتوقعة: QUEUED، الفعلية: {restored.state}"

    qm.stop()
    db.close()