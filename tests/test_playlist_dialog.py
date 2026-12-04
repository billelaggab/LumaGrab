"""اختبارات نافذة اختيار عناصر قائمة التشغيل."""

import pytest
from PySide6.QtCore import Qt

from app.ui.playlist_dialog import PlaylistDialog


@pytest.fixture
def entries():
    return [
        {"title": "فيديو 1", "id": "id1", "url": "https://example.com/1", "thumbnail": None},
        {"title": "فيديو 2", "id": "id2", "url": "https://example.com/2", "thumbnail": None},
        {"title": "فيديو 3", "id": "id3", "url": "https://example.com/3", "thumbnail": None},
    ]


def test_initial_selection_all_checked(qtbot, entries):
    """جميع العناصر محددة افتراضياً."""

    dlg = PlaylistDialog(entries, None)
    qtbot.addWidget(dlg)

    for i in range(dlg.list_widget.count()):
        item = dlg.list_widget.item(i)
        assert item.checkState() == Qt.CheckState.Checked


def test_select_all_and_none(qtbot, entries):
    """أزرار تحديد الكل وإلغاء الكل تعمل بشكل صحيح."""

    dlg = PlaylistDialog(entries, None)
    qtbot.addWidget(dlg)

    # إلغاء الكل
    dlg._select_none()
    for i in range(dlg.list_widget.count()):
        assert dlg.list_widget.item(i).checkState() == Qt.CheckState.Unchecked
    assert dlg.selected_entries() == []

    # تحديد الكل
    dlg._select_all()
    for i in range(dlg.list_widget.count()):
        assert dlg.list_widget.item(i).checkState() == Qt.CheckState.Checked
    assert len(dlg.selected_entries()) == 3


def test_invert_selection(qtbot, entries):
    """زر عكس التحديد يغير حالة كل عنصر."""

    dlg = PlaylistDialog(entries, None)
    qtbot.addWidget(dlg)

    dlg._invert()
    for i in range(dlg.list_widget.count()):
        assert dlg.list_widget.item(i).checkState() == Qt.CheckState.Unchecked

    dlg._invert()
    for i in range(dlg.list_widget.count()):
        assert dlg.list_widget.item(i).checkState() == Qt.CheckState.Checked


def test_selected_entries_returns_correct_data(qtbot, entries):
    """يعيد selected_entries() فقط العناصر المحددة مع بياناتها."""

    dlg = PlaylistDialog(entries, None)
    qtbot.addWidget(dlg)

    # إلغاء تحديد العنصر الثاني
    dlg.list_widget.item(1).setCheckState(Qt.CheckState.Unchecked)

    selected = dlg.selected_entries()
    assert len(selected) == 2
    assert selected[0]["id"] == "id1"
    assert selected[1]["id"] == "id3"