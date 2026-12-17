
from datetime import date, datetime
from uuid import UUID
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


Language = Literal["en", "ar", "ru"]

ArrivalStatus = Literal[
    "planning",
    "in_process",
    "already_in_uae",
]

MigrationGoal = Literal[
    "work",
    "study",
    "family",
    "business",
    "freelance",
    "general",
]

TimelineUrgency = Literal[
    "urgent",
    "within_1_month",
    "within_3_months",
    "flexible",
]

HousingType = Literal[
    "rent_apartment",
    "rent_room",
    "temporary",
    "buy",
    "not_sure",
]

DocumentsStatus = Literal[
    "not_started",
    "in_progress",
    "mostly_ready",
    "ready",
    "not_sure",
]


class IntakeCreate(BaseModel):
    preferred_language: Language = "en"

    target_emirate: str = Field(
        default="Dubai", min_length=2, max_length=64
    )
    target_city: str | None = Field(default="Dubai", max_length=100)

    origin_country: str | None = Field(default=None, max_length=100)

    migration_goal: MigrationGoal
    arrival_status: ArrivalStatus

    household_type: str | None = Field(default=None, max_length=40)
    employment_status: str | None = Field(default=None, max_length=60)

    budget_range: str | None = Field(default=None, max_length=60)

    planned_move_date: date | None = None
    timeline_urgency: TimelineUrgency | None = None

    housing_type: HousingType | None = None
    documents_status: DocumentsStatus | None = None

    notes: str | None = Field(default=None, max_length=2000)
    additional_preferences: str | None = Field(
        default=None, max_length=3000
    )


class IntakeProfileRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    origin_country: str | None
    migration_goal: str
    arrival_status: str

    household_type: str | None
    employment_status: str | None
    budget_range: str | None
    notes: str | None

    target_city: str | None
    planned_move_date: date | None
    timeline_urgency: str | None
    housing_type: str | None
    documents_status: str | None
    additional_preferences: str | None


class MigrationSessionRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    status: str
    preferred_language: str
    target_emirate: str
    created_at: datetime
    intake_profile: IntakeProfileRead | None = None


class IntakeCreated(BaseModel):
    session_id: UUID
    status: str
    message: str
