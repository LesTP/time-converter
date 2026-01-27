# Development Log - Unix Timestamp Converter

This file tracks implementation history, issues encountered, and lessons learned during development. Entries are append-only (never edit previous entries).

---

## Phase 1: Project Setup

### Phase 1a: Initialize Project
**Date:** 2026-01-27
**Objective:** Set up Python project structure and install core dependencies

**Changes:**
- [x] Created project directory structure (src/, src/resources/)
- [x] Initialized virtual environment: `python -m venv venv`
- [x] Installed PySide6 6.10.1, pytz 2025.2, keyboard 0.13.5, pyinstaller 6.18.0
- [x] Created requirements.txt with pinned versions

**Tests Passed:**
- ✓ Virtual environment activates correctly
- ✓ All dependencies import without errors
- ✓ PySide6 QApplication, QSystemTrayIcon, QTimer import successfully
- ✓ pytz timezone library imports successfully
- ✓ keyboard library imports successfully

**Issues Encountered:**
- keyboard library does not have a `__version__` attribute (minor, no impact on functionality)

**Lessons Learned:**
- PySide6 installation pulls in PySide6_Essentials and PySide6_Addons as sub-packages
- keyboard library v0.13.5 is the current stable version
- PyInstaller and its dependencies are included in requirements.txt for later packaging phase

---

### Phase 1b: Basic Application Structure
**Date:** 2026-01-27
**Objective:** Create skeleton classes for main components

**Changes:**
- [x] Created TrayApp class in tray_app.py (system tray management)
- [x] Created PopupWindow class in popup_window.py (UI shell with placeholder)
- [x] Created ConfigManager class in config.py (JSON persistence, singleton pattern)
- [x] Created Converter class in converter.py (conversion logic stub)
- [x] Created HotkeyManager class in hotkey_manager.py (global hotkey registration)
- [x] Added placeholder tray icon (programmatically generated clock icon)
- [x] main.py creates QApplication, TrayApp, and HotkeyManager instances
- [x] Added __init__.py with package version

**Tests Passed:**
- ✓ All Python files compile without syntax errors
- ✓ All modules import successfully together
- ✓ Application launches with tray icon visible (tray._tray_icon.isVisible() == True)
- ✓ Application exits cleanly after 1 second timer

**Issues Encountered:**
- config.py was not initially saved to disk (recreated successfully)
- PowerShell command chaining syntax differs from bash (use `;` not `&&`)

**Lessons Learned:**
- Must use `app.setQuitOnLastWindowClosed(False)` for tray-only apps
- QSystemTrayIcon requires parent QObject for proper signal handling
- Programmatic icon generation with QPainter works for placeholder (16x16 clock)
- Thread-safe popup triggering requires Qt Signal/Slot (show_popup_signal)

---

### Phase 1c: Configuration Management
**Date:** 2026-01-27
**Objective:** Implement persistent settings storage

**Changes:**
- [x] ConfigManager loads/saves JSON to %APPDATA%\timestamp-converter\config.json
- [x] Added default configuration values (timezone, auto_start, hotkey, window_size)
- [x] Implemented graceful handling of corrupted config (revert to defaults)
- [x] Added version field to config for future migrations
- [x] Singleton pattern via get_config() function

**Tests Passed:**
- ✓ Config saves correctly on first run (creates directory and file)
- ✓ Config loads on subsequent runs (modified values persist)
- ✓ Corrupted JSON reverts to defaults without crash
- ✓ Missing config file creates new one with defaults

**Test Details:**
- Config location: C:\Users\myeluashvili\AppData\Roaming\timestamp-converter\config.json
- All 4 configuration tests passed successfully

**Issues Encountered:**
- Unicode checkmark character caused terminal encoding error (cosmetic only, tests still passed)

**Lessons Learned:**
- Use ASCII characters for terminal output on Windows to avoid encoding issues
- Path / operator in pathlib works well for cross-platform path construction
- json.JSONDecodeError properly catches corrupted JSON files

---

## Phase 2: System Tray Implementation

### Phase 2a: Create Tray Icon
**Date:** 2026-01-27
**Objective:** Basic tray icon with Exit functionality

**Changes:**
- [x] Tray icon created with programmatic clock icon (16x16)
- [x] Tooltip set to "Timestamp Converter"
- [x] Icon visible in system tray immediately on launch

**Tests Passed:**
- Tray icon created: True
- Tray icon visible: True
- Tooltip displays correctly

**Issues Encountered:**
- None

**Lessons Learned:**
- QPainter with antialiasing creates decent placeholder icons

---

### Phase 2b: Implement Context Menu
**Date:** 2026-01-27
**Objective:** Right-click menu with Exit and About

**Changes:**
- [x] Context menu with 3 items: Start with Windows, About, Exit
- [x] Auto-start action is checkable and persists state
- [x] About dialog shows version, hotkey, and author info
- [x] Exit properly hides tray icon and quits application

**Tests Passed:**
- Menu items: ['Start with Windows', 'About', 'Exit']
- Auto-start is checkable: True
- All menu actions connected to handlers

**Issues Encountered:**
- None

**Lessons Learned:**
- QAction.setCheckable(True) enables checkbox-style menu items

---

### Phase 2c: Auto-Start Configuration
**Date:** 2026-01-27
**Objective:** Add "Start with Windows" toggle with registry support

**Changes:**
- [x] Created windows_utils.py with registry management functions
- [x] set_auto_start() adds/removes from HKCU\Software\Microsoft\Windows\CurrentVersion\Run
- [x] is_auto_start_enabled() checks current registry state
- [x] TrayApp._on_auto_start_toggled() now updates registry and config

**Tests Passed:**
- Enable auto-start: True (registry entry created)
- Disable auto-start: True (registry entry removed)
- is_auto_start_enabled() accurately reflects state

**Issues Encountered:**
- None (no admin privileges required for HKCU)

**Lessons Learned:**
- winreg module provides clean access to Windows registry
- HKEY_CURRENT_USER does not require admin privileges
- Quoting executable path handles spaces in paths

---

### Phase 2d: Tray Icon Click Handler
**Date:** 2026-01-27
**Objective:** Single-click opens popup window

**Changes:**
- [x] _on_tray_activated handles QSystemTrayIcon.ActivationReason.Trigger
- [x] Click toggles popup visibility (show if hidden, hide if visible)
- [x] Popup centers on screen when shown

**Tests Passed:**
- Popup initially visible: False
- Popup visible after click: True
- Popup hidden after second click: True (toggle works)

**Issues Encountered:**
- None

**Lessons Learned:**
- ActivationReason.Trigger = single left click
- Toggle pattern provides intuitive UX

---

## Phase 3: Global Hotkey Registration

### Phase 3a: Implement HotkeyManager
**Date:** 2026-01-27
**Objective:** Register Ctrl+Shift+; using keyboard library

**Changes:**
- [x] HotkeyManager class implemented with keyboard library
- [x] register() method adds global hotkey with callback
- [x] unregister() method properly removes hotkey
- [x] Callback mechanism triggers on hotkey press

**Tests Passed:**
- HotkeyManager created successfully
- Default hotkey: ctrl+shift+;
- Registration result: True
- Callback invoked correctly
- Unregister cleans up properly

**Issues Encountered:**
- None

**Lessons Learned:**
- keyboard library allows multiple registrations of same hotkey (no conflict error)
- Must store hotkey string for later unregistration

---

### Phase 3b: Error Handling
**Date:** 2026-01-27
**Objective:** Handle hotkey registration failures gracefully

**Changes:**
- [x] try/except wraps keyboard.add_hotkey() call
- [x] Returns False on registration failure
- [x] unregister() safely handles non-registered state
- [x] main.py shows warning dialog if hotkey registration fails

**Tests Passed:**
- Valid hotkey registration: True
- Duplicate hotkey registration: Handled (no crash)
- Unregister on non-registered manager: No crash

**Issues Encountered:**
- None

**Lessons Learned:**
- keyboard library is permissive with duplicate registrations
- Error handling prevents crashes on edge cases

---

### Phase 3c: Connect Hotkey to Popup
**Date:** 2026-01-27
**Objective:** Hotkey triggers popup window

**Changes:**
- [x] HotkeyManager callback connected to tray_app.trigger_popup()
- [x] trigger_popup() emits Qt signal for thread-safety
- [x] Signal connected to _show_popup() slot
- [x] Popup toggles visibility on hotkey press

**Tests Passed:**
- Hotkey registered: True
- Popup initially visible: False
- Popup visible after hotkey: True
- Popup hidden after second hotkey: True (toggle works)

**Issues Encountered:**
- None

**Lessons Learned:**
- Qt signals required for thread-safe GUI updates from keyboard library callback
- Signal/slot pattern cleanly decouples hotkey from popup

---

## Phase 4: Popup Window Shell

### Phase 4a: PopupWindow Class
**Date:** [Not started]
**Objective:** Create window with basic layout

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 4b: Window Positioning
**Date:** [Not started]
**Objective:** Center window on screen

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 4c: Input Field
**Date:** [Not started]
**Objective:** Auto-focused input field

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 4d: Timezone Selector
**Date:** [Not started]
**Objective:** Dropdown with timezone options

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 4e: Output Area
**Date:** [Not started]
**Objective:** Placeholder output display

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

## Phase 5: Conversion Logic

### Phase 5a: Input Type Detection
**Date:** [Not started]
**Objective:** Detect Unix vs Human datetime input

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 5b: Unix to Human Conversion
**Date:** [Not started]
**Objective:** Convert Unix timestamps to all human formats

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 5c: Human to Unix Conversion
**Date:** [Not started]
**Objective:** Parse human dates and convert to Unix

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 5d: Timezone Application
**Date:** [Not started]
**Objective:** Apply selected timezone to conversions

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 5e: Edge Case Handling
**Date:** [Not started]
**Objective:** Handle invalid input, out of range timestamps

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

## Phase 6: Output Display Integration

### Phase 6a: Connect Converter to UI
**Date:** [Not started]
**Objective:** Wire up conversion logic to PopupWindow

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 6b: Output Formatting
**Date:** [Not started]
**Objective:** Display conversion results

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 6c: Live Current Time
**Date:** [Not started]
**Objective:** Show updating current time when input empty

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 6d: Color State Changes
**Date:** [Not started]
**Objective:** Grey for default, black for converted

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 6e: Clear Returns to Live State
**Date:** [Not started]
**Objective:** Clearing input returns to grey live state

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

## Phase 7: Click-to-Copy and Auto-Close

### Phase 7a: Click-to-Copy
**Date:** [Not started]
**Objective:** Click output row copies value to clipboard

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 7b: Hover Effect
**Date:** [Not started]
**Objective:** Background color change on hover

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 7c: Click Flash Animation
**Date:** [Not started]
**Objective:** Brief visual feedback on click

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 7d: Auto-Close After Copy
**Date:** [Not started]
**Objective:** Window closes 500ms after copy

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 7e: Clear Button
**Date:** [Not started]
**Objective:** Add X button to clear input

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

## Phase 8: Packaging and Distribution

### Phase 8a: Configure PyInstaller
**Date:** [Not started]
**Objective:** Set up build with correct flags

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 8b: Create Application Icon
**Date:** [Not started]
**Objective:** Design and add .ico file

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 8c: Test on Clean System
**Date:** [Not started]
**Objective:** Verify exe works without Python installed

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 8d: GitHub Release
**Date:** [Not started]
**Objective:** Create release with documentation

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

## Retrospectives

### Post-v1.0 Retrospective
**Date:** [After completion]

**What went well:**
- (To be documented after completion)

**What could be improved:**
- (To be documented after completion)

**Key learnings:**
- (To be documented after completion)

**Recommendations for future projects:**
- (To be documented after completion)
