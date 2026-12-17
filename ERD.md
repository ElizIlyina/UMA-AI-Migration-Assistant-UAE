# AI Migration Assistant — UAE
## Entity Relationship Design (ERD)

**Status:** Proposed implementation specification | **Version:** 0.1 | **Date:** 26 November 2026  
**Decisions:** Hybrid dashboard; MVP authentication deferred; isolated demo workspace; no passport/Emirates ID image storage.

## 1. Design principles
- PostgreSQL is the proposed system of record.
- Every user-owned record is scoped by `workspace_id`; MVP creates one isolated demo workspace per browser/demo identity. This is not production authentication.
- Use UUID primary keys, UTC timestamps (`timestamptz`), soft deletion only where auditability requires it.
- Store document checklist metadata, not identity-document files.
- Store source evidence separately from generated assistant text.
- Do not persist secrets, full payment data, passport numbers or Emirates ID numbers in MVP.

## 2. ER diagram

```mermaid
erDiagram
  WORKSPACE ||--o{ PROFILE : owns
  WORKSPACE ||--o{ ASSESSMENT : owns
  WORKSPACE ||--o{ ASSISTANT_SESSION : owns
  WORKSPACE ||--o{ MIGRATION_PLAN : owns
  PROFILE ||--o{ ASSESSMENT : informs
  ASSESSMENT ||--o{ MIGRATION_PLAN : produces
  ASSISTANT_SESSION ||--o{ CHAT_MESSAGE : contains
  MIGRATION_PLAN ||--o{ PLAN_TASK : contains
  PLAN_TASK ||--o{ TASK_DEPENDENCY : predecessor
  PLAN_TASK ||--o{ TASK_SOURCE : cites
  SOURCE ||--o{ SOURCE_VERSION : versions
  SOURCE_VERSION ||--o{ TASK_SOURCE : supports
  CHAT_MESSAGE ||--o{ MESSAGE_SOURCE : cites
  SOURCE_VERSION ||--o{ MESSAGE_SOURCE : supports
  MIGRATION_PLAN ||--o{ DOCUMENT_CHECKLIST_ITEM : tracks
  WORKSPACE ||--o{ AUDIT_EVENT : records
```

## 3. Tables

### `workspaces`
| Column | Type | Rules |
|---|---|---|
| id | uuid | PK |
| mode | text | `demo` for MVP |
| display_name | text | nullable |
| created_at, updated_at | timestamptz | required |

### `profiles`
| Column | Type | Rules |
|---|---|---|
| id | uuid | PK |
| workspace_id | uuid | FK → workspaces, indexed |
| preferred_language | text | default `en`; MVP UI English |
| current_emirate | text | nullable; controlled enum/check |
| intended_emirate | text | nullable |
| arrival_stage | text | nullable |
| situation_summary | text | nullable, length-limited |
| consent_version | text | nullable |
| created_at, updated_at | timestamptz | required |

### `assessments`
`id uuid PK`; `workspace_id uuid FK`; `profile_id uuid FK nullable`; `goal text`; `status text` (`draft`, `in_progress`, `completed`, `archived`); `known_facts jsonb`; `unknowns jsonb`; `answers jsonb`; `created_at`, `updated_at`. Index `(workspace_id, created_at desc)`.

### `assistant_sessions`
`id uuid PK`; `workspace_id uuid FK`; `assessment_id uuid FK nullable`; `status text`; `title text nullable`; `created_at`, `updated_at`. Index `(workspace_id, updated_at desc)`.

### `chat_messages`
`id uuid PK`; `session_id uuid FK`; `role text` (`user`, `assistant`, `system`); `content text`; `structured_payload jsonb nullable`; `created_at`. Index `(session_id, created_at)`. Do not store hidden chain-of-thought; store user-visible answer, tool events and concise rationale only.

### `migration_plans`
`id uuid PK`; `workspace_id uuid FK`; `assessment_id uuid FK nullable`; `version integer`; `title text`; `summary text`; `emirate text`; `status text` (`draft`, `active`, `completed`, `archived`); `generated_at timestamptz`; `created_at`, `updated_at`. Unique `(workspace_id, version, assessment_id)` where applicable.

### `plan_tasks`
`id uuid PK`; `plan_id uuid FK`; `code text`; `title text`; `description text`; `status text` (`not_started`, `in_progress`, `blocked`, `completed`, `not_applicable`); `priority text` (`low`, `medium`, `high`); `sequence_no integer`; `due_date date nullable`; `due_date_basis text nullable`; `confidence text` (`verified`, `suggested`, `user_entered`, `unknown`); `emirate text nullable`; `created_at`, `updated_at`. Unique `(plan_id, code)`, index `(plan_id, sequence_no)`.

### `task_dependencies`
`task_id uuid FK`; `depends_on_task_id uuid FK`; `dependency_type text` (`required`, `suggested`); composite PK; check `task_id <> depends_on_task_id`. Validate cycles in application service.

### `document_checklist_items`
`id uuid PK`; `plan_id uuid FK`; `task_id uuid FK nullable`; `document_category text`; `description text`; `status text` (`unknown`, `needed_to_confirm`, `ready`, `not_applicable`); `notes text nullable`; `created_at`, `updated_at`. No binary file or identity number fields.

### `sources`
`id uuid PK`; `authority text`; `title text`; `canonical_url text`; `jurisdiction text`; `emirate_scope text[]`; `topic_tags text[]`; `source_type text`; `language text`; `access_method text`; `officiality_status text`; `enabled boolean`; `created_at`, `updated_at`. Unique canonical URL where appropriate.

### `source_versions`
`id uuid PK`; `source_id uuid FK`; `retrieved_at timestamptz`; `last_verified_at timestamptz nullable`; `published_at timestamptz nullable`; `content_hash text nullable`; `http_status integer nullable`; `validity_status text` (`current`, `stale`, `unavailable`, `conflicting`, `unverified`); `excerpt text nullable`; `metadata jsonb`; index `(source_id, retrieved_at desc)`.

### `message_sources` and `task_sources`
Join tables linking a message/task to a `source_version`; include `claim_or_relevance text`, composite or UUID PK. Never cite a source without a stored source record/version.

### `audit_events`
`id uuid PK`; `workspace_id uuid FK`; `event_type text`; `entity_type text`; `entity_id uuid nullable`; `actor_type text`; `metadata jsonb`; `created_at`. Avoid sensitive payloads.

## 4. Constraints and ownership
- All API reads/writes must include the active `workspace_id`; never accept workspace ownership from an untrusted request body.
- MVP demo token/session resolves to exactly one seeded workspace. No shared global demo workspace.
- Foreign keys use `ON DELETE RESTRICT` by default; explicit deletion workflow handles dependent records.
- JSONB is for flexible assessment answers and metadata, not core relational fields.
- Apply length limits and enum validation at API and database layers where practical.
- Add migrations with Alembic; test upgrade from empty database and downgrade where safe.

## 5. MVP simplifications
Email registration is deferred, not data isolation. The demo workspace mechanism is temporary and must be replaced before real multi-user deployment. No uploaded document storage in MVP. Add production auth, consent lifecycle, retention jobs and deletion export before public launch.
