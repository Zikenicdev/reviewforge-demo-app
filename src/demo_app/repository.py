from __future__ import annotations

import sqlite3

from demo_app.models import User


def init_schema(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
        """
    )
    conn.commit()


def create_user(conn: sqlite3.Connection, name: str, email: str) -> User:
    cursor = conn.execute(
        "INSERT INTO users (name, email) VALUES (?, ?)",
        (name.strip(), email.strip().lower()),
    )
    conn.commit()
    return User(id=int(cursor.lastrowid), name=name.strip(), email=email.strip().lower())


def get_user_by_id(conn: sqlite3.Connection, user_id: int) -> User | None:
    row = conn.execute(
        "SELECT id, name, email FROM users WHERE id = ?",
        (user_id,),
    ).fetchone()
    if row is None:
        return None
    return User(id=row[0], name=row[1], email=row[2])
