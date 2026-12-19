from fastapi import APIRouter, UploadFile, File, HTTPException
from services.storage_service import save_uploaded_image

router = APIRouter(tags=["Image Upload"])

@router.post("/upload-image")
async def upload_image_endpoint(file: UploadFile = File(...)):
    """
    POST /upload-image
    Uploads a night sky image file to server storage and records metadata in SQLite DB.
    """
    result = await save_uploaded_image(file)
    return {
        "status": "success",
        "message": "Night sky image uploaded successfully.",
        "data": result
    }
