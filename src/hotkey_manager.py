"""
Unix Timestamp Converter - Hotkey Manager

Handles global hotkey registration for triggering the popup window.
"""

import keyboard
from typing import Callable, Optional


class HotkeyManager:
    """Manages global hotkey registration."""

    def __init__(self, callback: Optional[Callable] = None):
        self._callback = callback
        self._hotkey = "ctrl+shift+;"
        self._registered = False

    def register(self, hotkey: Optional[str] = None) -> bool:
        """
        Register the global hotkey.

        Args:
            hotkey: Optional hotkey string (e.g., "ctrl+shift+;")

        Returns:
            True if registration succeeded, False otherwise.
        """
        if hotkey:
            # Normalize: lowercase, remove spaces
            self._hotkey = hotkey.lower().replace(" ", "")

        try:
            keyboard.add_hotkey(self._hotkey, self._on_hotkey_pressed)
            self._registered = True
            return True
        except Exception as e:
            print(f"Hotkey registration error: {e}")
            self._registered = False
            return False

    def unregister(self) -> None:
        """Unregister the global hotkey."""
        if self._registered:
            try:
                keyboard.remove_hotkey(self._hotkey)
            except Exception:
                pass
            self._registered = False

    def set_callback(self, callback: Callable) -> None:
        """Set the callback function for hotkey press."""
        self._callback = callback

    def _on_hotkey_pressed(self) -> None:
        """Internal handler for hotkey press."""
        if self._callback:
            self._callback()

    @property
    def is_registered(self) -> bool:
        """Check if hotkey is currently registered."""
        return self._registered

    @property
    def hotkey(self) -> str:
        """Get the current hotkey combination."""
        return self._hotkey
