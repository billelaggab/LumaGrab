"""Design tokens for LumaGrab — canonical colors, spacing, radius, elevation, typography."""

from __future__ import annotations

# ──────────────────────────────────────────────
# LIGHT THEME — "Luminous Precision"
# Cool blue-based neutral scale + royal blue primary + warm gold accent
# ──────────────────────────────────────────────
LIGHT: dict[str, str] = {
    # Background layers — blue-tinted neutrals for depth
    "bg.primary": "#F4F6FA",       # App background — cool near-white
    "bg.secondary": "#FFFFFF",     # Cards, panels, inputs
    "bg.tertiary": "#EBEFF6",      # Hover states, elevated surfaces

    # Text — deep blue-black for contrast
    "text.primary": "#0E1B2E",
    "text.secondary": "#3E4C63",
    "text.muted": "#7A8699",       # Captions, hints
    "text.inverse": "#FFFFFF",     # On accent

    # Borders — cool grey-blue
    "border.default": "#CBD4E1",
    "border.focus": "#F5B700",     # Brand gold focus ring
    "border.subtle": "#E3E8F0",

    # Accent (brand gold — user-configurable at runtime via ThemeManager)
    "accent.primary": "#F5B700",
    "accent.hover": "#E0A800",
    "accent.pressed": "#CC9900",

    # Semantic
    "success": "#16A34A",
    "success.hover": "#15803D",
    "error": "#DC2626",
    "error.hover": "#B91C1C",
    "error.subtle": "#FCECEC",
    "warning": "#EA580C",
    "warning.hover": "#C2410C",

    # Focus ring (used in QSS)
    "focus.ring": "#F5B700",
    "focus.ring.alpha": "rgba(245, 183, 0, 0.3)",
}

# ──────────────────────────────────────────────
# DARK THEME — blue-black surfaces, warm gold accent
# ──────────────────────────────────────────────
DARK: dict[str, str] = {
    "bg.primary": "#12151B",
    "bg.secondary": "#1A1F27",
    "bg.tertiary": "#242B36",

    "text.primary": "#E9EDF4",
    "text.secondary": "#AFB8C7",
    "text.muted": "#7E8899",
    "text.inverse": "#12151B",

    "border.default": "#2E3745",
    "border.focus": "#FFC933",
    "border.subtle": "#252C37",

    "accent.primary": "#FFC933",
    "accent.hover": "#FFD45C",
    "accent.pressed": "#E6B300",

    "success": "#4CC38A",
    "success.hover": "#6DD39E",
    "error": "#FF6B6B",
    "error.hover": "#FF8C8C",
    "error.subtle": "#2B1B1F",
    "warning": "#FFB02E",
    "warning.hover": "#FFC05C",

    "focus.ring": "#FFC933",
    "focus.ring.alpha": "rgba(255, 201, 51, 0.3)",
}

# ──────────────────────────────────────────────
# SEMANTIC TOKEN ALIASES (used in QSS templates)
# These map to the theme dicts above at runtime
# ──────────────────────────────────────────────
SEMANTIC_ALIASES = {
    # Background
    "bg": "bg.primary",
    "surface": "bg.secondary",
    "surface_hover": "bg.tertiary",

    # Text
    "text": "text.primary",
    "text_muted": "text.muted",
    "text_subtle": "text.secondary",
    "text_on_accent": "text.inverse",
    "accent_text": "text.inverse",

    # Border
    "border": "border.default",
    "border_focus": "border.focus",
    "border_subtle": "border.subtle",

    # Accent
    "accent": "accent.primary",
    "accent_hover": "accent.hover",
    "accent_pressed": "accent.pressed",

    # Semantic
    "success": "success",
    "error": "error",
    "error_subtle": "error.subtle",
    "warning": "warning",

    # Focus
    "focus_ring": "focus.ring",
    "focus_ring_alpha": "focus.ring.alpha",
}

# ──────────────────────────────────────────────
# STATE COLORS (for download items)
# ──────────────────────────────────────────────
STATE_COLORS: dict[str, str] = {
    "queued": "text.muted",
    "analyzing": "accent.primary",
    "downloading": "accent.primary",
    "processing": "accent.primary",
    "paused": "warning",
    "completed": "success",
    "failed": "error",
    "canceled": "text.muted",
}

# ──────────────────────────────────────────────
# SPACING (4px grid)
# ──────────────────────────────────────────────
SPACING = {
    "xs": 4,
    "sm": 8,
    "md": 12,
    "lg": 16,
    "xl": 24,
    "xxl": 32,
}

# ──────────────────────────────────────────────
# BORDER RADIUS
# ──────────────────────────────────────────────
RADIUS = {
    "sm": 4,
    "md": 8,
    "lg": 12,
    "xl": 16,
    "full": 9999,
}

# ──────────────────────────────────────────────
# TYPOGRAPHY
# ──────────────────────────────────────────────
TYPOGRAPHY = {
    # Rubik (المُضمّن في assets/fonts: Regular + Bold) أولاً؛ بقية القوائم
    # احتياط، وتسقط عليها الأحرف غير المدعومة في Rubik (مثل العربية)
    "family": '"Rubik", "Segoe UI Variable", "Segoe UI", "Tajawal", "Inter", -apple-system, sans-serif',
    "size": {
        "xs": 11,
        "sm": 12,
        "base": 14,
        "lg": 16,
        "xl": 18,
        "xxl": 22,
    },
    "weight": {
        "normal": 400,
        "medium": 500,
        "semibold": 600,
        "bold": 700,
    },
    "line_height": {
        "tight": 1.3,
        "normal": 1.5,
        "relaxed": 1.6,
    },
}

# ──────────────────────────────────────────────
# ELEVATION (shadows) — for reference, QSS uses borders
# ──────────────────────────────────────────────
ELEVATION = {
    "sm": "0 1px 2px rgba(0,0,0,0.08)",
    "md": "0 2px 6px rgba(0,0,0,0.1)",
    "lg": "0 4px 12px rgba(0,0,0,0.12)",
    "xl": "0 8px 24px rgba(0,0,0,0.15)",
}

# ──────────────────────────────────────────────
# ICON SIZES
# ──────────────────────────────────────────────
ICON_SIZE = {
    "sm": 12,
    "md": 16,
    "lg": 24,
    "xl": 32,
}

# ──────────────────────────────────────────────
# HELPERS
# ──────────────────────────────────────────────
def resolve_token(token: str, theme: dict[str, str]) -> str:
    """Resolve a semantic alias to actual theme value."""
    alias = SEMANTIC_ALIASES.get(token, token)
    return theme.get(alias, alias)


def get_theme_dict(theme_name: str) -> dict[str, str]:
    """Get theme dict by name."""
    if theme_name == "dark":
        return DARK
    return LIGHT


def all_tokens(theme_name: str) -> dict[str, str]:
    """Return flat dict of all resolved tokens for a theme (for QSS templating)."""
    theme = get_theme_dict(theme_name)
    result = {}
    for key, alias in SEMANTIC_ALIASES.items():
        result[key] = theme.get(alias, alias)
    # Add state colors
    for state, color_key in STATE_COLORS.items():
        result[f"state.{state}"] = theme.get(color_key, color_key)

    # Add typography tokens
    result["typo_family"] = TYPOGRAPHY["family"]
    result["typo_base"] = str(TYPOGRAPHY["size"]["base"])
    result["typo_xs"] = str(TYPOGRAPHY["size"]["xs"])
    result["typo_sm"] = str(TYPOGRAPHY["size"]["sm"])
    result["typo_lg"] = str(TYPOGRAPHY["size"]["lg"])
    result["typo_xl"] = str(TYPOGRAPHY["size"]["xl"])
    result["typo_xxl"] = str(TYPOGRAPHY["size"]["xxl"])
    result["typo_weight_normal"] = str(TYPOGRAPHY["weight"]["normal"])
    result["typo_weight_medium"] = str(TYPOGRAPHY["weight"]["medium"])
    result["typo_weight_semibold"] = str(TYPOGRAPHY["weight"]["semibold"])
    result["typo_weight_bold"] = str(TYPOGRAPHY["weight"]["bold"])
    result["typo_lh_tight"] = str(TYPOGRAPHY["line_height"]["tight"])
    result["typo_lh_normal"] = str(TYPOGRAPHY["line_height"]["normal"])

    # Add spacing tokens
    result["spacing_xs"] = str(SPACING["xs"])
    result["spacing_sm"] = str(SPACING["sm"])
    result["spacing_md"] = str(SPACING["md"])
    result["spacing_lg"] = str(SPACING["lg"])
    result["spacing_xl"] = str(SPACING["xl"])
    result["spacing_xxl"] = str(SPACING["xxl"])
    result["spacing_sm_plus"] = str(SPACING["sm"] + 2)
    result["spacing_sm_minus"] = str(SPACING["sm"] - 2)

    # Add radius tokens
    result["radius_sm"] = str(RADIUS["sm"])
    result["radius_md"] = str(RADIUS["md"])
    result["radius_lg"] = str(RADIUS["lg"])
    result["radius_xl"] = str(RADIUS["xl"])
    result["radius_full"] = str(RADIUS["full"])

    # Add derived/constant tokens
    result["btn_height"] = "26"
    result["input_height"] = "26"
    result["input_focus_pad"] = str(SPACING["md"] + 4)
    result["icon_btn_size"] = "36"
    result["icon_md"] = str(ICON_SIZE["md"])
    result["progress_h"] = "18"
    result["item_progress_h"] = "6"
    result["scrollbar_w"] = "8"
    result["scrollbar_w_half"] = "4"
    result["scrollbar_handle_min"] = "24"
    result["combo_btn_w"] = "26"
    result["tab_min_w"] = "80"

    return result


# ──────────────────────────────────────────────
# BACKWARD-COMPATIBLE FLAT TOKEN DICTS (for ThemeManager & tests)
# These provide the old flat structure that ThemeManager expects
# ──────────────────────────────────────────────

LIGHT_FLAT = all_tokens("light")
DARK_FLAT = all_tokens("dark")

# For backward compatibility with existing code expecting flat dicts
# Original structured dicts renamed to LIGHT_STRUCTURED / DARK_STRUCTURED
LIGHT_STRUCTURED = LIGHT
DARK_STRUCTURED = DARK

# LIGHT and DARK now point to flat dicts for ThemeManager backward compatibility
LIGHT = LIGHT_FLAT
DARK = DARK_FLAT