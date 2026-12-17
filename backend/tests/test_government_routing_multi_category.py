from app.agents.government_routing.service import (
    analyze_government_routing_request,
)
from app.schemas.government_routing.request import GovernmentRoutingRequest


def test_government_routing_returns_multiple_categories_and_authorities():
    request = GovernmentRoutingRequest(
        message=(
            "I need visa, employment, document attestation and "
            "housing tenancy services in Dubai."
        ),
        language="en",
        target_emirate="Dubai",
    )

    result = analyze_government_routing_request(request)

    assert result.status == "preliminary_guidance"
    assert set(result.detected_categories) == {
        "residency_visa",
        "work_employment",
        "document_attestation",
        "housing_tenancy",
    }
    authority_ids = {item["id"] for item in result.recommended_authorities}
    assert {"icp", "gdrfa", "mohre", "mofa", "dubai_land"}.issubset(authority_ids)
