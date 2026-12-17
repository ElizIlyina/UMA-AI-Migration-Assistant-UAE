# UMA — Architecture and Design

**Document status:** As-built MVP architecture with explicit prototype limitations  
**Product:** UMA / AI Migration Assistant UAE

## 1. System purpose

UMA helps a prospective UAE resident structure a relocation journey across five connected topics: residency/visa, documents, housing, employment, and government-service routing. Dubai is the initial practical focus. The system is designed to avoid assuming missing personal facts and to request clarification when needed.

## 2. As-built architecture

```mermaid
flowchart TB
    U[User] --> FE[React + TypeScript Dashboard]
    FE -->|JSON over HTTP| API[FastAPI]
    API --> ORCH[Orchestrator]
    ORCH --> CTX[Context extraction and enrichment]
    CTX --> ROUTE[Keyword / intent routing]
    ROUTE --> VISA[Residency & Visa workflow]
    ROUTE --> DOC[Documents workflow]
    ROUTE --> HOUSE[Housing workflow]
    ROUTE --> GOV[Government Routing workflow]
    ROUTE --> EMP[Employment workflow]
    VISA --> AGG[Structured result aggregation]
    DOC --> AGG
    HOUSE --> AGG
    GOV --> AGG
    EMP --> AGG
    AGG --> ROADMAP[Suggested 12-week roadmap]
    ROADMAP --> API
    API --> FE
    API --> DB[(PostgreSQL)]
    FE --> LS[(Browser localStorage)]
```

## 3. Main layers

### 3.1 Dashboard
React/TypeScript/Vite application. It provides the overview, AI Assistant, document workspace, housing workspace, employment workspace, government services, progress, settings, and help sections. The chat submits JSON to the orchestrator endpoint. The browser stores chat history locally; it is not a server-side conversation store.

### 3.2 API layer
FastAPI exposes versioned endpoints and generated OpenAPI documentation. Pydantic models validate request/response shapes. CORS is configured from application settings.

### 3.3 Orchestrator
The orchestrator:
1. Receives the user message, language, target emirate, and optional structured contexts.
2. Extracts explicit facts and enriches empty context fields without overwriting explicit structured context.
3. Routes the request to relevant specialist modules using the agent registry.
4. Executes selected workflows concurrently using a thread pool.
5. Collects structured specialist results and task statuses.
6. Returns a consolidated response, summary, next steps, and a suggested 12-week relocation roadmap.

The endpoint currently responds with HTTP 202 while processing and returning the response in the same request cycle. This is not a background-job queue.

### 3.4 Specialist workflows
| Module | Responsibility | Typical output |
|---|---|---|
| `residency_visa` | Identify visa/residency topic, missing applicant facts, preliminary route information | Scenario, facts, questions, sources, limitations |
| `documents` | Identify document process and missing document facts | Checklist/guidance, questions, source metadata |
| `housing` | Structure rental or housing planning | Area/budget/timing facts, preliminary guidance, questions |
| `government_routing` | Detect multiple service categories and map to authorities | Categories, authority references, next steps |
| `employment` | Job-search preparation and employment-process guidance | Initial recommendations, missing profession/experience details |

These are specialist workflow modules implemented in application code. The current MVP should not be described as five independently running LLMs. No configured LLM provider or autonomous agent runtime is assumed by this architecture.

## 4. Request lifecycle

1. User enters a relocation request in the assistant.
2. Frontend sends `message`, `language`, and `target_emirate` to `/api/v1/orchestrator/process`.
3. FastAPI validates the request against the Pydantic schema.
4. Context extraction recognizes only explicit facts (for example, target emirate, stated budget, planned move timing, or an explicit absence of Emirates ID/job offer).
5. Registry keyword matching selects one or more specialist modules.
6. The orchestrator dispatches selected modules concurrently.
7. Each module returns structured fields such as status, scenario, detected facts, missing fields, questions, guidance, sources, and limitations (the exact shape differs by module).
8. The orchestrator aggregates results and returns the response.
9. Frontend renders each specialist result and the roadmap.

## 5. Data persistence

Current database-backed entities include migration sessions and intake profiles. Intake fields cover preferred language, target emirate/city, origin country, migration goal, arrival status, household/employment context, budget range, planned move date, urgency, housing type, document status, notes, and preferences.

The MVP does not provide complete persistence for assistant messages, task progress, uploaded documents, or multi-device sessions. Browser chat history uses localStorage.

## 6. API surface

| Method | Route | Description |
|---|---|---|
| GET | `/health` | Process-level health |
| GET | `/api/v1/health` | API + DB health check (`SELECT 1`) |
| POST | `/api/v1/intake` | Create session and intake profile |
| GET | `/api/v1/intake/sessions/{session_id}` | Read session and linked profile |
| POST | `/api/v1/orchestrator/process` | Run specialist routing/workflows |

FastAPI schema is available at `/docs` and `/openapi.json` when the service is running. The OpenAPI schema is the source of truth for field-level contracts.

## 7. Technology decisions

| Layer | Technology |
|---|---|
| Frontend | React, TypeScript, Vite, CSS, lucide-react |
| API | Python, FastAPI, Pydantic v2 |
| Persistence | PostgreSQL, SQLAlchemy async |
| Migrations | Alembic |
| Testing | Pytest; frontend TypeScript/Vite build |
| Parallel dispatch | `concurrent.futures.ThreadPoolExecutor` |

## 8. Reliability and failure behavior

- Each specialist task has an explicit status such as planned, completed, failed, or requires clarification.
- Missing facts should trigger focused clarification, not fabricated values.
- An exception in one specialist should be represented as a failed task rather than silently presented as a completed result.
- The response requires human approval for consequential next actions.
- Source records should retain authority, URL, scope, and verification state where available.

## 9. Security boundaries

The MVP is a local/demo prototype:
- No authentication or authorization.
- No production-grade user isolation.
- No secure document vault or backend document ingestion.
- No payment, government submission, booking, or third-party messaging actions.
- No passport/Emirates ID numbers or identity-document scans should be collected.
- Environment secrets must remain outside source control.
- CORS should be restricted to the known dashboard origins.

## 10. Current limitations and design risks

- Keyword-based routing can miss paraphrases or over-trigger on ambiguous terms.
- Context extraction is conservative and language coverage is not necessarily equal across English, Russian, and Arabic.
- Source URLs may be registered but not live-verified during each request.
- The 12-week roadmap is a planning template, not an official legal sequence.
- Sample housing/job data are not live listings.
- The current request processing is synchronous from the client perspective despite the 202 response code.
- No configured LLM provider is assumed; do not claim model-powered generation unless the deployed code is changed and verified.

## 11. Next architecture increments

1. Add authentication, authorization, consent, and user-scoped data access.
2. Persist chat sessions, plans, tasks, and task status.
3. Add source freshness checks and evidence provenance.
4. Evaluate LLM integration with structured output, prompt-injection defenses, citations, and human review.
5. Expand verified coverage across emirates.
6. Add monitoring, redacted audit events, backup/restore, and incident response.
7. Only then consider secure document uploads and approved external integrations.
