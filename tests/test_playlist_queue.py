"""اختبارات دعم قوائم التشغيل: التوسعة إلى مهام فردية وبطاقة الرأس القابلة للطي."""

from pathlib import Path

import pytest
from PySide6.QtWidgets import QApplication

from app.core.engine import AnalysisResult
from app.core.history import HistoryDB
from app.core.playlist import expand_playlist_tasks, is_playlist_url
from app.core.settings_manager import SettingsManager
from app.core.thumbnail_cache import ThumbnailCache
from app.i18n.translator import Translator
from app.models.download_task import DownloadTask, TaskState, VideoKind
from app.ui.main_window import MainWindow
from app.ui.playlist_header import PlaylistHeader
from app.ui.theme_manager import ThemeManager

ROOT = Path(__file__).resolve().parent.parent
PLAYLIST_URL = "https://www.youtube.com/playlist?list=PLtest123"


@pytest.fixture
def app():
    return QApplication.instance() or QApplication([])


@pytest.fixture(autouse=True)
def no_thumbnail_network(monkeypatch):
    """يمنع الشبكة داخل الاختبارات: الصور المصغرة لا تُنزَّل أبداً.

    بدون هذا قد تتشبث خيوط التحميل الكسول باتصال HTTPS معلّق فيعيق الواجهة.
    """
    monkeypatch.setattr(ThumbnailCache, "download", lambda self, url, timeout=10: None)


def _entries(count: int = 5) -> list[dict]:
    return [
        {
            "title": f"حلقة {i}",
            "id": f"id{i}",
            "url": f"https://www.youtube.com/watch?v=id{i}",
            "thumbnail": f"https://i.ytimg.com/vi/id{i}/hqdefault.jpg",
        }
        for i in range(1, count + 1)
    ]


def _analysis(count: int = 5) -> AnalysisResult:
    return AnalysisResult(
        url=PLAYLIST_URL,
        title="قائمة الاختبار",
        platform="youtube",
        kind=VideoKind.VIDEO,
        playlist_id="PLtest",
        is_playlist=True,
        playlist_count=count,
        entries=_entries(count),
    )


@pytest.fixture
def window(app, tmp_path):
    """نافذة رئيسية معطولة الطابور (لا جدولة = لا تنزيل فعلي)."""

    settings_manager = SettingsManager(tmp_path / "settings.json")
    translator = Translator(ROOT / "app" / "i18n")
    db = HistoryDB(tmp_path / "queue.db")
    theme_manager = ThemeManager(
        app, ROOT / "app" / "ui" / "styles" / "base.qss.tpl"
    )
    win = MainWindow(
        app=app,
        settings_manager=settings_manager,
        translator=translator,
        db=db,
        theme_manager=theme_manager,
    )
    # منع جدولة تنزيل حقيقي داخل الاختبار
    win.queue_manager._running = False
    yield win
    win.queue_manager._running = True
    win.queue_manager.stop()


# ─────────────────────────────────────────────
# منطق التوسعة
# ─────────────────────────────────────────────
def test_is_playlist_url():
    """روابط القوائم الخالصة تُميَّز، والمزيج (فيديو + قائمة) لا."""

    assert is_playlist_url(PLAYLIST_URL)
    assert is_playlist_url("https://youtube.com/playlist?list=PLx")
    assert not is_playlist_url("https://www.youtube.com/watch?v=abc&list=PLx")
    assert not is_playlist_url("https://www.youtube.com/watch?v=abc")
    assert not is_playlist_url("")


def test_expand_creates_one_task_per_entry():
    """كل عنصر يعطي مهمة واحدة تحمل معرّف القائمة ورقمها وعنوانها."""

    tasks = expand_playlist_tasks(
        _analysis(4),
        quality="720p",
        fps=30,
        container="mp4",
        save_dir="/dl",
        subtitles=["en"],
    )
    assert len(tasks) == 4
    assert [t.playlist_index for t in tasks] == [1, 2, 3, 4]
    assert all(t.playlist_id == "PLtest" for t in tasks)
    assert all(t.playlist_title == "قائمة الاختبار" for t in tasks)
    assert [t.title for t in tasks] == ["حلقة 1", "حلقة 2", "حلقة 3", "حلقة 4"]
    assert all(t.quality == "720p" and t.fps == 30 for t in tasks)
    assert all(t.state == TaskState.QUEUED for t in tasks)
    assert all(t.thumbnail_url for t in tasks)
    assert all(t.url.startswith("https://www.youtube.com/watch?v=") for t in tasks)


def test_expand_skips_non_playlists():
    """نتيجة تحليل فيديو عادي لا تُوسَّع."""

    single = AnalysisResult(
        url="https://www.youtube.com/watch?v=x",
        title="فيديو",
        platform="youtube",
        kind=VideoKind.VIDEO,
    )
    assert expand_playlist_tasks(
        single, quality="best", fps=None, container="mp4", save_dir=""
    ) == []


# ─────────────────────────────────────────────
# الواجهة: بطاقة الرأس والطي
# ─────────────────────────────────────────────
def test_expand_replaces_card_with_header_and_children(window):
    """بطاقة التحليل تختفي ويحل محلها رأس قائمة ثم بطاقات الحلقات بالترتيب."""

    placeholder_id = window.queue_manager.add_task(
        DownloadTask(
            id="",
            url=PLAYLIST_URL,
            title=PLAYLIST_URL,
            platform="",
            kind=VideoKind.VIDEO,
            quality="720p",
            container="mp4",
            save_dir="",
            state=TaskState.ANALYZING,
        )
    )
    assert window.list_widget.count() == 1

    window._expand_playlist(_analysis(5), placeholder_id)

    # بطاقة التحليل القديمة أُزيلت
    assert window.queue_manager.get_task(placeholder_id) is None
    # رأس + 5 أبناء
    assert window.list_widget.count() == 6
    assert len(window.item_widgets) == 5

    header_item = window.playlist_headers["PLtest"]
    assert window.list_widget.row(header_item) == 0
    assert isinstance(window.list_widget.itemWidget(header_item), PlaylistHeader)

    # الأبناء مرتّبون تحت الرأس بترتيب القائمة
    for i in range(5):
        li = window.list_widget.item(i + 1)
        widget = window.list_widget.itemWidget(li)
        assert widget.task.playlist_index == i + 1
        assert widget.task.playlist_id == "PLtest"

    # خصائص الرأس
    header = window.playlist_widgets["PLtest"]
    assert header.expanded
    assert "5" in header.meta_label.text()
    assert any(t._url for t in header.tiles)  # فسيفساء مملوءة بالصور


def test_header_toggles_children_visibility(window):
    """زر الرأس يخفي/يكشف صفوف الأبناء ويحدّث سهم الطي."""

    placeholder_id = window.queue_manager.add_task(
        DownloadTask(
            id="",
            url=PLAYLIST_URL,
            title=PLAYLIST_URL,
            platform="",
            kind=VideoKind.VIDEO,
            state=TaskState.ANALYZING,
        )
    )
    window._expand_playlist(_analysis(4), placeholder_id)
    header = window.playlist_widgets["PLtest"]
    child_items = [window.task_widgets[c] for c in window.playlist_children["PLtest"]]
    assert not any(li.isHidden() for li in child_items)

    # طي
    window._on_playlist_toggle("PLtest")
    assert not header.expanded
    assert all(li.isHidden() for li in child_items)

    # كشف
    window._on_playlist_toggle("PLtest")
    assert header.expanded
    assert not any(li.isHidden() for li in child_items)


def test_header_aggregate_progress(window):
    """تقدّم الرأس الإجمالي يتبع حالات الأبناء (مكتمل/فاشل/النسبة)."""

    qm = window.queue_manager
    placeholder_id = qm.add_task(
        DownloadTask(
            id="",
            url=PLAYLIST_URL,
            title=PLAYLIST_URL,
            platform="",
            kind=VideoKind.VIDEO,
            state=TaskState.ANALYZING,
        )
    )
    window._expand_playlist(_analysis(4), placeholder_id)
    children = window.playlist_children["PLtest"]

    # إنهاء أول مهمة عبر آلة الحالات الحقيقية
    tid = children[0]
    for state in (
        TaskState.ANALYZING,
        TaskState.DOWNLOADING,
        TaskState.PROCESSING,
        TaskState.COMPLETED,
    ):
        qm._transition(tid, state)

    header = window.playlist_widgets["PLtest"]
    text = header.meta_label.text()
    assert "1/4" in text
    assert header.progress.bar.value() == 25  # 100/4

    # فشل الثانية
    qm._transition(children[1], TaskState.ANALYZING)
    qm._transition(children[1], TaskState.FAILED, error="boom")
    assert "1 failed" in header.meta_label.text()


def test_header_removed_when_children_removed(window):
    """حذف كل الأبناء يزيل بطاقة الرأس ويفرغ الطابور."""

    qm = window.queue_manager
    placeholder_id = qm.add_task(
        DownloadTask(
            id="",
            url=PLAYLIST_URL,
            title=PLAYLIST_URL,
            platform="",
            kind=VideoKind.VIDEO,
            state=TaskState.ANALYZING,
        )
    )
    window._expand_playlist(_analysis(3), placeholder_id)
    children = list(window.playlist_children["PLtest"])
    assert window.list_widget.count() == 4

    for cid in children:
        qm.remove_task(cid)

    assert "PLtest" not in window.playlist_widgets
    assert window.list_widget.count() == 0
    assert not window.task_widgets


def test_collapsed_new_child_stays_hidden(window):
    """طفل جديد يُضاف لقائمة مطوية يبقى مخفياً حتى يُكشف الرأس."""

    qm = window.queue_manager
    placeholder_id = qm.add_task(
        DownloadTask(
            id="",
            url=PLAYLIST_URL,
            title=PLAYLIST_URL,
            platform="",
            kind=VideoKind.VIDEO,
            state=TaskState.ANALYZING,
        )
    )
    window._expand_playlist(_analysis(2), placeholder_id)
    window._on_playlist_toggle("PLtest")

    extra = DownloadTask(
        id="",
        url="https://www.youtube.com/watch?v=extra",
        title="طفل إضافي",
        platform="youtube",
        kind=VideoKind.VIDEO,
        playlist_id="PLtest",
        playlist_index=3,
        playlist_title="قائمة الاختبار",
        state=TaskState.QUEUED,
    )
    qm.add_task(extra)

    children = window.playlist_children["PLtest"]
    assert len(children) == 3
    assert window.task_widgets[children[-1]].isHidden()
