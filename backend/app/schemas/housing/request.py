
from typing import Literal

from pydantic import BaseModel, Field


class HousingContext(BaseModel):
    accommodation_type: Literal[
        "rent",
        "buy",
        "temporary",
    ] | None = None

    target_area: str | None = Field(
        default=None,
        max_length=150,
    )

    monthly_budget_aed: float | None = Field(
        default=None,
        gt=0,
        le=10_000_000,
    )

    bedrooms: int | None = Field(
        default=None,
        ge=0,
        le=20,
    )

    move_in_date: str | None = Field(
        default=None,
        max_length=50,
    )

    furnished: bool | None = None

    family_size: int | None = Field(
        default=None,
        ge=1,
        le=50,
    )

    lease_duration_months: int | None = Field(
        default=None,
        ge=1,
        le=120,
    )

    has_residence_visa: bool | None = None

    has_emirates_id: bool | None = None


class HousingRequest(BaseModel):
    message: str = Field(
        min_length=3,
        max_length=5000,
    )

    language: Literal["en", "ar", "ru"] = "en"

    target_emirate: str = "Dubai"

    housing_context: HousingContext = Field(
        default_factory=HousingContext
    )
