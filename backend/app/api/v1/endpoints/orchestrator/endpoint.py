
from fastapi import APIRouter

from app.orchestrator.service import process_request
from app.schemas.orchestrator.request import OrchestratorRequest
from app.schemas.orchestrator.response import OrchestratorResponse


router = APIRouter()


@router.post(
    "/process",
    response_model=OrchestratorResponse,
    status_code=202,
)
async def process_migration_request(
    request: OrchestratorRequest,
):
    return process_request(request)
