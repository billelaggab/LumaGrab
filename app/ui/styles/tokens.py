"""قاموس الألوان للمظهرين الفاتح والداكن."""

from __future__ import annotations

from typing import Final

LIGHT: dict[str, str] = {
    "bg": "#FAFAFA",
    "surface": "#FFFFFF",
    "text": "#1B1B1B",
    "text_muted": "#6B6B6B",
    "border": "#E0E0E0",
    "accent": "#F5B700",
    "accent_text": "#1B1B1B",
    "success": "#2E9E5B",
    "error": "#D64545",
    "warning": "#E08A00",
}

DARK: dict[str, str] = {
    "bg": "#121212",
    "surface": "#1E1E1E",
    "text": "#EDEDED",
    "text_muted": "#9A9A9A",
    "border": "#333333",
    "accent": "#FFC933",
    "accent_text": "#121212",
    "success": "#4CC38A",
    "error": "#FF6B6B",
    "warning": "#FFB02E",
}

# ألوان حالات المهام
STATE_COLORS: dict[str, str] = {
    "queued": "#9A9A9A",
    "analyzing": "#F5B700",
    "downloading": "#F5B700",
    "processing": "#F5B700",
    "paused": "#E08A00",
    "completed": "#2E9E5B",
    "failed": "#D64545",
    "canceled": "#9A9A9A",
}