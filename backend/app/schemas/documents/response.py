
from datetime import datetime, timezone
from typing import Literal

from pydantic import BaseModel, Field


class DocumentQuestion(BaseModel):
    field: str
    question: str


class DocumentSourceReference(BaseModel):
    source_id: str
    title: str
    authority: str
    url: str
    scope: str
    verification_status: Literal[
        "official_source_not_live_verified",
        "live_verified",
    ] = "official_source_not_live_verified"


class DocumentsResult(BaseModel):
    agent: Literal["documents"] = "documents"

    status: Literal[
        "needs_clarification",
        "preliminary_guidance",
        "undetermined",
    ]

    scenario: Literal[
        "passport_identity",
        "emirates_id",
        "visa_residency",
        "employment",
        "housing_tenancy",
        "attestation_legalization",
        "family_civil",
        "education_qualification",
        "other",
        "undetermined",
    ]

    classification_confidence: Literal["low", "medium", "high"]

    target_emirate: str

    detected_facts: list[str] = Field(default_factory=list)
    missing_fields: list[str] = Field(default_factory=list)
    questions: list[DocumentQuestion] = Field(default_factory=list)
    matched_sources: list[DocumentSourceReference] = Field(
        default_factory=list
    )

    guidance: str

    limitations: list[str] = Field(default_factory=list)

    generated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    source_registry_checked_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
