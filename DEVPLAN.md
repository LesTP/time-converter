# Development Plan - Unix Timestamp Converter

## Product Vision

### Problem Statement
Data engineers and DBAs regularly work with Unix timestamps in SQL queries. Converting between timestamps and human-readable formats requires:
- Switching to a browser/tool
- Finding a converter
- Copy/paste/convert workflow
- Switching back

This creates friction in flow state during database work.

### Solution
Lightweight system tray utility with global hotkey for instant, frictionless conversion. Zero installation, zero UI chrome, zero cognitive overhead.

### Target User
Data engineers, database administrators, SQL developers who work with timestamps daily.

---

## Requirements

### Functional Requirements

#### FR-2.1: System Tray Presence

**FR-2.1.1: Persistent Tray Icon**
- Application runs in system tray when launched
- Icon visible at all times while application is running
- No main window when application starts (tray-only mode)
- Acceptance: Tray icon visible immediately after launch

**FR-2.1.2: Tray Context Menu**
- Right-click reveals menu: "Start with Windows" (checkbox), "About", "Exit"
- Acceptance: Menu accessible, all items functional

**FR-2.1.3: Auto-Start Configuration**
- User can enable/disable auto-start via tray menu
- When enabled, application adds itself to Windows startup registry
- Preference persists between launches
- Default: disabled
- Acceptance: Auto-start toggle works correctly and persists

---

#### FR-2.2: Global Hotkey

**FR-2.2.1: Hotkey Registration**
- Application registers Ctrl+Shift+; as global hotkey
- Hotkey works regardless of which application has focus
- Hotkey triggers popup window
- Acceptance: Hotkey triggers popup from any application

**FR-2.2.2: Tray Icon Click**
- Single-click on tray icon also opens popup window
- Provides alternative access method to hotkey
- Acceptance: Tray icon click triggers popup

**FR-2.2.3: Hotkey Conflict Handling**
- If hotkey is already registered by another application, show error notification
- Acceptance: Clear feedback if hotkey cannot be registered

---

#### FR-2.3: Popup Window

**FR-2.3.1: Window Appearance**
- Small, fixed-size window (approximately 500px width × 400px height)
- Centered on screen
- Always-on-top behavior
- Clean, minimal UI with no unnecessary chrome

**FR-2.3.2: Window Components**
1. **Header:** Timezone selector dropdown (top-right)
2. **Input:** Single-line text input field
3. **Output:** Multiple conversion results (initially showing current time)

**FR-2.3.3: Window Behavior**
- Appears centered when hotkey pressed
- Input field automatically focused (ready for paste)
- Closes on Esc key
- Closes when clicking outside window
- Closes automatically after copying a result
- Remembers last timezone selection
- Acceptance: All close triggers work correctly

---

#### FR-2.4: Timezone Handling

**FR-2.4.1: Timezone Selector**
Available options:
- UTC
- Pacific (PST/PDT with automatic DST handling)
- Eastern (EST/EDT with automatic DST handling)
- Mountain (MST/MDT with automatic DST handling)
- Central (CST/CDT with automatic DST handling)
- Local (system timezone, if different from above)

**FR-2.4.2: Timezone Persistence**
- Last selected timezone saved to config file
- Persists between application launches
- Default: UTC

**FR-2.4.3: Timezone Application**
- When converting Unix → Human: interprets timestamp in selected timezone
- When converting Human → Unix: treats input datetime as being in selected timezone
- All output formats reflect selected timezone
- Acceptance: DST transitions handled correctly

---

#### FR-2.5: Input Handling

**FR-2.5.1: Input Field Behavior**
- Single-line text input, approximately 40 characters visible
- Auto-focused when window appears
- Press Enter to trigger conversion
- Debounced automatic conversion fires 250ms after typing stops
- Clear button (small X icon) to clear input

**FR-2.5.2: Input Format Detection**

**Unix Timestamp (seconds):**
- 10 digits (Examples: 1609459200, 1737926532)

**Unix Timestamp (milliseconds):**
- 13 digits (Examples: 1609459200000, 1737926532000)

**Human Datetime Formats:**
- ISO 8601: 2025-01-26T14:22:12 or 2025-01-26T14:22:12Z or 2025-01-26T14:22:12-08:00
- SQL Format: 2025-01-26 14:22:12
- Date Only: 2025-01-26 (assumes midnight in selected timezone)
- Common Format: Jan 26, 2025 2:22 PM (if parseable)

**FR-2.5.3: Input Validation**
- If input cannot be parsed, show error message
- Error replaces output area with: "Could not parse input. Expected Unix timestamp or date format like: 2025-01-26 14:22:12"
- Error shown in red text

**FR-2.5.4: Empty Input Behavior**
- When input is empty, output area shows current time in all formats
- Current time updates every second while input remains empty

---

#### FR-2.6: Output Display

**FR-2.6.1: Default State (Empty Input)**
- Text color: Light grey (#999999)
- Updates every second
- All rows clickable/copyable

**FR-2.6.2: Converted State (After Input)**
- Text color: Solid black (#000000)
- Static values (no live updates)
- All rows clickable/copyable
- Long values wrap within the output row so messages stay within the window

**FR-2.6.3: Output Formats - Unix to Human**
```
ISO 8601:           2025-01-26T14:22:12-08:00
SQL friendly:       2025-01-26 14:22:12
Human readable:     Jan 26, 2025 2:22 PM
With timezone:      Jan 26, 2025 2:22:12 PM PST
Full:               Sunday, January 26, 2025 at 2:22:12 PM PST
```

**FR-2.6.4: Output Formats - Human to Unix**
```
Seconds:            1737926532
Milliseconds:       1737926532000
```

**FR-2.6.5: Output Row Interaction**
- Each output row is clickable
- Hover effect: subtle background color change (#F0F0F0)
- Click copies ONLY the value (not the label)
- Visual feedback on click: brief flash animation (200ms)
- After copy, window auto-closes (500ms delay for feedback visibility)

---

#### FR-2.7: Edge Cases and Special Handling

**FR-2.7.1: Timestamp Range**
- Support timestamps from 1970 to 2100
- Out-of-range timestamps show error: "Timestamp out of supported range (1970-2100)"

**FR-2.7.2: Ambiguous Date Input**
- Date-only input assumes midnight (00:00:00) in selected timezone

**FR-2.7.3: Timezone Offset in Input**
- If input includes timezone offset, respect that offset
- Override selected timezone for this conversion only
- Show warning indicator: "Using timezone from input"

**FR-2.7.4: Millisecond Detection**
- Timestamps with >10 digits automatically detected as milliseconds
- Both second and millisecond outputs always shown for Human→Unix conversion

---

### Non-Functional Requirements

#### NFR-3.1: Performance

**NFR-3.1.1: Startup Time**
- Application launches in <500ms
- Tray icon appears immediately

**NFR-3.1.2: Response Time**
- Popup window appears within 100ms of hotkey press
- Conversions complete instantly (<50ms)
- Live current time updates smoothly (1 second interval)

**NFR-3.1.3: Resource Usage**
- Minimal memory footprint while in tray (<50MB)
- Negligible CPU usage while idle

---

#### NFR-3.2: Reliability

**NFR-3.2.1: Crash Recovery**
- Application handles all foreseeable errors gracefully
- No crashes on invalid input
- No crashes if hotkey conflict exists

**NFR-3.2.2: Data Integrity**
- All timestamp conversions mathematically accurate
- Timezone calculations respect DST transitions
- No rounding errors in millisecond conversions

**NFR-3.2.3: Configuration Persistence**
- Preferences saved reliably
- Corrupted config file handled gracefully (revert to defaults)

---

#### NFR-3.3: Usability

**NFR-3.3.1: Keyboard Navigation**
- Tab key navigates between timezone selector and input field
- Enter triggers conversion
- Esc closes window
- No mouse required for basic workflow

**NFR-3.3.2: Visual Clarity**
- Clear visual distinction between default state (grey) and converted state (black)
- Labels clearly identify each format
- Error messages prominent and readable

---

## Design Specifications

### UI Specification

**Visual Design:**
Window dimensions: 500px × 400px (fixed, no resize)

**Color scheme (Dark Theme - Default):**
- Background: #2D2D2D
- Header background: #1E1E1E
- Text (labels): #AAAAAA
- Text (default/live values): #666666
- Text (converted values): #FFFFFF
- Input background: #3D3D3D
- Input text: #FFFFFF
- Placeholder text: #888888
- Hover: #3D3D3D
- Click flash: #4D4D4D
- Error: #FF6666
- Border: #555555
- Accent (focus): #0078D4

**Typography:**
- Font family: System default (Segoe UI on Windows)
- Label: 11pt, regular weight
- Value: 11pt, regular weight (monospace for timestamps)

**Layout:**
```
┌─────────────────────────────────────────┐
│  Timestamp Converter   [Timezone: UTC ▼]│ ← Header (30px)
├─────────────────────────────────────────┤
│                                         │
│  [_________________________________] ⌫  │ ← Input (50px)
│                                         │
├─────────────────────────────────────────┤
│  ISO 8601:        2025-01-26T14:22:12Z │ ← Output rows
│  SQL friendly:    2025-01-26 14:22:12  │   (35px each)
│  Human readable:  Jan 26, 2025 2:22 PM │
│  With timezone:   Jan 26, 2025 2:22 PST│
│  Full:            Sunday, January 26...│
│                                         │
│  Seconds:         1737926532            │
│  Milliseconds:    1737926532000         │
└─────────────────────────────────────────┘
```

### Technical Architecture

**Technology Stack:**
- Python 3.10+ with PySide6 (Qt for Python)
- pytz for timezone handling
- keyboard library for global hotkey registration
- PyInstaller for packaging

**Component Structure:**
```
src/
├── main.py              # Entry point, QApplication setup
├── tray_app.py          # System tray management
├── popup_window.py      # Conversion window UI
├── converter.py         # Conversion logic
├── config.py            # Settings persistence
├── hotkey_manager.py    # Global hotkey registration
└── resources/
    └── icon.png         # Tray icon
```

**Data Model - Configuration File:**
Location: `%APPDATA%/timestamp-converter/config.json`

```json
{
  "version": "1.0",
  "timezone": "UTC",
  "auto_start": false,
  "hotkey": "Ctrl+Shift+;",
  "window_size": {
    "width": 500,
    "height": 400
  }
}
```

---

## Decisions

### Decision Log

**D-001: Technology Stack - Python + PySide6**
Date: 2025-01-26
Status: Closed
Priority: Critical

Decision: Use Python 3.10+ with PySide6 (Qt) for cross-platform GUI

Rationale:
- Cross-platform capability (Windows primary, Mac/Linux future)
- Excellent system tray and global hotkey support
- Claude Code handles Python well
- PyInstaller produces single executable
- Strong datetime/timezone libraries in Python stdlib

Trade-offs:
- Larger executable (~50-80MB) vs C# WPF (~5MB)
- Slightly slower startup vs native C#
- Worth it for cross-platform portability

Revisit if: Windows-only distribution becomes permanent requirement

---

**D-002: Global Hotkey Selection - Ctrl+Shift+;**
Date: 2025-01-26
Status: Closed
Priority: Important

Decision: Use Ctrl+Shift+; as global hotkey (with tray icon click as alternative)

Rationale:
- Uncommon combination (most browser shortcuts taken)
- Ctrl+Shift+T conflicts with "new tab" in browsers
- Easy one-hand reach
- Semicolon mnemonic (colon separates time components)
- Tray icon click provides mouse-based alternative

Trade-offs:
- Not as intuitive as Ctrl+Shift+T (but that's taken)
- Requires reaching for punctuation key
- Acceptable trade-off for conflict-free operation

Revisit if: Multiple users report conflicts with other software

---

**D-003: Output Display - Live Current Time in Default State**
Date: 2025-01-26
Status: Closed
Priority: Important

Decision: Show live current time in all formats (grey text) when input empty

Rationale:
- Solves "what's the timestamp for now?" without extra UI
- Uses otherwise empty output space
- Visual distinction (grey vs black) clarifies state
- All formats remain clickable for quick copy

Trade-offs:
- Updates every second (minimal CPU cost)
- Slightly more complex state management
- Clean UX win outweighs complexity

Revisit if: Performance issues on low-end hardware

---

**D-004: Auto-Close After Copy**
Date: 2025-01-26
Status: Closed
Priority: Important

Decision: Window auto-closes 500ms after user clicks to copy a format

Rationale:
- Minimizes workflow interruption
- User rarely needs multiple formats simultaneously
- 500ms delay allows visual feedback to complete
- Esc key still available for manual close

Trade-offs:
- User must reopen window if they want multiple formats
- Worth it for streamlined single-format workflow (majority case)

Revisit if: User feedback indicates frequent multi-format needs

---

## Development Phases

### Phase 1: Project Setup ✅ COMPLETE

**Objective:** Initialize Python project with core dependencies and basic structure

**Steps:**
- 1a: ✅ Initialize Python project, install dependencies (PySide6, pytz, keyboard)
- 1b: ✅ Create basic application structure (main.py, component stubs)
- 1c: ✅ Set up configuration management (ConfigManager class, JSON persistence)

**Tests (Phase level):**
- [x] Application launches without errors
- [x] Config file created in %APPDATA%\timestamp-converter\
- [x] All dependencies import successfully

---

### Phase 2: System Tray Implementation ✅ COMPLETE

**Objective:** Create functional system tray icon with context menu

**Steps:**
- 2a: ✅ Create tray icon with placeholder functionality
- 2b: ✅ Implement context menu (Exit, About)
- 2c: ✅ Add auto-start configuration toggle (Windows registry)
- 2d: ✅ Add tray icon click to open window

**Tests (Phase level):**
- [x] Tray icon visible on launch
- [x] Right-click menu appears with all options
- [x] Exit closes application cleanly
- [x] About shows app version
- [x] Auto-start toggle persists across restarts
- [x] Single-click on tray icon opens popup

---

### Phase 3: Global Hotkey Registration ✅ COMPLETE

**Objective:** Register Ctrl+Shift+; as global hotkey

**Steps:**
- 3a: ✅ Implement HotkeyManager with keyboard library
- 3b: ✅ Handle registration errors gracefully
- 3c: ✅ Connect hotkey to popup window trigger

**Tests (Phase level):**
- [x] Hotkey triggers from any application
- [x] Error notification if hotkey already taken
- [x] Hotkey callback triggers popup toggle

---

### Phase 4: Popup Window Shell ✅ COMPLETE

**Objective:** Create popup window UI without conversion logic

**Steps:**
- 4a: ✅ Create PopupWindow class with layout
- 4b: ✅ Implement window positioning (centered)
- 4c: ✅ Add input field with auto-focus
- 4d: ✅ Add timezone selector dropdown
- 4e: ✅ Add output area (static placeholder text)

**Tests (Phase level):**
- [x] Window appears centered on hotkey
- [x] Input field focused automatically
- [x] Timezone dropdown shows all options
- [x] Esc closes window
- [x] Click outside closes window (erratic - see known issues)

---

### Phase 5: Conversion Logic ✅ COMPLETE

**Objective:** Implement bidirectional timestamp conversion

**Steps:**
- 5a: ✅ Implement input type detection
- 5b: ✅ Implement Unix → Human conversions
- 5c: ✅ Implement Human → Unix conversions
- 5d: ✅ Add timezone application
- 5e: ✅ Handle edge cases (invalid input, out of range)

**Tests (Phase level):**
- [x] Unix seconds → all human formats (correct)
- [x] Unix milliseconds → all human formats (correct)
- [x] ISO 8601 → Unix (correct)
- [x] SQL format → Unix (correct)
- [x] Date only → Unix with midnight assumption (correct)
- [x] Invalid input shows error message
- [x] All conversions respect selected timezone
- [x] DST transitions handled correctly

---

### Phase 6: Output Display Integration ✅ COMPLETE

**Objective:** Connect conversion logic to UI, implement live current time

**Note:** Phase 6 was completed as part of Phase 5 implementation.

**Steps:**
- 6a: ✅ Connect Converter to PopupWindow (done in Phase 5)
- 6b: ✅ Implement output formatting and display (done in Phase 5)
- 6c: ✅ Implement live current time in default state (done in Phase 5)
- 6d: ✅ Implement grey → white color change on input (done in Phase 5)
- 6e: ✅ Clear input returns to grey live state (done in Phase 5)

**Tests (Phase level):**
- [x] Empty input shows live current time (grey, updating)
- [x] Paste + Enter shows conversions (white, static)
- [x] Clear input returns to live current time
- [x] All output formats displayed correctly
- [x] Timezone change updates live display immediately

---

### Phase 7: Click-to-Copy and Auto-Close ✅ COMPLETE

**Objective:** Implement final UX polish

**Steps:**
- 7a: ✅ Implement click-to-copy for output rows (already done - signal emits on click)
- 7b: ✅ Add hover effect on output rows (already done - enterEvent/leaveEvent)
- 7c: ✅ Add click flash animation (200ms lighter background)
- 7d: ✅ Implement auto-close after copy (500ms delay)
- 7e: ✅ Add clear button to input field (already done)

**Tests (Phase level):**
- [x] Click output row copies value only (not label)
- [x] Hover changes background color
- [x] Click shows brief flash animation
- [x] Window closes 500ms after copy
- [x] Clear button empties input and returns to live state

---

### Phase 8: Packaging and Distribution

**Objective:** Produce a shippable Windows build and publishable release bundle.

**Subphases:**
- **8a – Audit and Gap Analysis ✅**
  - Completed inventory of packaging assets (`build/timestamp_converter.spec`, `hooks/`, `requirements.txt`, `src/resources/`).
  - Verified generated icon artefacts under `src/resources/` and removed redundant external documentation.
  - Logged packaging scope and automation gaps in `DEVLOG.md`.
- **8b – Build Script Restoration ✅**
  - Recreated `scripts/build/build.ps1` so it activates `venv`, installs requirements, and invokes PyInstaller.
  - Explicitly resolved project root before running clean-up; narrowed deletion to `dist/` and non-spec contents of `build/` to stop the prior self-delete loop.
  - Standardized invocation syntax: `pwsh -ExecutionPolicy Bypass -File "<abs path>\scripts\build\build.ps1" -Mode onefile -Clean` (PowerShell-style flags only).
- **8c – Artifact Build and Validation ✅**
  - Ran clean onefile build; resulting `dist/TimestampConverter.exe` is ~45.8 MB with embedded icon.
  - TODO: Run manual smoke checklist (startup, tray icon, hotkey, conversions) and Windows Sandbox verification.
- **8d – Release Packaging and Documentation ✅**
  - Created `release/TimestampConverter-v1.0.0.zip` containing the executable and README.
  - Generated SHA256 hash in `release/HASHES.txt` and drafted `release/NOTES.md` for publication.
  - Next update: incorporate smoke-test results into notes before tagging.
- **8e – Next Actions (Recommended)**
  - Execute smoke tests on both dev machine and Windows Sandbox; log outcomes in DEVLOG and release notes.
  - Plan tagging/signing flow (signtool, SmartScreen) and evaluate future size optimizations if needed.

**Bundle Size Findings:**
- PyInstaller onefile build with the minimal PySide6 modules required for the popup UI, tray integration, and SVG resources produces a ~48 MB executable. The majority of the payload is the PySide6 Qt runtime plus embedded Python interpreter; removing additional Qt plugins beyond the ones already excluded breaks UI rendering.
- Excluding unused plugins (SQL, web modules) and limiting hidden imports drops the artifact from ~236 MB to ~48 MB, but further reductions require alternative toolchains (e.g., Nuitka, PyOxidizer) or sacrificing portability. Recommendation is to accept ~48 MB for v1.0 and revisit after smoke tests if alternative packagers are worth the complexity.

**Tests (Phase level):**
- [x] Build script runs from repo root without deleting itself or its directory.
- [ ] `dist/TimestampConverter.exe` launches on clean system (Windows Sandbox/VM).
- [ ] No console window appears; tray icon and hotkey function.
- [ ] Executable size remains <100MB and passes smoke checklist.
- [ ] Release bundle includes hashes, notes, and documentation updates.

---

## Testing Strategy

### Unit Tests (Conversion Logic)
- Unix seconds → all human formats
- Unix milliseconds → all human formats
- All human formats → Unix (seconds and milliseconds)
- Edge cases: year boundaries, leap years, DST transitions
- Negative timestamps (pre-1970)
- Out-of-range timestamps

### Integration Tests (System Integration)
- Global hotkey registration
- Tray icon creation
- Window show/hide
- Clipboard operations
- Config file persistence
- Auto-start registry manipulation

### Manual Acceptance Tests (User Workflow)
1. Install → Launch → Verify tray icon appears
2. Press hotkey → Verify window appears centered
3. Paste Unix timestamp → Press Enter → Verify conversions
4. Click format → Verify clipboard contains value
5. Enable auto-start → Restart → Verify app launches
6. Change timezone → Convert → Verify output reflects timezone
7. Empty input → Verify live current time updates

---

## Future Enhancements

### Priority 1: High Value, Low Complexity
- Quick buttons: "Now", "Midnight today", "Start of week", "30 days ago"
- Custom hotkey configuration via settings dialog
- History: Last 10 conversions (accessible via tray menu)

### Priority 2: Nice to Have
- Additional timezone support (beyond US + UTC)
- Dark mode theme
- Conversion from natural language ("3 days ago", "next Monday at 9am")
- Batch conversion (paste multiple timestamps)

### Priority 3: Advanced
- Mac/Linux distribution
- API endpoint for programmatic access
- Browser extension (convert inline in web pages)
- Mobile companion app

---

## Known Limitations (v1.0)

- Single hotkey only (Ctrl+Shift+;)
- Fixed set of output formats
- No conversion history
- No natural language input
- Windows-focused (though cross-platform capable)
- No timezone offset detection from input (future: parse "+0800" suffix)

### Known Issues / TODOs

**Popup Dismiss Behavior (Erratic) - SHELVED**
- **Issue:** Click-outside and Esc dismiss are inconsistent. Sometimes they work, sometimes the popup loses focus and becomes unresponsive to both.
- **Workaround:** Use hotkey (Ctrl+Shift+;) or tray icon click to toggle the popup closed. Esc works when popup has focus. These methods are reliable.
- **Attempted fixes:**
  - H1: `grabKeyboard()` - broke keyboard input to QLineEdit entirely
  - H2: `Qt.WindowType.Popup` flag - auto-dismiss works but input field won't accept keyboard until clicked
  - H3: `Qt.WindowType.Dialog` + `changeEvent(ActivationChange)` - current approach, better focus but dismiss still erratic
- **Root cause hypothesis:** Frameless dialog windows have inconsistent focus/activation behavior on Windows. Qt.WindowType.Popup and Dialog have fundamentally different trade-offs (focus vs auto-dismiss).
- **Priority:** Low (workarounds exist)
- **Future consideration:** May require native Windows API (SetWindowLong, SetForegroundWindow) or a thin border to improve focus handling

**Dark Theme Only (v1.0)**
- Currently only dark theme is implemented
- Light theme option deferred to Priority 2 future enhancements

---

## Technical Reference

### Datetime Format Examples

**Input examples (human → Unix):**
```
- 2025-01-26
- 2025-01-26 14:22:12
- 2025-01-26T14:22:12
- 2025-01-26T14:22:12Z
- 2025-01-26T14:22:12-08:00
```

**Input examples (Unix → human):**
```
- 1737926532 (seconds)
- 1737926532000 (milliseconds)
- 1737926532.123 (seconds with fractional)
```

**Output examples (Unix → human):**
```
- ISO 8601: 2025-01-26T14:22:12-08:00
- SQL friendly: 2025-01-26 14:22:12
- Human readable: Jan 26, 2025 2:22 PM
- With timezone: Jan 26, 2025 2:22:12 PM PST
- Full: Sunday, January 26, 2025 at 2:22:12 PM PST
```

**Output examples (human → Unix):**
```
- Seconds: 1737926532
- Milliseconds: 1737926532000
```

---

## Glossary

- **Unix Timestamp:** Number of seconds (or milliseconds) since January 1, 1970 00:00:00 UTC (Unix epoch)
- **ISO 8601:** International standard for date/time representation (YYYY-MM-DDTHH:MM:SS)
- **DST:** Daylight Saving Time
- **System Tray:** Windows notification area (typically bottom-right of screen)
- **Global Hotkey:** Keyboard shortcut that works regardless of which application has focus
- **PyInstaller:** Tool to package Python applications as standalone executables
