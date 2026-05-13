"""Shared database provider."""

from functools import cache
import sqlite3


@cache
def get_sql_database() -> sqlite3.Connection:
    """Return a cached in-memory SQLite connection."""
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn
