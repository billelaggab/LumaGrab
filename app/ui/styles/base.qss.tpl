QMainWindow {
    background: {{bg}};
    color: {{text}};
}

QWidget {
    background: {{bg}};
    color: {{text}};
    font-size: 13px;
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
}

QPushButton#accent:hover {
    background: {{accent}};
    opacity: 0.9;
}

QLineEdit, QTextEdit, QComboBox, QSpinBox {
    background: {{surface}};
    border: 1px solid {{border}};
    border-radius: 6px;
    padding: 6px 10px;
    color: {{text}};
    selection-background-color: {{accent}};
    selection-color: {{accent_text}};
}

QListView {
    background: {{surface}};
    border: 1px solid {{border}};
    border-radius: 8px;
    outline: none;
    color: {{text}};
}

QListView::item {
    padding: 8px;
    border-bottom: 1px solid {{border}};
}

QListView::item:selected {
    background: {{accent}};
    color: {{accent_text}};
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

QHeaderView::section {
    background: {{surface}};
    border: 1px solid {{border}};
    color: {{text}};
    padding: 6px;
}

QDialog {
    background: {{bg}};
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

QSystemTrayIcon {
    /* لا يُستدعى مباشرة من QSS */
}