
import {
  BriefcaseBusiness,
  Building2,
  FileText,
  Landmark,
  Plane,
  CheckCircle2,
  AlertCircle,
  Clock3,
  XCircle,
} from "lucide-react";

import type {
  AgentTask,
  OrchestratorResponse,
} from "../services/orchestrator";

import "./AgentResults.css";

interface AgentDefinition {
  key: keyof OrchestratorResponse;
  name: string;
  icon: typeof Plane;
}

const AGENTS: AgentDefinition[] = [
  {
    key: "residency_visa_result",
    name: "Residency & Visa",
    icon: Plane,
  },
  {
    key: "documents_result",
    name: "Documents",
    icon: FileText,
  },
  {
    key: "housing_result",
    name: "Housing",
    icon: Building2,
  },
  {
    key: "government_routing_result",
    name: "Government Services",
    icon: Landmark,
  },
  {
    key: "employment_result",
    name: "Employment",
    icon: BriefcaseBusiness,
  },
];

function formatLabel(value: string): string {
  return value
    .replace(/_/g, " ")
    .replace(/\b\w/g, (letter) => letter.toUpperCase());
}

function StatusIcon({ status }: { status?: string }) {
  switch (status) {
    case "completed":
    case "preliminary_guidance":
      return <CheckCircle2 size={16} />;

    case "failed":
      return <XCircle size={16} />;

    case "requires_clarification":
    case "needs_clarification":
    case "undetermined":
      return <AlertCircle size={16} />;

    default:
      return <Clock3 size={16} />;
  }
}

function ValueView({
  value,
  depth = 0,
}: {
  value: unknown;
  depth?: number;
}) {
  if (value === null || value === undefined || value === "") {
    return null;
  }

  if (typeof value === "boolean") {
    return <span>{value ? "Yes" : "No"}</span>;
  }

  if (typeof value === "string" || typeof value === "number") {
    return <span>{String(value)}</span>;
  }

  if (Array.isArray(value)) {
    if (value.length === 0) return null;

    return (
      <ul className="agent-result-list">
        {value.map((item, index) => (
          <li key={index}>
            <ValueView value={item} depth={depth + 1} />
          </li>
        ))}
      </ul>
    );
  }

  if (typeof value === "object") {
    const entries = Object.entries(
      value as Record<string, unknown>
    ).filter(
      ([key, item]) =>
        !["agent", "generated_at"].includes(key) &&
        item !== null &&
        item !== undefined &&
        item !== ""
    );

    if (!entries.length) return null;

    return (
      <div className="agent-result-fields">
        {entries.map(([key, item]) => (
          <div className="agent-result-field" key={key}>
            <div className="agent-result-label">
              {formatLabel(key)}
            </div>

            <div className="agent-result-value">
              <ValueView value={item} depth={depth + 1} />
            </div>
          </div>
        ))}
      </div>
    );
  }

  return null;
}

function findTask(
  tasks: AgentTask[],
  agentName: string
): AgentTask | undefined {
  return tasks.find(
    (task) =>
      task.agent.toLowerCase() === agentName.toLowerCase()
  );
}

function AgentCard({
  definition,
  response,
}: {
  definition: AgentDefinition;
  response: OrchestratorResponse;
}) {
  const result = response[definition.key] as
    | Record<string, unknown>
    | null
    | undefined;

  const agentId = String(definition.key).replace("_result", "");
  const task = findTask(response.tasks ?? [], agentId);
  const status =
    String(result?.status ?? task?.status ?? "planned");

  const Icon = definition.icon;

  return (
    <section className="agent-result-card">
      <div className="agent-result-heading">
        <div className="agent-result-icon">
          <Icon size={19} />
        </div>

        <div className="agent-result-title">
          <strong>{definition.name}</strong>
          <span className={`agent-status status-${status}`}>
            <StatusIcon status={status} />
            {formatLabel(status)}
          </span>
        </div>
      </div>

      {result ? (
        <ValueView value={result} />
      ) : (
        <p className="agent-result-empty">
          {task?.reason ??
            "No result was returned by this agent for this request."}
        </p>
      )}
    </section>
  );
}

export default function AgentResults({
  response,
}: {
  response: OrchestratorResponse;
}) {
  return (
    <div className="agent-results">
      <div className="agent-results-header">
        <div>
          <h3>AI Agent Analysis</h3>
          <p>
            Results from the UAE Migration Assistant agents
          </p>
        </div>
      </div>

      {response.agent_summary && (
        <div className="agent-summary">
          <strong>Summary</strong>
          <p>{response.agent_summary}</p>
        </div>
      )}

      <div className="agent-results-grid">
        {AGENTS.map((agent) => (
          <AgentCard
            key={agent.key}
            definition={agent}
            response={response}
          />
        ))}
      </div>

      {response.next_steps &&
        response.next_steps.length > 0 && (
          <div className="agent-next-steps">
            <strong>Recommended next steps</strong>
            <ValueView value={response.next_steps} />
          </div>
        )}

      {response.requires_human_approval && (
        <div className="agent-human-approval">
          <AlertCircle size={17} />
          <span>
            Recommendations require human review and approval.
          </span>
        </div>
      )}
    </div>
  );
}
