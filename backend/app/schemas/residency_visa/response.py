from pydantic import BaseModel, Field
from datetime import datetime
from typing import Literal

from pydantic import BaseModel


VisaScenario = Literal[
    "employment",
    "family",
    "student",
    "investor",
    "freelancer",
    "remote_work",
    "retirement",
    "golden_visa",
    "other",
    "undetermined",
]


class SourceReference(BaseModel):
    source_id: str
    title: str
    authority: str
    url: str
    scope: str
    verification_status: Literal[
        "official_source_not_live_verified",
        "live_verified",
    ] = "official_source_not_live_verified"


class ClarifyingQuestion(BaseModel):
    field: str
    question: str


class ResidencyVisaResult(BaseModel):
    agent: Literal["residency_visa"] = "residency_visa"
    status: Literal[
        "needs_clarification",
        "preliminary_assessment",
        "undetermined",
    ]

    scenario: VisaScenario
    classification_confidence: Literal["low", "medium", "high"]
    assessment_confidence: Literal[
        "insufficient_information",
        "preliminary",
    ]

    target_emirate: str
    detected_facts: list[str]
    missing_fields: list[str]
    questions: list[ClarifyingQuestion]
    matched_sources: list[SourceReference]

    assessment: str
    limitations: list[str]

    generated_at: datetime
    source_registry_checked_at: datetime

    live_sources_verified_at: datetime | None = Field(
        default=None,
        description="Timestamp of live verification of official sources. "
        "None means that no live verification was performed.",
    )
