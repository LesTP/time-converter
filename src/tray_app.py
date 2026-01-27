"""
Unix Timestamp Converter - System Tray Application

Manages the system tray icon and context menu.
"""

import sys
from PySide6.QtWidgets import QSystemTrayIcon, QMenu, QApplication
from PySide6.QtGui import QIcon, QPixmap, QPainter, QColor, QAction
from PySide6.QtCore import QObject, Signal

from config import get_config
from popup_window import PopupWindow


class TrayApp(QObject):
    """Main system tray application controller."""

    # Signal to show popup (used for thread-safe hotkey handling)
    show_popup_signal = Signal()

    def __init__(self, app: QApplication):
        super().__init__()
        self._app = app
        self._config = get_config()

        # Create components
        self._popup_window = PopupWindow()
        self._tray_icon = self._create_tray_icon()
        self._menu = self._create_context_menu()

        # Connect signals
        self.show_popup_signal.connect(self._show_popup)
        self._tray_icon.activated.connect(self._on_tray_activated)

        # Set up tray
        self._tray_icon.setContextMenu(self._menu)
        self._tray_icon.show()

    def _create_tray_icon(self) -> QSystemTrayIcon:
        """Create the system tray icon."""
        tray_icon = QSystemTrayIcon(self)
        tray_icon.setIcon(self._create_default_icon())
        tray_icon.setToolTip("Timestamp Converter")
        return tray_icon

    def _create_default_icon(self) -> QIcon:
        """Create a simple default icon (placeholder)."""
        # Create a simple 16x16 icon with a clock-like appearance
        pixmap = QPixmap(16, 16)
        pixmap.fill(QColor(0, 0, 0, 0))  # Transparent background

        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Draw a simple circle (clock face)
        painter.setPen(QColor(64, 64, 64))
        painter.setBrush(QColor(240, 240, 240))
        painter.drawEllipse(1, 1, 14, 14)

        # Draw clock hands
        painter.setPen(QColor(64, 64, 64))
        painter.drawLine(8, 8, 8, 4)   # Hour hand (12 o'clock)
        painter.drawLine(8, 8, 12, 8)  # Minute hand (3 o'clock)

        painter.end()

        return QIcon(pixmap)

    def _create_context_menu(self) -> QMenu:
        """Create the right-click context menu."""
        menu = QMenu()

        # Auto-start toggle
        self._auto_start_action = QAction("Start with Windows", menu)
        self._auto_start_action.setCheckable(True)
        self._auto_start_action.setChecked(self._config.auto_start)
        self._auto_start_action.triggered.connect(self._on_auto_start_toggled)
        menu.addAction(self._auto_start_action)

        menu.addSeparator()

        # About
        about_action = QAction("About", menu)
        about_action.triggered.connect(self._on_about)
        menu.addAction(about_action)

        menu.addSeparator()

        # Exit
        exit_action = QAction("Exit", menu)
        exit_action.triggered.connect(self._on_exit)
        menu.addAction(exit_action)

        return menu

    def _on_tray_activated(self, reason: QSystemTrayIcon.ActivationReason) -> None:
        """Handle tray icon activation (click)."""
        if reason == QSystemTrayIcon.ActivationReason.Trigger:
            self._show_popup()

    def _show_popup(self) -> None:
        """Show the popup window."""
        if self._popup_window.isVisible():
            self._popup_window.hide()
        else:
            self._popup_window.show_centered()

    def _on_auto_start_toggled(self, checked: bool) -> None:
        """Handle auto-start toggle."""
        from windows_utils import set_auto_start

        # Update Windows registry
        success = set_auto_start(checked)

        if success:
            # Save preference to config
            self._config.auto_start = checked
            self._config.save()
        else:
            # Revert checkbox if registry update failed
            self._auto_start_action.setChecked(not checked)
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.warning(
                None,
                "Auto-Start Failed",
                "Could not update Windows startup settings.\n"
                "You may need to run as administrator."
            )

    def _on_about(self) -> None:
        """Show about dialog."""
        from PySide6.QtWidgets import QMessageBox
        QMessageBox.about(
            None,
            "About Timestamp Converter",
            "Unix Timestamp Converter v1.0\n\n"
            "A lightweight utility for converting between\n"
            "Unix timestamps and human-readable formats.\n\n"
            "Hotkey: Ctrl+Shift+;\n\n"
            "Developed by The Moving Finger Studios"
        )

    def _on_exit(self) -> None:
        """Handle exit action."""
        self._tray_icon.hide()
        self._app.quit()

    def trigger_popup(self) -> None:
        """Thread-safe method to trigger popup (called from hotkey)."""
        self.show_popup_signal.emit()
