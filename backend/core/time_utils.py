# backend/core/time_utils.py
#
# Datetime helpers shared across the codebase.

from datetime import datetime, timezone


def to_iso_z(dt: datetime) -> str:
    """Serialize a datetime to a JS-parseable ISO-8601 UTC string.

    Handles both naive (assumed UTC) and timezone-aware datetimes.
    Always returns a ``...Z``-suffixed string — never a double-timezone string.
    """
    if dt.tzinfo is not None:
        dt = dt.astimezone(timezone.utc).replace(tzinfo=None)
    return dt.isoformat() + "Z"
