
from typing import Literal

from pydantic import BaseModel, Field

from app.schemas.documents.request import DocumentContext
from app.schemas.housing.request import HousingContext
from app.schemas.residency_visa.request import ApplicantContext
from app.schemas.employment.request import EmploymentContext


class OrchestratorRequest(BaseModel):
    session_id: str | None = None
 
    employment_context: EmploymentContext = Field(
    default_factory=EmploymentContext
)

    message: str = Field(
        min_length=3,
        max_length=5000,
        description="User's migration-related request",
    )

    language: Literal["en", "ar", "ru"] = "en"
    target_emirate: str = "Dubai"

    applicant_context: ApplicantContext = Field(
        default_factory=ApplicantContext
    )

    document_context: DocumentContext = Field(
        default_factory=DocumentContext
    )

    housing_context: HousingContext = Field(
        default_factory=HousingContext
    )
