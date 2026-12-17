# AI Migration Assistant — UAE
## Agent and Orchestration Specification

**Status:** Proposed implementation specification | **Version:** 0.1

## 1. Runtime model
Implement one central **Orchestrator** with eight bounded specialist capabilities. In MVP these may be Python modules/tool functions rather than eight autonomous agents. Each capability receives a validated task, returns a typed result and cannot independently perform external side effects.

### Orchestrator responsibilities
1. Parse the user goal and classify intent.
2. Load only context belonging to the active workspace and selected assessment/plan.
3. Separate user-confirmed facts, inferred possibilities and unknowns.
4. Decide whether a focused clarification is required.
5. Select one or more specialist capabilities.
6. Retrieve approved source evidence through the source service.
7. Validate specialist outputs against Pydantic schemas.
8. Resolve overlaps/conflicts; preserve uncertainty and source provenance.
9. Generate a dependency-aware plan proposal.
10. Return user-visible answer, citations, questions and proposed updates.

The Orchestrator must not invent eligibility, legal interpretation, processing times, deadlines, fees, official API access or completed actions.

## 2. Routing policy
| Intent / signal | Capability | MVP depth |
|---|---|---|
| Residency route, visa/residency process | Residency & Visa | P0: source-grounded navigation and clarification |
| Required/prepared documents | Documents | P0: categories/checklist, no file storage |
| Which authority/service handles a step | Government Services | P0: official authority routing |
| Accommodation research/setup | Housing | P0: planning checklist and trusted links; no booking |
| Employment process | Employment | P1: bounded source navigation |
| Health coverage/health-system orientation | Healthcare | P1: bounded source navigation; no medical advice |
| Budget/settlement categories | Finance & Settlement | P1: budgeting structure; no financial advice |
| Local setup/everyday tasks | Everyday Settlement | P1: general checklist; no unsupported local claims |

A request may route to multiple capabilities. Use the smallest sufficient set. Do not force every query through all eight.

## 3. Typed input and output
Input:
```json
{
  "request_id":"uuid",
  "workspace_id":"server-resolved",
  "user_message":"...",
  "goal":"...",
  "emirate":"Dubai",
  "arrival_stage":"planning_before_arrival",
  "confirmed_facts":{},
  "unknowns":[],
  "active_plan_id":"uuid-or-null"
}
```
Output:
```json
{
  "status":"supported",
  "answer":"...",
  "capabilities_used":["residency_visa","documents"],
  "questions":[],
  "findings":[],
  "suggested_tasks":[],
  "source_version_ids":[],
  "limitations":[],
  "escalation":null
}
```
Never send model-generated workspace ownership values to persistence; backend injects the active workspace.

## 4. Capability contracts

### Residency & Visa
- Input: emirate, user-confirmed purpose/sponsor context if voluntarily supplied, arrival stage, question.
- Tools: approved source search; source metadata lookup.
- Output: process overview, variables that may affect route, unknowns, official authority links.
- Guardrail: never determine legal eligibility or guarantee approval. If facts are insufficient, ask or refer to authority/qualified professional.

### Documents
- Input: selected workflow, known facts, source evidence.
- Tools: document-category lookup and checklist builder.
- Output: category, why it may be relevant, readiness status, verification source.
- Guardrail: label lists as indicative until official applicability is confirmed. No passport/ID file upload or extraction in MVP.

### Housing
- Input: emirate/area preference if given, arrival stage, housing objective.
- Tools: official tenancy/real-estate guidance lookup; checklist template.
- Output: research steps, questions to ask, setup checklist and links.
- Guardrail: no property recommendation presented as verified without evidence; no transaction, booking or payment.

### Employment
- Input: employment-related question and confirmed context.
- Tools: approved labour authority source lookup.
- Output: general process navigation and official links.
- Guardrail: no legal interpretation of contract or claim of individual work authorization.

### Healthcare
- Input: healthcare-system or insurance navigation question.
- Tools: relevant official health authority source lookup.
- Output: system navigation, official service links, questions for provider.
- Guardrail: no diagnosis, treatment or personalized medical advice.

### Government Services
- Input: task, emirate, known authority context.
- Tools: source registry search by jurisdiction/topic.
- Output: responsible authority candidate, official portal/contact route, evidence status.
- Guardrail: do not claim an authority handles a process unless source evidence supports it.

### Finance & Settlement
- Input: settlement planning objective, user-entered budget constraints if volunteered.
- Tools: category checklist; official fee source lookup where registered and current.
- Output: budget categories and questions to verify.
- Guardrail: no investment, tax or personalized financial advice; do not invent fee values.

### Everyday Settlement
- Input: arrival stage, emirate and user goal.
- Tools: curated local setup checklist and approved official source lookup.
- Output: practical next-step checklist and relevant official links.
- Guardrail: do not assert availability, pricing, opening hours or service quality without current evidence.

## 5. Evidence and response rules
- Every material administrative claim should cite one or more source versions, or be explicitly marked as general orientation / unverified.
- Prefer current official sources scoped to the relevant emirate and topic.
- If sources conflict, show the conflict and route the user to the authority; do not silently choose.
- Stale or unavailable sources cannot support a definitive current requirement.
- Separate `fact`, `interpretation`, `suggestion` and `unknown` in internal structured output.
- A generated plan is a proposal. User can edit, skip or mark tasks not applicable.

## 6. Human confirmation and escalation
MVP performs no government submissions, payments, bookings or third-party communications. Before any future consequential action, require a clear preview, explicit user confirmation, auditable tool result and recovery path. Escalate high-impact, ambiguous or case-specific legal/medical/financial matters.

## 7. Observability
Record request ID, selected capability, tool name, source version IDs, schema validation result, latency and final status. Do not log hidden reasoning or unnecessary personal data. Maintain evaluation fixtures for routing, clarification, source grounding and refusal/escalation behavior.
