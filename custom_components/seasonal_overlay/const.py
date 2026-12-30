"""Constants for the Seasonal Overlay integration."""

from __future__ import annotations

DOMAIN = "seasonal_overlay"
NAME = "Seasonal Overlay"
VERSION = "1.2.3"
MANUFACTURER = "Degederon"

CARD_FILE = "seasonal-overlay.js"
CARD_URL = f"/{DOMAIN}/{CARD_FILE}"
# File names of copies people added to their dashboard resources by hand before the
# integration existed. They are only reported, never changed or removed.
LEGACY_CARD_FILES = (CARD_FILE, "seasonal-overlay-card.js")
# Set once the script's address is served. Kept until Home Assistant restarts,
# because a served address can't be removed or registered a second time.
DATA_STATIC_PATH = f"{DOMAIN}_static_path_registered"
# Set while the script is also loaded with every page; cleared when the integration is removed.
DATA_EXTRA_JS = f"{DOMAIN}_extra_js_added"

CONF_WEATHER_ENTITY = "weather_entity"

# Every entity carries this attribute so the overlay script can find its
# controls even if the entity IDs are renamed.
ATTR_ROLE = "overlay_role"
ATTR_WEATHER_ENTITY = "weather_entity"

THEMES = [
    "auto",
    "winter",
    "holiday",
    "newyear",
    "valentine",
    "spring",
    "summer",
    "july4",
    "fall",
    "halloween",
    "rain",
    "off",
]
MODES = ["both", "border", "falling"]

DEFAULT_THEME = "auto"
DEFAULT_MODE = "both"
DEFAULT_DENSITY = 5
DEFAULT_TOP_INSET = 56
