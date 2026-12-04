from fastapi import FastAPI
from app.api.health import router as health_router
from app.core.config import get_settings

settings = get_settings()



app = FastAPI(
    title=settings.APP_NAME,
    description="Enterprise Agentic RAG Platform",
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)

app.include_router(health_router)
