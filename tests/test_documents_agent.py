
import pytest

from app.agents.documents.service import (
    analyze_documents_request,
    detect_document_scenario,
)
from app.agents.documents.sources import get_sources_for_scenario
from app.schemas.documents.request import (
    DocumentContext,
    DocumentsRequest,
)


@pytest.mark.parametrize(
    ("message", "language", "expected"),
    [
        # English
        ("I need a passport", "en", "passport_identity"),
        ("I need an Emirates ID", "en", "emirates_id"),
        ("I need a residence permit", "en", "visa_residency"),
        ("I need an employment contract", "en", "employment"),
        ("I need a tenancy contract", "en", "housing_tenancy"),
        ("I need a birth certificate", "en", "family_civil"),
        ("I need a university diploma", "en", "education_qualification"),

        # Russian
        ("Мне нужен паспорт", "ru", "passport_identity"),
        ("Мне нужна карта Emirates ID", "ru", "emirates_id"),
        ("Мне нужен вид на жительство", "ru", "visa_residency"),
        ("Мне нужен трудовой договор", "ru", "employment"),
        ("Мне нужен договор аренды", "ru", "housing_tenancy"),
        ("Мне нужно свидетельство о браке", "ru", "family_civil"),
        ("Мне нужен диплом", "ru", "education_qualification"),

        # Arabic
        ("أحتاج إلى جواز سفر", "ar", "passport_identity"),
        ("أحتاج إلى الهوية الإماراتية", "ar", "emirates_id"),
        ("أحتاج إلى تأشيرة", "ar", "visa_residency"),
        ("أحتاج إلى عقد عمل", "ar", "employment"),
        ("أحتاج إلى عقد إيجار", "ar", "housing_tenancy"),
        ("أحتاج إلى شهادة ميلاد", "ar", "family_civil"),
        ("أحتاج إلى شهادة جامعية", "ar", "education_qualification"),
    ],
)
def test_document_scenario_detection(
    message: str,
    language: str,
    expected: str,
):
    scenario, score = detect_document_scenario(message, language)

    assert scenario == expected
    assert score > 0


@pytest.mark.parametrize(
    ("message", "language"),
    [
        ("I need to attest my university diploma", "en"),
        ("I need to translate my birth certificate", "en"),
        ("Мне нужно легализовать диплом", "ru"),
        ("Мне нужен апостиль на свидетельство о браке", "ru"),
        ("أحتاج إلى تصديق شهادة جامعية", "ar"),
    ],
)
def test_attestation_action_has_priority(
    message: str,
    language: str,
):
    scenario, score = detect_document_scenario(message, language)

    assert scenario == "attestation_legalization"
    assert score > 0


@pytest.mark.parametrize(
    ("message", "language"),
    [
        ("Hello, how are you?", "en"),
        ("Привет, как дела?", "ru"),
        ("مرحبا، كيف حالك؟", "ar"),
    ],
)
def test_unknown_request_is_undetermined(
    message: str,
    language: str,
):
    request = DocumentsRequest(
        message=message,
        language=language,
    )

    result = analyze_documents_request(request)

    assert result.status == "undetermined"
    assert result.scenario == "undetermined"
    assert result.classification_confidence == "low"
    assert result.questions


@pytest.mark.parametrize(
    ("language", "expected_question"),
    [
        ("en", "What exact document do you need help with?"),
        ("ru", "С каким именно документом вам нужна помощь?"),
        ("ar", "ما نوع الوثيقة التي تحتاج إلى مساعدة بشأنها؟"),
    ],
)
def test_questions_are_localized(
    language: str,
    expected_question: str,
):
    request = DocumentsRequest(
        message="I need help with a document",
        language=language,
    )

    result = analyze_documents_request(request)

    assert result.status == "undetermined"
    assert any(
        question.question == expected_question
        for question in result.questions
    )


def test_attestation_request_returns_clarification_and_sources():
    request = DocumentsRequest(
        message="I need to attest my university diploma",
        language="en",
    )

    result = analyze_documents_request(request)

    assert result.scenario == "attestation_legalization"
    assert result.status == "needs_clarification"
    assert "Suggested preparation" in result.guidance

    assert "document_type" in result.missing_fields
    assert "issuing_country" in result.missing_fields
    assert "target_authority" in result.missing_fields
    assert "purpose" in result.missing_fields

    source_ids = {
        source.source_id for source in result.matched_sources
    }

    assert "mofa_attestation" in source_ids
    assert "mohesr_education" in source_ids


def test_complete_context_returns_preliminary_guidance():
    request = DocumentsRequest(
        message="I need to attest my university diploma",
        language="en",
        document_context=DocumentContext(
            document_type="University diploma",
            issuing_country="Germany",
            target_authority="UAE employer",
            purpose="Employment",
        ),
    )

    result = analyze_documents_request(request)

    assert result.scenario == "attestation_legalization"
    assert result.status == "preliminary_guidance"
    assert result.missing_fields == []
    assert result.questions == []
    assert result.matched_sources


def test_document_sources_are_not_marked_as_live_verified():
    sources = get_sources_for_scenario("attestation_legalization")

    assert sources

    request = DocumentsRequest(
        message="I need an apostille for my diploma",
        language="en",
    )

    result = analyze_documents_request(request)

    assert all(
        source.verification_status == "official_source_not_live_verified"
        for source in result.matched_sources
    )


def test_orchestrator_runs_documents_agent():
    from app.orchestrator.service import process_request
    from app.schemas.orchestrator.request import OrchestratorRequest

    request = OrchestratorRequest(
        message="I need to attest my university diploma",
        language="en",
    )

    result = process_request(request)

    assert "documents" in result.detected_domains
    assert result.documents_result is not None
    assert result.documents_result.scenario == "attestation_legalization"
    assert result.documents_result.status == "needs_clarification"


def test_orchestrator_runs_residency_agent():
    from app.orchestrator.service import process_request
    from app.schemas.orchestrator.request import OrchestratorRequest

    request = OrchestratorRequest(
        message="I need a UAE residence visa",
        language="en",
    )

    result = process_request(request)

    assert "residency_visa" in result.detected_domains
    assert result.residency_visa_result is not None
    assert result.documents_result is None
