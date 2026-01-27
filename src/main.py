"""
Unix Timestamp Converter - Main Entry Point

Launches the system tray application with global hotkey support.
"""

import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QTimer

from tray_app import TrayApp
from hotkey_manager import HotkeyManager
from config import get_config


# Global reference to keep hotkey_manager alive
_hotkey_manager = None


def main():
    """Application entry point."""
    global _hotkey_manager
    
    # Create Qt application
    app = QApplication(sys.argv)

    # Don't quit when last window closes (we're a tray app)
    app.setQuitOnLastWindowClosed(False)

    # Set application metadata
    app.setApplicationName("Timestamp Converter")
    app.setApplicationVersion("1.0")
    app.setOrganizationName("TimestampConverter")

    # Initialize configuration
    config = get_config()

    # Create tray application
    tray_app = TrayApp(app)

    # Create hotkey manager (but don't register yet)
    _hotkey_manager = HotkeyManager(callback=tray_app.trigger_popup)
    
    def register_hotkey():
        """Register hotkey after event loop has started."""
        if not _hotkey_manager.register(config.hotkey):
            # Hotkey registration failed - show notification
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.warning(
                None,
                "Hotkey Registration Failed",
                f"Could not register global hotkey ({config.hotkey}).\n\n"
                "The hotkey may be in use by another application.\n"
                "You can still use the tray icon to access the converter."
            )
    
    # H6: Delay hotkey registration until Qt event loop is running
    # This gives the keyboard library time to initialize properly
    QTimer.singleShot(200, register_hotkey)

    # Save config on first run to create config file
    config.save()

    # Run the application
    exit_code = app.exec()

    # Cleanup
    _hotkey_manager.unregister()

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
