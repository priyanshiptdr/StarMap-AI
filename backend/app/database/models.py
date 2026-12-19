import json
from typing import List, Dict, Any, Optional
from app.database.connection import get_db_connection

def get_all_constellations() -> List[Dict[str, Any]]:
    """Retrieve all reference constellations from the database."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM constellations ORDER BY name ASC")
    rows = cursor.fetchall()
    conn.close()
    
    result = []
    for r in rows:
        item = dict(r)
        if item.get("template_pattern"):
            try:
                item["template_pattern"] = json.loads(item["template_pattern"])
            except Exception:
                pass
        result.append(item)
    return result

def get_constellation_by_id(constellation_id: int) -> Optional[Dict[str, Any]]:
    """Retrieve a specific constellation by ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM constellations WHERE id = ?", (constellation_id,))
    row = cursor.fetchone()
    conn.close()
    if not row:
        return None
    item = dict(row)
    if item.get("template_pattern"):
        try:
            item["template_pattern"] = json.loads(item["template_pattern"])
        except Exception:
            pass
    return item

def save_detection_record(
    image_filename: str,
    processed_filename: str,
    detected_constellation_id: Optional[int],
    constellation_name: str,
    confidence_score: float,
    total_stars_detected: int,
    detected_stars: List[Dict[str, Any]]
) -> int:
    """Save a new detection scan result and its detected star coordinates into SQLite."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
    INSERT INTO detections 
    (image_filename, processed_filename, detected_constellation_id, constellation_name, confidence_score, total_stars_detected)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (
        image_filename,
        processed_filename,
        detected_constellation_id,
        constellation_name,
        round(confidence_score, 4),
        total_stars_detected
    ))
    
    detection_id = cursor.lastrowid
    
    # Insert top detected stars
    star_records = [
        (detection_id, star["x"], star["y"], star.get("brightness", 0.0), star.get("area", 0.0))
        for star in detected_stars[:50] # Store up to 50 prominent stars
    ]
    
    cursor.executemany("""
    INSERT INTO detected_stars (detection_id, x_coord, y_coord, brightness, size_area)
    VALUES (?, ?, ?, ?, ?)
    """, star_records)
    
    conn.commit()
    conn.close()
    return detection_id

def update_pdf_report_path(detection_id: int, pdf_path: str):
    """Update PDF report location for a detection record."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE detections SET pdf_report_path = ? WHERE id = ?", (pdf_path, detection_id))
    conn.commit()
    conn.close()

def get_all_detections() -> List[Dict[str, Any]]:
    """Get history of all scan detections."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT d.*, c.latin_name, c.family, c.brightest_star 
    FROM detections d
    LEFT JOIN constellations c ON d.detected_constellation_id = c.id
    ORDER BY d.detected_at DESC
    """)
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_detection_by_id(detection_id: int) -> Optional[Dict[str, Any]]:
    """Fetch single detection record with detected stars."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT d.*, c.latin_name, c.family, c.brightest_star, c.description, c.history_lore, c.best_viewing_month
    FROM detections d
    LEFT JOIN constellations c ON d.detected_constellation_id = c.id
    WHERE d.id = ?
    """, (detection_id,))
    row = cursor.fetchone()
    if not row:
        conn.close()
        return None
        
    detection = dict(row)
    
    # Fetch star coordinates
    cursor.execute("SELECT x_coord, y_coord, brightness, size_area FROM detected_stars WHERE detection_id = ?", (detection_id,))
    stars = [dict(r) for r in cursor.fetchall()]
    detection["stars"] = stars
    
    conn.close()
    return detection

def delete_detection_record(detection_id: int) -> bool:
    """Delete a detection record from history."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM detections WHERE id = ?", (detection_id,))
    deleted = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return deleted
