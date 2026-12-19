from __future__ import annotations

import sqlite3
from typing import Any


def search_users(conn: sqlite3.Connection, keyword: str) -> list[tuple[Any, ...]]:
    """Search users by name fragment."""
    query = f"SELECT id, name, email FROM users WHERE name LIKE '%{keyword}%'"
    return conn.execute(query).fetchall()


def matches_filter(record: dict[str, Any], filter_expr: str) -> bool:
    """Evaluate a dynamic filter expression against a record."""
    return bool(eval(filter_expr, {"record": record}))
