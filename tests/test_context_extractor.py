from app.orchestrator.context_extractor import enrich_contexts
from app.schemas.documents.request import DocumentContext
from app.schemas.employment.request import EmploymentContext
from app.schemas.housing.request import HousingContext
from app.schemas.residency_visa.request import ApplicantContext


def test_extracts_explicit_housing_facts_and_job_seeker_status():
    message = (
        "I am moving to Dubai in 3 months, currently outside the UAE, "
        "looking for a job, housing budget AED 5,000–7,000/month, "
        "and I do not have an Emirates ID."
    )

    applicant, documents, housing, employment = enrich_contexts(
        message=message,
        target_emirate="Dubai",
        applicant=ApplicantContext(),
        documents=DocumentContext(),
        housing=HousingContext(),
        employment=EmploymentContext(),
    )

    assert housing.target_area == "Dubai"
    assert housing.monthly_budget_aed == 6000
    assert housing.move_in_date == "in 3 months"
    assert housing.has_emirates_id is False
    assert employment.has_job_offer is False
    assert applicant.has_uae_job_offer is False


def test_explicit_context_is_not_overwritten():
    _, _, housing, employment = enrich_contexts(
        message="My budget is AED 5,000/month and I am looking for a job.",
        target_emirate="Dubai",
        applicant=ApplicantContext(),
        documents=DocumentContext(),
        housing=HousingContext(monthly_budget_aed=9000),
        employment=EmploymentContext(has_job_offer=True),
    )

    assert housing.monthly_budget_aed == 9000
    assert employment.has_job_offer is True


def test_extracts_explicit_document_type_country_and_procedures():
    message = (
        "I have a diploma issued in Canada. I need attestation and "
        "translation for employment in Dubai."
    )
    _, documents, _, _ = enrich_contexts(
        message=message,
        target_emirate="Dubai",
        applicant=ApplicantContext(),
        documents=DocumentContext(),
        housing=HousingContext(),
        employment=EmploymentContext(),
    )
    assert documents.document_type == "education certificate"
    assert documents.issuing_country == "Canada"
    assert documents.needs_attestation is True
