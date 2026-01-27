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
**Date:** [Not started]
**Objective:** Create skeleton classes for main components

**Changes:**
- [ ] Created TrayApp class in tray_app.py
- [ ] Created PopupWindow class in popup_window.py
- [ ] Created ConfigManager class in config.py
- [ ] Added placeholder tray icon
- [ ] main.py creates QApplication and TrayApp instance

**Tests Passed:**
- [ ] Application launches with tray icon
- [ ] Tray menu appears with Exit option
- [ ] Exit actually quits application
- [ ] Config file created in %APPDATA%\timestamp-converter\

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 1c: Configuration Management
**Date:** [Not started]
**Objective:** Implement persistent settings storage

**Changes:**
- [ ] ConfigManager loads/saves JSON to %APPDATA%\timestamp-converter\config.json
- [ ] Added default configuration values
- [ ] Implemented graceful handling of corrupted config
- [ ] Added version field to config for future migrations

**Tests Passed:**
- [ ] Config saves correctly on first run
- [ ] Config loads on subsequent runs
- [ ] Corrupted JSON reverts to defaults without crash
- [ ] Missing config file creates new one with defaults

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

## Phase 2: System Tray Implementation

### Phase 2a: Create Tray Icon
**Date:** [Not started]
**Objective:** Basic tray icon with Exit functionality

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 2b: Implement Context Menu
**Date:** [Not started]
**Objective:** Right-click menu with Exit and About

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 2c: Auto-Start Configuration
**Date:** [Not started]
**Objective:** Add "Start with Windows" toggle

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 2d: Tray Icon Click Handler
**Date:** [Not started]
**Objective:** Single-click opens popup window

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

## Phase 3: Global Hotkey Registration

### Phase 3a: Implement HotkeyManager
**Date:** [Not started]
**Objective:** Register Ctrl+Shift+; using keyboard library

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 3b: Error Handling
**Date:** [Not started]
**Objective:** Handle hotkey registration failures gracefully

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

---

### Phase 3c: Connect Hotkey to Popup
**Date:** [Not started]
**Objective:** Hotkey triggers popup window

**Changes:**
- (To be documented during implementation)

**Tests Passed:**
- (To be documented during implementation)

**Issues Encountered:**
- (To be documented during implementation)

**Lessons Learned:**
- (To be documented during implementation)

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
