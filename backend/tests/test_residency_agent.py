
import pytest

from app.agents.residency_visa.service import (
    analyze_residency_request,
    detect_scenario,
)
from app.schemas.residency_visa.request import (
    ApplicantContext,
    ResidencyVisaRequest,
)


# ---------------------------------------------------------
# English scenario classification
# ---------------------------------------------------------

@pytest.mark.parametrize(
    ("message", "expected_scenario"),
    [
        ("I need an employment visa in the UAE.", "employment"),
        ("I need a family visa for my spouse.", "family"),
        ("I want a student visa to study in Dubai.", "student"),
        ("I am looking for an investor visa in the UAE.", "investor"),
        ("I want to work as a freelancer in Dubai.", "freelancer"),
        ("I need a remote work visa as a digital nomad.", "remote_work"),
        ("I am retired and need a retirement visa.", "retirement"),
        ("I want to apply for a Golden Visa.", "golden_visa"),
    ],
)
def test_detect_all_english_scenarios(message, expected_scenario):
    scenario, score = detect_scenario(message)

    assert scenario == expected_scenario
    assert score >= 1


# ---------------------------------------------------------
# Russian scenario classification
# ---------------------------------------------------------

@pytest.mark.parametrize(
    ("message", "expected_scenario"),
    [
        ("Мне нужна рабочая виза в ОАЭ.", "employment"),
        ("Мне нужна семейная виза для семьи в Дубае.", "family"),
        ("Я хочу учиться в университете в ОАЭ.", "student"),
        ("Я хочу получить визу инвестора в ОАЭ.", "investor"),
        ("Я хочу работать как фрилансер в Дубае.", "freelancer"),
        ("Я работаю удалённо на иностранную компанию.", "remote_work"),
        ("Я пенсионер и хочу переехать в ОАЭ.", "retirement"),
        ("Я хочу получить золотую визу.", "golden_visa"),
    ],
)
def test_detect_all_russian_scenarios(message, expected_scenario):
    scenario, score = detect_scenario(message)

    assert scenario == expected_scenario
    assert score >= 1


# ---------------------------------------------------------
# Arabic scenario classification
# ---------------------------------------------------------

@pytest.mark.parametrize(
    ("message", "expected_scenario"),
    [
        ("أريد تأشيرة عمل في الإمارات.", "employment"),
        ("أريد تأشيرة عائلية في الإمارات.", "family"),
        ("أريد تأشيرة طالب للدراسة في الإمارات.", "student"),
        ("أريد تأشيرة مستثمر في الإمارات.", "investor"),
        ("أريد العمل الحر في الإمارات.", "freelancer"),
        ("أريد العمل عن بُعد لصالح شركة خارج الإمارات.", "remote_work"),
        ("أنا متقاعد وأبحث عن إقامة تقاعدية في الإمارات.", "retirement"),
        ("أريد التقدم للحصول على التأشيرة الذهبية.", "golden_visa"),
    ],
)
def test_detect_all_arabic_scenarios(message, expected_scenario):
    scenario, score = detect_scenario(message)

    assert scenario == expected_scenario
    assert score >= 1


# ---------------------------------------------------------
# Existing classification behavior
# ---------------------------------------------------------

def test_detect_employment_scenario():
    scenario, score = detect_scenario(
        "I have a job offer from a UAE employer and need a work visa."
    )

    assert scenario == "employment"
    assert score >= 2


def test_detect_remote_work_before_employment():
    scenario, _ = detect_scenario(
        "I want to work remotely for a foreign company in Dubai."
    )

    assert scenario == "remote_work"


def test_detect_golden_visa():
    scenario, _ = detect_scenario(
        "I want to apply for a Golden Visa in the UAE."
    )

    assert scenario == "golden_visa"


def test_detect_russian_family_scenario():
    scenario, _ = detect_scenario(
        "Мне нужна семейная виза для семьи в Дубае."
    )

    assert scenario == "family"


# ---------------------------------------------------------
# Ambiguous and unknown requests
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "message",
    [
        "I need a visa.",
        "I want to move to the UAE.",
        "Please help me with UAE residency.",
    ],
)
def test_unknown_scenario_requires_clarification(message):
    request = ResidencyVisaRequest(
        message=message,
        language="en",
    )

    result = analyze_residency_request(request)

    assert result.status == "undetermined"
    assert result.scenario == "undetermined"
    assert result.questions
    assert "migration_goal" in result.missing_fields


def test_equal_employment_and_family_matches_are_ambiguous():
    scenario, score = detect_scenario(
        "I need a work visa and a family visa."
    )

    assert scenario == "undetermined"
    assert score == 1


def test_ambiguous_request_requires_clarification():
    request = ResidencyVisaRequest(
        message="I need a work visa and a family visa.",
        language="en",
    )

    result = analyze_residency_request(request)

    assert result.status == "undetermined"
    assert result.scenario == "undetermined"
    assert result.questions


# ---------------------------------------------------------
# Employment assessment
# ---------------------------------------------------------

def test_employment_requires_missing_information():
    request = ResidencyVisaRequest(
        message="I need an employment visa in Dubai.",
        language="en",
    )

    result = analyze_residency_request(request)

    assert result.status == "needs_clarification"
    assert result.scenario == "employment"
    assert "has_uae_job_offer" in result.missing_fields
    assert len(result.questions) == 2


def test_employment_preliminary_review_when_context_is_complete():
    request = ResidencyVisaRequest(
        message="I need an employment visa in Dubai.",
        language="en",
        applicant_context=ApplicantContext(
            has_uae_job_offer=True,
            employer_in_uae=True,
        ),
    )

    result = analyze_residency_request(request)

    assert result.status == "preliminary_assessment"
    assert result.assessment_confidence == "preliminary"
    assert result.missing_fields == []
    assert result.matched_sources


# ---------------------------------------------------------
# Localization of clarification questions
# ---------------------------------------------------------

def test_family_questions_are_in_russian():
    request = ResidencyVisaRequest(
        message="Мне нужна семейная виза для семьи в Дубае.",
        language="ru",
    )

    result = analyze_residency_request(request)

    assert result.scenario == "family"
    assert result.questions
    assert "спонсор" in result.questions[0].question.lower()


def test_family_questions_are_in_arabic():
    request = ResidencyVisaRequest(
        message="أريد تأشيرة عائلية في الإمارات.",
        language="ar",
    )

    result = analyze_residency_request(request)

    assert result.scenario == "family"
    assert result.questions
    assert "الكفيل" in result.questions[0].question


def test_undetermined_question_is_in_arabic():
    request = ResidencyVisaRequest(
        message="أريد الانتقال إلى الإمارات.",
        language="ar",
    )

    result = analyze_residency_request(request)

    assert result.status == "undetermined"
    assert result.questions
    assert result.questions[0].question == (
        "ما السبب الرئيسي لانتقالك إلى الإمارات؟"
    )


def test_undetermined_question_is_in_russian():
    request = ResidencyVisaRequest(
        message="Я хочу переехать в ОАЭ.",
        language="ru",
    )

    result = analyze_residency_request(request)

    assert result.status == "undetermined"
    assert result.questions
    assert result.questions[0].question == (
        "Какова ваша основная причина переезда в ОАЭ?"
    )


# ---------------------------------------------------------
# Official sources
# ---------------------------------------------------------

def test_remote_work_sources_are_matched():
    request = ResidencyVisaRequest(
        message="I work remotely for a company outside the UAE.",
        language="en",
    )

    result = analyze_residency_request(request)

    source_ids = {
        source.source_id for source in result.matched_sources
    }

    assert "uae_residence_general_rules" in source_ids


def test_sources_are_not_claimed_as_live_verified():
    request = ResidencyVisaRequest(
        message="I need a work visa in Dubai.",
        language="en",
    )

    result = analyze_residency_request(request)

    assert result.matched_sources
    assert all(
        source.verification_status
        == "official_source_not_live_verified"
        for source in result.matched_sources
    )
