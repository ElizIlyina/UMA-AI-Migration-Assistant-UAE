# Agent Specification — MVP

## Orchestrator
Responsibilities:
- accept a normalized user request and intake context;
- select one or more specialist agents;
- pass only the minimum required context;
- collect structured outputs and citations;
- surface missing information and uncertainty;
- never invent official requirements or claim that an action was completed.

## Initial specialists
1. Residency & Visa — identify relevant residence/entry pathways and questions requiring clarification.
2. Documents — provide document checklists based on verified source records.
3. Housing — help structure location, budget, tenancy and move-in research.
4. Government Routing — direct users to the relevant official authority or service channel.

## Output contract (planned)
`status`, `summary`, `required_clarifications[]`, `recommended_actions[]`, `citations[]`, `disclaimer`, `updated_at`.

LLM provider is not selected. Implement provider adapters behind an interface. Until configured, return `not_configured`; do not fabricate model output.
