import os
from fastapi import APIRouter, HTTPException, Query, Path
from fastapi.responses import FileResponse
from services.report_service import create_or_get_pdf_report

router = APIRouter(tags=["PDF Report Download"])

@router.get("/download-report")
def download_report_query(detection_id: int = Query(..., description="ID of the detection scan record")):
    """
    GET /download-report?detection_id=1
    Generates and serves downloadable ReportLab PDF celestial report.
    """
    try:
        pdf_path = create_or_get_pdf_report(detection_id)
        filename = f"starmap_report_scan_{detection_id}.pdf"
        return FileResponse(
            path=pdf_path,
            filename=filename,
            media_type="application/pdf"
        )
    except ValueError as ve:
        raise HTTPException(status_code=404, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate PDF report: {str(e)}")

@router.get("/download-report/{detection_id}")
def download_report_path(detection_id: int = Path(..., description="ID of the detection scan record")):
    """
    GET /download-report/1
    Generates and serves downloadable ReportLab PDF celestial report.
    """
    return download_report_query(detection_id=detection_id)
