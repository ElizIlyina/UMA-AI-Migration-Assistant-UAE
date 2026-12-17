
from fastapi import APIRouter

from app.api.v1.endpoints import health, intake
from app.api.v1.endpoints.orchestrator import endpoint as orchestrator


api_router = APIRouter()

api_router.include_router(health.router, tags=["System"])

api_router.include_router(
    intake.router,
    prefix="/intake",
    tags=["Intake"],
)

api_router.include_router(
    orchestrator.router,
    prefix="/orchestrator",
    tags=["AI Orchestrator"],
)
