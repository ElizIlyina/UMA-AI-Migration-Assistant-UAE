"""Conservative extraction of explicit facts from a user's migration message.

The extractor only fills missing structured fields. It deliberately avoids
turning uncertain wording into negative answers or eligibility decisions.
"""

import re

from app.schemas.documents.request import DocumentContext
from app.schemas.employment.request import EmploymentContext
from app.schemas.housing.request import HousingContext
from app.schemas.residency_visa.request import ApplicantContext


_NUMBER = r"\d{1,3}(?:[ ,.]\d{3})*(?:[.,]\d+)?|\d+"


def _number(value: str) -> float:
    cleaned = value.replace(" ", "").replace(",", "")
    # A single dot in a thousands-looking number is treated as decimal only
    # when followed by one or two digits; otherwise as a thousands separator.
    if re.fullmatch(r"\d{1,3}(?:\.\d{3})+", cleaned):
        cleaned = cleaned.replace(".", "")
    return float(cleaned)


def _extract_budget(message: str) -> float | None:
    text = message.casefold()
    patterns = [
        rf"(?:aed|د\.إ|дирхам(?:ов|а)?|دراهم)\s*({_NUMBER})(?:\s*(?:-|–|—|to|до)\s*(?:aed|د\.إ)?\s*({_NUMBER}))?",
        rf"({_NUMBER})\s*(?:-|–|—|to|до)\s*({_NUMBER})\s*(?:aed|د\.إ|дирхам(?:ов|а)?|درهم)",
        rf"(?:budget|бюджет|ميزانية)[^\d]{{0,20}}({_NUMBER})(?:\s*(?:-|–|—|to|до)\s*({_NUMBER}))?",
    ]
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if not match:
            continue
        first = _number(match.group(1))
        second = _number(match.group(2)) if match.lastindex and match.lastindex >= 2 and match.group(2) else None
        value = (first + second) / 2 if second is not None else first
        # Convert annual rent to a monthly equivalent only when explicitly
        # marked as annual; otherwise preserve the stated monthly amount.
        if re.search(r"(?:per\s+year|/\s*year|год(?:овой|овых)?|в\s+год|سنوي)", text):
            value /= 12
        return value if value > 0 else None
    return None


def _extract_move_in(message: str) -> str | None:
    text = message.casefold()
    patterns = (
        r"\b(?:in|within)\s+(\d{1,2})\s+months?\b",
        r"\bчерез\s+(\d{1,2})\s+месяц(?:а|ев)?\b",
        r"\bчерез\s+(\d{1,2})\s+недел(?:ю|и|ь)\b",
        r"\b(?:in|within)\s+(\d{1,2})\s+weeks?\b",
    )
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            unit = "weeks" if "week" in pattern else "недель" if "недел" in pattern else "months"
            return f"in {match.group(1)} {unit}" if unit == "weeks" else f"через {match.group(1)} {unit}" if unit == "недель" else f"in {match.group(1)} months"
    if re.search(r"\bnext month\b|\bв следующем месяце\b", text):
        return "next month"
    return None


def _has_phrase(message: str, phrases: tuple[str, ...]) -> bool:
    text = message.casefold()
    return any(phrase in text for phrase in phrases)


def enrich_contexts(
    message: str,
    target_emirate: str,
    applicant: ApplicantContext,
    documents: DocumentContext,
    housing: HousingContext,
    employment: EmploymentContext,
) -> tuple[ApplicantContext, DocumentContext, HousingContext, EmploymentContext]:
    text = message.casefold()

    applicant_data = applicant.model_dump()
    document_data = documents.model_dump()
    housing_data = housing.model_dump()
    employment_data = employment.model_dump()

    # Housing: only infer facts that are stated directly in the message.
    if housing_data.get("target_area") is None:
        area_match = re.search(r"\b(dubai|abu dhabi|sharjah|ajman|ras al khaimah|fujairah|umm al quwain|дубае|дубай|абу-даби|шардже)\b", text)
        if area_match:
            housing_data["target_area"] = area_match.group(1).title()
        elif target_emirate:
            housing_data["target_area"] = target_emirate

    if housing_data.get("monthly_budget_aed") is None:
        budget = _extract_budget(message)
        if budget is not None:
            housing_data["monthly_budget_aed"] = budget

    if housing_data.get("move_in_date") is None:
        move_in = _extract_move_in(message)
        if move_in:
            housing_data["move_in_date"] = move_in

    if housing_data.get("has_emirates_id") is None and _has_phrase(
        message,
        ("no emirates id", "don't have an emirates id", "do not have an emirates id", "нет emirates id", "нет эмиратес айди", "нет emirates id"),
    ):
        housing_data["has_emirates_id"] = False

    if housing_data.get("has_residence_visa") is None and _has_phrase(
        message,
        ("no residence visa", "don't have a residence visa", "do not have a residence visa", "нет резидентской визы", "нет вида на жительство"),
    ):
        housing_data["has_residence_visa"] = False

    if housing_data.get("family_size") is None and _has_phrase(
        message,
        ("moving alone", "just me", "я переезжаю один", "я переезжаю одна", "переезжаю один", "переезжаю одна"),
    ):
        housing_data["family_size"] = 1

    if housing_data.get("bedrooms") is None and _has_phrase(message, ("studio", "студия")):
        housing_data["bedrooms"] = 0

    # Employment: job-seeker wording safely indicates no offer has been received yet.
    if employment_data.get("has_job_offer") is None and _has_phrase(
        message,
        ("job seeker", "looking for a job", "looking for work", "seeking employment", "ищу работу", "ищет работу", "в поиске работы"),
    ):
        employment_data["has_job_offer"] = False

    if (
        applicant_data.get("has_uae_job_offer") is None
        and employment_data.get("has_job_offer") is not None
    ):
        applicant_data["has_uae_job_offer"] = employment_data["has_job_offer"]

    # A direct statement that the user is outside the UAE does not determine
    # visa eligibility or employer status, so no residency flags are inferred.

    return (
        ApplicantContext.model_validate(applicant_data),
        DocumentContext.model_validate(document_data),
        HousingContext.model_validate(housing_data),
        EmploymentContext.model_validate(employment_data),
    )
