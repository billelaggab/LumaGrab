/* ============================================================
   LumaGrab — Base QSS Template
   "Quiet instrument": cool blue-grey surfaces, one gold signal.
   Box model note: min-height covers content only; total height
   = content + padding + border. Controls target 26px TOTAL.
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
   App chrome: header / footer bars
   ────────────────────────────────────────────── */
QFrame#headerBar {
    background: {{surface}};
    border: none;
    border-bottom: 1px solid {{border_subtle}};
}

QFrame#footerBar {
    background: {{surface}};
    border: none;
    border-top: 1px solid {{border_subtle}};
}

/* ──────────────────────────────────────────────
   Buttons — three levels: accent / default / quiet
   ────────────────────────────────────────────── */

/* Primary (accent gold) — border none → 26px content = 26px total */
QPushButton#accent,
QPushButton[accent="true"] {
    background: {{accent}};
    color: {{accent_text}};
    border: none;
    border-radius: {{radius_md}}px;
    padding: 0px {{spacing_lg}}px;
    font-size: {{typo_base}}px;
    font-weight: {{typo_weight_semibold}};
    min-height: 26px;
}

QPushButton#accent:hover,
QPushButton[accent="true"]:hover {
    background: {{accent_hover}};
    color: {{accent_text}};
}

QPushButton#accent:pressed,
QPushButton[accent="true"]:pressed {
    background: {{accent_pressed}};
}

QPushButton#accent:disabled,
QPushButton[accent="true"]:disabled {
    background: {{surface_hover}};
    color: {{text_muted}};
}

/* Default — 24px content + 1px border ×2 = 26px total */
QPushButton {
    background: {{surface}};
    color: {{text}};
    border: 1px solid {{border}};
    border-radius: {{radius_md}}px;
    padding: 0px {{spacing_md}}px;
    font-size: {{typo_base}}px;
    font-weight: {{typo_weight_medium}};
    min-height: 24px;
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
}

QPushButton:focus {
    border-color: {{border_focus}};
}

QPushButton:disabled {
    background: {{bg}};
    color: {{text_muted}};
    border-color: {{border_subtle}};
}

/* Quiet — text-only action (footer/header secondary) */
QPushButton#quiet {
    background: transparent;
    border: none;
    color: {{text_subtle}};
    border-radius: {{radius_md}}px;
    padding: 0px {{spacing_sm}}px;
    font-weight: {{typo_weight_medium}};
    min-height: 26px;
}

QPushButton#quiet:hover {
    background: {{surface_hover}};
    color: {{accent}};
}

QPushButton#quiet:pressed {
    color: {{accent_pressed}};
}

/* Icon button (card actions, toolbar) — 16px content + 4px padding ×2 + 1px border ×2 = 26px */
QPushButton#iconButton {
    background: transparent;
    border: 1px solid transparent;
    border-radius: {{radius_md}}px;
    padding: {{spacing_xs}}px;
    min-width: 16px;
    min-height: 16px;
}

QPushButton#iconButton:hover {
    background: {{surface_hover}};
    border-color: {{border}};
}

QPushButton#iconButton:pressed {
    background: {{border_subtle}};
}

QPushButton#iconButton:disabled {
    color: {{text_muted}};
}

/* ──────────────────────────────────────────────
   Inputs: LineEdit, ComboBox, SpinBox, TextEdit
   24px content + 1px border ×2 = 26px total
   ────────────────────────────────────────────── */
QLineEdit, QTextEdit, QComboBox, QSpinBox, QDoubleSpinBox {
    background: {{surface}};
    color: {{text}};
    border: 1px solid {{border}};
    border-radius: {{radius_md}}px;
    padding: 0px {{spacing_sm}}px;
    font-size: {{typo_base}}px;
    selection-background-color: {{accent}};
    selection-color: {{accent_text}};
    min-height: 24px;
}

QLineEdit:hover, QTextEdit:hover, QComboBox:hover, QSpinBox:hover, QDoubleSpinBox:hover {
    border-color: {{accent}};
}

QLineEdit:focus, QTextEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus {
    border-color: {{border_focus}};
    outline: none;
}

QLineEdit:disabled, QTextEdit:disabled, QComboBox:disabled, QSpinBox:disabled, QDoubleSpinBox:disabled {
    background: {{bg}};
    color: {{text_muted}};
    border-color: {{border_subtle}};
}

/* Multiline editors need inner padding */
QTextEdit, QPlainTextEdit {
    padding: 6px 8px;
}

/* ComboBox drop-down — سهم حقيقي مولَّد عند التشغيل (image token) */
QComboBox::drop-down {
    border: none;
    width: {{combo_btn_w}}px;
    background: transparent;
}

QComboBox::down-arrow {
    image: {{combo_arrow}};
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
   Empty state (queue placeholder)
   ────────────────────────────────────────────── */
QLabel#emptyState {
    color: {{text_muted}};
    font-size: {{typo_base}}px;
}

QLabel#emptyStateTitle {
    color: {{text_subtle}};
    font-size: {{typo_lg}}px;
    font-weight: {{typo_weight_semibold}};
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
    border: 1px solid {{border_subtle}};
    border-radius: {{radius_lg}}px;
    min-height: 80px;
}

QWidget#downloadItem:hover {
    border-color: {{border}};
}

/* Title label states */
QLabel#itemTitle {
    color: {{text}};
    font-size: {{typo_base}}px;
    font-weight: {{typo_weight_semibold}};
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
    color: {{text_subtle}};
}

/* Meta / Stats labels */
QLabel#itemMeta,
QLabel#itemStats {
    color: {{text_muted}};
    font-size: {{typo_sm}}px;
    font-weight: {{typo_weight_normal}};
}

/* Thumbnail placeholder surface (inside cards) */
QLabel#thumb {
    background: {{bg}};
    border-radius: {{radius_md}}px;
}

/* ──────────────────────────────────────────────
   Playlist header card (#playlistHeader)
   ────────────────────────────────────────────── */
QWidget#playlistHeader {
    background: {{surface}};
    border: 1px solid {{border_subtle}};
    border-radius: {{radius_lg}}px;
    min-height: 80px;
}

QWidget#playlistHeader:hover {
    border-color: {{border}};
}

/* Kind badge (Video / Reel / Audio pill) */
QLabel#kindBadge {
    background: {{surface_hover}};
    border: 1px solid {{border_subtle}};
    border-radius: {{radius_full}}px;
    color: {{text_subtle}};
    font-size: {{typo_xs}}px;
    font-weight: {{typo_weight_semibold}};
    padding: 0px {{spacing_sm}}px;
}

/* Brand label */
QLabel#brand {
    font-size: {{typo_lg}}px;
    font-weight: {{typo_weight_bold}};
    color: {{text}};
    letter-spacing: 0.3px;
}

/* Status text in footer — no box */
QLabel#statusLabel {
    color: {{text_muted}};
    font-size: {{typo_sm}}px;
    background: transparent;
    border: none;
}

/* ──────────────────────────────────────────────
   Progress Bars
   ────────────────────────────────────────────── */
QProgressBar {
    background: {{border_subtle}};
    border: none;
    border-radius: {{radius_sm}}px;
    text-align: center;
    color: {{text}};
    font-size: {{typo_xs}}px;
    font-weight: {{typo_weight_medium}};
    min-height: {{progress_h}}px;
    padding: 0;
}

QProgressBar::chunk {
    background: {{accent}};
    border-radius: {{radius_sm}}px;
}

/* Inline progress bar (inside download item) */
QProgressBar#itemProgress {
    border: none;
    background: {{border_subtle}};
    border-radius: {{item_progress_h}}px;
    min-height: {{item_progress_h}}px;
    text-align: right;
    padding: 0;
}

QProgressBar#itemProgress::chunk {
    border-radius: {{item_progress_h}}px;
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

QProgressBar#itemProgress[tone="muted"]::chunk {
    background: {{text_muted}};
}

QProgressBar#itemProgress[tone="accent"]::chunk {
    background: {{accent}};
}

/* ──────────────────────────────────────────────
   Headers / Tables (if used)
   ────────────────────────────────────────────── */
QHeaderView::section {
    background: {{bg}};
    border: none;
    border-bottom: 1px solid {{border}};
    color: {{text_muted}};
    padding: {{spacing_sm}}px {{spacing_md}}px;
    font-size: {{typo_sm}}px;
    font-weight: {{typo_weight_semibold}};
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
    border: 1px solid {{border_subtle}};
    border-radius: {{radius_lg}}px;
    margin-top: {{spacing_xl}}px;
    padding: {{spacing_lg}}px {{spacing_md}}px {{spacing_md}}px {{spacing_md}}px;
    color: {{text}};
    font-weight: {{typo_weight_semibold}};
    font-size: {{typo_base}}px;
    background: {{surface}};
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
    background: transparent;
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
    background: transparent;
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
    background: {{text}};
    color: {{bg}};
    border: none;
    border-radius: {{radius_sm}}px;
    padding: {{spacing_xs}}px {{spacing_sm}}px;
    font-size: {{typo_sm}}px;
}

/* ──────────────────────────────────────────────
   Separators
   ────────────────────────────────────────────── */
QFrame#separator {
    background: {{border_subtle}};
    height: 1px;
    max-height: 1px;
    margin: 0;
}

/* ──────────────────────────────────────────────
   CheckBox / RadioButton
   24px indicator + 1px border ×2 = 26px total
   ────────────────────────────────────────────── */
QCheckBox, QRadioButton {
    spacing: {{spacing_sm}}px;
    color: {{text}};
    min-height: 26px;
}

QCheckBox::indicator, QRadioButton::indicator {
    width: 24px;
    height: 24px;
    border: 1px solid {{border}};
    background: {{surface}};
}

QCheckBox::indicator {
    border-radius: {{radius_sm}}px;
}

QRadioButton::indicator {
    border-radius: 12px;
}

QCheckBox::indicator:hover, QRadioButton::indicator:hover {
    border-color: {{accent}};
}

QCheckBox::indicator:checked, QRadioButton::indicator:checked {
    background: {{accent}};
    border-color: {{accent}};
}

QCheckBox::indicator:disabled, QRadioButton::indicator:disabled {
    background: {{bg}};
    border-color: {{border_subtle}};
}

QCheckBox:disabled, QRadioButton:disabled {
    color: {{text_muted}};
}

/* ──────────────────────────────────────────────
   TabWidget — segmented control style
   ────────────────────────────────────────────── */
QTabWidget::pane {
    border: 1px solid {{border_subtle}};
    border-radius: {{radius_lg}}px;
    margin-top: 6px;
    background: {{surface}};
}

QTabBar {
    background: transparent;
}

QTabBar::tab {
    background: transparent;
    color: {{text_muted}};
    border: none;
    border-radius: {{radius_full}}px;
    padding: 5px {{spacing_lg}}px;
    margin-right: {{spacing_xs}}px;
    font-size: {{typo_base}}px;
    font-weight: {{typo_weight_medium}};
    min-width: {{tab_min_w}}px;
}

QTabBar::tab:selected {
    background: {{accent}};
    color: {{accent_text}};
}

QTabBar::tab:hover:!selected {
    background: {{surface_hover}};
    color: {{text_subtle}};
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
    background: {{surface_hover}};
    color: {{accent}};
}

QMenu::separator {
    height: 1px;
    background: {{border_subtle}};
    margin: {{spacing_xs}}px {{spacing_md}}px;
}

/* ──────────────────────────────────────────────
   Alert banner (ffmpeg warning)
   ────────────────────────────────────────────── */
QFrame#alertBanner {
    background: {{error_subtle}};
    border: 1px solid {{error}};
    border-radius: {{radius_md}}px;
}

QFrame#alertBanner QLabel {
    color: {{error}};
    font-size: {{typo_sm}}px;
    background: transparent;
    border: none;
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
  {{text_subtle}}       → text.secondary
  {{border}}            → border.default
  {{border_subtle}}     → border.subtle
  {{border_focus}}      → border.focus
  {{accent}}            → accent.primary
  {{accent_hover}}      → accent.hover
  {{accent_pressed}}    → accent.pressed
  {{accent_text}}       → text.inverse
  {{success}}           → success
  {{error}}             → error
  {{error_subtle}}      → error.subtle
  {{warning}}           → warning
  {{focus_ring}}        → focus.ring
  {{typo_family}}       → font.family
  {{typo_base}}         → font.size.base (14)
  {{typo_xs}}           → font.size.xs (11)
  {{typo_sm}}           → font.size.sm (12)
  {{typo_lg}}           → font.size.lg (16)
  {{radius_sm/md/lg}}   → radius tokens
  {{radius_full}}       → 9999
  {{spacing_*}}         → spacing tokens (4/8/12/16/24/32)
  {{btn_height}}        → 26
  {{input_height}}      → 26
  {{icon_btn_size}}     → 36
  {{progress_h}}        → 18
  {{item_progress_h}}   → 6
  {{scrollbar_*}}       → scrollbar tokens
  {{combo_btn_w}}       → 26
  {{combo_arrow}}       → url(.../combo-arrow-{muted}.png) مولَّد عند التشغيل
  {{tab_min_w}}         → 80
*/
