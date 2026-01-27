# Unix Timestamp Converter

## Cold Start Summary

**What this is:**
Lightweight Windows system tray utility for bidirectional conversion between Unix timestamps and human-readable datetime formats. Designed to eliminate workflow friction during SQL database work.

**Key constraints:**
- Python 3.10+ with PySide6 (Qt for Python)
- Single executable distribution via PyInstaller (~50-80MB)
- Global hotkey requires platform-specific implementation (keyboard library on Windows)
- Timezone calculations must respect DST transitions

**Gotchas:**
- QSystemTrayIcon requires QApplication event loop running
- Global hotkey registration can fail silently if already taken by another app
- PyInstaller needs `--windowed` flag to hide console window
- Config file must be in %APPDATA% not executable directory (write permissions)
- PySide6 datetime display requires explicit timezone context or will use system local
- Ctrl+Shift+; chosen for hotkey (Ctrl+Shift+T conflicts with browser new tab)
- keyboard library requires admin privileges on Windows for global hotkey registration
- Hotkey must be registered AFTER Qt event loop starts (use QTimer.singleShot delay)

**Known Issues (v1.0):**
- **Popup dismiss erratic:** Click-outside and Esc dismiss are inconsistent. Workaround: use hotkey toggle (Ctrl+Shift+;) or tray icon click to close.
- **Dark theme only:** Light theme not yet implemented (deferred to future release)

---

## Current Status

**Phase:** 5 Complete - Conversion Logic
**Focus:** Ready for Phase 6 - Output Display Integration (live current time)
**Blocked/Broken:** None

---

## Quick Start

### Installation
1. Download `TimestampConverter.exe` from GitHub releases
2. Run the executable (tray icon appears)
3. Press Ctrl+Shift+; or click tray icon to open converter

### Usage
1. Copy a Unix timestamp (e.g., `1737926532`) or datetime (e.g., `2025-01-26 14:22:12`)
2. Press Ctrl+Shift+; (or click tray icon)
3. Paste into input field, press Enter
4. Click any output format to copy it
5. Window auto-closes, return to work

### Uninstallation
1. Right-click tray icon → Exit
2. Delete executable
3. (Optional) Delete `%APPDATA%\timestamp-converter\` folder

---

## Architecture Overview

**Component Structure:**

```
TrayApp (system tray management)
├── manages icon and context menu
├── registers global hotkey
└── shows/hides PopupWindow

PopupWindow (conversion UI)
├── handles input/output display
├── manages timezone selector
└── delegates conversion to Converter

Converter (conversion logic)
├── detects input type
├── performs conversions
└── formats output strings

ConfigManager (persistence)
└── loads/saves preferences
```

**Key Relationships:**
- TrayApp owns PopupWindow instance (created once, shown/hidden on demand)
- PopupWindow owns Converter instance (stateless, created once)
- ConfigManager is singleton accessed by all components

**File Structure:**
```
timestamp-converter/
├── README.md          # Cold start + status
├── DEVPLAN.md         # Requirements + decisions
├── DEVLOG.md          # Implementation diary
└── src/
    ├── main.py              # Application entry point
    ├── tray_app.py          # System tray management
    ├── popup_window.py      # Main conversion window
    ├── converter.py         # Conversion logic
    ├── config.py            # Settings persistence
    ├── hotkey_manager.py    # Global hotkey registration
    └── resources/
        └── icon.png         # Tray icon
```

---

## Testing

### Manual Test Checklist
- [ ] Launch app, verify tray icon appears
- [ ] Press hotkey, verify window opens centered
- [ ] Click tray icon, verify window opens
- [ ] Paste Unix timestamp, press Enter, verify conversions
- [ ] Click format, verify clipboard contains value only
- [ ] Press Esc, verify window closes
- [ ] Enable auto-start, restart, verify app launches
- [ ] Change timezone, verify all outputs respect selection

---

## Development

### Prerequisites
- Python 3.10+
- Virtual environment recommended

### Setup
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
.\venv\Scripts\activate

# Install dependencies
pip install pyside6 pytz keyboard pyinstaller
```

### Building Executable
```bash
pyinstaller --onefile --windowed \
  --name "TimestampConverter" \
  --icon src/resources/icon.ico \
  src/main.py
```

---

## License

MIT License - See LICENSE file for details.

---

## Author

The Moving Finger Studios - January 2025
