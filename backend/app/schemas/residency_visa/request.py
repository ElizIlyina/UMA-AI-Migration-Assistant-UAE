
from typing import Literal

from pydantic import BaseModel, Field


Language = Literal["en", "ar", "ru"]


class ApplicantContext(BaseModel):
    """
    Optional structured facts supplied by the user.
    Missing values must not be treated as negative answers.
    """

    has_uae_job_offer: bool | None = None
    employer_in_uae: bool | None = None

    relationship_to_sponsor: str | None = None
    sponsor_has_valid_residence: bool | None = None

    enrolled_in_uae_institution: bool | None = None
    institution_name: str | None = None

    investment_type: str | None = None
    investment_in_uae: bool | None = None

    has_freelance_permit: bool | None = None
    annual_freelance_income_aed: int | None = Field(default=None, ge=0)
    education_level: str | None = None

    works_remotely_for_foreign_employer: bool | None = None
    monthly_income_aed: int | None = Field(default=None, ge=0)
    has_health_insurance: bool | None = None

    age: int | None = Field(default=None, ge=0, le=120)
    retirement_income_aed: int | None = Field(default=None, ge=0)
    owns_uae_property: bool | None = None

    golden_visa_basis: str | None = None
    supporting_evidence_available: bool | None = None


class ResidencyVisaRequest(BaseModel):
    message: str = Field(min_length=3, max_length=5000)
    language: Language = "en"
    target_emirate: str = "Dubai"
    applicant_context: ApplicantContext = Field(
        default_factory=ApplicantContext
    )
