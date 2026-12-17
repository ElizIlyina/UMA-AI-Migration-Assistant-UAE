from app.agents.employment.service import analyze_employment_request
from app.schemas.employment.request import EmploymentContext, EmploymentRequest


def test_overseas_job_seeker_gets_actionable_guidance_and_questions():
    request = EmploymentRequest(
        message="I am looking for a job and currently outside the UAE.",
        language="en",
        target_emirate="Dubai",
        employment_context=EmploymentContext(has_job_offer=False),
    )
    result = analyze_employment_request(request)
    assert result.scenario == "job_search"
    assert result.status == "needs_clarification"
    assert {"profession", "experience_years"}.issubset(result.missing_fields)
    assert any("outside the UAE" in fact for fact in result.detected_facts)
    assert "Overseas job-search plan" in result.guidance[0]
