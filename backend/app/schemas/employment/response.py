
from datetime import datetime, timezone
from typing import Literal

from pydantic import BaseModel, Field


class EmploymentResult(BaseModel):
    agent: Literal["employment"] = "employment"

    status: Literal[
        "preliminary_guidance",
        "needs_clarification",
        "undetermined",
    ]

    scenario: Literal[
        "job_search",
        "job_offer",
        "work_permit",
        "employment_contract",
        "freelance",
        "remote_work",
        "undetermined",
    ]

    classification_confidence: Literal["low", "medium", "high"]

    target_emirate: str

    detected_facts: list[str] = Field(default_factory=list)
    missing_fields: list[str] = Field(default_factory=list)
    questions: list[str] = Field(default_factory=list)

    matched_sources: list[dict[str, str]] = Field(
        default_factory=list
    )

    guidance: list[str] = Field(default_factory=list)
    limitations: list[str] = Field(default_factory=list)

    generated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    source_registry_checked_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
