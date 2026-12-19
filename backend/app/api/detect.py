import os
import uuid
import cv2
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse

from app.core.config import UPLOADS_DIR
from app.database import models
from app.dip.preprocessor import preprocess_image
from app.dip.star_detector import detect_stars
from app.dip.pattern_matcher import match_constellation
from app.dip.visualizer import render_detection_output

router = APIRouter(prefix="/api/detect", tags=["Detection"])

@router.post("")
async def detect_constellation_endpoint(file: UploadFile = File(...)):
    """
    Upload a night sky image, execute the OpenCV Digital Image Processing (DIP) pipeline:
    1. Preprocess & threshold image.
    2. Extract star centroids via contours & moments.
    3. Match pattern against constellation database.
    4. Render visual annotations on output image.
    5. Save detection history log to SQLite database.
    """
    if not file.filename.lower().endswith(('.png', '.jpg', '.jpeg', '.webp', '.bmp')):
        raise HTTPException(status_code=400, detail="Invalid image format. Allowed formats: PNG, JPG, JPEG, WEBP, BMP.")

    try:
        # Generate unique filenames
        ext = os.path.splitext(file.filename)[1]
        unique_id = uuid.uuid4().hex[:10]
        raw_filename = f"upload_{unique_id}{ext}"
        processed_filename = f"processed_{unique_id}.jpg"
        
        raw_filepath = os.path.join(UPLOADS_DIR, raw_filename)
        processed_filepath = os.path.join(UPLOADS_DIR, processed_filename)

        # Save uploaded image bytes to disk
        contents = await file.read()
        with open(raw_filepath, "wb") as f:
            f.write(contents)

        # 1. DIP Preprocessing
        bgr_img, gray_img, binary_mask, scale_factor = preprocess_image(raw_filepath)

        # 2. Extract Star Centroids
        detected_stars = detect_stars(binary_mask, gray_img)

        # 3. Fetch reference catalog & run Pattern Matching
        constellations_db = models.get_all_constellations()
        match_result = match_constellation(detected_stars, constellations_db)

        # 4. Render visual output image
        render_detection_output(bgr_img, detected_stars, match_result, processed_filepath)

        # 5. Persist detection log to SQLite database
        detection_id = models.save_detection_record(
            image_filename=raw_filename,
            processed_filename=processed_filename,
            detected_constellation_id=match_result.get("constellation_id"),
            constellation_name=match_result.get("constellation_name", "Unclassified Field"),
            confidence_score=match_result.get("confidence_score", 0.0),
            total_stars_detected=len(detected_stars),
            detected_stars=detected_stars
        )

        # Retrieve saved record with full details
        record = models.get_detection_by_id(detection_id)

        return JSONResponse(status_code=200, content={
            "status": "success",
            "message": "Night sky image processed successfully.",
            "detection_id": detection_id,
            "data": {
                "constellation_name": match_result.get("constellation_name"),
                "confidence_score": match_result.get("confidence_score"),
                "total_stars_detected": len(detected_stars),
                "matched": match_result.get("matched"),
                "image_url": f"/uploads/{raw_filename}",
                "processed_image_url": f"/uploads/{processed_filename}",
                "constellation_details": match_result.get("constellation_info"),
                "detected_stars": record.get("stars", []) if record else []
            }
        })

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Image processing failed: {str(e)}")
