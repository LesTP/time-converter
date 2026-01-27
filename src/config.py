"""
Unix Timestamp Converter - Configuration Manager

Handles loading and saving user preferences to a JSON config file.
Location: %APPDATA%/timestamp-converter/config.json (Windows)
"""

import json
import os
from pathlib import Path
from typing import Any


class ConfigManager:
    """Manages application configuration with persistent storage."""

    DEFAULT_CONFIG = {
        "version": "1.0",
        "timezone": "UTC",
        "auto_start": False,
        "hotkey": "Ctrl+Shift+;",
        "window_size": {
            "width": 500,
            "height": 400
        }
    }

    def __init__(self):
        self._config_dir = self._get_config_dir()
        self._config_file = self._config_dir / "config.json"
        self._config = self._load_config()

    def _get_config_dir(self) -> Path:
        """Get the configuration directory path."""
        if os.name == 'nt':  # Windows
            app_data = os.environ.get('APPDATA', '')
            config_dir = Path(app_data) / "timestamp-converter"
        else:  # Linux/Mac
            config_dir = Path.home() / ".config" / "timestamp-converter"

        return config_dir

    def _ensure_config_dir(self) -> None:
        """Create the config directory if it doesn't exist."""
        self._config_dir.mkdir(parents=True, exist_ok=True)

    def _load_config(self) -> dict:
        """Load configuration from file or return defaults."""
        if not self._config_file.exists():
            return self.DEFAULT_CONFIG.copy()

        try:
            with open(self._config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
                # Merge with defaults to handle missing keys
                merged = self.DEFAULT_CONFIG.copy()
                merged.update(config)
                return merged
        except (json.JSONDecodeError, IOError):
            # Corrupted config - revert to defaults
            return self.DEFAULT_CONFIG.copy()

    def save(self) -> bool:
        """Save current configuration to file."""
        try:
            self._ensure_config_dir()
            with open(self._config_file, 'w', encoding='utf-8') as f:
                json.dump(self._config, f, indent=2)
            return True
        except IOError:
            return False

    def get(self, key: str, default: Any = None) -> Any:
        """Get a configuration value."""
        return self._config.get(key, default)

    def set(self, key: str, value: Any) -> None:
        """Set a configuration value."""
        self._config[key] = value

    @property
    def timezone(self) -> str:
        """Get the selected timezone."""
        return self._config.get("timezone", "UTC")

    @timezone.setter
    def timezone(self, value: str) -> None:
        """Set the timezone."""
        self._config["timezone"] = value

    @property
    def auto_start(self) -> bool:
        """Get auto-start preference."""
        return self._config.get("auto_start", False)

    @auto_start.setter
    def auto_start(self, value: bool) -> None:
        """Set auto-start preference."""
        self._config["auto_start"] = value

    @property
    def hotkey(self) -> str:
        """Get the hotkey combination."""
        return self._config.get("hotkey", "Ctrl+Shift+;")

    @property
    def config_path(self) -> Path:
        """Get the path to the config file."""
        return self._config_file


# Singleton instance
_config_manager = None


def get_config() -> ConfigManager:
    """Get the singleton ConfigManager instance."""
    global _config_manager
    if _config_manager is None:
        _config_manager = ConfigManager()
    return _config_manager
