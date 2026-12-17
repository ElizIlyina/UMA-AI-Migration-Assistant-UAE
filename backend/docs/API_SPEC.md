# API Specification — v0.1

Base path: `/api/v1`

| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | API and database readiness |
| POST | `/intake` | Create a session and intake profile |
| GET | `/intake/sessions/{session_id}` | Retrieve saved intake session |

### POST /intake
Example request:
```json
{
  "preferred_language": "en",
  "target_emirate": "Dubai",
  "origin_country": "Germany",
  "migration_goal": "work",
  "arrival_status": "planning",
  "household_type": "individual",
  "employment_status": "seeking_employment",
  "budget_range": "2000-4000",
  "notes": "Planning a move in the next six months."
}
```
Response: `201 Created` with `session_id`, `status`, and `message`.

Language values: `en`, `ar`, `ru`. Migration goals: `work`, `study`, `family`, `business`, `freelance`, `general`. Arrival status: `planning`, `in_process`, `already_in_uae`.
