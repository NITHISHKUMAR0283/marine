from fastapi import APIRouter, Query
from ..services.lakehouse import LakehouseService


router = APIRouter()
lake = LakehouseService()


@router.get("/floats")
def list_floats(lat: float | None = Query(None), lon: float | None = Query(None), radius_km: float = 50):
    return lake.query_float_metadata(lat=lat, lon=lon, radius_km=radius_km)


