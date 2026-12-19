from fastapi import APIRouter, HTTPException
from app.database import models

router = APIRouter(prefix="/api/constellations", tags=["Constellations Library"])

@router.get("")
def list_constellations():
    """Fetch all celestial reference constellations from database library."""
    data = models.get_all_constellations()
    return {"status": "success", "count": len(data), "data": data}

@router.get("/{constellation_id}")
def get_constellation(constellation_id: int):
    """Fetch detailed astronomical data for a specific constellation."""
    data = models.get_constellation_by_id(constellation_id)
    if not data:
        raise HTTPException(status_code=404, detail=f"Constellation with ID {constellation_id} not found.")
    return {"status": "success", "data": data}
