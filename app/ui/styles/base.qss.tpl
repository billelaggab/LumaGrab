/* ============================================================
   LumaGrab — Base QSS Template
   Token-driven, light/dark aware, 4px grid spacing
   ============================================================ */

/* ──────────────────────────────────────────────
   Global / Window
   ────────────────────────────────────────────── */
QMainWindow, QDialog {
    background: {{bg}};
    color: {{text}};
}

QWidget {
    color: {{text}};
    font-size: {{typo_base}}px;
    font-family: {{typo_family}};
}

/* ──────────────────────────────────────────────
   Buttons
   ────────────────────────────────────────────── */

/* Primary / Accent button */
QPushButton#accent,
QPushButton[accent="true"] {
    background: {{accent}};
    color: {{accent_text}};
    border: none;
    border-radius: {{radius_md}}px;
    padding: {{spacing_sm}}px {{spacing_lg}}px;
    font-size: {{typo_base}}px;
    font-weight: {{typo_weight_medium}};
    min-height: {{btn_height}}px;
    height: {{btn_height}}px;
}

QPushButton#accent:hover,
QPushButton[accent="true"]:hover {
    background: {{accent_hover}};
    color: {{accent_text}};
}

QPushButton#accent:pressed,
QPushButton[accent="true"]:pressed {
    background: {{accent_pressed}};
    padding-top: {{spacing_sm_plus}}px;
    padding-bottom: {{spacing_sm_minus}}px;
}

QPushButton#accent:focus,
QPushButton[accent="true"]:focus {
    border-color: {{border_focus}};
    color: {{accent}};
}

QPushButton#accent:disabled,
QPushButton[accent="true"]:disabled {
    background: {{surface_hover}};
    color: {{text_muted}};
}

/* Secondary button (default) */
QPushButton {
    background: {{surface}};
    color: {{text}};
    border: 1px solid {{border}};
    border-radius: {{radius_md}}px;
    padding: {{spacing_sm}}px {{spacing_md}}px;
    font-size: {{typo_base}}px;
    font-weight: {{typo_weight_normal}};
    min-height: {{btn_height}}px;
    height: {{btn_height}}px;
}

QPushButton:hover {
    background: {{surface_hover}};
    border-color: {{accent}};
    color: {{accent}};
}

QPushButton:pressed {
    background: {{surface_hover}};
    border-color: {{accent_pressed}};
    color: {{accent_pressed}};
    padding-top: {{spacing_sm_plus}}px;
    padding-bottom: {{spacing_sm_minus}}px;
}

QPushButton:focus {
    border-color: {{border_focus}};
    color: {{accent}};
}

QPushButton:disabled {
    background: {{surface}};
    color: {{text_muted}};
    border-color: {{border_subtle}};
}

/* Icon button (toolbar actions) */
QPushButton#iconButton {
    background: transparent;
    border: 1px solid transparent;
    border-radius: {{radius_md}}px;
    padding: {{spacing_xs}}px;
    min-width: {{icon_btn_size}}px;
    min-height: {{icon_btn_size}}px;
}

QPushButton#iconButton:hover {
    background: {{surface_hover}};
    border-color: {{border}};
}

QPushButton#iconButton:pressed {
    background: {{surface_hover}};
}

QPushButton#iconButton:focus {
    border-color: {{border_focus}};
    color: {{accent}};
}

QPushButton#iconButton:disabled {
    color: {{text_muted}};
}

/* ──────────────────────────────────────────────
   Inputs: LineEdit, ComboBox, SpinBox, TextEdit
   ────────────────────────────────────────────── */
QLineEdit, QTextEdit, QComboBox, QSpinBox, QDoubleSpinBox {
    background: {{surface}};
    color: {{text}};
    border: 1px solid {{border}};
    border-radius: {{radius_md}}px;
    padding: {{spacing_sm}}px {{spacing_md}}px;
    font-size: {{typo_base}}px;
    selection-background-color: {{accent}};
    selection-color: {{accent_text}};
    min-height: {{input_height}}px;
    height: {{input_height}}px;
}

QLineEdit:hover, QTextEdit:hover, QComboBox:hover, QSpinBox:hover, QDoubleSpinBox:hover {
    border-color: {{accent}};
}

QLineEdit:focus, QTextEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus {
    border-color: {{border_focus}};
    outline: none;
    padding-left: {{input_focus_pad}}px;
    padding-right: {{input_focus_pad}}px;
}

QLineEdit:disabled, QTextEdit:disabled, QComboBox:disabled, QSpinBox:disabled, QDoubleSpinBox:disabled {
    background: {{surface_hover}};
    color: {{text_muted}};
    border-color: {{border_subtle}};
}

/* ComboBox drop-down */
QComboBox::drop-down {
    border: none;
    width: {{combo_btn_w}}px;
    background: transparent;
}

QComboBox::down-arrow {
    image: none;
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-top: 6px solid {{text}};
    margin-right: {{spacing_sm}}px;
}

QComboBox QAbstractItemView {
    background: {{surface}};
    border: 1px solid {{border}};
    border-radius: {{radius_md}}px;
    padding: {{spacing_xs}}px;
    selection-background-color: {{accent}};
    selection-color: {{accent_text}};
    outline: none;
}

/* ──────────────────────────────────────────────
   ListView (queue)
   ────────────────────────────────────────────── */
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
    margin: 2px 0;
    min-height: 80px;
}

QListView::item:selected {
    background: transparent;
}

/* ──────────────────────────────────────────────
   Download Item Card (#downloadItem)
   ────────────────────────────────────────────── */
QWidget#downloadItem {
    background: {{surface}};
    border: 1px solid {{border}};
    border-radius: {{radius_lg}}px;
    min-height: 80px;
}

QWidget#downloadItem:hover {
    border-color: {{border_focus}};
}

/* Title label states */
QLabel#itemTitle {
    color: {{text}};
    font-size: {{typo_lg}}px;
    font-weight: {{typo_weight_semibold}};
    line-height: {{typo_lh_tight}};
}

QLabel#itemTitle[state="downloading"],
QLabel#itemTitle[state="analyzing"],
QLabel#itemTitle[state="processing"] {
    color: {{accent}};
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

/* Meta / Stats labels */
QLabel#itemMeta,
QLabel#itemStats {
    color: {{text_muted}};
    font-size: {{typo_sm}}px;
    font-weight: {{typo_weight_normal}};
}

/* Brand label */
QLabel#brand {
    font-size: {{typo_xl}}px;
    font-weight: {{typo_weight_bold}};
    color: {{text}};
}

/* ──────────────────────────────────────────────
   Progress Bars
   ────────────────────────────────────────────── */
QProgressBar {
    background: {{surface_hover}};
    border: 1px solid {{border}};
    border-radius: {{radius_md}}px;
    text-align: center;
    color: {{text}};
    font-size: {{typo_sm}}px;
    font-weight: {{typo_weight_medium}};
    min-height: {{progress_h}}px;
    padding: 0;
}

QProgressBar::chunk {
    background: {{accent}};
    border-radius: {{radius_sm}}px;
    margin: 1px;
}

/* Inline progress bar (inside download item) */
QProgressBar#itemProgress {
    border: none;
    background: {{border_subtle}};
    border-radius: {{radius_sm}}px;
    min-height: {{item_progress_h}}px;
    text-align: right;
    padding: 0;
}

QProgressBar#itemProgress::chunk {
    border-radius: {{radius_sm}}px;
    margin: 0;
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

QProgressBar#itemProgress[tone="downloading"]::chunk {
    background: {{accent}};
}

/* ──────────────────────────────────────────────
   Headers / Tables (if used)
   ────────────────────────────────────────────── */
QHeaderView::section {
    background: {{surface}};
    border: none;
    border-bottom: 1px solid {{border}};
    color: {{text_muted}};
    padding: {{spacing_sm}}px {{spacing_md}}px;
    font-size: {{typo_base}}px;
    font-weight: {{typo_weight_medium}};
}

/* ──────────────────────────────────────────────
   Labels
   ────────────────────────────────────────────── */
QLabel {
    color: {{text}};
}

QLabel#muted {
    color: {{text_muted}};
}

QLabel#subtitle {
    font-size: {{typo_sm}}px;
    color: {{text_muted}};
}

QLabel#caption {
    font-size: {{typo_xs}}px;
    color: {{text_muted}};
}

/* ──────────────────────────────────────────────
   GroupBox (Settings sections)
   ────────────────────────────────────────────── */
QGroupBox {
    border: 1px solid {{border}};
    border-radius: {{radius_md}}px;
    margin-top: {{spacing_lg}}px;
    padding-top: {{spacing_lg}}px;
    color: {{text}};
    font-weight: {{typo_weight_semibold}};
    font-size: {{typo_base}}px;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: {{spacing_md}}px;
    padding: 0 {{spacing_sm}}px;
    background: {{surface}};
    color: {{text}};
}

/* ──────────────────────────────────────────────
   Scroll Bars (modern, thin)
   ────────────────────────────────────────────── */
QScrollBar:vertical {
    width: {{scrollbar_w}}px;
    background: {{surface}};
    margin: 0;
    border: none;
}

QScrollBar::handle:vertical {
    background: {{border}};
    min-height: {{scrollbar_handle_min}}px;
    border-radius: {{scrollbar_w_half}}px;
    margin: {{spacing_xs}}px;
}

QScrollBar::handle:vertical:hover {
    background: {{accent}};
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    height: 0;
}

QScrollBar::add-page:vertical,
QScrollBar::sub-page:vertical {
    background: transparent;
}

QScrollBar:horizontal {
    height: {{scrollbar_w}}px;
    background: {{surface}};
    margin: 0;
    border: none;
}

QScrollBar::handle:horizontal {
    background: {{border}};
    min-width: {{scrollbar_handle_min}}px;
    border-radius: {{scrollbar_w_half}}px;
    margin: {{spacing_xs}}px;
}

QScrollBar::handle:horizontal:hover {
    background: {{accent}};
}

QScrollBar::add-line:horizontal,
QScrollBar::sub-line:horizontal {
    width: 0;
}

QScrollBar::add-page:horizontal,
QScrollBar::sub-page:horizontal {
    background: transparent;
}

/* ──────────────────────────────────────────────
   Tooltips
   ────────────────────────────────────────────── */
QToolTip {
    background: {{surface}};
    color: {{text}};
    border: 1px solid {{border}};
    border-radius: {{radius_md}}px;
    padding: {{spacing_sm}}px {{spacing_md}}px;
    font-size: {{typo_sm}}px;
}

/* ──────────────────────────────────────────────
   Separators
   ────────────────────────────────────────────── */
QFrame#separator {
    background: {{border}};
    height: 1px;
    margin: {{spacing_md}}px 0;
}

/* ──────────────────────────────────────────────
   CheckBox / RadioButton
   ────────────────────────────────────────────── */
QCheckBox, QRadioButton {
    spacing: {{spacing_sm}}px;
    color: {{text}};
}

QCheckBox::indicator, QRadioButton::indicator {
    width: {{icon_md}}px;
    height: {{icon_md}}px;
    border: 1px solid {{border}};
    background: {{surface}};
}

QCheckBox::indicator {
    border-radius: {{radius_sm}}px;
}

QRadioButton::indicator {
    border-radius: {{radius_md}}px;
}

QCheckBox::indicator:hover, QRadioButton::indicator:hover {
    border-color: {{accent}};
}

QCheckBox::indicator:checked {
    background: {{accent}};
    border-color: {{accent}};
}

QRadioButton::indicator:checked {
    background: {{accent}};
    border-color: {{accent}};
}

QCheckBox::indicator:checked::after {
    /* checkmark via unicode or image — skip, handled by style */
}

QCheckBox:disabled, QRadioButton:disabled {
    color: {{text_muted}};
}

/* ──────────────────────────────────────────────
   TabWidget
   ────────────────────────────────────────────── */
QTabWidget::pane {
    border: 1px solid {{border}};
    border-radius: 0 0 {{radius_md}}px {{radius_md}}px;
    top: {{spacing_sm}}px;
    background: {{surface}};
}

QTabBar::tab {
    background: {{surface}};
    color: {{text_muted}};
    border: 1px solid {{border}};
    border-bottom: none;
    border-radius: {{radius_md}}px {{radius_md}}px 0 0;
    padding: {{spacing_sm}}px {{spacing_lg}}px;
    margin-right: {{spacing_xs}}px;
    font-size: {{typo_base}}px;
    min-width: {{tab_min_w}}px;
}

QTabBar::tab:selected {
    background: {{bg}};
    color: {{text}};
    border-color: {{border}};
    border-bottom-color: {{bg}};
}

QTabBar::tab:hover:!selected {
    background: {{surface_hover}};
    color: {{accent}};
}

QTabBar::tab:selected:hover {
    background: {{surface_hover}};
    color: {{accent}};
}

/* ──────────────────────────────────────────────
   Menu
   ────────────────────────────────────────────── */
QMenu {
    background: {{surface}};
    border: 1px solid {{border}};
    border-radius: {{radius_md}}px;
    padding: {{spacing_xs}}px;
}

QMenu::item {
    padding: {{spacing_sm}}px {{spacing_lg}}px;
    border-radius: {{radius_sm}}px;
    color: {{text}};
}

QMenu::item:selected {
    background: {{accent}};
    color: {{accent_text}};
}

QMenu::separator {
    height: 1px;
    background: {{border}};
    margin: {{spacing_xs}}px {{spacing_md}}px;
}

/* ──────────────────────────────────────────────
   TEMPLATE VALUES (injected by ThemeManager)
   ────────────────────────────────────────────── */
/*
  {{bg}}                → bg.primary
  {{surface}}           → bg.secondary
  {{surface_hover}}     → bg.tertiary
  {{text}}              → text.primary
  {{text_muted}}        → text.muted
  {{border}}            → border.default
  {{border_subtle}}     → border.subtle
  {{border_focus}}      → border.focus
  {{accent}}            → accent.primary
  {{accent_hover}}      → accent.hover
  {{accent_pressed}}    → accent.pressed
  {{accent_text}}       → text.inverse
  {{success}}           → success
  {{error}}             → error
  {{warning}}           → warning
  {{focus_ring}}        → focus.ring
  {{focus_ring_alpha}}  → focus.ring.alpha
  {{typo_family}}       → font.family
  {{typo_base}}         → font.size.base
  {{typo_xs}}           → font.size.xs
  {{typo_sm}}           → font.size.sm
  {{typo_lg}}           → font.size.lg
  {{typo_xl}}           → font.size.xl
  {{typo_xxl}}          → font.size.xxl
  {{typo_weight_normal}} → font.weight.normal
  {{typo_weight_medium}} → font.weight.medium
  {{typo_weight_semibold}} → font.weight.semibold
  {{typo_weight_bold}}   → font.weight.bold
  {{typo_lh_tight}}      → line.height.tight
  {{typo_lh_normal}}     → line.height.normal
  {{spacing_xs}}         → spacing.xs
  {{spacing_sm}}         → spacing.sm
  {{spacing_md}}         → spacing.md
  {{spacing_lg}}         → spacing.lg
  {{spacing_xl}}         → spacing.xl
  {{spacing_xxl}}        → spacing.xxl
  {{spacing_sm_plus}}    → spacing.sm + 2
  {{spacing_sm_minus}}   → spacing.sm - 2
  {{radius_sm}}          → radius.sm
  {{radius_md}}          → radius.md
  {{radius_lg}}          → radius.lg
  {{radius_xl}}          → radius.xl
  {{btn_height}}         → 36 (2 * spacing.lg)
  {{input_height}}       → 36
  {{input_focus_pad}}    → spacing.md + 4
  {{icon_btn_size}}      → 36
  {{icon_md}}            → icon.size.md
  {{progress_h}}         → 20
  {{item_progress_h}}    → 6
  {{scrollbar_w}}        → 8
  {{scrollbar_w_half}}   → 4
  {{scrollbar_handle_min}} → 24
  {{combo_btn_w}}        → 24
  {{tab_min_w}}          → 80
*/