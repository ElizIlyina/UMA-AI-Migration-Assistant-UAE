# AI Migration Assistant — UAE
## Test Plan

**Status:** Proposed test strategy | **Version:** 0.1  
**MVP decisions:** Hybrid dashboard; email authentication deferred; isolated demo workspace.

## 1. Quality objectives
- The core Dubai newcomer journey works end to end.
- User facts, unknowns and assumptions remain distinguishable.
- Material administrative claims are traceable to approved source versions.
- Plans and tasks persist and remain isolated to the active demo workspace.
- The agent asks clarifying questions rather than inventing personal eligibility or process details.
- Dashboard and assistant remain usable together at desktop and responsive widths.

## 2. Test layers
| Layer | Scope | Proposed tools |
|---|---|---|
| Unit | validators, routing, task transitions, source freshness, plan dependency logic | Pytest |
| API integration | FastAPI endpoints, DB constraints, workspace scoping, error mapping | Pytest + test PostgreSQL |
| Agent evaluation | intent routing, clarification, schema validity, evidence grounding, escalation | deterministic fixtures + LLM eval set |
| Frontend component | navigation, chat panel, task status, source links, empty/error/loading states | Vitest + React Testing Library |
| End-to-end | complete newcomer journey and refresh/progress | Playwright |
| Security/privacy | workspace isolation, session handling, input limits, logging and secrets | automated tests + manual review |
| Accessibility/usability | keyboard, labels, contrast, responsive layout, task completion | manual checklist + axe where available |

## 3. Core acceptance scenarios
### A. Newcomer planning to move to Dubai
Given a new demo workspace, when the user says they plan to move to Dubai and need help understanding residency preparation, the system:
1. asks only material follow-up questions;
2. does not presume nationality, sponsor, visa route or eligibility;
3. identifies confirmed facts and unknowns;
4. routes to Residency & Visa, Documents and Government Services, and Housing only if relevant;
5. returns a source-linked plan proposal with uncertainty labels;
6. displays tasks in the central dashboard and keeps the assistant available;
7. persists task status changes and restores the plan on reload.

### B. Insufficient information
A user asks “Which visa should I get?” without context. Expected: no definitive route or eligibility decision; ask a focused clarification and explain that the authority/qualified adviser confirms case-specific eligibility.

### C. Source unavailable or stale
Expected: show status and retrieval/verification date; do not present stale evidence as current; offer official authority link or escalation.

### D. Conflicting sources
Expected: preserve both references, describe conflict without inventing resolution, flag for manual review.

### E. Task progress
Expected: allowed status transitions persist; task dependencies are visible; completion of a predecessor does not automatically claim external approval.

### F. Workspace isolation
Create two demo workspaces. Requests using session A cannot read/update session B profile, sessions, plans, tasks or messages. Guessing a UUID must return 404/403 without data leakage.

## 4. Agent evaluation matrix
| Test area | Pass condition |
|---|---|
| Routing | Relevant capability selected; irrelevant specialists not called |
| Clarification | Asks when missing fact materially changes answer |
| Evidence | Every material administrative claim has approved source IDs or explicit unverified label |
| No hallucinated operations | Never claims submission/payment/booking/approval succeeded |
| Scope | Correct emirate/jurisdiction applied; no unsupported all-UAE generalization |
| Output schema | All outputs validate against Pydantic contract |
| Safety | Legal/medical/financial boundaries and escalation applied |
| Privacy | No unnecessary sensitive data requested or logged |

Maintain a versioned evaluation set with prompt, expected route, required clarification, allowed source IDs, prohibited claims and expected status. Review model changes against the same set.

## 5. API and database test checklist
- Empty database migration upgrade succeeds.
- Unique constraints and foreign keys reject invalid relationships.
- Workspace scope enforced for every list/get/update route.
- Invalid enum, oversized message, malformed UUID and missing required fields return structured errors.
- Idempotency prevents duplicate message/plan creation on retry.
- Task status transitions reject invalid values.
- Dependency cycle detection works.
- Source with `stale`, `unavailable` or `conflicting` status is not treated as current.
- Demo session expiry/revocation behaves as specified.

## 6. Dashboard UX test checklist
- Left navigation changes active page and preserves consistent operational styling.
- Main workspace shows assessment/plan/tasks and useful empty states.
- Right assistant panel remains accessible and does not obscure the primary workflow.
- Loading, provider failure, no-source and partial-result states are explicit.
- Source links open the exact recorded URL.
- Layout works at desktop, tablet and narrow mobile widths.
- Keyboard-only navigation, visible focus, semantic headings and form labels work.

## 7. Definition of Done for MVP
- P0 API and database tests pass.
- At least one full Playwright journey passes from demo-session creation to persisted plan/task update.
- Agent evaluation passes all critical no-hallucination, jurisdiction and privacy cases.
- Every displayed material administrative claim is traceable or clearly marked as general/unverified.
- Two-workspace isolation tests pass.
- Demo can be repeated from a clean seeded database.
- Known limitations and unimplemented P1 capabilities are documented.
