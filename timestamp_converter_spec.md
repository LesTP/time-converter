# Unix Timestamp Converter - Technical Specification

**Version:** 1.0  
**Date:** January 26, 2025  
**Target Platform:** Windows (with cross-platform future option)  
**Author:** Mike

---

## 1. Overview

### 1.1 Purpose
A lightweight system tray utility for bidirectional conversion between Unix timestamps and human-readable datetime formats. Designed to eliminate workflow friction during SQL database work where timestamp conversions are frequent.

### 1.2 Target User
Data engineers, database administrators, and developers who regularly work with Unix timestamps in SQL queries, database inspection, and data analysis.

### 1.3 Core Workflow
1. User copies a timestamp or datetime string
2. User presses global hotkey (Ctrl+Shift+;) OR clicks tray icon
3. Popup window appears with auto-focused input field
4. User pastes string and presses Enter
5. Multiple format conversions appear instantly
6. User clicks desired format to copy it
7. Window auto-closes; user continues working

### 1.4 Design Philosophy
- Zero installation friction (single executable)
- Zero UI friction (hotkey → paste → copy → close)
- Zero cognitive overhead (auto-detect conversion direction)
- Minimal but sufficient feature set

---

## 2. Functional Requirements

### 2.1 System Tray Presence

**FR-2.1.1: Persistent Tray Icon**
- Application runs in system tray when launched
- Icon visible at all times while application is running
- No main window when application starts (tray-only mode)

**FR-2.1.2: Tray Context Menu**
- Right-click tray icon reveals context menu with:
  - "Start with Windows" (checkbox, toggles auto-start)
  - "About" (shows app version and basic info)
  - "Exit" (closes application)

**FR-2.1.3: Auto-Start Configuration**
- User can enable/disable auto-start via tray menu
- When enabled, application adds itself to Windows startup registry
- Preference persists between launches
- Default: disabled

**Acceptance Criteria:**
- Tray icon visible immediately after launch
- Context menu accessible via right-click
- Auto-start toggle works correctly and persists
- Application starts with Windows when enabled

---

### 2.2 Global Hotkey

**FR-2.2.1: Hotkey Registration**
- Application registers Ctrl+Shift+; as global hotkey
- Hotkey works regardless of which application has focus
- Hotkey triggers popup window

**FR-2.2.2: Tray Icon Click**
- Single-click on tray icon also opens popup window
- Provides alternative access method to hotkey
- Same popup behavior as hotkey trigger

**FR-2.2.3: Hotkey Conflict Handling**
- If hotkey is already registered by another application, show error notification
- Tray menu includes option to view/change hotkey (future enhancement)

**Acceptance Criteria:**
- Hotkey triggers popup from any application
- Tray icon click triggers popup
- Hotkey does not interfere with system or other application shortcuts
- Clear feedback if hotkey cannot be registered

---

### 2.3 Popup Window

**FR-2.3.1: Window Appearance**
- Small, fixed-size window (approximately 500px width × 400px height)
- Centered on screen
- Always-on-top behavior (stays above other windows)
- Clean, minimal UI with no unnecessary chrome

**FR-2.3.2: Window Components**
Window contains three sections:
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

**Acceptance Criteria:**
- Window appears instantly on hotkey press
- Window is properly centered and sized
- Input field ready for immediate paste
- All close triggers work correctly

---

### 2.4 Timezone Handling

**FR-2.4.1: Timezone Selector**
- Dropdown in window header showing current timezone selection
- Available options:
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

**Acceptance Criteria:**
- Timezone selector works correctly
- Selection persists across restarts
- All conversions respect selected timezone
- DST transitions handled correctly

---

### 2.5 Input Handling

**FR-2.5.1: Input Field Behavior**
- Single-line text input, approximately 40 characters visible
- Auto-focused when window appears
- Press Enter to trigger conversion
- Clear button (small X icon) to clear input

**FR-2.5.2: Input Format Detection**
Application auto-detects input type:

**Unix Timestamp (seconds):**
- 10 digits
- Examples: 1609459200, 1737926532

**Unix Timestamp (milliseconds):**
- 13 digits
- Examples: 1609459200000, 1737926532000

**Human Datetime Formats:**
- ISO 8601: 2025-01-26T14:22:12 or 2025-01-26T14:22:12Z or 2025-01-26T14:22:12-08:00
- SQL Format: 2025-01-26 14:22:12
- Date Only: 2025-01-26 (assumes midnight in selected timezone)
- Common Format: Jan 26, 2025 2:22 PM (if parseable)

**FR-2.5.3: Input Validation**
- If input cannot be parsed as either Unix timestamp or datetime, show error message
- Error replaces output area with: "Could not parse input. Expected Unix timestamp or date format like: 2025-01-26 14:22:12"
- Error shown in red text

**FR-2.5.4: Empty Input Behavior**
- When input is empty, output area shows current time in all formats (see FR-2.6.1)
- Current time updates every second while input remains empty

**Acceptance Criteria:**
- All listed formats correctly detected and parsed
- Invalid input produces clear error message
- Empty input shows live current time
- Clear button works correctly

---

### 2.6 Output Display

**FR-2.6.1: Default State (Empty Input)**
When input field is empty, output area displays current time in all formats:
- Text color: Light grey (#999999)
- Updates every second
- All rows clickable/copyable
- Shows both Unix formats and all human-readable formats

**FR-2.6.2: Converted State (After Input)**
When user provides input and presses Enter:
- Text color: Solid black (#000000)
- Static values (no live updates)
- Shows only relevant conversions (Unix→Human OR Human→Unix)
- All rows clickable/copyable

**FR-2.6.3: Output Formats - Unix to Human**
When converting Unix timestamp to human-readable:

```
ISO 8601:           2025-01-26T14:22:12-08:00
SQL friendly:       2025-01-26 14:22:12
Human readable:     Jan 26, 2025 2:22 PM
With timezone:      Jan 26, 2025 2:22:12 PM PST
Full:               Sunday, January 26, 2025 at 2:22:12 PM PST
```

**Format details:**
- ISO 8601: Includes timezone offset
- SQL friendly: Standard SQL datetime format (no timezone indicator)
- Human readable: Month spelled out, 12-hour time
- With timezone: Includes timezone abbreviation (PST/PDT/EST/etc)
- Full: Day of week, full date, 12-hour time with timezone

**FR-2.6.4: Output Formats - Human to Unix**
When converting human-readable datetime to Unix:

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

**Acceptance Criteria:**
- Default state shows live current time in grey
- Converted state shows static results in black
- All format outputs are accurate and correctly formatted
- Click-to-copy works reliably
- Visual feedback is clear and responsive
- Auto-close timing feels natural

---

### 2.7 Edge Cases and Special Handling

**FR-2.7.1: Timestamp Range**
- Support timestamps from 1970 to 2100 (Unix epoch 0 to ~4 billion)
- Support negative timestamps (pre-1970) if technically simple
- Out-of-range timestamps show error: "Timestamp out of supported range (1970-2100)"

**FR-2.7.2: Ambiguous Date Input**
- Date-only input (e.g., "2025-01-26") assumes midnight (00:00:00) in selected timezone
- No time component needed; midnight is default

**FR-2.7.3: Timezone Offset in Input**
- If input includes timezone offset (e.g., "2025-01-26T14:22:12-05:00"), respect that offset
- Override selected timezone for this conversion only
- Show warning indicator: "Using timezone from input"

**FR-2.7.4: Millisecond Detection**
- Timestamps with >10 digits automatically detected as milliseconds
- No manual toggle needed
- Both second and millisecond outputs always shown for Human→Unix conversion

**FR-2.7.5: Invalid Input Handling**
- Show clear, friendly error messages
- Do not crash or show technical error details
- Examples:
  - "Could not parse input"
  - "Invalid date format"
  - "Timestamp out of range"

**Acceptance Criteria:**
- All edge cases handled gracefully
- Error messages are user-friendly
- No crashes on invalid input
- Ambiguous inputs handled logically

---

## 3. Non-Functional Requirements

### 3.1 Performance

**NFR-3.1.1: Startup Time**
- Application launches in <500ms
- Tray icon appears immediately
- No visible delay registering hotkey

**NFR-3.1.2: Response Time**
- Popup window appears within 100ms of hotkey press
- Conversions complete instantly (<50ms)
- Live current time updates smoothly (1 second interval)

**NFR-3.1.3: Resource Usage**
- Minimal memory footprint while in tray (<50MB)
- Negligible CPU usage while idle
- No disk I/O except when saving preferences

**Acceptance Criteria:**
- Application feels instantaneous
- No noticeable lag in any operation
- System resources minimally impacted

---

### 3.2 Reliability

**NFR-3.2.1: Crash Recovery**
- Application handles all foreseeable errors gracefully
- No crashes on invalid input
- No crashes if hotkey conflict exists
- Logs errors to local log file for debugging

**NFR-3.2.2: Data Integrity**
- All timestamp conversions mathematically accurate
- Timezone calculations respect DST transitions
- No rounding errors in millisecond conversions

**NFR-3.2.3: Configuration Persistence**
- Preferences saved reliably
- Corrupted config file handled gracefully (revert to defaults)

**Acceptance Criteria:**
- Application never crashes under normal use
- Conversions are always accurate
- Settings persist correctly

---

### 3.3 Usability

**NFR-3.3.1: Keyboard Navigation**
- Tab key navigates between timezone selector and input field
- Enter triggers conversion
- Esc closes window
- No mouse required for basic workflow

**NFR-3.3.2: Visual Clarity**
- Clear visual distinction between default state (grey) and converted state (black)
- Labels clearly identify each format
- Error messages prominent and readable

**NFR-3.3.3: Error Recovery**
- User can immediately correct invalid input
- Clear button allows quick restart
- Errors don't require window close/reopen

**Acceptance Criteria:**
- Application is intuitive without documentation
- Keyboard shortcuts work consistently
- Visual feedback is clear and helpful

---

## 4. Technical Architecture

### 4.1 Technology Stack

**Primary Recommendation: Python + PySide6 (Qt)**

**Rationale:**
- Cross-platform compatibility (Windows/Mac/Linux)
- Excellent system tray and global hotkey support
- Good performance for this use case
- Strong datetime/timezone libraries (Python standard library + pytz)
- Claude Code handles Python well
- PyInstaller produces single executable

**Core Dependencies:**
- Python 3.10+
- PySide6 (Qt for Python)
- pytz (timezone handling)
- keyboard or pynput (global hotkey registration)
- PyInstaller (packaging)

**Alternative Stack: C# + WPF**
- Better performance, smaller executable
- Windows-only
- More complex for Claude Code
- Consider if cross-platform is definitely not needed

---

### 4.2 Application Architecture

**4.2.1 Component Structure**
```
timestamp-converter/
├── main.py                 # Application entry point
├── tray_app.py            # System tray management
├── popup_window.py        # Main conversion window
├── converter.py           # Conversion logic
├── config.py              # Settings persistence
├── hotkey_manager.py      # Global hotkey registration
└── resources/
    └── icon.png           # Tray icon
```

**4.2.2 Key Classes**

**TrayApp:**
- Manages system tray icon
- Handles context menu
- Registers global hotkey
- Shows/hides popup window

**PopupWindow:**
- UI layout and styling
- Input handling
- Output display
- Click-to-copy functionality

**Converter:**
- Detects input type
- Performs conversions
- Formats output strings
- Handles timezones

**ConfigManager:**
- Loads/saves preferences
- Manages auto-start registry entry
- Default configuration

**HotkeyManager:**
- Registers global hotkey
- Handles hotkey conflicts
- Platform-specific implementations

---

### 4.3 Data Model

**4.3.1 Configuration File**
Location: `%APPDATA%/timestamp-converter/config.json` (Windows)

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

**4.3.2 Conversion Data Flow**

```
User Input → Input Parser → Type Detector → Converter → Formatter → Output Display
                                ↓
                        Timezone Context
```

---

### 4.4 Platform-Specific Considerations

**4.4.1 Windows**
- Global hotkeys: Use `keyboard` library or Win32 API
- System tray: QSystemTrayIcon (PySide6)
- Auto-start: Registry key `HKCU\Software\Microsoft\Windows\CurrentVersion\Run`
- Executable: PyInstaller with `--onefile --windowed`

**4.4.2 Mac (future)**
- Global hotkeys: Requires accessibility permissions
- System tray: QSystemTrayIcon works
- Auto-start: Login Items via osascript

**4.4.3 Linux (future)**
- Global hotkeys: X11 or Wayland-specific
- System tray: QSystemTrayIcon (may vary by desktop environment)
- Auto-start: Desktop file in `~/.config/autostart/`

---

## 5. User Interface Specification

### 5.1 Visual Design

**5.1.1 Window Layout**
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

**5.1.2 Color Scheme**
- Background: #FFFFFF (white)
- Text (default/grey): #999999
- Text (converted): #000000
- Hover: #F0F0F0
- Click flash: #E0E0E0
- Error: #CC0000
- Border: #CCCCCC

**5.1.3 Typography**
- Font family: System default (Segoe UI on Windows)
- Label: 11pt, regular weight
- Value: 11pt, regular weight (monospace for timestamps)
- Error: 11pt, regular weight

---

### 5.2 Interaction Design

**5.2.1 Hover States**
- Output rows: Background changes to #F0F0F0
- Clear button: Slight opacity change
- Dropdown: Standard OS hover behavior

**5.2.2 Click Feedback**
- Output row clicked: Brief flash (200ms) to #E0E0E0
- Immediate copy to clipboard
- 500ms delay, then window closes

**5.2.3 Focus States**
- Input field: Subtle border color change
- Dropdown: Standard OS focus behavior

---

### 5.3 Responsive Behavior

**5.3.1 Window Sizing**
- Fixed size (no resize)
- Centered on screen
- Adapts to screen resolution (minimum 800×600)

**5.3.2 Text Overflow**
- Long format labels: No overflow (designed to fit)
- Long values: Horizontal scroll within row (unlikely but handled)

---

## 6. Testing Requirements

### 6.1 Unit Tests

**Conversion Logic:**
- Unix seconds → all human formats
- Unix milliseconds → all human formats
- All human formats → Unix (seconds and milliseconds)
- Edge cases: year boundaries, leap years, DST transitions
- Negative timestamps (pre-1970)
- Out-of-range timestamps

**Timezone Handling:**
- UTC conversions
- US timezone conversions (Pacific, Eastern, Mountain, Central)
- DST transition dates
- Timezone offset in input strings

**Input Parsing:**
- All documented formats
- Invalid formats
- Empty input
- Extremely long input

---

### 6.2 Integration Tests

**System Integration:**
- Global hotkey registration
- Tray icon creation
- Window show/hide
- Clipboard operations
- Config file persistence
- Auto-start registry manipulation

---

### 6.3 User Acceptance Tests

**Workflow Tests:**
1. Install → Launch → Verify tray icon appears
2. Press hotkey → Verify window appears centered
3. Paste Unix timestamp → Press Enter → Verify conversions
4. Click format → Verify clipboard contains value
5. Enable auto-start → Restart → Verify app launches
6. Change timezone → Convert → Verify output reflects timezone
7. Empty input → Verify live current time updates

**Edge Case Tests:**
1. Invalid input → Verify error message
2. Hotkey conflict → Verify error notification
3. Corrupted config → Verify defaults loaded
4. Close via Esc → Verify window closes
5. Close via outside click → Verify window closes

---

## 7. Deployment and Distribution

### 7.1 Build Process

**7.1.1 Packaging**
```bash
# Install dependencies
pip install pyinstaller pyside6 pytz keyboard

# Build single executable
pyinstaller --onefile --windowed \
  --name "TimestampConverter" \
  --icon resources/icon.ico \
  main.py

# Output: dist/TimestampConverter.exe (~50-80MB)
```

**7.1.2 Code Signing** (optional but recommended)
- Obtain code signing certificate
- Sign executable to avoid Windows SmartScreen warnings
- Cost: ~$100-300/year for certificate

---

### 7.2 Distribution Channels

**7.2.1 Primary: GitHub Releases**
- Host on GitHub repository
- Create release with tagged version
- Attach signed .exe as release asset
- Include README with installation instructions

**7.2.2 Secondary: Chocolatey** (optional)
- Submit package to Chocolatey community repository
- Users install via: `choco install timestamp-converter`
- Requires maintaining .nuspec package definition

**7.2.3 Tertiary: Microsoft Store** (future consideration)
- Requires MSIX packaging
- $19 one-time developer account fee
- Certification process (~24-48 hours)
- Benefits: Auto-updates, discoverability, user trust

---

### 7.3 Installation Instructions

**For Users:**
```
1. Download TimestampConverter.exe from GitHub releases
2. Run the executable
3. (Optional) Right-click tray icon → Enable "Start with Windows"
```

**Uninstallation:**
```
1. Right-click tray icon → Exit
2. Delete executable
3. (Optional) Delete config: %APPDATA%\timestamp-converter\
4. (Optional) Remove auto-start: Win+R → shell:startup → delete shortcut
```

---

## 8. Future Enhancements

### 8.1 Potential Features (Post-v1.0)

**Priority 1: High Value, Low Complexity**
- Quick buttons: "Now", "Midnight today", "Start of week", "30 days ago"
- Custom hotkey configuration via settings
- History: Last 10 conversions (accessible via tray menu)

**Priority 2: Nice to Have**
- Additional timezone support (beyond US + UTC)
- Dark mode theme
- Conversion from natural language ("3 days ago", "next Monday at 9am")
- Batch conversion (paste multiple timestamps)

**Priority 3: Advanced**
- API endpoint for programmatic access
- Browser extension (convert inline in web pages)
- Mobile companion app

---

### 8.2 Known Limitations

**v1.0 Limitations:**
- Single hotkey only (Ctrl+Shift+T)
- Fixed set of output formats
- No conversion history
- No natural language input
- Windows-focused (though cross-platform capable)

---

## 9. Documentation Requirements

### 9.1 Documentation Philosophy

This project follows a three-file documentation standard optimized for iterative development with Claude Code. Documentation provides enough context of intent, constraints, and decisions for any collaborator (human or AI) to start cold each session.

**Core Principles:**
- Documentation is source of truth (don't rely on previous conversations)
- If something is ambiguous, ASK (don't guess)
- Prioritize clarity over speed
- Update docs at specific workflow checkpoints, never mid-implementation

---

### 9.2 Three-File Structure

Every project maintains three documentation files:

| File | Purpose | When to Update |
|------|---------|----------------|
| **README.md** | Cold start summary + current status | Summary: major shifts; Status: after each phase |
| **DEVPLAN.md** | Product vision, roadmap, requirements, design specs, decisions | Before each dev iteration |
| **DEVLOG.md** | Implementation history, issues encountered, lessons learned | After each dev iteration |

**File Organization:**
```
timestamp-converter/
├── README.md          # Cold start + status
├── DEVPLAN.md         # Requirements + decisions
├── DEVLOG.md          # Implementation diary
└── src/
    ├── main.py
    ├── tray_app.py
    └── [other code files]
```

---

### 9.3 README.md Specification

**Purpose:** Enable any collaborator to understand the project and current state immediately.

**Required Structure:**

```markdown
# Unix Timestamp Converter

## Cold Start Summary

**What this is:**
Lightweight Windows system tray utility for bidirectional conversion between 
Unix timestamps and human-readable datetime formats. Designed to eliminate 
workflow friction during SQL database work.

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

---

## Current Status

**Phase:** [e.g., "2b - System Tray Context Menu"]
**Focus:** [e.g., "Implement auto-start toggle and About dialog"]
**Blocked/Broken:** [e.g., "None" or "Hotkey registration fails on Win10 build 1909"]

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


**Key Relationships:**
- TrayApp owns PopupWindow instance (created once, shown/hidden on demand)
- PopupWindow owns Converter instance (stateless, created once)
- ConfigManager is singleton accessed by all components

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
```

**Update Frequency:**
- **Cold Start Summary:** Only when architecture changes significantly
- **Current Status:** After every phase completes
- **Quick Start:** When user-facing behavior changes
- **Architecture Overview:** When component structure changes

---

### 9.4 DEVPLAN.md Specification

**Purpose:** Complete product specification, requirements, and all design decisions.

**Required Structure:**

```markdown
# Development Plan - Unix Timestamp Converter

## Product Vision

### Problem Statement
Data engineers and DBAs regularly work with Unix timestamps in SQL queries. 
Converting between timestamps and human-readable formats requires:
- Switching to a browser/tool
- Finding a converter
- Copy/paste/convert workflow
- Switching back

This creates friction in flow state during database work.

### Solution
Lightweight system tray utility with global hotkey for instant, frictionless 
conversion. Zero installation, zero UI chrome, zero cognitive overhead.

### Target User
Data engineers, database administrators, SQL developers who work with 
timestamps daily.

---

## Requirements

### Functional Requirements

**FR-2.1: System Tray Presence**

FR-2.1.1: Persistent Tray Icon
- Application runs in system tray when launched
- Icon visible at all times while application is running
- No main window when application starts (tray-only mode)
- Acceptance: Tray icon visible immediately after launch

FR-2.1.2: Tray Context Menu
- Right-click reveals menu: "Start with Windows" (checkbox), "About", "Exit"
- Acceptance: Menu accessible, all items functional

[Continue with all FR requirements from sections 2.1-2.7 of this spec...]

### Non-Functional Requirements

**NFR-3.1: Performance**

NFR-3.1.1: Startup Time
- Application launches in <500ms
- Tray icon appears immediately
- No visible delay registering hotkey
- Acceptance: Startup feels instantaneous

[Continue with all NFR requirements from section 3...]

---

## Design Specifications

### UI Specification

**Visual Design:**
Window dimensions: 500px × 400px (fixed, no resize)
Color scheme:
- Background: #FFFFFF
- Text (default): #999999
- Text (converted): #000000
- Hover: #F0F0F0
- Error: #CC0000

**Layout:**

┌─────────────────────────────────────────┐
│  Timestamp Converter   [Timezone: UTC ▼]│ ← Header (30px)
├─────────────────────────────────────────┤
│  [_________________________________] ⌫  │ ← Input (50px)
├─────────────────────────────────────────┤
│  ISO 8601:        2025-01-26T14:22:12Z │ ← Output rows
│  SQL friendly:    2025-01-26 14:22:12  │   (35px each)
│  [... more formats ...]                 │
└─────────────────────────────────────────┘

[Complete UI spec from section 5...]

### Technical Architecture

**Technology Stack:**
Python 3.10+ with PySide6 (Qt for Python)

**Component Structure:**

src/
├── main.py              # Entry point, QApplication setup
├── tray_app.py         # System tray management
├── popup_window.py     # Conversion window UI
├── converter.py        # Conversion logic
├── config.py           # Settings persistence
├── hotkey_manager.py   # Global hotkey registration
└── resources/
    └── icon.png        # Tray icon


[Complete architecture from section 4...]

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
- Tested in Firefox, no conflicts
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

[Continue with all significant decisions...]

---

## Development Phases

### Phase 1: Project Setup

**Objective:** Initialize Python project with core dependencies and basic structure

**Steps:**
- 1a: Initialize Python project, install dependencies (PySide6, pytz, keyboard)
- 1b: Create basic application structure (main.py, component stubs)
- 1c: Set up configuration management (ConfigManager class, JSON persistence)

**Tests (Phase level):**
- [ ] Application launches without errors
- [ ] Config file created in %APPDATA%\timestamp-converter\
- [ ] All dependencies import successfully

---

### Phase 2: System Tray Implementation

**Objective:** Create functional system tray icon with context menu

**Steps:**
- 2a: Create tray icon with placeholder functionality
- 2b: Implement context menu (Exit, About)
- 2c: Add auto-start configuration toggle
- 2d: Add tray icon click to open window

**Tests (Phase level):**
- [ ] Tray icon visible on launch
- [ ] Right-click menu appears with all options
- [ ] Exit closes application cleanly
- [ ] About shows app version
- [ ] Auto-start toggle persists across restarts
- [ ] Single-click on tray icon opens popup

---

### Phase 3: Global Hotkey Registration

**Objective:** Register Ctrl+Shift+; as global hotkey

**Steps:**
- 3a: Implement HotkeyManager with keyboard library
- 3b: Handle registration errors gracefully
- 3c: Connect hotkey to popup window trigger

**Tests (Phase level):**
- [ ] Hotkey triggers from any application
- [ ] Error notification if hotkey already taken
- [ ] Hotkey preference persists in config

---

### Phase 4: Popup Window Shell

**Objective:** Create popup window UI without conversion logic

**Steps:**
- 4a: Create PopupWindow class with layout
- 4b: Implement window positioning (centered)
- 4c: Add input field with auto-focus
- 4d: Add timezone selector dropdown
- 4e: Add output area (static placeholder text)

**Tests (Phase level):**
- [ ] Window appears centered on hotkey
- [ ] Input field focused automatically
- [ ] Timezone dropdown shows all options
- [ ] Esc closes window
- [ ] Click outside closes window

---

### Phase 5: Conversion Logic

**Objective:** Implement bidirectional timestamp conversion

**Steps:**
- 5a: Implement input type detection
- 5b: Implement Unix → Human conversions
- 5c: Implement Human → Unix conversions
- 5d: Add timezone application
- 5e: Handle edge cases (invalid input, out of range)

**Tests (Phase level):**
- [ ] Unix seconds → all human formats (correct)
- [ ] Unix milliseconds → all human formats (correct)
- [ ] ISO 8601 → Unix (correct)
- [ ] SQL format → Unix (correct)
- [ ] Date only → Unix with midnight assumption (correct)
- [ ] Invalid input shows error message
- [ ] All conversions respect selected timezone
- [ ] DST transitions handled correctly

---

### Phase 6: Output Display Integration

**Objective:** Connect conversion logic to UI, implement live current time

**Steps:**
- 6a: Connect Converter to PopupWindow
- 6b: Implement output formatting and display
- 6c: Implement live current time in default state
- 6d: Implement grey → black color change on input
- 6e: Clear input returns to grey live state

**Tests (Phase level):**
- [ ] Empty input shows live current time (grey, updating)
- [ ] Paste + Enter shows conversions (black, static)
- [ ] Clear input returns to live current time
- [ ] All output formats displayed correctly
- [ ] Timezone change updates live display immediately

---

### Phase 7: Click-to-Copy and Auto-Close

**Objective:** Implement final UX polish

**Steps:**
- 7a: Implement click-to-copy for output rows
- 7b: Add hover effect on output rows
- 7c: Add click flash animation
- 7d: Implement auto-close after copy (500ms delay)
- 7e: Add clear button to input field

**Tests (Phase level):**
- [ ] Click output row copies value only (not label)
- [ ] Hover changes background color
- [ ] Click shows brief flash animation
- [ ] Window closes 500ms after copy
- [ ] Clear button empties input and returns to live state

---

### Phase 8: Packaging and Distribution

**Objective:** Create distributable single executable

**Steps:**
- 8a: Configure PyInstaller with correct flags
- 8b: Create application icon
- 8c: Test executable on clean Windows system
- 8d: Create GitHub release with instructions

**Tests (Phase level):**
- [ ] .exe runs on clean system (no Python installed)
- [ ] No console window appears
- [ ] Icon displays correctly in tray
- [ ] Executable size reasonable (<100MB)
- [ ] All features work identically to development version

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
```

**Update Frequency:**
- Before each development iteration (phase planning)
- When decisions are made (add to decision log immediately)
- When requirements change or clarify

---

### 9.5 DEVLOG.md Specification

**Purpose:** Implementation diary documenting what was done, what was learned, and what broke. Append-only (never edit previous entries).

**Required Structure:**

```markdown
# Development Log - Unix Timestamp Converter

## Phase 1: Project Setup

### Phase 1a: Initialize Project
**Date:** 2025-01-26
**Objective:** Set up Python project structure and install core dependencies

**Changes:**
- Created project directory structure
- Initialized virtual environment: `python -m venv venv`
- Installed PySide6 6.6.1, pytz 2024.1, keyboard 0.13.5
- Created requirements.txt with pinned versions

**Tests Passed:**
- ✓ Virtual environment activates correctly
- ✓ All dependencies import without errors
- ✓ PySide6 application launches and exits cleanly

**Issues Encountered:**
- keyboard library requires admin privileges on Windows for global hotkey registration
- Documented in README gotchas section

**Lessons Learned:**
- keyboard library works but has permission requirements
- Consider pynput as alternative if keyboard causes issues in testing
- PyQt6 vs PySide6: Both work identically, chose PySide for better licensing

---

### Phase 1b: Basic Application Structure
**Date:** 2025-01-26
**Objective:** Create skeleton classes for main components

**Changes:**
- Created TrayApp class in tray_app.py (manages system tray)
- Created PopupWindow class in popup_window.py (UI shell, no functionality yet)
- Created ConfigManager class in config.py (load/save preferences)
- Added placeholder tray icon (16x16 PNG)
- main.py creates QApplication and TrayApp instance

**Tests Passed:**
- ✓ Application launches with tray icon
- ✓ Tray menu appears with Exit option
- ✓ Exit actually quits application
- ✓ Config file created in %APPDATA%\timestamp-converter\

**Issues Encountered:**
- QSystemTrayIcon.show() doesn't guarantee visibility immediately
- Added 100ms delay before checking isVisible()
- Initial config file had wrong path (used cwd instead of APPDATA)

**Lessons Learned:**
- Must call QApplication.setQuitOnLastWindowClosed(False) for tray-only apps
- Tray icon best practices: 16×16 icon for Windows, simple high-contrast design
- Use QStandardPaths.writableLocation(QStandardPaths.AppDataLocation) for config path

---

### Phase 1c: Configuration Management
**Date:** 2025-01-27
**Objective:** Implement persistent settings storage

**Changes:**
- ConfigManager loads/saves JSON to %APPDATA%\timestamp-converter\config.json
- Added default configuration values
- Implemented graceful handling of corrupted config (revert to defaults)
- Added version field to config for future migrations

**Tests Passed:**
- ✓ Config saves correctly on first run
- ✓ Config loads on subsequent runs
- ✓ Corrupted JSON reverts to defaults without crash
- ✓ Missing config file creates new one with defaults

**Issues Encountered:**
- None

**Lessons Learned:**
- Always validate config JSON on load
- Include version field for future schema changes
- Log config location on first run for user awareness

---

## Phase 2: System Tray Implementation

### Phase 2a: Create Tray Icon
**Date:** 2025-01-27
**Objective:** Basic tray icon with Exit functionality

**Changes:**
- [Implementation details...]

**Tests Passed:**
- [Test results...]

**Issues Encountered:**
- [Problems and solutions...]

**Lessons Learned:**
- [Insights gained...]

---

[Continue for each phase and step...]

```

**Update Frequency:**
- After each step completes (all tests passing)
- Immediately after encountering and resolving issues
- Never retroactively edited (append-only history)

---

### 9.6 Decision Template

When a decision point is reached during Discuss mode, document in DEVPLAN.md using this format:

```markdown
D-###: [Decision Title]
Date: YYYY-MM-DD
Status: [Open / Closed]
Priority: [Critical / Important / Nice-to-have]

Decision: [What was decided - one sentence]

Rationale:
- [Why this choice was made]
- [Supporting evidence or reasoning]

Trade-offs:
- [What we're giving up]
- [What we're accepting]
- [Why it's worth it]

Revisit if: [Conditions that would warrant reconsidering]
```

**Rules:**
- Assign sequential numbers (D-001, D-002, etc.)
- Mark "Open" until actually decided
- Once "Closed", don't reopen without new evidence
- Keep in DEVPLAN.md under "Decisions" section
- Reference decision numbers in code comments when relevant

---

### 9.7 Documentation Workflow

**At Project Start:**
1. Create README.md with Cold Start Summary
2. Create DEVPLAN.md with requirements and initial phases
3. Create empty DEVLOG.md

**Before Each Phase (Discuss Mode):**
1. Update DEVPLAN.md with phase steps and tests
2. Document any decisions needed (use decision template)
3. Update README.md Current Status

**During Each Step (Code/Debug Mode):**
1. Work in Code/Debug mode
2. Do NOT update docs until tests pass
3. Focus on implementation only

**After Each Step:**
1. All tests must pass before proceeding
2. Update DEVLOG.md with implementation notes
3. Commit with message: "Complete Phase Xa: [step description]"

**After Each Phase (Review Mode):**
1. Run all phase-level tests
2. Review mode: check for documentation drift
3. Update DEVLOG.md with phase completion summary
4. Clean up documentation redundancies
5. Commit with message: "Complete Phase X: [phase description]"

**On Major Changes:**
1. Update README.md Cold Start Summary if architecture changed
2. Add decision to DEVPLAN.md with justification
3. Note in DEVLOG.md what triggered the change

---

### 9.8 What Goes Where

Reference guide for information placement:

| Information Type | README | DEVPLAN | DEVLOG |
|------------------|--------|---------|---------|
| Project purpose | ✓ (summary) | ✓ (detailed) | — |
| Architecture overview | ✓ | ✓ (specs) | — |
| Key constraints | ✓ | — | — |
| Gotchas | ✓ | — | — |
| Current status | ✓ | — | — |
| Requirements | — | ✓ | — |
| Design decisions | — | ✓ | — |
| Development phases | — | ✓ | — |
| Implementation details | — | — | ✓ |
| Bugs encountered | — | — | ✓ |
| Lessons learned | — | — | ✓ |
| Test results | — | — | ✓ |
| Future plans | — | ✓ | — |
| Installation instructions | ✓ | — | — |

---

### 9.9 Work Modes

Development proceeds in one of three modes:

**1. Discuss Mode**
- Involves documentation updates but **NO code changes at all**
- Every iteration starts with a discuss session
- Prioritize simplest solutions possible
- Check existing architecture before proposing changes
- Preserve existing architecture unless clear reason to change (use decision template)
- Reuse existing structures/functions/names
- Do not invent variable names, APIs, schemas, or file structures
- If context is missing, ask before proceeding
- Consider and discuss edge cases, document decisions
- Every discuss session ends with a DEVPLAN update, and a README update if context shifted

**2. Code/Debug Mode**
- **Code:** Implement the plan made in discuss session
- **Debug:** Propose specific testable hypothesis, only make code changes after testing
- Claude will switch between these as needed during implementation

**3. Review Mode**
- Goal: improve existing code, not write anything new
- **Priority #1:** Preserve existing functionality
- **Priority #2:** Optimize and simplify code
- For trade-offs between performance and simplicity, clarify using decision template
- Outcome should ideally be less and simpler code
- More complexity only okay if notable performance improvement
- Confirm architecture alignment (no drift)
- Doc sync: ensure docs are up to date, remove redundancies

---

### 9.10 Developer Documentation (Post-Implementation)

After v1.0 completion, create additional documentation for open source contributions:

**CONTRIBUTING.md:**
- Development environment setup
- Building from source
- Running tests
- Code style guidelines
- Pull request process

**ARCHITECTURE.md:**
- Component diagram with relationships
- Data flow diagrams
- Key design patterns used
- Extension points for future features

---

## 10. Success Metrics

### 10.1 Portfolio Demonstration Value

**Technical Competencies Demonstrated:**
- System-level programming (tray apps, global hotkeys)
- Cross-platform development (via Qt)
- Clean architecture and separation of concerns
- User-focused design (minimal friction)
- Packaging and distribution

**LinkedIn/Resume Talking Points:**
- Built production-ready desktop utility
- Solved real workflow pain point
- Cross-platform architecture
- Published to multiple distribution channels

---

### 10.2 User Adoption (if publicly released)

**Success Indicators:**
- GitHub stars/forks
- Chocolatey download count
- User feedback and feature requests
- Low bug report rate

---

## 11. Appendix

### 11.1 Technical Reference

**Datetime Format Examples:**
```
Input examples (human → Unix):
- 2025-01-26
- 2025-01-26 14:22:12
- 2025-01-26T14:22:12
- 2025-01-26T14:22:12Z
- 2025-01-26T14:22:12-08:00

Input examples (Unix → human):
- 1737926532 (seconds)
- 1737926532000 (milliseconds)
- 1737926532.123 (seconds with fractional)

Output examples (Unix → human):
- ISO 8601: 2025-01-26T14:22:12-08:00
- SQL friendly: 2025-01-26 14:22:12
- Human readable: Jan 26, 2025 2:22 PM
- With timezone: Jan 26, 2025 2:22:12 PM PST
- Full: Sunday, January 26, 2025 at 2:22:12 PM PST

Output examples (human → Unix):
- Seconds: 1737926532
- Milliseconds: 1737926532000
```

---

### 11.2 Glossary

- **Unix Timestamp:** Number of seconds (or milliseconds) since January 1, 1970 00:00:00 UTC (Unix epoch)
- **ISO 8601:** International standard for date/time representation (YYYY-MM-DDTHH:MM:SS)
- **DST:** Daylight Saving Time
- **System Tray:** Windows notification area (typically bottom-right of screen)
- **Global Hotkey:** Keyboard shortcut that works regardless of which application has focus
- **PyInstaller:** Tool to package Python applications as standalone executables

---

### 11.3 Version History

**v1.0** (Initial specification)
- Core conversion functionality
- System tray presence
- Global hotkey (Ctrl+Shift+T)
- Timezone support (UTC + US timezones)
- Click-to-copy output
- Auto-start configuration
- Single executable distribution

---

## Document Control

**Last Updated:** January 26, 2025  
**Status:** Draft - Ready for Implementation  
**Next Review:** After initial implementation / user testing

---

**End of Specification**
