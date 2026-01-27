"""
Unix Timestamp Converter - Windows Utilities

Windows-specific functionality like auto-start registry management.
"""

import sys
import os
from pathlib import Path


def get_executable_path() -> str:
    """Get the path to the current executable or script."""
    if getattr(sys, 'frozen', False):
        # Running as compiled executable (PyInstaller)
        return sys.executable
    else:
        # Running as script
        return os.path.abspath(sys.argv[0])


def set_auto_start(enabled: bool, app_name: str = "TimestampConverter") -> bool:
    """
    Enable or disable auto-start with Windows.

    Args:
        enabled: True to enable auto-start, False to disable
        app_name: Registry key name for the application

    Returns:
        True if successful, False otherwise
    """
    if sys.platform != 'win32':
        return False

    try:
        import winreg

        # Registry path for current user startup
        key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"

        # Open the registry key
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            key_path,
            0,
            winreg.KEY_SET_VALUE | winreg.KEY_QUERY_VALUE
        )

        try:
            if enabled:
                # Add to startup
                exe_path = get_executable_path()
                winreg.SetValueEx(key, app_name, 0, winreg.REG_SZ, f'"{exe_path}"')
            else:
                # Remove from startup
                try:
                    winreg.DeleteValue(key, app_name)
                except FileNotFoundError:
                    # Key doesn't exist, that's fine
                    pass
            return True
        finally:
            winreg.CloseKey(key)

    except Exception as e:
        print(f"Auto-start registry error: {e}")
        return False


def is_auto_start_enabled(app_name: str = "TimestampConverter") -> bool:
    """
    Check if auto-start is currently enabled.

    Args:
        app_name: Registry key name for the application

    Returns:
        True if auto-start is enabled, False otherwise
    """
    if sys.platform != 'win32':
        return False

    try:
        import winreg

        key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"

        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            key_path,
            0,
            winreg.KEY_QUERY_VALUE
        )

        try:
            winreg.QueryValueEx(key, app_name)
            return True
        except FileNotFoundError:
            return False
        finally:
            winreg.CloseKey(key)

    except Exception:
        return False
