import os
from typing import Optional
from database.connection import get_db_connection
from utils.pdf_builder import build_pdf_report

def create_or_get_pdf_report(detection_id: int) -> str:
    """
    Retrieves detection log record along with full constellation catalog metadata (description,
    brightest_star, best_viewing_season), generates ReportLab PDF report inside reports/ folder,
    and returns absolute file path.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT d.*, c.description, c.brightest_star, c.best_viewing_season
    FROM detections d
    LEFT JOIN constellations c ON d.constellation_id = c.id
    WHERE d.id = ?
    """, (detection_id,))
    row = cursor.fetchone()
    if not row:
        conn.close()
        raise ValueError(f"Detection record #{detection_id} not found in database.")

    detection = dict(row)

    # Check if PDF already exists or generate new PDF
    pdf_path = detection.get("pdf_report_path")
    if not pdf_path or not os.path.exists(pdf_path):
        pdf_path = build_pdf_report(detection)
        cursor.execute("UPDATE detections SET pdf_report_path = ? WHERE id = ?", (pdf_path, detection_id))
        conn.commit()

    conn.close()
    return pdf_path
