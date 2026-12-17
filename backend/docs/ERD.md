# Initial ERD

```mermaid
erDiagram
    MIGRATION_SESSIONS ||--o| INTAKE_PROFILES : has
    MIGRATION_SESSIONS {
        uuid id PK
        string status
        string preferred_language
        string target_emirate
        datetime created_at
        datetime updated_at
    }
    INTAKE_PROFILES {
        uuid id PK
        uuid session_id FK
        string origin_country
        string migration_goal
        string arrival_status
        string household_type
        string employment_status
        string budget_range
        text notes
        datetime created_at
    }
```

Planned next entities: migration_plans, plan_tasks, agent_runs, source_records, source_citations. Authentication is deferred. No passport/Emirates ID data is stored in this MVP.
