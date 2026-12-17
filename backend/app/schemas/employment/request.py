
from typing import Literal

from pydantic import BaseModel, Field


class EmploymentContext(BaseModel):
    employment_type: Literal[
        "full_time",
        "part_time",
        "freelance",
        "remote",
        "internship",
        "undetermined",
    ] | None = None

    profession: str | None = Field(default=None, max_length=150)
    experience_years: int | None = Field(default=None, ge=0, le=60)
    target_salary_aed: float | None = Field(default=None, gt=0, le=10_000_000)
    target_area: str | None = Field(default=None, max_length=150)
    has_job_offer: bool | None = None
    has_work_permit: bool | None = None
    has_residence_visa: bool | None = None
    education_level: str | None = Field(default=None, max_length=100)


class EmploymentRequest(BaseModel):
    message: str = Field(min_length=3, max_length=5000)
    language: Literal["en", "ar", "ru"] = "en"
    target_emirate: str = "Dubai"
    employment_context: EmploymentContext = Field(
        default_factory=EmploymentContext
    )
