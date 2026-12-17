
from datetime import datetime, timezone
from typing import Literal

from pydantic import BaseModel, Field


GovernmentScenario = Literal[
    "residency_visa",
    "work_employment",
    "document_attestation",
    "housing_tenancy",
    "healthcare",
    "business",
    "education",
    "general",
    "undetermined",
]


class GovernmentRoutingResult(BaseModel):
    agent: Literal["government_routing"] = "government_routing"
    status: Literal[
        "preliminary_guidance",
        "needs_clarification",
        "undetermined",
    ]
    scenario: GovernmentScenario
    detected_categories: list[GovernmentScenario] = Field(default_factory=list)
    classification_confidence: Literal["low", "medium", "high"]
    target_emirate: str
    recommended_authorities: list[dict[str, str]] = Field(
        default_factory=list
    )
    detected_facts: list[str] = Field(default_factory=list)
    missing_fields: list[str] = Field(default_factory=list)
    questions: list[str] = Field(default_factory=list)
    guidance: list[str] = Field(default_factory=list)
    limitations: list[str] = Field(default_factory=list)
    generated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    source_registry_checked_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
