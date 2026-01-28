"""
Shared constants for the Unix Timestamp Converter application.
"""

from typing import Dict, List, Tuple

# Timezone configuration
TIMEZONE_DISPLAY_NAMES: List[str] = ["UTC", "Pacific", "Eastern", "Mountain", "Central"]

TIMEZONE_MAPPING: Dict[str, str] = {
    "UTC": "UTC",
    "Pacific": "US/Pacific",
    "Eastern": "US/Eastern",
    "Mountain": "US/Mountain",
    "Central": "US/Central",
}

TIMEZONE_ABBREVIATIONS: Dict[str, Tuple[str, str]] = {
    "US/Pacific": ("PST", "PDT"),
    "US/Eastern": ("EST", "EDT"),
    "US/Mountain": ("MST", "MDT"),
    "US/Central": ("CST", "CDT"),
    "UTC": ("UTC", "UTC"),
}

DEFAULT_TIMEZONE: str = "UTC"

# UI timing configuration
DEBOUNCE_INTERVAL_MS: int = 250


class ThemeColors:
    """Centralized theme colors for the popup UI."""

    BACKGROUND = "#2D2D2D"
    HEADER_BACKGROUND = "#1E1E1E"
    SEPARATOR = "#444444"

    TITLE_TEXT = "#FFFFFF"
    LABEL_TEXT = "#AAAAAA"
    INPUT_TEXT = "#FFFFFF"
    PLACEHOLDER_TEXT = "#888888"
    OUTPUT_DEFAULT_TEXT = "#666666"
    OUTPUT_CONVERTED_TEXT = "#FFFFFF"
    ERROR_TEXT = "#FF6666"

    INPUT_BACKGROUND = "#3D3D3D"
    HOVER_BACKGROUND = "#3D3D3D"
    FLASH_BACKGROUND = "#4D4D4D"
    TRANSPARENT = "transparent"

    BORDER = "#555555"
    SEPARATOR_BORDER = "#444444"
    ACCENT = "#0078D4"

    CLEAR_BUTTON_NORMAL = "#AAAAAA"
    CLEAR_BUTTON_HOVER = "#FF6666"
    DROPDOWN_ARROW = "#AAAAAA"
    COMBO_SELECTION_BACKGROUND = "#0078D4"
