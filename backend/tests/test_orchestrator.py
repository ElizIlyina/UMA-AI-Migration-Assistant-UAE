
import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app
from app.orchestrator.router import route_request


def test_orchestrator_detects_multiple_domains():
    result = route_request(
        "I need a visa, an apartment and help with documents in Dubai."
    )

    detected = {item["agent"] for item in result}

    assert detected == {
        "residency_visa",
        "documents",
        "housing",
    }


def test_orchestrator_detects_russian_request():
    result = route_request(
        "Мне нужна виза и помощь с арендой квартиры в Дубае."
    )

    detected = {item["agent"] for item in result}

    assert "residency_visa" in detected
    assert "housing" in detected


def test_orchestrator_detects_employment():
    result = route_request(
        "I need help finding a job in Dubai."
    )

    detected = {item["agent"] for item in result}

    assert "employment" in detected


def test_orchestrator_detects_government_routing():
    result = route_request(
        "I need help with MOHRE government services."
    )

    detected = {item["agent"] for item in result}

    assert "government_routing" in detected


def test_orchestrator_detects_all_five_agents():
    result = route_request(
        "I need a visa, an apartment, help with documents, "
        "a job and assistance with MOHRE government services."
    )

    detected = {item["agent"] for item in result}

    assert detected == {
        "residency_visa",
        "documents",
        "housing",
        "employment",
        "government_routing",
    }


def test_orchestrator_handles_unknown_request():
    result = route_request("Hello, how are you today?")

    assert result == []


@pytest.mark.asyncio
async def test_orchestrator_api():
    transport = ASGITransport(app=app)

    async with AsyncClient(
        transport=transport,
        base_url="http://test",
    ) as client:
        response = await client.post(
            "/api/v1/orchestrator/process",
            json={
                "message": (
                    "I need a visa, an apartment "
                    "and help with documents in Dubai."
                ),
                "language": "en",
                "target_emirate": "Dubai",
            },
        )

    assert response.status_code == 202

    data = response.json()

    assert data["status"] == "accepted"

    assert set(data["detected_domains"]) == {
        "residency_visa",
        "documents",
        "housing",
    }

    assert len(data["tasks"]) == 3

    task_statuses = {
        task["agent"]: task["status"]
        for task in data["tasks"]
    }

    assert task_statuses == {
        "residency_visa": "requires_clarification",
        "documents": "requires_clarification",
        "housing": "requires_clarification",
    }

    visa_result = data["residency_visa_result"]

    assert visa_result is not None
    assert visa_result["status"] == "undetermined"
    assert visa_result["scenario"] == "undetermined"
    assert len(visa_result["questions"]) > 0


@pytest.mark.asyncio
async def test_orchestrator_api_runs_all_five_agents():
    transport = ASGITransport(app=app)

    async with AsyncClient(
        transport=transport,
        base_url="http://test",
    ) as client:
        response = await client.post(
            "/api/v1/orchestrator/process",
            json={
                "message": (
                    "I need a visa, an apartment, help with documents, "
                    "a job and assistance with MOHRE government services."
                ),
                "language": "en",
                "target_emirate": "Dubai",
            },
        )

    assert response.status_code == 202

    data = response.json()

    expected_agents = {
        "residency_visa",
        "documents",
        "housing",
        "employment",
        "government_routing",
    }

    assert set(data["detected_domains"]) == expected_agents
    assert len(data["tasks"]) == 5

    assert data["residency_visa_result"] is not None
    assert data["documents_result"] is not None
    assert data["housing_result"] is not None
    assert data["employment_result"] is not None
    assert data["government_routing_result"] is not None

    task_agents = {task["agent"] for task in data["tasks"]}
    assert task_agents == expected_agents
