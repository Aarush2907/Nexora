from fastapi import APIRouter
from app.schemas.health import HealthResponse

router = APIRouter(tags=["Health"])

@router.get("/health" , response_model=HealthResponse , status_code=200)
def health_check():
    return {
        "status" : "ok",
        "service" : "Nexora",
        "version" : "0.1.0",
    }