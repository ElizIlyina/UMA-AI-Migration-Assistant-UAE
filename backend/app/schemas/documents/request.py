
from typing import Literal

from pydantic import BaseModel, Field


class DocumentContext(BaseModel):
    document_type: str | None = None
    issuing_country: str | None = None
    target_authority: str | None = None
    purpose: str | None = None
    document_status: str | None = None
    needs_translation: bool | None = None
    needs_attestation: bool | None = None


class DocumentsRequest(BaseModel):
    message: str = Field(
        min_length=3,
        max_length=5000,
        description="User's document-related request",
    )
    language: Literal["en", "ar", "ru"] = "en"
    target_emirate: str = "Dubai"
    document_context: DocumentContext = Field(
        default_factory=DocumentContext
    )
