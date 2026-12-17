
from typing import Literal

from pydantic import BaseModel, Field


class GovernmentRoutingRequest(BaseModel):
    message: str = Field(min_length=3, max_length=5000)
    language: Literal["en", "ar", "ru"] = "en"
    target_emirate: str = "Dubai"
