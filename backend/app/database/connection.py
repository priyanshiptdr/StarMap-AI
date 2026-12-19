import sqlite3
from typing import Generator
from app.core.config import DB_PATH

def get_db_connection() -> sqlite3.Connection:
    """Creates a sqlite3 connection with Row factory enabled for dictionary-style access."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def dict_factory(cursor, row):
    """Helper to convert database rows to standard dictionary."""
    d = {}
    for idx, col in enumerate(cursor.description):
        d[col[0]] = row[idx]
    return d
