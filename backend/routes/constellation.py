from fastapi import APIRouter, HTTPException
from services.constellation_service import fetch_constellation_by_id, fetch_all_constellations

router = APIRouter(tags=["Constellation Catalog"])

@router.get("/constellation/{id}")
def get_constellation_by_id_endpoint(id: int):
    """
    GET /constellation/{id}
    Retrieves detailed astronomical information for a specific constellation ID from SQLite DB.
    """
    data = fetch_constellation_by_id(id)
    if not data:
        raise HTTPException(status_code=404, detail=f"Constellation with ID #{id} not found.")
    return {
        "status": "success",
        "data": data
    }

@router.get("/constellations")
def list_constellations_endpoint():
    """
    GET /constellations
    Retrieves all constellations from database library.
    """
    data = fetch_all_constellations()
    return {
        "status": "success",
        "count": len(data),
        "data": data
    }
