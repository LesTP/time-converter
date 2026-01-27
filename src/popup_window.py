"""
Unix Timestamp Converter - Popup Window

Main conversion window UI that appears on hotkey press or tray icon click.
"""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QApplication,
    QLineEdit, QComboBox, QFrame, QPushButton
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont

from config import get_config


class OutputRow(QFrame):
    """A single output row displaying a label and value."""

    clicked = Signal(str)  # Emits the value when clicked

    def __init__(self, label: str, parent=None):
        super().__init__(parent)
        self._label_text = label
        self._value = ""
        self._is_default_state = True
        self._setup_ui()

    def _setup_ui(self):
        """Set up the row UI."""
        self.setFrameShape(QFrame.Shape.NoFrame)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedHeight(35)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 5, 10, 5)
        layout.setSpacing(10)

        # Label (fixed width) - dark theme
        self._label = QLabel(self._label_text)
        self._label.setFixedWidth(120)
        self._label.setStyleSheet("color: #AAAAAA; font-size: 11pt;")
        layout.addWidget(self._label)

        # Value (monospace font for timestamps) - dark theme
        self._value_label = QLabel("")
        font = QFont("Consolas", 11)
        self._value_label.setFont(font)
        self._value_label.setStyleSheet("color: #666666; font-size: 11pt;")
        layout.addWidget(self._value_label)
        layout.addStretch()

    def set_value(self, value: str, is_default: bool = True):
        """Set the displayed value."""
        self._value = value
        self._is_default_state = is_default
        self._value_label.setText(value)

        # Dark theme: muted for default/live state, bright for converted state
        color = "#666666" if is_default else "#FFFFFF"
        self._value_label.setStyleSheet(f"color: {color}; font-size: 11pt;")

    def get_value(self) -> str:
        """Get the current value."""
        return self._value

    def enterEvent(self, event):
        """Handle mouse enter - show hover effect."""
        self.setStyleSheet("background-color: #3D3D3D;")
        super().enterEvent(event)

    def leaveEvent(self, event):
        """Handle mouse leave - remove hover effect."""
        self.setStyleSheet("background-color: transparent;")
        super().leaveEvent(event)

    def mousePressEvent(self, event):
        """Handle click - emit signal with value."""
        if event.button() == Qt.MouseButton.LeftButton and self._value:
            self.clicked.emit(self._value)
        super().mousePressEvent(event)


class PopupWindow(QWidget):
    """Main popup window for timestamp conversion."""

    # Output format labels
    OUTPUT_FORMATS = [
        ("ISO 8601:", "iso_8601"),
        ("SQL friendly:", "sql_friendly"),
        ("Human readable:", "human_readable"),
        ("With timezone:", "with_timezone"),
        ("Full:", "full_format"),
        ("Seconds:", "unix_seconds"),
        ("Milliseconds:", "unix_milliseconds"),
    ]

    def __init__(self, parent=None):
        super().__init__(parent)
        self._config = get_config()
        self._output_rows = {}
        self._setup_window()
        self._setup_ui()

    def _setup_window(self):
        """Configure window properties."""
        self.setWindowTitle("Timestamp Converter")
        self.setFixedSize(500, 400)

        # Use Dialog for proper focus handling, frameless for clean look
        self.setWindowFlags(
            Qt.WindowType.Dialog |
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint
        )
        # Ensure window can receive focus for keyboard events
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)

        # Dark theme background
        self.setStyleSheet("background-color: #2D2D2D;")

    def _setup_ui(self):
        """Set up the user interface."""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # === Header Section ===
        header = self._create_header()
        main_layout.addWidget(header)

        # === Input Section ===
        input_section = self._create_input_section()
        main_layout.addWidget(input_section)

        # === Separator ===
        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)
        separator.setStyleSheet("color: #444444;")
        main_layout.addWidget(separator)

        # === Output Section ===
        output_section = self._create_output_section()
        main_layout.addWidget(output_section)

        main_layout.addStretch()

    def _create_header(self) -> QWidget:
        """Create the header with title and timezone selector."""
        header = QFrame()
        header.setFixedHeight(40)
        header.setStyleSheet("background-color: #1E1E1E; border-bottom: 1px solid #444444;")

        layout = QHBoxLayout(header)
        layout.setContentsMargins(15, 5, 15, 5)

        # Title
        title = QLabel("Timestamp Converter")
        title.setStyleSheet("font-size: 12pt; font-weight: bold; color: #FFFFFF;")
        layout.addWidget(title)

        layout.addStretch()

        # Timezone label
        tz_label = QLabel("Timezone:")
        tz_label.setStyleSheet("font-size: 10pt; color: #AAAAAA;")
        layout.addWidget(tz_label)

        # Timezone selector - dark theme
        self._timezone_combo = QComboBox()
        self._timezone_combo.addItems(["UTC", "Pacific", "Eastern", "Mountain", "Central"])
        self._timezone_combo.setCurrentText(self._config.timezone)
        self._timezone_combo.setFixedWidth(100)
        self._timezone_combo.setStyleSheet("""
            QComboBox {
                background-color: #3D3D3D;
                color: #FFFFFF;
                border: 1px solid #555555;
                border-radius: 4px;
                padding: 4px 8px;
            }
            QComboBox:hover {
                border-color: #0078D4;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 6px solid #AAAAAA;
                margin-right: 8px;
            }
            QComboBox QAbstractItemView {
                background-color: #3D3D3D;
                color: #FFFFFF;
                selection-background-color: #0078D4;
                border: 1px solid #555555;
            }
        """)
        self._timezone_combo.currentTextChanged.connect(self._on_timezone_changed)
        layout.addWidget(self._timezone_combo)

        return header

    def _create_input_section(self) -> QWidget:
        """Create the input section with text field and clear button."""
        input_section = QFrame()
        input_section.setFixedHeight(60)

        layout = QHBoxLayout(input_section)
        layout.setContentsMargins(15, 10, 15, 10)
        layout.setSpacing(10)

        # Input field - dark theme
        self._input_field = QLineEdit()
        self._input_field.setPlaceholderText("Enter Unix timestamp or datetime...")
        self._input_field.setStyleSheet("""
            QLineEdit {
                font-size: 12pt;
                padding: 8px;
                border: 1px solid #555555;
                border-radius: 4px;
                background-color: #3D3D3D;
                color: #FFFFFF;
            }
            QLineEdit::placeholder {
                color: #888888;
            }
            QLineEdit:focus {
                border-color: #0078D4;
            }
        """)
        self._input_field.returnPressed.connect(self._on_input_submitted)
        self._input_field.textChanged.connect(self._on_input_changed)
        layout.addWidget(self._input_field)

        # Clear button - dark theme
        self._clear_button = QPushButton("✕")
        self._clear_button.setFixedSize(30, 30)
        self._clear_button.setStyleSheet("""
            QPushButton {
                font-size: 14pt;
                color: #AAAAAA;
                border: none;
                background-color: transparent;
            }
            QPushButton:hover {
                color: #FF6666;
            }
        """)
        self._clear_button.clicked.connect(self._on_clear)
        layout.addWidget(self._clear_button)

        return input_section

    def _create_output_section(self) -> QWidget:
        """Create the output section with format rows."""
        output_section = QFrame()
        layout = QVBoxLayout(output_section)
        layout.setContentsMargins(5, 10, 5, 10)
        layout.setSpacing(0)

        # Create output rows for each format
        for label, key in self.OUTPUT_FORMATS:
            row = OutputRow(label)
            row.clicked.connect(self._on_output_clicked)
            self._output_rows[key] = row
            layout.addWidget(row)

        # Set placeholder values
        self._show_placeholder_values()

        return output_section

    def _show_placeholder_values(self):
        """Show placeholder values in output rows."""
        placeholders = {
            "iso_8601": "2025-01-26T14:22:12-08:00",
            "sql_friendly": "2025-01-26 14:22:12",
            "human_readable": "Jan 26, 2025 2:22 PM",
            "with_timezone": "Jan 26, 2025 2:22:12 PM PST",
            "full_format": "Sunday, January 26, 2025 at 2:22:12 PM PST",
            "unix_seconds": "1737926532",
            "unix_milliseconds": "1737926532000",
        }

        for key, value in placeholders.items():
            if key in self._output_rows:
                self._output_rows[key].set_value(value, is_default=True)

    def _on_timezone_changed(self, timezone: str):
        """Handle timezone selection change."""
        self._config.timezone = timezone
        self._config.save()
        # TODO: Update displayed values in Phase 5/6

    def _on_input_submitted(self):
        """Handle Enter key press in input field."""
        # TODO: Perform conversion in Phase 5/6
        pass

    def _on_input_changed(self, text: str):
        """Handle input text changes."""
        # TODO: Update output display in Phase 5/6
        pass

    def _on_clear(self):
        """Clear the input field."""
        self._input_field.clear()
        self._show_placeholder_values()
        self._input_field.setFocus()

    def _on_output_clicked(self, value: str):
        """Handle click on output row - copy to clipboard."""
        clipboard = QApplication.clipboard()
        clipboard.setText(value)
        # TODO: Add visual feedback and auto-close in Phase 7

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

        # Focus the input field for immediate typing
        self._input_field.setFocus()
        self._input_field.selectAll()

    def keyPressEvent(self, event):
        """Handle key press events."""
        if event.key() == Qt.Key.Key_Escape:
            self.hide()
        else:
            super().keyPressEvent(event)

    def changeEvent(self, event):
        """Handle window state changes - dismiss on deactivation."""
        from PySide6.QtCore import QEvent
        if event.type() == QEvent.Type.ActivationChange:
            if not self.isActiveWindow():
                self.hide()
        super().changeEvent(event)
