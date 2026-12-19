import os
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from app.database import models
from app.utils.pdf_generator import generate_constellation_pdf

router = APIRouter(prefix="/api/reports", tags=["PDF Reports"])

@router.get("/{detection_id}/download")
def download_pdf_report(detection_id: int):
    """
    Generate and serve downloadable celestial PDF report for a given detection scan ID.
    """
    record = models.get_detection_by_id(detection_id)
    if not record:
        raise HTTPException(status_code=404, detail=f"Detection log #{detection_id} not found.")

    try:
        # Check if PDF already generated or generate anew
        pdf_path = record.get("pdf_report_path")
        if not pdf_path or not os.path.exists(pdf_path):
            pdf_path = generate_constellation_pdf(record)
            models.update_pdf_report_path(detection_id, pdf_path)

        filename = f"starmap_report_scan_{detection_id}.pdf"
        return FileResponse(
            path=pdf_path,
            filename=filename,
            media_type="application/pdf"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate PDF report: {str(e)}")
