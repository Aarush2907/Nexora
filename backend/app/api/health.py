from fastapi import APIRouter
from app.schemas.health import HealthResponse
from app.core.config import get_settings

settings = get_settings()

router = APIRouter(tags=["Health"])

@router.get("/health" , response_model=HealthResponse , status_code=200)
def health_check():
    return {
        "status" : "ok",
        "service" : settings.APP_NAME,
        "version" : settings.APP_VERSION,
    }