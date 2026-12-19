import sqlite3
import os
from pathlib import Path

# Paths definition
BASE_DIR = Path(__file__).resolve().parent.parent.parent
DB_DIR = BASE_DIR / "database"
DB_PATH = DB_DIR / "starmap.db"

os.makedirs(DB_DIR, exist_ok=True)

def get_db_connection() -> sqlite3.Connection:
    """Returns a SQLite connection with Row factory enabled."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn
