
export type AppLanguage = "en" | "ar" | "ru";

export type AgentTaskStatus =
  | "planned"
  | "completed"
  | "failed"
  | "requires_clarification";

export interface AgentTask {
  agent: string;
  reason?: string;
  status: AgentTaskStatus | string;
}

export interface OrchestratorResponse {
  request_id: string;
  status: "accepted" | "completed" | "failed" | string;
  detected_domains: string[];
  tasks: AgentTask[];
  message: string;
  agent_summary?: string | null;
  next_steps?: string[] | null;
  language: AppLanguage;
  target_emirate: string;
  requires_human_approval: boolean;

  residency_visa_result?: Record<string, unknown> | null;
  documents_result?: Record<string, unknown> | null;
  housing_result?: Record<string, unknown> | null;
  government_routing_result?: Record<string, unknown> | null;
  employment_result?: Record<string, unknown> | null;

  generated_at?: string;
}

export interface OrchestratorRequest {
  message: string;
  language: AppLanguage;
  target_emirate: string;
  session_id?: string | null;
}

const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL ?? ""
).replace(/\/+$/, "");

const API_ENDPOINT = `${API_BASE_URL}/api/v1/orchestrator/process`;

export async function processOrchestratorMessage(
  payload: OrchestratorRequest
): Promise<OrchestratorResponse> {
  const response = await fetch(API_ENDPOINT, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "application/json",
    },
    body: JSON.stringify(payload),
  });

  const data = await response.json().catch(() => null);

  if (!response.ok) {
    const detail =
      data?.detail ??
      data?.message ??
      `Server error: ${response.status}`;

    throw new Error(
      typeof detail === "string"
        ? detail
        : JSON.stringify(detail)
    );
  }

  return data as OrchestratorResponse;
}
