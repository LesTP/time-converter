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
- Hotkey not working on first press after app startup (see Bug Fix section below)

**Lessons Learned:**
- Qt signals required for thread-safe GUI updates from keyboard library callback
- Signal/slot pattern cleanly decouples hotkey from popup

---

## Bug Fixes: Hotkey and Dismiss Behavior

### Issue: Hotkey Not Working on First Press
**Date:** 2026-01-27
**Reported:** During manual testing after Phase 3

**Symptoms:**
- Ctrl+Shift+; hotkey would not trigger on first press after app startup
- Would start working after a few attempts
- Became reliable after some usage

**Hypotheses Tested:**
| ID | Hypothesis | Result |
|----|------------|--------|
| H5 | keyboard library needs warmup time | Not tested |
| H6 | Qt event loop not running when hotkey registered | ✅ FIXED |
| H7 | Thread synchronization issue | Not tested |

**Root Cause:**
- Hotkey was being registered BEFORE `app.exec()` started the Qt event loop
- The keyboard library callback uses Qt signals, which require the event loop to process

**Fix Applied:**
- Moved hotkey registration inside the event loop using `QTimer.singleShot(200, register_hotkey)`
- The 200ms delay ensures the event loop is fully running before registering

**Code Change (main.py):**
```python
# Before: Hotkey registered before app.exec()
hotkey_manager.register(config.hotkey)
app.exec()

# After: Delayed registration inside event loop
QTimer.singleShot(200, register_hotkey)
app.exec()
```

**Lessons Learned:**
- keyboard library hooks work best when Qt event loop is already running
- QTimer.singleShot() is the standard pattern for deferring work until after event loop starts

---

### Issue: Erratic Popup Dismiss Behavior (Esc / Click Outside)
**Date:** 2026-01-27
**Reported:** During manual testing after Phase 3
**Status:** SHELVED

**Symptoms:**
- Esc key only works if user first clicks INTO the popup window
- Clicking outside the popup does not always dismiss it
- After clicking outside, popup loses ability to be dismissed by Esc
- Behavior is inconsistent and hard to reproduce

**Hypotheses Tested:**
| ID | Hypothesis | Result |
|----|------------|--------|
| H1 | Window not receiving focus (grabKeyboard) | Tested - broke keyboard input entirely |
| H2 | Qt.WindowType.Popup for auto-dismiss | Erratic, focus issues with input field |
| H3 | Qt.WindowType.Dialog + ActivationChange event | Partially works but still erratic |
| H4 | Timing issue with focus | Not tested |

**Attempted Fixes:**
1. **grabKeyboard()** - Captured all keyboard input at window level, prevented QLineEdit from receiving keystrokes. Reverted.
2. **Qt.WindowType.Popup flag** - Auto-dismiss on outside click, but input field wouldn't accept keyboard input until clicked. Reverted.
3. **Qt.WindowType.Dialog + changeEvent(ActivationChange)** - Better focus handling for input, dismiss on deactivation works sometimes but still erratic.

**Resolution:** SHELVED
- Documented as known issue in DEVPLAN.md and README.md
- Reliable workarounds exist: Esc key (when focused), hotkey toggle (Ctrl+Shift+;), and tray icon click
- Root cause: Frameless dialog windows have inconsistent focus/activation behavior on Windows
- May require platform-specific investigation or native Windows API in future

**Lessons Learned:**
- Qt.WindowType.Popup and Qt.WindowType.Dialog have fundamentally different focus behaviors
- Popup: auto-dismiss but poor keyboard focus to child widgets
- Dialog: good keyboard focus but no auto-dismiss, requires manual implementation
- Frameless windows compound these issues
- When a bug is erratic and workarounds exist, shelving with documentation is acceptable

---

### Issue: UI Visibility (White-on-White)
**Date:** 2026-01-27
**Reported:** During manual testing of Phase 4

**Symptoms:**
- Input field text invisible (white text on white background)
- Timezone dropdown text invisible
- Overall UI had poor contrast

**Root Cause:**
- Default Qt styling inherits system theme colors
- Frameless window with white background but widgets using system theme (which may be dark)

**Fix Applied:**
- Implemented dark theme as default
- Explicit styling for all UI components

**Color Scheme (Dark Theme):**
| Element | Color |
|---------|-------|
| Window background | #2D2D2D |
| Header background | #1E1E1E |
| Title text | #FFFFFF |
| Labels | #AAAAAA |
| Input background | #3D3D3D |
| Input text | #FFFFFF |
| Placeholder text | #888888 |
| Default values | #666666 (muted) |
| Converted values | #FFFFFF (bright) |
| Hover background | #3D3D3D |
| Borders | #555555 |
| Accent (focus) | #0078D4 |

**Lessons Learned:**
- Always set explicit colors for all UI elements in custom-styled windows
- System theme inheritance can cause visibility issues
- Dark theme provides better contrast and modern look

---

## Phase 4: Popup Window Shell

### Phase 4a: PopupWindow Class
**Date:** 2026-01-27
**Objective:** Create window with basic layout

**Changes:**
- [x] Created full PopupWindow class with 3-section layout (header, input, output)
- [x] Added OutputRow class for clickable output format rows
- [x] Implemented hover effect on output rows (#F0F0F0)
- [x] Connected click-to-copy signal for output rows

**Tests Passed:**
- Window size: 500x400
- All sections render correctly

**Issues Encountered:**
- None

**Lessons Learned:**
- QFrame with custom styling works well for row-based layouts
- Signal/slot pattern clean for row click handling

---

### Phase 4b: Window Positioning
**Date:** 2026-01-27
**Objective:** Center window on screen

**Changes:**
- [x] show_centered() calculates center based on primary screen geometry
- [x] Uses availableGeometry() to respect taskbar

**Tests Passed:**
- Window appears centered on hotkey/tray click

**Issues Encountered:**
- None (already implemented in earlier phases)

**Lessons Learned:**
- QApplication.primaryScreen().availableGeometry() gives usable area

---

### Phase 4c: Input Field
**Date:** 2026-01-27
**Objective:** Auto-focused input field

**Changes:**
- [x] QLineEdit with placeholder text
- [x] Auto-focused when popup opens
- [x] returnPressed signal connected for Enter key
- [x] textChanged signal connected for live updates
- [x] Clear button (X) to reset input

**Tests Passed:**
- Input field has focus: True
- Placeholder text displays correctly
- Clear button clears and refocuses

**Issues Encountered:**
- None

**Lessons Learned:**
- selectAll() after setFocus() provides good UX for paste-and-replace

---

### Phase 4d: Timezone Selector
**Date:** 2026-01-27
**Objective:** Dropdown with timezone options

**Changes:**
- [x] QComboBox with 5 timezone options (UTC, Pacific, Eastern, Mountain, Central)
- [x] Loads saved timezone from config on startup
- [x] Saves selection to config when changed
- [x] Positioned in header section

**Tests Passed:**
- Timezone options: ['UTC', 'Pacific', 'Eastern', 'Mountain', 'Central']
- Current selection persists

**Issues Encountered:**
- None

**Lessons Learned:**
- QComboBox.currentTextChanged is cleaner than currentIndexChanged for string values

---

### Phase 4e: Output Area
**Date:** 2026-01-27
**Objective:** Placeholder output display

**Changes:**
- [x] 7 output rows: ISO 8601, SQL friendly, Human readable, With timezone, Full, Seconds, Milliseconds
- [x] Each row has label (fixed width) and value (monospace font)
- [x] Placeholder values display in grey (#999999)
- [x] Click on row copies value to clipboard
- [x] Hover effect on rows

**Tests Passed:**
- Number of output rows: 7
- ISO 8601 placeholder: 2025-01-26T14:22:12-08:00
- All rows clickable

**Issues Encountered:**
- None

**Lessons Learned:**
- Consolas font provides good monospace display for timestamps

---

## Phase 5: Conversion Logic

### Phase 5a: Input Type Detection
**Date:** 2026-01-27
**Objective:** Detect Unix vs Human datetime input

**Changes:**
- [x] Implemented `detect_input_type()` method in Converter class
- [x] Detects Unix seconds (10 digits), milliseconds (13+ digits), float timestamps
- [x] Parses ISO 8601 (with/without timezone), SQL format, date-only
- [x] Added `MILLISECONDS_THRESHOLD` constant for clarity
- [x] Returns tuple of (type, parsed_datetime, unix_timestamp)

**Tests Passed:**
- ✓ Unix seconds detected correctly (1737926532)
- ✓ Unix milliseconds detected correctly (1737926532000)
- ✓ Float timestamps converted to milliseconds
- ✓ ISO 8601 formats parsed (with Z, with offset, without timezone)
- ✓ SQL format parsed (2025-01-26 14:22:12)
- ✓ Date-only parsed with midnight assumption

**Issues Encountered:**
- None

**Lessons Learned:**
- RE2-style regex patterns work well for datetime parsing
- Named constants improve code readability

---

### Phase 5b: Unix to Human Conversion
**Date:** 2026-01-27
**Objective:** Convert Unix timestamps to all human formats

**Changes:**
- [x] Implemented `_unix_to_datetime()` for timestamp to datetime conversion
- [x] Implemented `_format_datetime()` for all 5 output formats
- [x] Added DST-aware timezone abbreviations (PST/PDT, EST/EDT, etc.)
- [x] Custom 12-hour clock formatting with AM/PM

**Tests Passed:**
- ✓ ISO 8601 format with UTC offset (2025-01-26T13:22:12-08:00)
- ✓ SQL friendly format (2025-01-26 13:22:12)
- ✓ Human readable format (Jan 26, 2025 1:22 PM)
- ✓ With timezone format (Jan 26, 2025 1:22:12 PM PST)
- ✓ Full format (Sunday, January 26, 2025 at 1:22:12 PM PST)

**Issues Encountered:**
- None

**Lessons Learned:**
- pytz handles DST transitions automatically
- Custom formatting gives more control than strftime for complex formats

---

### Phase 5c: Human to Unix Conversion
**Date:** 2026-01-27
**Objective:** Parse human dates and convert to Unix

**Changes:**
- [x] Implemented `_datetime_to_unix()` for datetime to timestamp conversion
- [x] Implemented `_parse_datetime()` with regex patterns for multiple formats
- [x] Timezone-aware parsing respects input timezone if provided
- [x] Falls back to selected timezone if no timezone in input

**Tests Passed:**
- ✓ ISO 8601 → Unix seconds and milliseconds
- ✓ SQL format → Unix
- ✓ Date only → Unix (midnight in selected timezone)
- ✓ Timezone offset preserved when parsing ISO 8601 with offset

**Issues Encountered:**
- None

**Lessons Learned:**
- pytz.localize() is preferred over replace(tzinfo=) for naive datetimes
- datetime.timezone (stdlib) works for fixed offsets from parsed input

---

### Phase 5d: Timezone Application
**Date:** 2026-01-27
**Objective:** Apply selected timezone to conversions

**Changes:**
- [x] `set_timezone()` method updates converter timezone
- [x] `_get_tz_abbrev()` returns correct DST-aware abbreviation
- [x] All output formats respect selected timezone
- [x] Timezone selector in UI triggers re-conversion

**Tests Passed:**
- ✓ UTC conversions correct
- ✓ Pacific timezone shows PST/PDT appropriately
- ✓ Changing timezone updates all output values
- ✓ DST abbreviations display correctly

**Issues Encountered:**
- None

**Lessons Learned:**
- Storing both timezone name and pytz object simplifies lookups

---

### Phase 5e: Edge Case Handling
**Date:** 2026-01-27
**Objective:** Handle invalid input, out of range timestamps

**Changes:**
- [x] Timestamp range validation (1970-2100)
- [x] Invalid input detection with helpful error message
- [x] Error display in UI with red text styling
- [x] Added `set_error_style()` method to OutputRow class

**Tests Passed:**
- ✓ Invalid input shows: "Could not parse input..."
- ✓ Out of range (>2100) shows: "Timestamp out of supported range..."
- ✓ Negative timestamps rejected (pre-1970)
- ✓ Error displayed in red (#FF6666)

**Issues Encountered:**
- None

**Lessons Learned:**
- Encapsulating error styling in a method improves maintainability

---

### Phase 5 UI Integration
**Date:** 2026-01-27
**Objective:** Connect conversion logic to PopupWindow

**Changes:**
- [x] Created Converter instance in PopupWindow.__init__
- [x] Implemented live current time display with QTimer (1 second interval)
- [x] Live mode shows grey/muted values, converted mode shows bright white
- [x] `_perform_conversion()` handles all conversion and display logic
- [x] Timer starts on show, stops on hide for efficiency
- [x] Clear button returns to live mode

**Tests Passed:**
- ✓ Live time updates every second when popup visible
- ✓ Typing input switches to conversion mode
- ✓ Clearing input returns to live mode
- ✓ Timezone change updates display immediately
- ✓ All 7 output rows populated correctly

**Issues Encountered:**
- None

**Lessons Learned:**
- QTimer.stop() in hideEvent prevents unnecessary background processing
- State management (is_live_mode) keeps UI behavior predictable

---

## Phase 6: Output Display Integration

### Phase 6 Summary
**Date:** 2026-01-27
**Objective:** Connect conversion logic to UI, implement live current time

**Note:** Phase 6 functionality was implemented during Phase 5. This phase serves as verification that all requirements are met.

**Verification Results:**
- [x] `PopupWindow._show_live_time()` exists and works
- [x] `PopupWindow._perform_conversion()` exists and works
- [x] `OutputRow.set_value(value, is_default)` supports state coloring
- [x] `OutputRow.set_error_style()` provides red error text
- [x] `Converter.get_current_time_formats()` returns live time
- [x] QTimer updates live display every second
- [x] Timer starts on show, stops on hide

**All Phase 6 tests passed - no additional implementation needed.**

**Lessons Learned:**
- When phases are tightly coupled, implementing them together can be more efficient
- Verification testing confirms completeness without redundant work

---

## Phase 7: Click-to-Copy and Auto-Close

### Phase 7 Summary
**Date:** 2026-01-27
**Objective:** Implement final UX polish for output row interactions

**Changes:**
- [x] Click-to-copy already implemented (clicked signal emits value)
- [x] Hover effect already implemented (enterEvent/leaveEvent with #3D3D3D background)
- [x] Added click flash animation (200ms lighter #4D4D4D background)
- [x] Added auto-close after copy (500ms delay via QTimer.singleShot)
- [x] Clear button already implemented

**Implementation Details:**

**Flash Animation (OutputRow._flash_animation):**
```python
def _flash_animation(self):
    self.setStyleSheet("background-color: #4D4D4D;")
    QTimer.singleShot(200, lambda: self.setStyleSheet("background-color: #3D3D3D;"))
```

**Auto-Close (PopupWindow._on_output_clicked):**
```python
def _on_output_clicked(self, value: str):
    clipboard = QApplication.clipboard()
    clipboard.setText(value)
    QTimer.singleShot(500, self.hide)
```

**Tests Passed:**
- ✓ Click output row copies value only (not label)
- ✓ Hover changes background to #3D3D3D
- ✓ Click shows brief flash (#4D4D4D for 200ms)
- ✓ Window closes 500ms after copy
- ✓ Clear button empties input and returns to live state

**Issues Encountered:**
- None

**Lessons Learned:**
- QTimer.singleShot with lambda provides clean delayed callbacks
- Flash animation timing (200ms) is subtle but noticeable
- Auto-close delay (500ms) allows user to see the feedback

---

---

## Phase 7 Enhancements: Debounce & Styling

### Phase 7d: Input Debounce and Shared Constants
**Date:** 2026-01-28
**Objective:** Reduce redundant conversions and centralize shared resources

**Changes:**
- [x] Added QTimer-based debounce (250ms) to `_on_input_changed` in `popup_window.py`
- [x] Ensured Enter key submission bypasses debounce for immediate feedback
- [x] Introduced `_setup_debounce_timer` helper and state guards for timers
- [x] Refactored timezone lists and color constants into new `constants.py`
- [x] Adjusted converter to import shared timezone metadata

**Tests Passed:**
- ✓ Rapid typing triggers single conversion after pause
- ✓ Enter submits conversion immediately even during debounce window
- ✓ Timezone dropdown reflects converter selection after refactor
- ✓ validate_changes

**Issues Encountered:**
- None

**Lessons Learned:**
- Centralizing UI constants simplifies future theming updates
- Debouncing via `QTimer` keeps implementation idiomatic to Qt

### Phase 7e: Output Layout Adjustments
**Date:** 2026-01-28
**Objective:** Improve readability of output rows and error messages

**Changes:**
- [x] Enabled word wrap and vertical alignment for output value labels
- [x] Expanded label column width to keep titles (e.g., "Full:") visible
- [x] Allowed row height to grow with wrapped content while maintaining styling
- [x] Added hover state tracking so flash animation restores correct background

**Tests Passed:**
- ✓ Long error messages wrap within window bounds
- ✓ Output labels no longer truncate at 500px width
- ✓ Hover state restored correctly after flash animation
- ✓ validate_changes

**Issues Encountered:**
- None

**Lessons Learned:**
- Tracking hover state avoids conflicts between animations and pointer events
- Slightly wider label columns can prevent tooltip requirements later on

---

## Phase 8: Packaging and Distribution

### Phase 8a: Audit and Gap Analysis
**Date:** 2026-01-28
**Objective:** Inventory packaging assets and capture blockers before rebuilding automation

**Changes:**
- Reviewed existing PyInstaller spec, hooks directory, requirements, and resource icons
- Updated DEVPLAN Phase 8 to spell out subphases (8a–8d) and highlight build script guardrails
- Removed redundant standalone packaging docs; consolidated plan information into DEVPLAN

**Tests Passed:**
- ✓ Manual inspection confirms icons generated in `src/resources/`

**Issues Encountered:**
- Legacy helper plans under `.llms/plans/` cannot be deleted via tooling (permission limitation); noted for manual cleanup outside session

**Lessons Learned:**
- Keep all active planning in DEVPLAN/DEVLOG only to avoid diverging instructions
- Document command syntax explicitly to prevent PowerShell from mis-parsing Unix-style flags

---

### Phase 8b: Build Script Restoration
**Date:** 2026-01-28
**Objective:** Recreate build automation without triggering self-deletion loop

**Changes:**
- Rewrote `scripts/build/build.ps1` to resolve project root via the script path and use absolute operations
- Updated clean routine to delete only `dist/` and non-spec contents of `build/`, preventing the previous self-delete bug
- Standardized PowerShell invocation flags (`-Clean -Mode onefile`) and dropped Unix `--flag` syntax that ValidateSet rejected
- Added option to toggle between spec-driven build and direct CLI invocation

**Tests Passed:**
- ✓ `pwsh -ExecutionPolicy Bypass -File "<abs path>\scripts\build\build.ps1" -Clean -Mode onefile` executes without removing the script directory

**Issues Encountered:**
- Early runs failed when spec used relative paths; fixed by computing project root once per execution
- First build produced 236 MB EXE because `collect_submodules('PySide6')` pulled the entire Qt stack; trimmed hidden imports to core modules and rebuilt

**Lessons Learned:**
- Always derive cleanup targets from explicit absolute paths to avoid accidental recursive deletes
- Avoid overly broad hidden-import collection; include only modules actually used to keep bundle size reasonable (~46 MB)

---

### Phase 8c: Artifact Build and Validation
**Date:** 2026-01-28
**Objective:** Generate distributable EXE and confirm basic integrity

**Changes:**
- Ran clean onefile build via restored script; PyInstaller outputs in `dist/TimestampConverter.exe`
- Reduced bundle size from ~236 MB to ~46 MB by limiting hidden imports

**Tests Passed:**
- ✓ EXE generated successfully with embedded icon
- ✓ File size 47.8 MB (`Get-Item dist/TimestampConverter.exe | Format-List Length`)

**Issues Encountered:**
- None beyond PySide6 dependency warnings for unused SQL drivers (accepted for now)

**Lessons Learned:**
- PyInstaller warnings about optional DB drivers can be ignored unless functionality requires them; consider excluding plugins later for further size reduction

---

### Phase 8d: Release Packaging and Documentation
**Date:** [Pending]
**Objective:** Zip artifacts, produce hashes, and update release notes

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 8e: Next Actions
**Date:** 2026-01-28
**Objective:** Capture follow-up steps before shipping

**Recommendations:**
1. Complete smoke testing of `dist/TimestampConverter.exe` on dev machine and Windows Sandbox; document results
2. Assemble release ZIP with README, LICENSE, executable, plus `release/HASHES.txt` and drafted notes
3. Consider pruning unused PySide6 plugins (e.g., SQL drivers) via PyInstaller excludes to lower size further
4. Investigate code-signing process to mitigate SmartScreen prompts prior to public distribution

---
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
