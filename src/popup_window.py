"""
Unix Timestamp Converter - Popup Window

Main conversion window UI that appears on hotkey press or tray icon click.
"""

from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QApplication
from PySide6.QtCore import Qt


class PopupWindow(QWidget):
    """Main popup window for timestamp conversion."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_window()
        self._setup_ui()

    def _setup_window(self):
        """Configure window properties."""
        self.setWindowTitle("Timestamp Converter")
        self.setFixedSize(500, 400)

        # H2: Use Popup flag - popups auto-dismiss when clicking outside
        self.setWindowFlags(
            Qt.WindowType.Popup |
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint
        )
        # Ensure window can receive focus for keyboard events
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)

    def _setup_ui(self):
        """Set up the user interface."""
        layout = QVBoxLayout(self)

        # Placeholder label - will be replaced with full UI in Phase 4
        placeholder = QLabel("Timestamp Converter\n\n(UI coming in Phase 4)")
        placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(placeholder)

    def show_centered(self):
        """Show the window centered on screen."""
        screen = QApplication.primaryScreen()
        if screen:
            screen_geometry = screen.availableGeometry()
            x = (screen_geometry.width() - self.width()) // 2
            y = (screen_geometry.height() - self.height()) // 2
            self.move(screen_geometry.x() + x, screen_geometry.y() + y)
        self.show()
        self.raise_()
        self.activateWindow()
        self.setFocus()

    def keyPressEvent(self, event):
        """Handle key press events."""
        if event.key() == Qt.Key.Key_Escape:
            self.hide()
        else:
            super().keyPressEvent(event)
