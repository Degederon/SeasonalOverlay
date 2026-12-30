# Changelog

## 1.2.3

#### 🐛 Fixed
- **Density 0 now turns the falling effects off.** It used to draw the default amount (5), because 0 was treated as "not set". The same fix applies to the frame-rate setting.
- **Removing the integration and adding it again works without a restart.** The script's address stays served until Home Assistant restarts, and setting up again tried to serve it a second time, which could make setup fail. The integration now remembers that the address is already served, and only redoes the dashboard resource and the page loading. Removing the integration now also stops loading the overlay with every page.

#### 🛡️ Changed
- **Seasonal Overlay no longer deletes dashboard resources you added yourself.** Earlier versions removed any hand-added `seasonal-overlay.js` or `seasonal-overlay-card.js` entry. Now the integration only creates, updates or removes the resource at its own address (`/seasonal_overlay/seasonal-overlay.js`). If an old hand-added entry is found, it's left alone: a warning in the log and a reminder under **Settings → Repairs** name the entry, so you can remove it yourself. The README's "Moving from the hand-installed version" steps now walk you through that.

## 1.2.2

#### 🛡️ Hardened
- Theme names are now matched only against Seasonal Overlay's own list. A custom `schedule` entry with a name such as `toString` used to slip through and could break the drawing, with odd text on the badge. Each schedule entry's theme is now checked when the card is set up, with a clear message if it isn't a known theme.
- The language lookup for the card badge uses the same safe matching.

## 1.2.1

A maintenance release that gets Seasonal Overlay ready for the Home Assistant Marketplace and the HACS default list, and fixes the decorations missing on the new Overview page. Nothing was removed, and your settings carry over.

#### 🐛 Fixed
- **The decorations now show on the new Overview.** On new installs, Home Assistant 2026.12 and later opens on a new Overview page that doesn't load dashboard resources. Before, the overlay appeared only after you had opened a regular dashboard. It now loads with every page, so it's there from the start. This also covers dashboards in YAML mode. The script still runs only once, even when it's loaded both ways.

#### ✨ Improved
- **Easier to install.** The README now starts with searching for **Seasonal Overlay** in the Marketplace or HACS, with one-click **Open in HACS** and **Add integration** buttons. Adding it by link is kept as a fallback.
- **New screenshots** of the setup screen and the device controls.
- **New README sections:**
  - **Comments and feedback:** how to post ideas and bug reports on the Issues page.
  - **Privacy:** Seasonal Overlay makes no internet requests, has no account, and sends no data anywhere. Follow the weather reads only the weather entity you pick in your own Home Assistant.

#### 🔧 Under the hood
- The integration now lists its code owner (`@Degederon`) and its category (`helpers`) in `manifest.json`.
- Every change is now checked automatically by the official **HACS** and **hassfest** validators, on every push and pull request, once a week, and on demand.

#### ✅ Tested
- On a real Home Assistant **2026.12.3** install:
  - the setup screen and the options screen
  - all six controls (on/off, theme, mode, density, Follow the weather, Space for the header)
  - theme changes and turning it off
  - a sections dashboard, where the card leaves no blank space
- With the weather service unreachable at startup: the overlay still loads, even with Follow the weather on.

## 1.2.0
- Move the mouse into a corner and the decorations there fade away, so the sidebar menu and other buttons underneath are easy to see. They come back when the mouse leaves. A soft clear spot also follows the mouse anywhere on screen. Touch screens are unaffected. Turn it off on a card with `hover_fade: false`.
- Troubleshooting now explains how to turn animations back on when only the border shows.

## 1.1.0
- German, Spanish and French: the setup screens, options, controls and theme names now follow your Home Assistant language.
- The card's label in edit mode is translated too.

## 1.0.0
- First release: seasonal and holiday decorations drawn over your dashboards, as a border, falling effects, or both.
- 11 themes: Winter, Holiday lights, New Year's, Valentine's Day, Spring, Summer (day and night), Fourth of July, Fall, Halloween and Rainy day.
- **Automatic** follows the calendar, with holidays winning over seasons.
- Installs as an **integration**: the overlay loads on every dashboard by itself, with nothing to add under dashboard resources.
- Controls that keep their setting across restarts: on/off, theme, mode, density, space for the header, and Follow the weather.
- Follow the weather: real rain or snow replaces the seasonal theme. Choose the weather entity under the integration's options.
- Turn it off on a single device with `?seasonal_overlay=off`.
- The `custom:seasonal-overlay-card` card for decorating only some views, and a plain script for pages outside Home Assistant.
- Removes an earlier hand-added `seasonal-overlay-card.js` dashboard resource, so the overlay only loads once.
- An app icon for the Marketplace and **Devices & services** (Home Assistant 2026.3 or later).
