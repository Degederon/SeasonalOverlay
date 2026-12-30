"""Keep the overlay script registered as a dashboard resource and pointing at the current version."""

from __future__ import annotations

import logging
from typing import Any

from homeassistant.core import HomeAssistant
from homeassistant.helpers import issue_registry as ir

from .const import CARD_FILE, CARD_URL, DOMAIN, LEGACY_CARD_FILES, VERSION

_LOGGER = logging.getLogger(__name__)

LOVELACE_DOMAIN = "lovelace"
ISSUE_LEGACY_RESOURCE = "legacy_resource"
README_MOVING = "https://github.com/Degederon/SeasonalOverlay#moving-from-the-hand-installed-version"


def resource_url() -> str:
    """The address dashboards load, with the version so browsers fetch new releases."""
    return f"{CARD_URL}?v={VERSION}"


def _path(item: dict[str, Any]) -> str:
    return str(item.get("url", "")).split("?", 1)[0]


def _resource_collection(hass: HomeAssistant) -> Any | None:
    """Return the dashboard resource collection, if it can be edited."""
    lovelace = hass.data.get(LOVELACE_DOMAIN)
    if lovelace is None:
        return None
    resources = getattr(lovelace, "resources", None)
    if resources is None and isinstance(lovelace, dict):
        resources = lovelace.get("resources")
    # Dashboards in YAML mode have a read-only collection without create/update.
    if resources is None or not hasattr(resources, "async_create_item"):
        return None
    return resources


async def async_ensure_resource(hass: HomeAssistant) -> bool:
    """Add or update this integration's own resource. Returns False when it must be added by hand.

    Only the resource at this integration's own address is ever created, changed or
    removed. A copy someone added by hand (for example the earlier
    seasonal-overlay-card.js in /local) is theirs: it is left alone and only reported,
    in the log and as a repair, so they can remove it themselves.
    """
    resources = _resource_collection(hass)
    if resources is None:
        return False

    wanted = resource_url()
    try:
        if hasattr(resources, "async_get_info"):
            await resources.async_get_info()  # loads stored resources if needed
        items = list(resources.async_items())
        ours = [item for item in items if _path(item) == CARD_URL]
        _async_report_legacy(hass, items)

        if not ours:
            await resources.async_create_item({"res_type": "module", "url": wanted})
            _LOGGER.info("Added dashboard resource %s", wanted)
            return True

        first, *duplicates = ours
        if first.get("url") != wanted or first.get("type", "module") != "module":
            await resources.async_update_item(first["id"], {"res_type": "module", "url": wanted})
            _LOGGER.info("Updated dashboard resource to %s", wanted)
        for item in duplicates:
            await resources.async_delete_item(item["id"])
        return True
    except Exception:  # noqa: BLE001 - never block setup over a resource problem
        _LOGGER.warning(
            "Could not register the Seasonal Overlay dashboard resource automatically; "
            "add %s as a JavaScript module under Settings > Dashboards > Resources",
            wanted,
            exc_info=True,
        )
        return False


def _async_report_legacy(hass: HomeAssistant, items: list[dict[str, Any]]) -> None:
    """Point out hand-added copies of the overlay, without touching them."""
    legacy = [
        str(item.get("url", ""))
        for item in items
        if _path(item) != CARD_URL
        and any(_path(item).rsplit("/", 1)[-1] == name for name in LEGACY_CARD_FILES)
    ]
    if not legacy:
        ir.async_delete_issue(hass, DOMAIN, ISSUE_LEGACY_RESOURCE)
        return
    urls = ", ".join(legacy)
    _LOGGER.warning(
        "Found a Seasonal Overlay dashboard resource you added by hand (%s). The integration "
        "now loads its own copy, so please remove the old entry under Settings > Dashboards > "
        "Resources. See %s",
        urls,
        README_MOVING,
    )
    ir.async_create_issue(
        hass,
        DOMAIN,
        ISSUE_LEGACY_RESOURCE,
        is_fixable=False,
        is_persistent=False,
        severity=ir.IssueSeverity.WARNING,
        translation_key=ISSUE_LEGACY_RESOURCE,
        translation_placeholders={"urls": urls, "file": CARD_FILE},
        learn_more_url=README_MOVING,
    )


async def async_remove_resource(hass: HomeAssistant) -> None:
    """Remove this integration's own resource when the integration is deleted."""
    ir.async_delete_issue(hass, DOMAIN, ISSUE_LEGACY_RESOURCE)
    resources = _resource_collection(hass)
    if resources is None:
        return
    try:
        if hasattr(resources, "async_get_info"):
            await resources.async_get_info()
        for item in list(resources.async_items()):
            if _path(item) == CARD_URL:
                await resources.async_delete_item(item["id"])
    except Exception:  # noqa: BLE001 - removal is best effort
        _LOGGER.debug("Could not remove the Seasonal Overlay dashboard resource", exc_info=True)
