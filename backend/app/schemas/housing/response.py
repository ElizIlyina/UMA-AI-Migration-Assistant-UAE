
from datetime import datetime, timezone
from typing import Literal

from pydantic import BaseModel, Field


class HousingResult(BaseModel):
    agent: Literal["housing"] = "housing"

    status: Literal[
        "needs_clarification",
        "preliminary_guidance",
        "undetermined",
    ]

    scenario: Literal[
        "rent",
        "buy",
        "temporary_accommodation",
        "undetermined",
    ]

    classification_confidence: Literal[
        "low",
        "medium",
        "high",
    ]

    target_emirate: str

    detected_facts: list[str] = Field(
        default_factory=list
    )

    missing_fields: list[str] = Field(
        default_factory=list
    )

    questions: list[str] = Field(
        default_factory=list
    )

    matched_sources: list[dict[str, str]] = Field(
        default_factory=list
    )

    guidance: list[str] = Field(
        default_factory=list
    )

    limitations: list[str] = Field(
        default_factory=list
    )

    generated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    source_registry_checked_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
