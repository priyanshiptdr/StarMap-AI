import os
import uuid
from pathlib import Path
from fastapi import UploadFile, HTTPException

from database.connection import BASE_DIR, get_db_connection

UPLOADS_DIR = BASE_DIR / "uploads"
os.makedirs(UPLOADS_DIR, exist_ok=True)

async def save_uploaded_image(file: UploadFile) -> dict:
    """Saves uploaded image file to uploads directory and records file metadata in SQLite."""
    if not file.filename.lower().endswith(('.png', '.jpg', '.jpeg', '.webp', '.bmp')):
        raise HTTPException(status_code=400, detail="Invalid image format. Allowed formats: PNG, JPG, JPEG, WEBP, BMP.")

    try:
        file_id = uuid.uuid4().hex[:12]
        ext = os.path.splitext(file.filename)[1]
        save_filename = f"upload_{file_id}{ext}"
        filepath = os.path.join(UPLOADS_DIR, save_filename)

        contents = await file.read()
        file_size = len(contents)

        with open(filepath, "wb") as f:
            f.write(contents)

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO uploads (file_id, filename, filepath, file_size)
        VALUES (?, ?, ?, ?)
        """, (file_id, save_filename, filepath, file_size))
        conn.commit()
        conn.close()

        return {
            "file_id": file_id,
            "filename": save_filename,
            "image_url": f"/uploads/{save_filename}",
            "file_size": file_size
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to store uploaded image: {str(e)}")

def get_upload_by_file_id(file_id: str) -> dict:
    """Retrieves upload record by file ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM uploads WHERE file_id = ?", (file_id,))
    row = cursor.fetchone()
    conn.close()
    if not row:
        return None
    return dict(row)
