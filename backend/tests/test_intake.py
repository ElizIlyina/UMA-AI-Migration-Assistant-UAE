
from uuid import uuid4

import pytest


VALID_INTAKE = {
    "preferred_language": "en",
    "target_emirate": "Dubai",
    "target_city": "Dubai",
    "origin_country": "Germany",
    "migration_goal": "work",
    "arrival_status": "planning",
    "household_type": "individual",
    "employment_status": "looking_for_work",
    "budget_range": "2000-4000 AED",
    "planned_move_date": "2027-02-01",
    "timeline_urgency": "within_3_months",
    "housing_type": "rent_apartment",
    "documents_status": "in_progress",
    "notes": "Planning relocation to the UAE",
    "additional_preferences": "Prefer English-speaking environment",
}


@pytest.mark.asyncio
async def test_create_intake(test_client):
    response = await test_client.post(
        "/api/v1/intake",
        json=VALID_INTAKE,
    )

    assert response.status_code == 201

    data = response.json()
    assert data["session_id"]
    assert data["status"] == "intake_completed"


@pytest.mark.asyncio
async def test_get_intake_session(test_client):
    create_response = await test_client.post(
        "/api/v1/intake",
        json=VALID_INTAKE,
    )

    assert create_response.status_code == 201

    session_id = create_response.json()["session_id"]

    response = await test_client.get(
        f"/api/v1/intake/sessions/{session_id}"
    )

    assert response.status_code == 200

    data = response.json()
    profile = data["intake_profile"]

    assert data["id"] == session_id
    assert profile["migration_goal"] == "work"
    assert profile["target_city"] == "Dubai"
    assert profile["planned_move_date"] == "2027-02-01"
    assert profile["timeline_urgency"] == "within_3_months"
    assert profile["housing_type"] == "rent_apartment"
    assert profile["documents_status"] == "in_progress"
    assert profile["additional_preferences"] == (
        "Prefer English-speaking environment"
    )


@pytest.mark.asyncio
async def test_get_missing_session_returns_404(test_client):
    response = await test_client.get(
        f"/api/v1/intake/sessions/{uuid4()}"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Migration session not found"


@pytest.mark.asyncio
async def test_invalid_intake_returns_422(test_client):
    invalid_payload = {
        **VALID_INTAKE,
        "migration_goal": "invalid_goal",
    }

    response = await test_client.post(
        "/api/v1/intake",
        json=invalid_payload,
    )

    assert response.status_code == 422
