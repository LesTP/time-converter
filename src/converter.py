"""
Unix Timestamp Converter - Converter Logic

Handles bidirectional conversion between Unix timestamps and human-readable formats.
"""

from datetime import datetime, timezone, timedelta
from typing import Optional, Tuple
import re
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

    # Timezone abbreviation mappings for display
    TZ_ABBREVS = {
        "US/Pacific": ("PST", "PDT"),
        "US/Eastern": ("EST", "EDT"),
        "US/Mountain": ("MST", "MDT"),
        "US/Central": ("CST", "CDT"),
        "UTC": ("UTC", "UTC"),
    }

    # Valid timestamp range (1970 to 2100)
    MIN_TIMESTAMP = 0  # 1970-01-01 00:00:00 UTC
    MAX_TIMESTAMP = 4102444800  # 2100-01-01 00:00:00 UTC

    # Threshold for detecting milliseconds vs seconds (10 billion = year 2286 in seconds)
    MILLISECONDS_THRESHOLD = 10_000_000_000

    # Datetime parsing patterns
    DATETIME_PATTERNS = [
        # ISO 8601 with timezone offset
        (r'^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})([+-]\d{2}):?(\d{2})$', 'iso_tz'),
        # ISO 8601 with Z (UTC)
        (r'^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})Z$', 'iso_utc'),
        # ISO 8601 without timezone
        (r'^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})$', 'iso'),
        # SQL format with time
        (r'^(\d{4})-(\d{2})-(\d{2})\s+(\d{2}):(\d{2}):(\d{2})$', 'sql'),
        # Date only
        (r'^(\d{4})-(\d{2})-(\d{2})$', 'date_only'),
    ]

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

    def _get_tz_abbrev(self, dt: datetime) -> str:
        """Get timezone abbreviation for a datetime."""
        tz_string = self.TIMEZONES.get(self._timezone_name, "UTC")
        abbrevs = self.TZ_ABBREVS.get(tz_string, ("UTC", "UTC"))
        # Check if DST is in effect
        if dt.dst() and dt.dst().total_seconds() > 0:
            return abbrevs[1]  # DST abbreviation
        return abbrevs[0]  # Standard abbreviation

    def detect_input_type(self, input_str: str) -> Tuple[str, Optional[datetime], Optional[int]]:
        """
        Detect the type of input and parse it.

        Returns: (type, parsed_datetime, unix_timestamp)
        - type: 'unix_seconds', 'unix_milliseconds', 'datetime', or 'invalid'
        """
        input_str = input_str.strip()

        if not input_str:
            return ('empty', None, None)

        # Check if it's a numeric Unix timestamp (including negative for pre-1970)
        if input_str.lstrip('-').isdigit():
            timestamp = int(input_str)

            # 13+ digits = milliseconds, otherwise seconds
            if len(input_str.lstrip('-')) >= 13:
                return ('unix_milliseconds', None, timestamp)
            else:
                return ('unix_seconds', None, timestamp)

        # Check if it's a float (seconds with fractional)
        try:
            if '.' in input_str:
                timestamp_float = float(input_str)
                # Convert to milliseconds
                timestamp_ms = int(timestamp_float * 1000)
                return ('unix_milliseconds', None, timestamp_ms)
        except ValueError:
            pass

        # Try parsing as datetime
        parsed_dt, has_tz = self._parse_datetime(input_str)
        if parsed_dt:
            return ('datetime', parsed_dt, None)

        return ('invalid', None, None)

    def _parse_datetime(self, input_str: str) -> Tuple[Optional[datetime], bool]:
        """
        Parse a datetime string.

        Returns: (datetime, has_timezone)
        """
        for pattern, pattern_type in self.DATETIME_PATTERNS:
            match = re.match(pattern, input_str)
            if match:
                groups = match.groups()

                try:
                    if pattern_type == 'iso_tz':
                        # Has timezone offset
                        year, month, day, hour, minute, second, tz_hour, tz_min = groups
                        dt = datetime(
                            int(year), int(month), int(day),
                            int(hour), int(minute), int(second)
                        )
                        # Calculate offset in seconds
                        offset_seconds = int(tz_hour) * 3600 + int(tz_min) * 60
                        if tz_hour.startswith('-'):
                            offset_seconds = -abs(offset_seconds)
                        # Create timezone-aware datetime
                        tz = timezone(timedelta(seconds=offset_seconds))
                        dt = dt.replace(tzinfo=tz)
                        return (dt, True)

                    elif pattern_type == 'iso_utc':
                        # UTC timezone
                        year, month, day, hour, minute, second = groups
                        dt = datetime(
                            int(year), int(month), int(day),
                            int(hour), int(minute), int(second),
                            tzinfo=pytz.UTC
                        )
                        return (dt, True)

                    elif pattern_type in ('iso', 'sql'):
                        # No timezone, use selected timezone
                        year, month, day, hour, minute, second = groups
                        dt = datetime(
                            int(year), int(month), int(day),
                            int(hour), int(minute), int(second)
                        )
                        # Localize to selected timezone
                        dt = self._timezone.localize(dt)
                        return (dt, False)

                    elif pattern_type == 'date_only':
                        # Date only, assume midnight in selected timezone
                        year, month, day = groups
                        dt = datetime(
                            int(year), int(month), int(day),
                            0, 0, 0
                        )
                        # Localize to selected timezone
                        dt = self._timezone.localize(dt)
                        return (dt, False)

                except (ValueError, OverflowError):
                    continue

        return (None, False)

    def _validate_timestamp(self, timestamp: int) -> Optional[str]:
        """Validate timestamp is within supported range."""
        # For milliseconds, convert to seconds for comparison
        ts_seconds = timestamp if timestamp < self.MILLISECONDS_THRESHOLD else timestamp // 1000

        if ts_seconds < self.MIN_TIMESTAMP:
            return "Timestamp out of supported range (must be >= 1970)"
        if ts_seconds > self.MAX_TIMESTAMP:
            return "Timestamp out of supported range (must be < 2100)"
        return None

    def _unix_to_datetime(self, timestamp: int, is_milliseconds: bool = False) -> datetime:
        """Convert Unix timestamp to datetime in selected timezone."""
        if is_milliseconds:
            timestamp = timestamp / 1000
        dt = datetime.fromtimestamp(timestamp, tz=pytz.UTC)
        return dt.astimezone(self._timezone)

    def _datetime_to_unix(self, dt: datetime) -> Tuple[int, int]:
        """Convert datetime to Unix timestamp (seconds and milliseconds)."""
        # Convert to UTC if not already
        if dt.tzinfo is None:
            dt = self._timezone.localize(dt)
        utc_dt = dt.astimezone(pytz.UTC)
        timestamp = int(utc_dt.timestamp())
        return (timestamp, timestamp * 1000)

    def _format_datetime(self, dt: datetime) -> dict:
        """Format datetime into all output formats."""
        tz_abbrev = self._get_tz_abbrev(dt)

        # Get UTC offset for ISO 8601
        utc_offset = dt.strftime('%z')
        if utc_offset:
            utc_offset = utc_offset[:3] + ':' + utc_offset[3:]

        # Day of week names
        day_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        day_name = day_names[dt.weekday()]

        # Month names
        month_names = ['January', 'February', 'March', 'April', 'May', 'June',
                       'July', 'August', 'September', 'October', 'November', 'December']
        month_name = month_names[dt.month - 1]
        month_abbrev = month_name[:3]

        # Format hour for 12-hour clock
        hour_12 = dt.hour % 12
        if hour_12 == 0:
            hour_12 = 12
        am_pm = 'AM' if dt.hour < 12 else 'PM'

        return {
            'iso_8601': f"{dt.strftime('%Y-%m-%dT%H:%M:%S')}{utc_offset}",
            'sql_friendly': dt.strftime('%Y-%m-%d %H:%M:%S'),
            'human_readable': f"{month_abbrev} {dt.day}, {dt.year} {hour_12}:{dt.strftime('%M')} {am_pm}",
            'with_timezone': f"{month_abbrev} {dt.day}, {dt.year} {hour_12}:{dt.strftime('%M:%S')} {am_pm} {tz_abbrev}",
            'full_format': f"{day_name}, {month_name} {dt.day}, {dt.year} at {hour_12}:{dt.strftime('%M:%S')} {am_pm} {tz_abbrev}",
        }

    def convert(self, input_str: str) -> ConversionResult:
        """Convert input string to all available formats."""
        result = ConversionResult()
        input_type, parsed_dt, timestamp = self.detect_input_type(input_str)

        result.input_type = input_type

        if input_type == 'empty':
            result.error_message = "No input provided"
            return result

        if input_type == 'invalid':
            result.error_message = "Could not parse input. Expected Unix timestamp or date format like: 2025-01-26 14:22:12"
            return result

        try:
            if input_type in ('unix_seconds', 'unix_milliseconds'):
                # Validate timestamp range
                error = self._validate_timestamp(timestamp)
                if error:
                    result.error_message = error
                    return result

                # Convert Unix to datetime
                is_ms = (input_type == 'unix_milliseconds')
                dt = self._unix_to_datetime(timestamp, is_milliseconds=is_ms)

                # Format all outputs
                formats = self._format_datetime(dt)
                result.iso_8601 = formats['iso_8601']
                result.sql_friendly = formats['sql_friendly']
                result.human_readable = formats['human_readable']
                result.with_timezone = formats['with_timezone']
                result.full_format = formats['full_format']

                # Also provide Unix timestamps
                if is_ms:
                    result.unix_seconds = timestamp // 1000
                    result.unix_milliseconds = timestamp
                else:
                    result.unix_seconds = timestamp
                    result.unix_milliseconds = timestamp * 1000

            elif input_type == 'datetime':
                # Datetime to Unix conversion
                seconds, milliseconds = self._datetime_to_unix(parsed_dt)

                # Validate timestamp range
                error = self._validate_timestamp(seconds)
                if error:
                    result.error_message = error
                    return result

                result.unix_seconds = seconds
                result.unix_milliseconds = milliseconds

                # Also format the datetime
                # Convert to selected timezone for display
                dt_in_tz = parsed_dt.astimezone(self._timezone)
                formats = self._format_datetime(dt_in_tz)
                result.iso_8601 = formats['iso_8601']
                result.sql_friendly = formats['sql_friendly']
                result.human_readable = formats['human_readable']
                result.with_timezone = formats['with_timezone']
                result.full_format = formats['full_format']

            result.success = True

        except (ValueError, OverflowError, OSError) as e:
            result.error_message = f"Conversion error: {str(e)}"

        return result

    def get_current_time_formats(self) -> ConversionResult:
        """Get current time in all formats (for default display)."""
        result = ConversionResult()
        result.success = True
        result.input_type = 'current_time'

        now_utc = datetime.now(pytz.UTC)
        now_local = now_utc.astimezone(self._timezone)

        # Unix timestamps
        result.unix_seconds = int(now_utc.timestamp())
        result.unix_milliseconds = int(now_utc.timestamp() * 1000)

        # Human formats
        formats = self._format_datetime(now_local)
        result.iso_8601 = formats['iso_8601']
        result.sql_friendly = formats['sql_friendly']
        result.human_readable = formats['human_readable']
        result.with_timezone = formats['with_timezone']
        result.full_format = formats['full_format']

        return result
