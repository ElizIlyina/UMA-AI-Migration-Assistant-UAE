# UMA API Specification (MVP)

The live FastAPI OpenAPI schema at `/openapi.json` and Swagger UI at `/docs` are authoritative for exact field definitions. This document summarizes the implemented routes.

Base URL (local): `http://127.0.0.1:8000`

## Endpoints

### `GET /health`
Process-level health check. Does not verify PostgreSQL.

Example:
```json
{"status":"ok","service":"ai-migration-assistant"}
```

### `GET /api/v1/health`
Checks API/database connectivity by executing a simple database query.

Typical response:
```json
{"status":"ok","database":"connected"}
```

### `POST /api/v1/intake`
Creates a migration session and linked intake profile.

The schema supports:
- `preferred_language`: `en`, `ar`, `ru`
- `target_emirate`, `target_city`
- `origin_country`
- `migration_goal`: `work`, `study`, `family`, `business`, `freelance`, `general`
- `arrival_status`: `planning`, `in_process`, `already_in_uae`
- household and employment descriptors
- budget range, planned move date, urgency
- housing type and document status
- notes and additional preferences

Returns a session ID, status, and message. Do not include passport or Emirates ID numbers in free-text fields.

### `GET /api/v1/intake/sessions/{session_id}`
Retrieves a session and its linked intake profile. Returns 404 if the session does not exist.

### `POST /api/v1/orchestrator/process`
Routes the user's message to relevant specialist workflows and returns their structured outputs.

Example request:
```json
{
  "message": "I am planning to move to Dubai in three months. I am looking for a job and need help with my documents and rental housing.",
  "language": "en",
  "target_emirate": "Dubai"
}
```

The current request schema additionally supports optional structured contexts:
- `applicant_context`
- `document_context`
- `housing_context`
- `employment_context`
- optional `session_id`

The response includes:
- `request_id`
- overall status and message
- detected specialist domains and task statuses
- agent summary and next steps
- language and target emirate
- `requires_human_approval`
- optional result objects for residency/visa, documents, housing, government routing, and employment
- generation timestamp
- roadmap field if present in the current response schema

The endpoint currently declares HTTP 202. It returns the orchestrator result in the same request; it is not a queued asynchronous job API.

## Error and status interpretation

- HTTP validation errors are returned by FastAPI/Pydantic for malformed requests.
- A session lookup for an unknown UUID returns 404.
- Specialist task statuses distinguish completion, clarification, planned work, and failures.
- A successful HTTP response does not imply that every specialist task completed.

## Operational notes

- No API authentication is currently implemented.
- Keep the API behind a trusted local/demo environment.
- Do not expose database credentials or private configuration in examples.
- Check `/docs` after each schema change and regenerate this document when routes or contracts change.
