import sqlite3

from demo_app.repository import create_user, get_user_by_id, init_schema


def test_create_and_fetch_user():
    conn = sqlite3.connect(":memory:")
    init_schema(conn)
    created = create_user(conn, "Alice", "ALICE@example.com")
    fetched = get_user_by_id(conn, created.id)
    assert fetched is not None
    assert fetched.name == "Alice"
    assert fetched.email == "alice@example.com"
