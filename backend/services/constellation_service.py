from typing import Optional, List, Dict, Any
from database.connection import get_db_connection

def fetch_constellation_by_id(constellation_id: int) -> Optional[Dict[str, Any]]:
    """Retrieves constellation record from database by ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM constellations WHERE id = ?", (constellation_id,))
    row = cursor.fetchone()
    conn.close()
    if not row:
        return None
    return dict(row)

def fetch_all_constellations() -> List[Dict[str, Any]]:
    """Retrieves all constellations from database library."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM constellations ORDER BY name ASC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]
