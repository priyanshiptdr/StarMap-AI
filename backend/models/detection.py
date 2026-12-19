from pydantic import BaseModel
from typing import Optional, List, Dict, Any

class UploadImageResponse(BaseModel):
    status: str
    file_id: str
    filename: str
    image_url: str
    file_size: int

class DetectConstellationRequest(BaseModel):
    file_id: Optional[str] = None

class DetectionResponse(BaseModel):
    status: str
    detection_id: int
    file_id: str
    constellation_name: str
    confidence_score: float
    stars_detected_count: int
    image_url: str
    processed_image_url: str
    pdf_report_url: str
    constellation_details: Optional[Dict[str, Any]] = None
