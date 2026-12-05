QMainWindow, QDialog {
    background: {{bg}};
    color: {{text}};
}

QWidget {
    color: {{text}};
    font-size: 14px;
}

QPushButton {
    background: {{surface}};
    border: 1px solid {{border}};
    border-radius: 6px;
    padding: 6px 12px;
    color: {{text}};
}

QPushButton:hover {
    border-color: {{accent}};
}

QPushButton:pressed {
    background: {{accent}};
    color: {{accent_text}};
}

QPushButton:disabled {
    color: {{text_muted}};
    border-color: {{border}};
}

QPushButton#accent {
    background: {{accent}};
    color: {{accent_text}};
    border: none;
    font-weight: 600;
    padding: 7px 18px;
}

QPushButton#accent:hover {
    border: none;
}

QPushButton#iconButton {
    background: transparent;
    border: 1px solid transparent;
    border-radius: 6px;
    padding: 0;
}

QPushButton#iconButton:hover {
    background: {{bg}};
    border-color: {{border}};
}

QLineEdit, QTextEdit, QComboBox, QSpinBox {
    background: {{surface}};
    border: 1px solid {{border}};
    border-radius: 6px;
    padding: 7px 10px;
    color: {{text}};
    selection-background-color: {{accent}};
    selection-color: {{accent_text}};
}

QLineEdit:focus, QTextEdit:focus, QComboBox:focus, QSpinBox:focus {
    border-color: {{accent}};
}

QListView {
    background: transparent;
    border: none;
    outline: none;
    color: {{text}};
}

QListView::item {
    background: transparent;
    border: none;
    padding: 0;
}

QListView::item:selected {
    background: transparent;
}

QWidget#downloadItem {
    background: {{surface}};
    border: 1px solid {{border}};
    border-radius: 10px;
}

QLabel#brand {
    font-size: 16px;
    font-weight: 700;
    color: {{text}};
}

QLabel#itemTitle {
    color: {{text}};
    font-size: 14px;
    font-weight: 600;
}

QLabel#itemTitle[state="downloading"],
QLabel#itemTitle[state="analyzing"],
QLabel#itemTitle[state="processing"] {
    color: {{text}};
}

QLabel#itemTitle[state="completed"] {
    color: {{success}};
}

QLabel#itemTitle[state="failed"] {
    color: {{error}};
}

QLabel#itemTitle[state="paused"] {
    color: {{warning}};
}

QLabel#itemTitle[state="queued"],
QLabel#itemTitle[state="canceled"] {
    color: {{text_muted}};
}

QLabel#itemMeta, QLabel#itemStats {
    color: {{text_muted}};
    font-size: 12px;
}

QProgressBar {
    border: 1px solid {{border}};
    border-radius: 6px;
    text-align: center;
    color: {{text}};
    background: {{surface}};
}

QProgressBar::chunk {
    background: {{accent}};
    border-radius: 5px;
}

QProgressBar#itemProgress {
    border: none;
    background: {{border}};
    border-radius: 3px;
}

QProgressBar#itemProgress::chunk {
    background: {{accent}};
    border-radius: 3px;
}

QProgressBar#itemProgress[tone="error"]::chunk {
    background: {{error}};
}

QProgressBar#itemProgress[tone="success"]::chunk {
    background: {{success}};
}

QProgressBar#itemProgress[tone="warning"]::chunk {
    background: {{warning}};
}

QHeaderView::section {
    background: {{surface}};
    border: 1px solid {{border}};
    color: {{text}};
    padding: 6px;
}

QLabel {
    color: {{text}};
}

QLabel#muted {
    color: {{text_muted}};
}

QGroupBox {
    border: 1px solid {{border}};
    border-radius: 8px;
    margin-top: 12px;
    padding-top: 16px;
    color: {{text}};
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 12px;
    padding: 0 6px;
    color: {{text}};
}

QToolTip {
    background: {{surface}};
    color: {{text}};
    border: 1px solid {{border}};
    padding: 4px 6px;
}
