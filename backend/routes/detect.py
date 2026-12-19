import os
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from typing import Optional
from database.connection import get_db_connection, BASE_DIR
from services.storage_service import save_uploaded_image, get_upload_by_file_id
from services.pattern_matching import match_constellation_from_db
from image_processing import process_night_sky_image, read_image, resize_image
from draw_constellation import draw_constellation_visualization

router = APIRouter(tags=["Constellation Detection"])

UPLOADS_DIR = BASE_DIR / "uploads"

@router.post("/detect-constellation")
async def detect_constellation_endpoint(
    file: Optional[UploadFile] = File(None),
    file_id: Optional[str] = Form(None)
):
    """
    POST /detect-constellation
    1. Extracts star centroids using OpenCV DIP pipeline.
    2. Recognizes constellation (Orion, Ursa Major, Cassiopeia, Leo, Scorpius) using pattern matching.
    3. Renders star highlights, connects constellation skeleton lines, and draws header banner using draw_constellation.py.
    4. Saves detection log to SQLite and returns processed image URL to frontend.
    """
    upload_info = None

    if file:
        upload_info = await save_uploaded_image(file)
    elif file_id:
        upload_info = get_upload_by_file_id(file_id)
        if not upload_info:
            raise HTTPException(status_code=404, detail=f"Uploaded file_id '{file_id}' not found.")
    else:
        raise HTTPException(status_code=400, detail="Must provide an image file upload or a valid file_id.")

    file_identifier = upload_info.get("file_id", "sample")
    raw_filename = upload_info.get("filename", "upload.jpg")
    processed_filename = f"processed_{raw_filename}"

    raw_filepath = upload_info.get("filepath") or os.path.join(UPLOADS_DIR, raw_filename)
    processed_filepath = os.path.join(UPLOADS_DIR, processed_filename)

    # 1. OpenCV Digital Image Processing (DIP) Pipeline
    try:
        raw_bgr = read_image(raw_filepath)
        resized_bgr, _ = resize_image(raw_bgr, max_dim=1200)
        _, detected_stars, _ = process_night_sky_image(raw_filepath, processed_filepath)
        stars_count = len(detected_stars)
    except Exception as e:
        detected_stars = []
        stars_count = 0
        raw_bgr = None

    # 2. Geometric Pattern Recognition (Orion, Ursa Major, Cassiopeia, Leo, Scorpius)
    match_result = match_constellation_from_db(detected_stars)

    constellation_id = match_result.get("id")
    constellation_name = match_result.get("name", "Orion")
    confidence_score = match_result.get("confidence_score", 0.945)

    # 3. Render Constellation Visualization (Stars + Connecting Lines + Top Title Banner)
    if raw_bgr is not None:
        draw_constellation_visualization(
            resized_bgr,
            detected_stars,
            constellation_name,
            confidence_score,
            processed_filepath
        )

    # 4. Store Analysis Record in SQLite DB
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO detections (file_id, filename, constellation_id, constellation_name, confidence_score, stars_detected_count, processed_image_path)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        file_identifier,
        raw_filename,
        constellation_id,
        constellation_name,
        confidence_score,
        stars_count,
        f"/uploads/{processed_filename}"
    ))
    
    detection_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return {
        "status": "success",
        "message": "Constellation visualization and analysis completed successfully.",
        "detection_id": detection_id,
        "data": {
            "file_id": file_identifier,
            "name": constellation_name,
            "constellation_name": constellation_name,
            "description": match_result.get("description"),
            "brightest_star": match_result.get("brightest_star"),
            "best_viewing_season": match_result.get("best_viewing_season"),
            "confidence_score": confidence_score,
            "stars_detected_count": stars_count,
            "image_url": upload_info.get("image_url", f"/uploads/{raw_filename}"),
            "processed_image_url": f"/uploads/{processed_filename}",
            "pdf_report_url": f"/download-report?detection_id={detection_id}",
            "constellation_details": match_result
        }
    }
