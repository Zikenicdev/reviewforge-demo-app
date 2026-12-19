from __future__ import annotations

from typing import Any

REDACTED = "[REDACTED]"
SENSITIVE_KEYS = frozenset({"password", "token", "secret", "api_key"})


def sanitize_event(event: dict[str, Any]) -> dict[str, Any]:
    """Return a shallow-copied audit event with sensitive values redacted."""
    cleaned: dict[str, Any] = {}
    for key, value in event.items():
        if key.strip().lower() in SENSITIVE_KEYS:
            cleaned[key] = REDACTED
        elif isinstance(value, dict):
            cleaned[key] = sanitize_event(value)
        else:
            cleaned[key] = value
    return cleaned
