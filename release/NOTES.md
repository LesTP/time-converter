# Timestamp Converter v1.0.0 Release Notes (Draft)

## Summary
- First packaged Windows release of the Timestamp Converter system tray utility
- Provides hotkey-driven popup for Unix ↔ human-readable conversion with timezone awareness

## Artifacts
- `TimestampConverter-v1.0.0.zip` (executable + README)
- `HASHES.txt` (SHA256 checksums for verification)

## Highlights
- Debounced input handling reduces redundant conversions during typing
- Wrapped error messages and adjusted output layout for better readability
- Onefile PyInstaller build (~48 MB) with embedded icon and dependencies

## Validation
- Smoke tests pending (dev machine + Windows Sandbox)
- Need to document test outcomes in DEVLOG once executed

## Follow-Up
- Investigate code signing to mitigate SmartScreen warnings
- Consider pruning unused Qt plugins or alternative packagers for future size reductions
