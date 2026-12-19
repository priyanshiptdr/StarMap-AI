from fastapi import APIRouter, HTTPException
from app.database import models

router = APIRouter(prefix="/api/history", tags=["Detection History"])

@router.get("")
def list_detection_history():
    """Retrieve history log of past star detection scans."""
    history = models.get_all_detections()
    return {"status": "success", "count": len(history), "data": history}

@router.get("/{detection_id}")
def get_detection_detail(detection_id: int):
    """Retrieve full details of a specific detection scan."""
    record = models.get_detection_by_id(detection_id)
    if not record:
        raise HTTPException(status_code=404, detail="Detection log record not found.")
    return {"status": "success", "data": record}

@router.delete("/{detection_id}")
def delete_detection(detection_id: int):
    """Delete a detection record from database history."""
    deleted = models.delete_detection_record(detection_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Detection record not found or already deleted.")
    return {"status": "success", "message": f"Detection record #{detection_id} successfully deleted."}
