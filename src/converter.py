"""
Unix Timestamp Converter - Converter Logic

Handles bidirectional conversion between Unix timestamps and human-readable formats.
"""

from datetime import datetime
from typing import Optional, Tuple
import pytz


class ConversionResult:
    """Container for conversion results."""

    def __init__(self):
        self.success = False
        self.error_message: Optional[str] = None
        self.input_type: Optional[str] = None  # 'unix_seconds', 'unix_milliseconds', 'datetime'

        # Unix to Human results
        self.iso_8601: Optional[str] = None
        self.sql_friendly: Optional[str] = None
        self.human_readable: Optional[str] = None
        self.with_timezone: Optional[str] = None
        self.full_format: Optional[str] = None

        # Human to Unix results
        self.unix_seconds: Optional[int] = None
        self.unix_milliseconds: Optional[int] = None


class Converter:
    """Handles timestamp conversion logic."""

    # Supported timezone mappings
    TIMEZONES = {
        "UTC": "UTC",
        "Pacific": "US/Pacific",
        "Eastern": "US/Eastern",
        "Mountain": "US/Mountain",
        "Central": "US/Central",
    }

    def __init__(self, timezone: str = "UTC"):
        self._timezone_name = timezone
        self._timezone = self._get_timezone(timezone)

    def _get_timezone(self, name: str) -> pytz.BaseTzInfo:
        """Get pytz timezone from name."""
        tz_string = self.TIMEZONES.get(name, "UTC")
        return pytz.timezone(tz_string)

    def set_timezone(self, timezone: str) -> None:
        """Update the timezone for conversions."""
        self._timezone_name = timezone
        self._timezone = self._get_timezone(timezone)

    def detect_input_type(self, input_str: str) -> Tuple[str, Optional[datetime], Optional[int]]:
        """
        Detect the type of input and parse it.

        Returns: (type, parsed_datetime, unix_timestamp)
        - type: 'unix_seconds', 'unix_milliseconds', 'datetime', or 'invalid'
        """
        input_str = input_str.strip()

        if not input_str:
            return ('empty', None, None)

        # Check if it's a numeric Unix timestamp
        if input_str.isdigit() or (input_str.startswith('-') and input_str[1:].isdigit()):
            timestamp = int(input_str)

            # 13 digits = milliseconds, 10 digits = seconds
            if len(input_str.lstrip('-')) >= 13:
                return ('unix_milliseconds', None, timestamp)
            else:
                return ('unix_seconds', None, timestamp)

        # TODO: Parse datetime formats in Phase 5
        return ('invalid', None, None)

    def convert(self, input_str: str) -> ConversionResult:
        """
        Convert input string to all available formats.

        Full implementation in Phase 5.
        """
        result = ConversionResult()
        input_type, parsed_dt, timestamp = self.detect_input_type(input_str)

        result.input_type = input_type

        if input_type == 'empty':
            result.error_message = "No input provided"
            return result

        if input_type == 'invalid':
            result.error_message = "Could not parse input. Expected Unix timestamp or date format like: 2025-01-26 14:22:12"
            return result

        # Stub - full implementation in Phase 5
        result.success = True
        return result

    def get_current_time_formats(self) -> ConversionResult:
        """Get current time in all formats (for default display)."""
        result = ConversionResult()
        result.success = True
        result.input_type = 'current_time'

        # Stub - full implementation in Phase 5/6
        now = datetime.now(pytz.UTC)
        result.unix_seconds = int(now.timestamp())
        result.unix_milliseconds = int(now.timestamp() * 1000)

        return result
