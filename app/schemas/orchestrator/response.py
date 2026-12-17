
from datetime import datetime, timezone
from typing import Literal

from pydantic import BaseModel, Field

from app.schemas.documents.response import DocumentsResult
from app.schemas.housing.response import HousingResult
from app.schemas.residency_visa.response import ResidencyVisaResult
from app.schemas.employment.response import EmploymentResult
from app.schemas.government_routing.response import GovernmentRoutingResult


AgentName = Literal[
    "residency_visa",
    "documents",
    "housing",
    "government_routing",
    "employment",
]


class AgentTask(BaseModel):
    agent: AgentName
    reason: str
    status: Literal[
        "planned",
        "completed",
        "failed",
        "requires_clarification",
    ] = "planned"


class OrchestratorResponse(BaseModel):
    request_id: str
    employment_result: EmploymentResult | None = None

    status: Literal[
        "accepted",
        "completed",
        "failed",
    ]

    detected_domains: list[AgentName]
    tasks: list[AgentTask]

    message: str
    agent_summary: str = ""
    next_steps: list[str] = Field(default_factory=list)
    migration_roadmap: list[str] = Field(default_factory=list)

    language: Literal["en", "ar", "ru"]
    target_emirate: str

    requires_human_approval: bool = True

    residency_visa_result: ResidencyVisaResult | None = None
    documents_result: DocumentsResult | None = None
    housing_result: HousingResult | None = None
    government_routing_result: GovernmentRoutingResult | None = None

    generated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
