
import { useEffect, useState } from "react";
import {
  LayoutDashboard,
  Bot,
  FileText,
  House,
  BriefcaseBusiness,
  Landmark,
  ClipboardCheck,
  Settings,
  CircleHelp,
  Bell,
  Search,
  ChevronDown,
  ArrowRight,
  ArrowUpRight,
  Send,
  Sparkles,
  MapPin,
  CalendarDays,
  CheckCircle2,
  Clock3,
  Globe2,
  Menu,
  X,
  ShieldCheck,
  Plane,
  PanelRightClose,
  AlertCircle,
  Check,
  LoaderCircle,
  ChevronRight,
  Upload,
  Filter,
  BedDouble,
  MapPinned,
  Wallet,
  Heart,
  ExternalLink,
  Phone,
  Mail,
  UserRound,
  Save,
  SlidersHorizontal,
  CheckCheck,
  Building2,
} from "lucide-react";
import "./App.css";

type AppLanguage = "en" | "ar" | "ru";

type AgentTask = {
  agent?: string;
  status?: string;
  reason?: string;
  [key: string]: unknown;
};

type OrchestratorResponse = {
  message?: string;
  status?: string;
  request_id?: string;
  detected_domains?: string[];
  tasks?: AgentTask[];
  agent_summary?: string;
  summary?: string;
  next_steps?: string[];
  migration_roadmap?: string[];
  requires_human_approval?: boolean;

  residency_visa_result?: unknown;
  documents_result?: unknown;
  housing_result?: unknown;
  government_routing_result?: unknown;
  employment_result?: unknown;

  results?: Record<string, unknown>;
  [key: string]: unknown;
};

type ChatMessage = {
  id: string;
  role: "user" | "assistant";
  content: string;
  response?: OrchestratorResponse;
  createdAt?: string;
};

const navigation = [
  { label: "Overview", icon: LayoutDashboard },
  { label: "AI Assistant", icon: Bot },
  { label: "My Documents", icon: FileText },
  { label: "Find Housing", icon: House },
  { label: "Employment", icon: BriefcaseBusiness },
  { label: "Government Services", icon: Landmark },
  { label: "My Progress", icon: ClipboardCheck },
];

const quickActions = [
  {
    title: "Visa & Residency",
    description: "Explore your UAE visa options",
    icon: ShieldCheck,
    color: "green",
    page: "AI Assistant",
    prompt: "I need help understanding UAE visa and residency options.",
  },
  {
    title: "Find Housing",
    description: "Plan your accommodation",
    icon: House,
    color: "blue",
    page: "Find Housing",
    prompt: "I want to find housing in the UAE.",
  },
  {
    title: "Find a Job",
    description: "Explore employment pathways",
    icon: BriefcaseBusiness,
    color: "gold",
    page: "Employment",
    prompt: "I need help finding a job in the UAE.",
  },
  {
    title: "Documents",
    description: "Prepare your paperwork",
    icon: FileText,
    color: "red",
    page: "My Documents",
    prompt: "Help me understand which documents I need for moving to the UAE.",
  },
];

const agentDefinitions = [
  {
    key: "residency_visa_result",
    taskName: "residency_visa",
    title: "Residency & Visa",
    icon: Plane,
  },
  {
    key: "documents_result",
    taskName: "documents",
    title: "Documents",
    icon: FileText,
  },
  {
    key: "housing_result",
    taskName: "housing",
    title: "Housing",
    icon: House,
  },
  {
    key: "government_routing_result",
    taskName: "government_routing",
    title: "Government Services",
    icon: Landmark,
  },
  {
    key: "employment_result",
    taskName: "employment",
    title: "Employment",
    icon: BriefcaseBusiness,
  },
] as const;

const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL ?? ""
).replace(/\/+$/, "");

const API_ENDPOINT = `${API_BASE_URL}/api/v1/orchestrator/process`;

function BrandMark() {
  return (
    <svg
      className="brand-mark-svg"
      viewBox="0 0 64 64"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      aria-hidden="true"
    >
      <path
        d="M32 5.5C17.36 5.5 5.5 17.36 5.5 32S17.36 58.5 32 58.5 58.5 46.64 58.5 32 46.64 5.5 32 5.5Z"
        stroke="currentColor"
        strokeWidth="2"
      />
      <path
        d="M19 43V31.5L25 25V43M25 43V34L32 27V43M32 43V21L38 15V43M38 43V31L45 25V43"
        stroke="currentColor"
        strokeWidth="2.5"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
      <path
        d="M15 47H49"
        stroke="currentColor"
        strokeWidth="2"
        strokeLinecap="round"
      />
      <path
        d="M32 10V15M32 49V54M10 32H15M49 32H54"
        stroke="currentColor"
        strokeWidth="1.5"
        strokeLinecap="round"
        opacity=".7"
      />
    </svg>
  );
}

function createMessageId() {
  return `${Date.now()}-${Math.random().toString(36).slice(2, 9)}`;
}

function getApiLanguage(language: string): AppLanguage {
  switch (language.toUpperCase()) {
    case "AR":
      return "ar";
    case "RU":
      return "ru";
    default:
      return "en";
  }
}

function formatLabel(value: string) {
  return value
    .replace(/_/g, " ")
    .replace(/\b\w/g, (letter) => letter.toUpperCase());
}


const CHAT_STORAGE_KEY = "uma-chat-history-v1";

function loadChatHistory(): ChatMessage[] {
  try {
    const saved = window.localStorage.getItem(CHAT_STORAGE_KEY);
    if (!saved) return [];
    const parsed: unknown = JSON.parse(saved);
    if (!Array.isArray(parsed)) return [];

    return parsed.filter(
      (item): item is ChatMessage =>
        Boolean(
          item &&
          typeof item === "object" &&
          typeof (item as ChatMessage).id === "string" &&
          ((item as ChatMessage).role === "user" ||
            (item as ChatMessage).role === "assistant") &&
          typeof (item as ChatMessage).content === "string"
        )
    );
  } catch {
    return [];
  }
}

function collectClarificationQuestions(
  response: OrchestratorResponse
): string[] {
  const found = new Set<string>();
  const questionKey =
    /(^questions?$|missing_questions?|clarifying_questions?|clarification_questions?|follow_up_questions?|questions_to_ask)/i;

  const visit = (value: unknown, key = "", depth = 0) => {
    if (depth > 7 || value === null || value === undefined) return;

    if (typeof value === "string") {
      if (questionKey.test(key) && value.trim()) found.add(value.trim());
      return;
    }

    if (Array.isArray(value)) {
      value.forEach((item) => {
        if (typeof item === "string" && questionKey.test(key)) {
          if (item.trim()) found.add(item.trim());
        } else {
          visit(item, key, depth + 1);
        }
      });
      return;
    }

    if (typeof value === "object") {
      Object.entries(value as Record<string, unknown>).forEach(
        ([childKey, childValue]) => visit(childValue, childKey, depth + 1)
      );
    }
  };

  visit(response);
  return [...found];
}

function getTaskForAgent(
  response: OrchestratorResponse,
  agentName: string
): AgentTask | undefined {
  if (!Array.isArray(response.tasks)) {
    return undefined;
  }

  return response.tasks.find((task) => {
    const name = String(task.agent ?? "").toLowerCase();

    return (
      name === agentName ||
      name.replace(/_agent$/, "") === agentName
    );
  });
}

function getAgentResult(
  response: OrchestratorResponse,
  key: string
): unknown {
  const directResult = response[key];

  if (directResult !== undefined && directResult !== null) {
    return directResult;
  }

  const nestedResults = response.results;

  if (
    nestedResults &&
    typeof nestedResults === "object" &&
    key in nestedResults
  ) {
    return nestedResults[key];
  }

  return null;
}

function getAgentStatus(
  result: unknown,
  task?: AgentTask
): string {
  if (
    result &&
    typeof result === "object" &&
    "status" in result
  ) {
    return String(
      (result as Record<string, unknown>).status
    );
  }

  if (task?.status) {
    return task.status;
  }

  return "not_returned";
}

function StatusIcon({ status }: { status: string }) {
  if (
    status === "completed" ||
    status === "preliminary_guidance" ||
    status === "success"
  ) {
    return <CheckCircle2 size={15} />;
  }

  if (status === "failed" || status === "error") {
    return <AlertCircle size={15} />;
  }

  if (
    status.includes("clarification") ||
    status === "undetermined"
  ) {
    return <AlertCircle size={15} />;
  }

  return <Clock3 size={15} />;
}

function StructuredValue({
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
    if (value.length === 0) {
      return null;
    }

    return (
      <ul
        style={{
          margin: "5px 0 0",
          paddingLeft: "18px",
        }}
      >
        {value.map((item, index) => (
          <li key={index} style={{ marginBottom: "5px" }}>
            <StructuredValue value={item} depth={depth + 1} />
          </li>
        ))}
      </ul>
    );
  }

  if (typeof value === "object") {
    if (depth > 5) {
      return <span>Additional details available.</span>;
    }

    const entries = Object.entries(
      value as Record<string, unknown>
    ).filter(
      ([key, item]) =>
        !["agent", "generated_at"].includes(key) &&
        item !== null &&
        item !== undefined &&
        item !== ""
    );

    if (entries.length === 0) {
      return null;
    }

    return (
      <div
        style={{
          display: "flex",
          flexDirection: "column",
          gap: "9px",
          marginTop: "8px",
        }}
      >
        {entries.map(([key, item]) => (
          <div key={key}>
            <div
              style={{
                color: "#788397",
                fontSize: "11px",
                fontWeight: 600,
                marginBottom: "3px",
              }}
            >
              {formatLabel(key)}
            </div>

            <div
              style={{
                color: "#26364f",
                fontSize: "12px",
                lineHeight: 1.55,
                overflowWrap: "anywhere",
              }}
            >
              <StructuredValue
                value={item}
                depth={depth + 1}
              />
            </div>
          </div>
        ))}
      </div>
    );
  }

  return null;
}

function AgentResults({
  response,
}: {
  response: OrchestratorResponse;
}) {
  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        gap: "11px",
        marginTop: "13px",
        width: "100%",
      }}
    >
      <div
        style={{
          padding: "12px 13px",
          borderRadius: "11px",
          background: "#dce8f7",
        }}
      >
        <strong
          style={{
            display: "block",
            color: "#102f60",
            fontSize: "12px",
          }}
        >
          AI Agent Analysis
        </strong>

        <span
          style={{
            display: "block",
            color: "#64748b",
            fontSize: "11px",
            marginTop: "4px",
          }}
        >
          Results returned by the migration assistant agents
        </span>

        {Array.isArray(response.detected_domains) &&
          response.detected_domains.length > 0 && (
            <div
              style={{
                display: "flex",
                flexWrap: "wrap",
                gap: "5px",
                marginTop: "9px",
              }}
            >
              {response.detected_domains.map((domain) => (
                <span
                  key={domain}
                  style={{
                    padding: "4px 8px",
                    borderRadius: "20px",
                    background: "#ffffff",
                    color: "#102f60",
                    fontSize: "10px",
                  }}
                >
                  {formatLabel(domain)}
                </span>
              ))}
            </div>
          )}
      </div>

      {agentDefinitions.map((agent) => {
        const Icon = agent.icon;
        const result = getAgentResult(
          response,
          agent.key
        );

        const task = getTaskForAgent(
          response,
          agent.taskName
        );

        const status = getAgentStatus(result, task);

        return (
          <div
            key={agent.key}
            style={{
              padding: "12px",
              border: "1px solid #e8eaf0",
              borderRadius: "11px",
              background: "#ffffff",
              minWidth: 0,
            }}
          >
            <div
              style={{
                display: "flex",
                alignItems: "center",
                gap: "9px",
              }}
            >
              <div
                style={{
                  width: "32px",
                  height: "32px",
                  borderRadius: "9px",
                  background: "#dce8f7",
                  color: "#102f60",
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  flexShrink: 0,
                }}
              >
                <Icon size={17} />
              </div>

              <div
                style={{
                  display: "flex",
                  flexDirection: "column",
                  gap: "4px",
                  minWidth: 0,
                }}
              >
                <strong
                  style={{
                    color: "#102f60",
                    fontSize: "12px",
                  }}
                >
                  {agent.title}
                </strong>

                <span
                  style={{
                    display: "flex",
                    alignItems: "center",
                    gap: "5px",
                    color:
                      status === "completed" ||
                      status === "preliminary_guidance" ||
                      status === "success"
                        ? "#00843d"
                        : status === "failed" ||
                            status === "error"
                          ? "#c8102e"
                          : "#a27a2d",
                    fontSize: "10px",
                  }}
                >
                  <StatusIcon status={status} />
                  {formatLabel(status)}
                </span>
              </div>
            </div>

            {result !== null && result !== undefined ? (
              <StructuredValue value={result} />
            ) : (
              <p
                style={{
                  margin: "10px 0 0",
                  color: "#788397",
                  fontSize: "11px",
                  lineHeight: 1.5,
                }}
              >
                {task?.reason
                  ? String(task.reason)
                  : "This agent did not return a separate result for this request."}
              </p>
            )}
          </div>
        );
      })}

      {response.agent_summary && (
        <div
          style={{
            padding: "12px",
            borderRadius: "11px",
            background: "#f7f4ed",
            color: "#26364f",
            fontSize: "12px",
            lineHeight: 1.55,
          }}
        >
          <strong style={{ color: "#102f60" }}>
            Agent summary
          </strong>
          <p style={{ margin: "6px 0 0" }}>
            {response.agent_summary}
          </p>
        </div>
      )}

      {Array.isArray(response.next_steps) &&
        response.next_steps.length > 0 && (
          <div
            style={{
              padding: "12px",
              borderRadius: "11px",
              background: "#f7f4ed",
              color: "#26364f",
              fontSize: "12px",
            }}
          >
            <strong style={{ color: "#102f60" }}>
              Recommended next steps
            </strong>

            <StructuredValue value={response.next_steps} />
          </div>
        )}

      {Array.isArray(response.migration_roadmap) &&
        response.migration_roadmap.length > 0 && (
          <div
            style={{
              padding: "12px",
              borderRadius: "11px",
              background: "#edf3fa",
              color: "#26364f",
              fontSize: "12px",
              lineHeight: 1.6,
            }}
          >
            <strong style={{ color: "#102f60" }}>
              3-month migration roadmap
            </strong>
            <StructuredValue value={response.migration_roadmap} />
          </div>
        )}

      {response.requires_human_approval === true && (
        <div
          style={{
            display: "flex",
            alignItems: "flex-start",
            gap: "7px",
            padding: "10px",
            borderRadius: "9px",
            background: "#fbf7ed",
            color: "#87651f",
            fontSize: "11px",
            lineHeight: 1.5,
          }}
        >
          <AlertCircle size={15} />
          <span>
            Recommendations require human review and approval.
          </span>
        </div>
      )}
    </div>
  );
}


type WorkspaceProps = {
  page: string;
  language: string;
  setLanguage: (language: string) => void;
  onNavigate: (page: string) => void;
  onAskAssistant: (prompt: string) => void;
};

const demoDocuments = [
  { id: 1, name: "Passport", category: "Identity", status: "Required", date: "Not uploaded", type: "PDF" },
  { id: 2, name: "Passport-size photograph", category: "Identity", status: "Required", date: "Not uploaded", type: "JPG" },
  { id: 3, name: "University degree certificate", category: "Education", status: "Recommended", date: "Not uploaded", type: "PDF" },
  { id: 4, name: "Employment offer", category: "Employment", status: "When applicable", date: "Not uploaded", type: "PDF" },
  { id: 5, name: "Proof of accommodation", category: "Housing", status: "Recommended", date: "Not uploaded", type: "PDF" },
];

const demoHomes = [
  { id: 1, title: "Modern studio near the metro", area: "Jumeirah Village Circle", rent: 52000, beds: "Studio", type: "Apartment", tag: "Good value", commute: "20 min to central Dubai" },
  { id: 2, title: "Bright one-bedroom apartment", area: "Dubai Marina", rent: 88000, beds: "1 bedroom", type: "Apartment", tag: "Popular area", commute: "Near tram and metro" },
  { id: 3, title: "Quiet room in shared villa", area: "Al Barsha", rent: 36000, beds: "Private room", type: "Shared", tag: "Budget friendly", commute: "Close to daily amenities" },
];

const demoJobs = [
  { id: 1, title: "Customer Experience Associate", company: "UAE Retail Group", location: "Dubai", type: "Full-time", category: "Customer service", salary: "AED 6,000–8,000 / month" },
  { id: 2, title: "Junior Operations Coordinator", company: "Gulf Operations", location: "Dubai", type: "Full-time", category: "Operations", salary: "AED 7,000–9,000 / month" },
  { id: 3, title: "Digital Marketing Assistant", company: "Creative Hub ME", location: "Abu Dhabi", type: "Hybrid", category: "Marketing", salary: "AED 5,500–7,500 / month" },
];

const governmentServices = [
  { title: "Residency and entry permits", description: "Explore visa, entry permit and residency services.", authority: "ICP", url: "https://icp.gov.ae/", icon: ShieldCheck },
  { title: "Employment and labour", description: "Information about work permits and labour services.", authority: "MOHRE", url: "https://www.mohre.gov.ae/", icon: BriefcaseBusiness },
  { title: "UAE government information", description: "Official guidance about living, working and settling in the UAE.", authority: "U.AE", url: "https://u.ae/", icon: Landmark },
  { title: "Dubai land and property", description: "Property-related information and real estate services.", authority: "Dubai Land Department", url: "https://dubailand.gov.ae/", icon: Building2 },
];

function WorkspacePage({ page, language, setLanguage, onNavigate, onAskAssistant }: WorkspaceProps) {
  const [documentQuery, setDocumentQuery] = useState("");
  const [documentFilter, setDocumentFilter] = useState("All");
  const [uploadedFiles, setUploadedFiles] = useState<Record<number, string>>({});
  const [homeQuery, setHomeQuery] = useState("");
  const [homeType, setHomeType] = useState("All");
  const [maxRent, setMaxRent] = useState("100000");
  const [savedHomes, setSavedHomes] = useState<number[]>([]);
  const [jobQuery, setJobQuery] = useState("");
  const [jobCategory, setJobCategory] = useState("All");
  const [savedJobs, setSavedJobs] = useState<number[]>([]);
  const [completedTasks, setCompletedTasks] = useState<string[]>([]);
  const [profileSaved, setProfileSaved] = useState(false);
  const [profile, setProfile] = useState({ fullName: "UAE Explorer", email: "", phone: "", emirate: "Dubai", arrival: "", goal: "Work" });
  const [notifications, setNotifications] = useState({ email: true, reminders: true, product: false });
  const [faqOpen, setFaqOpen] = useState<number | null>(0);
  const [serviceQuery, setServiceQuery] = useState("");

  const pageMeta: Record<string, { eyebrow: string; title: string; description: string }> = {
    "My Documents": { eyebrow: "DOCUMENT CENTER", title: "Your documents, organized.", description: "Keep track of the paperwork commonly needed during your move to the UAE." },
    "Find Housing": { eyebrow: "HOUSING DISCOVERY", title: "Find a place to call home.", description: "Explore areas and accommodation types as you plan your stay in the Emirates." },
    Employment: { eyebrow: "CAREER JOURNEY", title: "Take the next step in your career.", description: "Explore sample opportunities and prepare for the UAE job market." },
    "Government Services": { eyebrow: "OFFICIAL RESOURCES", title: "Navigate UAE government services.", description: "Find the right public authority and understand where to continue your application." },
    "My Progress": { eyebrow: "YOUR RELOCATION PLAN", title: "Your UAE journey, step by step.", description: "Build your personal checklist and keep track of the milestones ahead." },
    Settings: { eyebrow: "PREFERENCES", title: "Make UMA work your way.", description: "Manage your language and notification preferences." },
    "Help & Support": { eyebrow: "WE ARE HERE TO HELP", title: "How can we help?", description: "Find answers to common questions or ask the AI Assistant for guidance." },
    "My Account": { eyebrow: "YOUR ACCOUNT", title: "Your personal profile.", description: "Manage the details used to personalize your relocation guidance." },
  };

  const meta = pageMeta[page] ?? pageMeta["My Account"];

  const filteredDocuments = demoDocuments.filter((doc) =>
    (documentFilter === "All" || doc.category === documentFilter) &&
    doc.name.toLowerCase().includes(documentQuery.toLowerCase())
  );

  const filteredHomes = demoHomes.filter((home) =>
    (homeType === "All" || home.type === homeType) &&
    home.rent <= Number(maxRent || 0) &&
    `${home.title} ${home.area}`.toLowerCase().includes(homeQuery.toLowerCase())
  );

  const filteredJobs = demoJobs.filter((job) =>
    (jobCategory === "All" || job.category === jobCategory) &&
    `${job.title} ${job.company} ${job.location}`.toLowerCase().includes(jobQuery.toLowerCase())
  );

  const progressTasks = [
    { id: "profile", title: "Complete your migration profile", detail: "Add your goals, destination and expected arrival date.", action: "My Account" },
    { id: "visa", title: "Understand your visa pathway", detail: "Review residency options that may apply to your situation.", action: "AI Assistant" },
    { id: "documents", title: "Prepare your essential documents", detail: "Review the document checklist and mark what you have ready.", action: "My Documents" },
    { id: "housing", title: "Plan your accommodation", detail: "Compare areas, rent ranges and accommodation types.", action: "Find Housing" },
    { id: "career", title: "Prepare for employment", detail: "Explore roles and learn about work permit requirements.", action: "Employment" },
  ];
  const progress = Math.round((completedTasks.length / progressTasks.length) * 100);

  return (
    <div className="workspace-content">
      <section className="workspace-hero">
        <div>
          <div className="workspace-eyebrow"><Sparkles size={13} /> {meta.eyebrow}</div>
          <h1>{meta.title}</h1>
          <p>{meta.description}</p>
        </div>
        <div className="workspace-hero-mark"><BrandMark /></div>
      </section>

      {page === "My Documents" && (
        <>
          <div className="workspace-stats">
            <div className="workspace-stat"><span>Checklist items</span><strong>{demoDocuments.length}</strong><small>Suggested for your move</small></div>
            <div className="workspace-stat"><span>Uploaded</span><strong>{Object.keys(uploadedFiles).length}</strong><small>Files selected in this session</small></div>
            <div className="workspace-stat"><span>Still to prepare</span><strong>{demoDocuments.length - Object.keys(uploadedFiles).length}</strong><small>Review before your move</small></div>
          </div>
          <section className="workspace-panel">
            <div className="workspace-panel-heading">
              <div><h2>Document checklist</h2><p>Requirements depend on your visa type and personal circumstances.</p></div>
              <label className="upload-button"><Upload size={16} /> Add a document<input type="file" accept=".pdf,.jpg,.jpeg,.png" onChange={(event) => {
                const file = event.target.files?.[0];
                if (file) setUploadedFiles((old) => ({ ...old, [Date.now()]: file.name }));
              }} /></label>
            </div>
            <div className="workspace-toolbar">
              <div className="workspace-search"><Search size={16} /><input value={documentQuery} onChange={(e) => setDocumentQuery(e.target.value)} placeholder="Search documents..." /></div>
              <div className="workspace-filter"><Filter size={15} /><select value={documentFilter} onChange={(e) => setDocumentFilter(e.target.value)}><option>All</option><option>Identity</option><option>Education</option><option>Employment</option><option>Housing</option></select></div>
            </div>
            <div className="document-list">
              {filteredDocuments.map((doc) => (
                <div className="document-row" key={doc.id}>
                  <div className="document-icon"><FileText size={19} /></div>
                  <div className="document-main"><strong>{doc.name}</strong><span>{doc.category} · {doc.type}</span></div>
                  <span className={`document-status ${uploadedFiles[doc.id] ? "is-ready" : ""}`}>{uploadedFiles[doc.id] ? "Selected" : doc.status}</span>
                  <div className="document-actions">
                    <label className="small-action"><Upload size={14} /> <span>{uploadedFiles[doc.id] ? "Replace" : "Choose file"}<input type="file" accept=".pdf,.jpg,.jpeg,.png" onChange={(event) => { const file = event.target.files?.[0]; if (file) setUploadedFiles((old) => ({ ...old, [doc.id]: file.name })); }} /></span></label>
                  </div>
                  {uploadedFiles[doc.id] && <small className="selected-file">{uploadedFiles[doc.id]}</small>}
                </div>
              ))}
              {filteredDocuments.length === 0 && <div className="workspace-empty">No documents match your search.</div>}
            </div>
            <p className="workspace-note"><AlertCircle size={14} /> Demo workspace: choosing a file only records its name in this browser session. Secure document upload and storage are not connected yet.</p>
          </section>
          <section className="workspace-tip"><ShieldCheck size={19} /><div><strong>Keep personal documents secure</strong><p>Only share identity and financial documents through verified government or service-provider portals.</p></div></section>
        </>
      )}

      {page === "Find Housing" && (
        <>
          <div className="workspace-panel housing-filters">
            <div className="workspace-panel-heading"><div><h2>Explore accommodation</h2><p>Use the filters to narrow down these illustrative listings.</p></div><span className="demo-pill">DEMO LISTINGS</span></div>
            <div className="workspace-toolbar housing-toolbar">
              <div className="workspace-search"><Search size={16} /><input value={homeQuery} onChange={(e) => setHomeQuery(e.target.value)} placeholder="Search area or property..." /></div>
              <div className="workspace-filter"><House size={15} /><select value={homeType} onChange={(e) => setHomeType(e.target.value)}><option>All</option><option>Apartment</option><option>Shared</option></select></div>
              <div className="workspace-filter"><Wallet size={15} /><select value={maxRent} onChange={(e) => setMaxRent(e.target.value)}><option value="40000">Up to AED 40k</option><option value="60000">Up to AED 60k</option><option value="80000">Up to AED 80k</option><option value="100000">Up to AED 100k</option><option value="150000">Any listed price</option></select></div>
            </div>
          </div>
          <div className="housing-layout">
            <div className="housing-results-heading"><strong>{filteredHomes.length} places to explore</strong><span>Illustrative annual rent · AED</span></div>
            <div className="housing-grid">
              {filteredHomes.map((home) => (
                <article className="housing-card" key={home.id}>
                  <div className={`housing-visual housing-visual-${home.id}`}><House size={31} /><span>{home.tag}</span><button aria-label="Save listing" className={`save-button ${savedHomes.includes(home.id) ? "saved" : ""}`} onClick={() => setSavedHomes((old) => old.includes(home.id) ? old.filter((id) => id !== home.id) : [...old, home.id])}><Heart size={17} fill={savedHomes.includes(home.id) ? "currentColor" : "none"} /></button></div>
                  <div className="housing-card-body"><div className="housing-location"><MapPin size={13} /> {home.area}</div><h3>{home.title}</h3><div className="housing-details"><span><BedDouble size={14} /> {home.beds}</span><span><MapPinned size={14} /> {home.commute}</span></div><div className="housing-price"><strong>AED {home.rent.toLocaleString("en-US")}</strong><span>/ year</span></div><button className="outline-action" onClick={() => onAskAssistant(`Help me evaluate accommodation in ${home.area}. My budget is AED ${home.rent} per year.`)}>Ask UMA about this area <ArrowRight size={14} /></button></div>
                </article>
              ))}
              {filteredHomes.length === 0 && <div className="workspace-empty">No sample listings match these filters. Try increasing your budget or changing the area.</div>}
            </div>
          </div>
          <p className="workspace-note"><AlertCircle size={14} /> These are fictional demonstration listings, not live property offers. Verify rent, availability, fees and contract terms independently.</p>
        </>
      )}

      {page === "Employment" && (
        <>
          <div className="workspace-stats">
            <div className="workspace-stat"><span>Sample opportunities</span><strong>{demoJobs.length}</strong><small>Illustrative roles</small></div>
            <div className="workspace-stat"><span>Saved roles</span><strong>{savedJobs.length}</strong><small>Stored in this page session</small></div>
            <div className="workspace-stat"><span>Work location</span><strong>UAE</strong><small>All seven emirates</small></div>
          </div>
          <section className="workspace-panel">
            <div className="workspace-panel-heading"><div><h2>Explore job opportunities</h2><p>Sample roles to help you understand the local job market.</p></div><span className="demo-pill">DEMO DATA</span></div>
            <div className="workspace-toolbar">
              <div className="workspace-search"><Search size={16} /><input value={jobQuery} onChange={(e) => setJobQuery(e.target.value)} placeholder="Search role, company or city..." /></div>
              <div className="workspace-filter"><Filter size={15} /><select value={jobCategory} onChange={(e) => setJobCategory(e.target.value)}><option>All</option><option>Customer service</option><option>Operations</option><option>Marketing</option></select></div>
            </div>
            <div className="job-list">
              {filteredJobs.map((job) => (
                <article className="job-card" key={job.id}><div className="job-company-icon"><BriefcaseBusiness size={20} /></div><div className="job-card-main"><div className="job-card-top"><span className="demo-pill">SAMPLE ROLE</span><span className="job-type">{job.type}</span></div><h3>{job.title}</h3><strong>{job.company}</strong><div className="job-meta"><span><MapPin size={14} /> {job.location}</span><span><Wallet size={14} /> {job.salary}</span></div></div><button className={`save-job ${savedJobs.includes(job.id) ? "saved" : ""}`} onClick={() => setSavedJobs((old) => old.includes(job.id) ? old.filter((id) => id !== job.id) : [...old, job.id])}><Heart size={16} fill={savedJobs.includes(job.id) ? "currentColor" : "none"} /> {savedJobs.includes(job.id) ? "Saved" : "Save"}</button></article>
              ))}
              {filteredJobs.length === 0 && <div className="workspace-empty">No sample roles match your search.</div>}
            </div>
          </section>
          <section className="workspace-tip"><ShieldCheck size={19} /><div><strong>Understand work authorization first</strong><p>Do not start working until you have the appropriate authorization. Ask UMA to explain work permit pathways for your situation.</p><button className="inline-link" onClick={() => onAskAssistant("Explain UAE work permit and employment visa steps for someone planning to move to Dubai.")}>Explore work permit guidance <ArrowRight size={14} /></button></div></section>
        </>
      )}

      {page === "Government Services" && (
        <>
          <section className="workspace-panel">
            <div className="workspace-panel-heading"><div><h2>Find the right authority</h2><p>Use official portals for current requirements, applications and fees.</p></div><span className="official-pill"><ShieldCheck size={13} /> OFFICIAL PORTALS</span></div>
            <div className="workspace-toolbar"><div className="workspace-search"><Search size={16} /><input value={serviceQuery} onChange={(e) => setServiceQuery(e.target.value)} placeholder="Search services or authorities..." /></div></div>
            <div className="government-grid">
              {governmentServices.filter((service) => `${service.title} ${service.description} ${service.authority}`.toLowerCase().includes(serviceQuery.toLowerCase())).map((service) => {
                const Icon = service.icon;
                return <article className="government-card" key={service.authority}><div className="government-icon"><Icon size={21} /></div><span className="official-label">{service.authority}</span><h3>{service.title}</h3><p>{service.description}</p><a href={service.url} target="_blank" rel="noreferrer">Visit official portal <ExternalLink size={14} /></a></article>;
              })}
            </div>
          </section>
          <section className="workspace-tip"><AlertCircle size={19} /><div><strong>Check the authority before applying</strong><p>Visa, labour, tenancy and municipal services may be handled by different federal or emirate-level authorities. Requirements can change.</p></div></section>
        </>
      )}

      {page === "My Progress" && (
        <>
          <section className="progress-overview-panel">
            <div className="progress-overview-copy"><span>YOUR RELOCATION READINESS</span><strong>{progress}%</strong><p>{completedTasks.length} of {progressTasks.length} milestones completed</p></div>
            <div className="large-progress-track"><span style={{ width: `${progress}%` }} /></div>
            <div className="progress-overview-foot"><span>Start with the essentials. You can update this checklist as your plans change.</span><span>{progress === 100 ? "All milestones completed" : "In progress"}</span></div>
          </section>
          <section className="workspace-panel">
            <div className="workspace-panel-heading"><div><h2>Your relocation checklist</h2><p>Mark milestones as you complete them.</p></div><span className="status-pill status-gold">{completedTasks.length}/{progressTasks.length} complete</span></div>
            <div className="milestone-list">
              {progressTasks.map((task, index) => {
                const done = completedTasks.includes(task.id);
                return <div className={`milestone-row ${done ? "milestone-done" : ""}`} key={task.id}><button className="milestone-check" aria-label={`Mark ${task.title} ${done ? "incomplete" : "complete"}`} onClick={() => setCompletedTasks((old) => done ? old.filter((id) => id !== task.id) : [...old, task.id])}>{done ? <CheckCheck size={18} /> : <span>{index + 1}</span>}</button><div className="milestone-copy"><strong>{task.title}</strong><p>{task.detail}</p></div><button className="milestone-action" onClick={() => task.action === "AI Assistant" ? onAskAssistant("Help me understand UAE visa and residency options based on my plans.") : onNavigate(task.action)}>{task.action === "AI Assistant" ? "Ask UMA" : "Open"} <ArrowUpRight size={14} /></button></div>;
              })}
            </div>
          </section>
        </>
      )}

      {page === "My Account" && (
        <section className="workspace-panel account-panel">
          <div className="workspace-panel-heading"><div><h2>Personal information</h2><p>These details are used to tailor your relocation checklist.</p></div><div className="account-avatar"><UserRound size={25} /></div></div>
          <form className="account-form" onSubmit={(event) => { event.preventDefault(); setProfileSaved(true); }}>
            <label>Full name<input value={profile.fullName} onChange={(e) => { setProfileSaved(false); setProfile({ ...profile, fullName: e.target.value }); }} placeholder="Your full name" /></label>
            <label>Email address<input type="email" value={profile.email} onChange={(e) => { setProfileSaved(false); setProfile({ ...profile, email: e.target.value }); }} placeholder="you@example.com" /></label>
            <label>Phone number<input value={profile.phone} onChange={(e) => { setProfileSaved(false); setProfile({ ...profile, phone: e.target.value }); }} placeholder="+971 ..." /></label>
            <label>Target emirate<select value={profile.emirate} onChange={(e) => { setProfileSaved(false); setProfile({ ...profile, emirate: e.target.value }); }}><option>Dubai</option><option>Abu Dhabi</option><option>Sharjah</option><option>Ajman</option><option>Ras Al Khaimah</option><option>Fujairah</option><option>Umm Al Quwain</option></select></label>
            <label>Expected arrival date<input type="date" value={profile.arrival} onChange={(e) => { setProfileSaved(false); setProfile({ ...profile, arrival: e.target.value }); }} /></label>
            <label>Main relocation goal<select value={profile.goal} onChange={(e) => { setProfileSaved(false); setProfile({ ...profile, goal: e.target.value }); }}><option>Work</option><option>Study</option><option>Family</option><option>Business</option><option>Freelance</option><option>General relocation</option></select></label>
            <div className="account-form-footer">{profileSaved && <span className="save-confirmation"><CheckCircle2 size={15} /> Profile saved in this session</span>}<button className="primary-button" type="submit"><Save size={15} /> Save profile</button></div>
          </form>
          <p className="workspace-note"><AlertCircle size={14} /> Demo profile: information is kept in the current page state only. Account authentication and secure profile storage are not connected.</p>
        </section>
      )}

      {page === "Settings" && (
        <section className="workspace-panel settings-panel">
          <div className="workspace-panel-heading"><div><h2>Preferences</h2><p>Choose how UMA communicates with you.</p></div><SlidersHorizontal size={22} className="muted-icon" /></div>
          <div className="settings-group"><h3>Language</h3><p>Choose the language for the dashboard and AI guidance.</p><div className="language-cards">{["EN", "AR", "RU"].map((lang) => <button key={lang} className={`language-card ${language === lang ? "selected" : ""}`} onClick={() => setLanguage(lang)}><Globe2 size={18} /><strong>{lang === "EN" ? "English" : lang === "AR" ? "العربية" : "Русский"}</strong><span>{language === lang ? "Selected" : "Select language"}</span></button>)}</div></div>
          <div className="settings-group"><h3>Notifications</h3><p>Control which reminders and updates you want to receive.</p>{([{ key: "email", title: "Email updates", detail: "Important updates about your relocation journey." }, { key: "reminders", title: "Task reminders", detail: "Reminders about documents and upcoming milestones." }, { key: "product", title: "Product announcements", detail: "News about new UMA features and improvements." }] as const).map((item) => <div className="setting-row" key={item.key}><div><strong>{item.title}</strong><span>{item.detail}</span></div><button type="button" role="switch" aria-checked={notifications[item.key]} className={`toggle-switch ${notifications[item.key] ? "on" : ""}`} onClick={() => setNotifications((old) => ({ ...old, [item.key]: !old[item.key] }))}><span /></button></div>)}</div>
          <p className="workspace-note"><AlertCircle size={14} /> Preferences are currently stored only while this page is open. Persistent account settings will be connected with authentication.</p>
        </section>
      )}

      {page === "Help & Support" && (
        <>
          <section className="support-hero-card"><div className="support-hero-icon"><CircleHelp size={25} /></div><div><h2>Need a hand with your move?</h2><p>Ask UMA for personalized guidance or browse the answers below.</p></div><button className="primary-button" onClick={() => onAskAssistant("I need help with my UAE relocation. Please help me identify the next steps.")}>Ask AI Assistant <ArrowRight size={15} /></button></section>
          <section className="workspace-panel faq-panel"><div className="workspace-panel-heading"><div><h2>Frequently asked questions</h2><p>General information to help you get started.</p></div></div>{[
            ["Where should I start with moving to the UAE?", "Start by clarifying your relocation goal, likely visa pathway, target emirate and expected arrival date. Then prepare the relevant documents and plan housing and employment steps."],
            ["Do I need a job offer before moving?", "It depends on your intended residency route. Many employment-based routes require an employer and work authorization. Other residency categories have different criteria."],
            ["Can UMA submit applications for me?", "No. The current MVP provides informational guidance and helps organize next steps. Applications and payments must be completed through the relevant official channels."],
            ["Are the housing and job listings live?", "No. Listings in this demo are illustrative sample data and are not live offers. Verify all details with the provider before making decisions."],
            ["Where can I verify visa requirements?", "Use the official ICP portal and UAE government portal. Requirements vary by visa category and may change, so check the authority responsible for your case."]
          ].map(([question, answer], index) => <div className="faq-item" key={question}><button onClick={() => setFaqOpen(faqOpen === index ? null : index)}><span>{question}</span><ChevronDown size={17} className={faqOpen === index ? "faq-chevron open" : "faq-chevron"} /></button>{faqOpen === index && <p>{answer}</p>}</div>)}</section>
          <div className="support-contact-grid"><div><Mail size={18} /><strong>Email support</strong><span>Support contact will be available after account services are connected.</span></div><div><Phone size={18} /><strong>Contact options</strong><span>For urgent immigration matters, contact the relevant UAE authority directly.</span></div></div>
        </>
      )}
    </div>
  );
}


function App() {
  const [activePage, setActivePage] = useState("Overview");
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState<ChatMessage[]>(loadChatHistory);
  const [lastFailedMessage, setLastFailedMessage] = useState("");
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [assistantOpen, setAssistantOpen] = useState(false);
  const [language, setLanguage] = useState("EN");
  const [isSending, setIsSending] = useState(false);
  const [apiError, setApiError] = useState<string | null>(null);

  useEffect(() => {
    try {
      window.localStorage.setItem(CHAT_STORAGE_KEY, JSON.stringify(messages));
    } catch (error) {
      console.warn("Unable to save UMA chat history:", error);
    }
  }, [messages]);

  const sendMessage = async (
    textOverride?: string,
    isRetry = false
  ) => {
    const trimmed = (textOverride ?? message).trim();

    if (!trimmed || isSending) return;

    if (!isRetry) {
      const userMessage: ChatMessage = {
        id: createMessageId(),
        role: "user",
        content: trimmed,
        createdAt: new Date().toISOString(),
      };

      setMessages((previous) => [...previous, userMessage]);
    }

    setMessage("");
    setApiError(null);
    setIsSending(true);

    try {
      const response = await fetch(API_ENDPOINT, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Accept: "application/json",
        },
        body: JSON.stringify({
          message: trimmed,
          language: getApiLanguage(language),
          target_emirate: "Dubai",
        }),
      });

      const responseData = await response
        .json()
        .catch(() => null);

      if (!response.ok) {
        const detail =
          responseData?.detail ??
          responseData?.message ??
          `Server error: ${response.status}`;

        throw new Error(
          typeof detail === "string"
            ? detail
            : JSON.stringify(detail)
        );
      }

      if (
        !responseData ||
        typeof responseData !== "object"
      ) {
        throw new Error(
          "The server returned an invalid response."
        );
      }

      const result =
        responseData as OrchestratorResponse;

      const assistantText =
        typeof result.message === "string"
          ? result.message
          : typeof result.agent_summary === "string"
            ? result.agent_summary
            : typeof result.summary === "string"
              ? result.summary
              : "Your request has been processed. Review the agent results below.";

      const assistantMessage: ChatMessage = {
        id: createMessageId(),
        role: "assistant",
        content: assistantText,
        response: result,
        createdAt: new Date().toISOString(),
      };

      setLastFailedMessage("");
      setMessages((previous) => [
        ...previous,
        assistantMessage,
      ]);
    } catch (error) {
      const errorMessage =
        error instanceof Error
          ? error.message
          : "Unable to connect to the migration assistant.";

      setApiError(errorMessage);
      setLastFailedMessage(trimmed);
    } finally {
      setIsSending(false);
    }
  };

  const selectTopic = (prompt: string) => {
    setMessage(prompt);
    setAssistantOpen(true);
    setActivePage("AI Assistant");
  };

  const openAssistant = () => {
    setAssistantOpen(true);
    setActivePage("AI Assistant");
    setMobileMenuOpen(false);
  };

  return (
    <div
      className={`app-shell ${
        assistantOpen ? "assistant-open" : "assistant-collapsed"
      } ${activePage === "AI Assistant" ? "assistant-page-active" : ""}`}
    >
      {mobileMenuOpen && (
        <button
          className="mobile-overlay"
          aria-label="Close navigation"
          onClick={() => setMobileMenuOpen(false)}
        />
      )}

      <aside
        className={`sidebar ${
          mobileMenuOpen ? "sidebar-open" : ""
        }`}
      >
        <div className="brand">
          <div className="brand-symbol">
            <BrandMark />
          </div>

          <div className="brand-text">
            <div className="brand-name">UMA</div>
            <div className="brand-caption">
              UAE MIGRATION ASSISTANT
            </div>
          </div>

          <button
            className="mobile-close"
            onClick={() => setMobileMenuOpen(false)}
            aria-label="Close menu"
          >
            <X size={20} />
          </button>
        </div>

        <div className="sidebar-section-label">
          WORKSPACE
        </div>

        <nav className="navigation">
          {navigation.map((item) => {
            const Icon = item.icon;

            return (
              <button
                key={item.label}
                className={`nav-item ${
                  activePage === item.label
                    ? "nav-item-active"
                    : ""
                }`}
                onClick={() => {
                  setActivePage(item.label);
                  setMobileMenuOpen(false);

                  if (item.label === "AI Assistant") {
                    setAssistantOpen(true);
                  } else {
                    // Keep the dashboard spacious when returning from the full assistant page.
                    setAssistantOpen(false);
                  }
                }}
              >
                <Icon size={19} strokeWidth={1.8} />
                <span>{item.label}</span>

                {item.label === "AI Assistant" && (
                  <span className="nav-new">AI</span>
                )}
              </button>
            );
          })}
        </nav>

        <div className="sidebar-divider" />

        <div className="sidebar-section-label">
          PREFERENCES
        </div>

        <button
          className={`nav-item ${
            activePage === "Settings"
              ? "nav-item-active"
              : ""
          }`}
          onClick={() => {
            setActivePage("Settings");
            setAssistantOpen(false);
            setMobileMenuOpen(false);
          }}
        >
          <Settings size={19} />
          <span>Settings</span>
        </button>

        <button
          className={`nav-item ${
            activePage === "Help & Support"
              ? "nav-item-active"
              : ""
          }`}
          onClick={() => {
            setActivePage("Help & Support");
            setAssistantOpen(false);
            setMobileMenuOpen(false);
          }}
        >
          <CircleHelp size={19} />
          <span>Help & Support</span>
        </button>

        <div className="sidebar-bottom">
          <div className="support-card">
            <div className="support-icon">
              <Sparkles size={18} />
            </div>

            <div className="support-title">
              Your journey matters
            </div>

            <p>
              We're here to make your move to the UAE easier.
            </p>

            <button onClick={openAssistant}>
              Talk to AI Assistant <ArrowRight size={14} />
            </button>
          </div>

          <button
            className={`profile profile-button ${activePage === "My Account" ? "profile-active" : ""}`}
            onClick={() => {
              setActivePage("My Account");
              setAssistantOpen(false);
              setMobileMenuOpen(false);
            }}
          >
            <div className="profile-avatar">U</div>
            <div className="profile-info">
              <strong>My Account</strong>
              <span>UAE Explorer</span>
            </div>
            <ChevronDown size={16} />
          </button>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div className="topbar-left">
            <button
              className="mobile-menu"
              onClick={() => setMobileMenuOpen(true)}
              aria-label="Open menu"
            >
              <Menu size={22} />
            </button>

            <div className="breadcrumb">
              UAE MIGRATION ASSISTANT <span>/</span>
              <strong>{activePage}</strong>
            </div>
          </div>

          <div className="topbar-actions">
            <div className="language-select">
              <Globe2 size={16} />

              <select
                value={language}
                onChange={(event) =>
                  setLanguage(event.target.value)
                }
                aria-label="Language"
              >
                <option value="EN">EN</option>
                <option value="AR">AR</option>
                <option value="RU">RU</option>
              </select>

              <ChevronDown size={13} />
            </div>

            <button
              className="icon-button"
              aria-label="Search"
            >
              <Search size={19} />
            </button>

            <button
              className="icon-button notification-button"
              aria-label="Notifications"
            >
              <Bell size={19} />
              <span />
            </button>

            <button className="topbar-avatar topbar-avatar-button" aria-label="Open account" onClick={() => setActivePage("My Account")}>U</button>
          </div>
        </header>

        {activePage === "Overview" ? (
        <div className="dashboard-content">
          <section className="welcome-banner">
            <div className="welcome-photo" />

            <div className="welcome-copy">
              <div className="eyebrow">
                <Sparkles size={14} />
                YOUR NEW BEGINNING
              </div>

              <h1>
                Welcome to your new life in the UAE!
              </h1>

              <p>
                Your journey starts here. Let's make your move
                to the Emirates simple, clear and stress-free.
              </p>

              <button
                className="primary-button"
                onClick={() =>
                  setActivePage("My Progress")
                }
              >
                Explore your journey <ArrowRight size={16} />
              </button>
            </div>

            <div className="welcome-location">
              <MapPin size={14} />
              UNITED ARAB EMIRATES
            </div>
          </section>

          <div className="section-heading progress-heading">
            <div>
              <h2>Your migration overview</h2>
              <p>
                Keep track of your relocation journey.
              </p>
            </div>

            <button
              className="text-button"
              onClick={() =>
                setActivePage("My Progress")
              }
            >
              View details <ArrowUpRight size={16} />
            </button>
          </div>

          <section className="overview-grid">
            <div className="card progress-card">
              <div className="card-topline">
                <div className="card-icon green-icon">
                  <Plane size={20} />
                </div>

                <span className="status-pill status-neutral">
                  Getting started
                </span>
              </div>

              <div className="metric-label">
                Migration progress
              </div>

              <div className="progress-value">
                0<span>%</span>
              </div>

              <div className="progress-track">
                <div className="progress-fill" />
              </div>

              <div className="card-footnote">
                Let's take the first step together
              </div>
            </div>

            <div className="card next-step-card">
              <div className="card-topline">
                <div className="card-icon gold-icon">
                  <ClipboardCheck size={20} />
                </div>

                <span className="status-pill status-gold">
                  Recommended
                </span>
              </div>

              <div className="metric-label">
                Your next step
              </div>

              <h3>Complete your migration profile</h3>

              <p>
                Tell us about your plans so we can prepare a
                personalized roadmap.
              </p>

              <button
                className="inline-link"
                onClick={() =>
                  setActivePage("My Progress")
                }
              >
                Complete profile <ArrowRight size={15} />
              </button>
            </div>

            <div className="card destination-card">
              <div className="card-topline">
                <div className="card-icon blue-icon">
                  <MapPin size={20} />
                </div>

                <span className="status-pill status-blue">
                  Your destination
                </span>
              </div>

              <div className="metric-label">
                Target emirate
              </div>

              <h3>Dubai, UAE</h3>

              <p>
                Your journey to one of the world's most dynamic
                cities starts here.
              </p>

              <div className="destination-meta">
                <Globe2 size={15} />
                United Arab Emirates
              </div>
            </div>
          </section>

          <section className="quick-section">
            <div className="section-heading">
              <div>
                <h2>Explore your journey</h2>
                <p>
                  Everything you need, all in one place.
                </p>
              </div>

              <span className="section-caption">
                QUICK ACTIONS
              </span>
            </div>

            <div className="quick-grid">
              {quickActions.map((action) => {
                const Icon = action.icon;

                return (
                  <button
                    className="card quick-card"
                    key={action.title}
                    onClick={() => {
                      setActivePage(action.page);
                      if (action.page === "AI Assistant") {
                        selectTopic(action.prompt);
                      } else {
                        setAssistantOpen(false);
                        setMessage(action.prompt);
                      }
                    }}
                  >
                    <div
                      className={`quick-icon ${action.color}`}
                    >
                      <Icon size={21} />
                    </div>

                    <div className="quick-card-copy">
                      <h3>{action.title}</h3>
                      <p>{action.description}</p>
                    </div>

                    <ArrowUpRight
                      className="quick-arrow"
                      size={17}
                    />
                  </button>
                );
              })}
            </div>
          </section>

          <section className="bottom-grid">
            <div className="card checklist-card">
              <div className="section-heading compact-heading">
                <div>
                  <h2>Your getting-started checklist</h2>
                  <p>
                    A few things to prepare for your move.
                  </p>
                </div>

                <ClipboardCheck
                  size={21}
                  className="muted-icon"
                />
              </div>

              <div className="checklist-item">
                <div className="check-icon">
                  <CheckCircle2 size={17} />
                </div>

                <div>
                  <strong>
                    Create your migration profile
                  </strong>
                  <span>Share your goals and plans</span>
                </div>

                <span className="task-label">To do</span>
              </div>

              <div className="checklist-item">
                <div className="check-icon">
                  <Clock3 size={17} />
                </div>

                <div>
                  <strong>Explore visa options</strong>
                  <span>
                    Understand possible residency pathways
                  </span>
                </div>

                <span className="task-label">
                  Upcoming
                </span>
              </div>

              <div className="checklist-item">
                <div className="check-icon">
                  <CalendarDays size={17} />
                </div>

                <div>
                  <strong>
                    Plan your relocation timeline
                  </strong>
                  <span>
                    Set your preferred moving date
                  </span>
                </div>

                <span className="task-label">
                  Upcoming
                </span>
              </div>
            </div>

            <div className="card insight-card">
              <div className="insight-top">
                <div className="insight-icon">
                  <Sparkles size={19} />
                </div>

                <span>UAE INSIGHT</span>
              </div>

              <h3>
                Every great journey begins with a plan.
              </h3>

              <p>
                Your relocation may involve residency,
                documents, housing and employment. UMA helps
                you organize each step.
              </p>

              <div className="insight-footer">
                <ShieldCheck size={16} />
                Guidance supported by official sources
              </div>
            </div>
          </section>

          <footer className="dashboard-footer">
            <span>
              © 2026 UMA · UAE Migration Assistant
            </span>
            <span>
              Built to make your UAE journey easier.
            </span>
          </footer>
        </div>
        ) : activePage !== "AI Assistant" ? (
          <WorkspacePage
            page={activePage}
            language={language}
            setLanguage={setLanguage}
            onNavigate={(nextPage) => setActivePage(nextPage)}
            onAskAssistant={selectTopic}
          />
        ) : null}
      </main>

      {assistantOpen && (
        <aside className="assistant-panel">
          <div className="assistant-header">
            <div className="assistant-heading">
              <div className="assistant-avatar">
                <Bot size={21} />
                <span className="online-dot" />
              </div>

              <div>
                <h2>AI Assistant</h2>
                <span>
                  <span className="online-text-dot" />
                  {isSending ? "Analyzing your request" : "Ready to help"}
                </span>
              </div>
            </div>

            <button
              className="icon-button assistant-toggle"
              onClick={() => setAssistantOpen(false)}
              aria-label="Collapse AI Assistant"
              title="Collapse AI Assistant"
            >
              <PanelRightClose size={19} />
            </button>
          </div>

          <div className="assistant-context">
            <Sparkles size={15} />
            <span>
              Your personal UAE relocation companion
            </span>
          </div>

          <div className="chat-content">
            <div className="chat-date">
              {messages.length > 0
                ? "YOUR CONVERSATION"
                : "YOUR JOURNEY STARTS HERE"}
            </div>

            <div className="assistant-message">
              <div className="message-avatar">
                <Bot size={17} />
              </div>

              <div className="message-bubble">
                <p>
                  Hello! 👋 Welcome to the UAE Migration
                  Assistant.
                </p>

                <p>
                  I'm here to help you navigate your move to
                  the Emirates. Whether it's your visa,
                  documents, housing or finding a job, we can
                  figure it out together.
                </p>

                <strong>
                  What would you like help with first?
                </strong>
              </div>
            </div>

            {messages.map((item) => (
              <div key={item.id}>
                {item.role === "user" ? (
                  <div className="user-message">
                    {item.content}
                    {item.createdAt && (
                      <span style={{
                        display: "block",
                        marginTop: "5px",
                        fontSize: "9px",
                        opacity: 0.65,
                        textAlign: "right",
                      }}>
                        {new Date(item.createdAt).toLocaleTimeString([], {
                          hour: "2-digit",
                          minute: "2-digit",
                        })}
                      </span>
                    )}
                  </div>
                ) : (
                  <div className="assistant-message">
                    <div className="message-avatar">
                      <Bot size={17} />
                    </div>

                    <div
                      className="message-bubble"
                      style={{ minWidth: 0, maxWidth: "100%" }}
                    >
                      <p>{item.content}</p>
                      {item.createdAt && (
                        <span style={{
                          display: "block",
                          marginTop: "5px",
                          color: "#94a3b8",
                          fontSize: "9px",
                        }}>
                          {new Date(item.createdAt).toLocaleTimeString([], {
                            hour: "2-digit",
                            minute: "2-digit",
                          })}
                        </span>
                      )}

                      {item.response &&
                        collectClarificationQuestions(item.response).length > 0 && (
                          <div style={{
                            marginTop: "12px",
                            padding: "11px 12px",
                            borderRadius: "10px",
                            background: "#fbf7ed",
                            border: "1px solid #eadfc8",
                            color: "#76591f",
                            fontSize: "12px",
                            lineHeight: 1.5,
                          }}>
                            <strong>A few details would help</strong>
                            <ul style={{ margin: "7px 0 0", paddingLeft: "18px" }}>
                              {collectClarificationQuestions(item.response).map(
                                (question, index) => (
                                  <li key={`${item.id}-question-${index}`}>
                                    {question}
                                  </li>
                                )
                              )}
                            </ul>
                            <p style={{ margin: "8px 0 0" }}>
                              Reply in the message box below and the assistant will
                              process your answer.
                            </p>
                          </div>
                        )}

                      {item.response && (
                        <AgentResults
                          response={item.response}
                        />
                      )}
                    </div>
                  </div>
                )}
              </div>
            ))}

            {isSending && (
              <div className="assistant-message">
                <div className="message-avatar">
                  <Bot size={17} />
                </div>

                <div className="message-bubble">
                  <div
                    style={{
                      display: "flex",
                      alignItems: "center",
                      gap: "8px",
                      color: "#64748b",
                      fontSize: "12px",
                    }}
                  >
                    <LoaderCircle
                      size={16}
                      className="loading-spinner"
                    />
                    AI agents are analyzing your request...
                  </div>
                </div>
              </div>
            )}

            {apiError && (
              <div
                style={{
                  display: "flex",
                  alignItems: "flex-start",
                  gap: "8px",
                  padding: "11px",
                  marginTop: "12px",
                  borderRadius: "10px",
                  background: "#fff1f2",
                  color: "#c8102e",
                  fontSize: "12px",
                  lineHeight: 1.5,
                }}
              >
                <AlertCircle
                  size={16}
                  style={{ flexShrink: 0 }}
                />
                <div>
                  <strong>Unable to process your request</strong>
                  <p style={{ margin: "4px 0 0" }}>
                    {apiError}
                  </p>
                  {lastFailedMessage && (
                    <button
                      type="button"
                      onClick={() => void sendMessage(lastFailedMessage, true)}
                      disabled={isSending}
                      style={{
                        display: "inline-flex",
                        alignItems: "center",
                        gap: "6px",
                        marginTop: "9px",
                        padding: "7px 11px",
                        border: "1px solid #e8aab3",
                        borderRadius: "8px",
                        background: "#ffffff",
                        color: "#a20d28",
                        font: "inherit",
                        fontWeight: 600,
                        cursor: isSending ? "not-allowed" : "pointer",
                      }}
                    >
                      <ArrowRight size={13} />
                      Retry
                    </button>
                  )}
                </div>
              </div>
            )}

            {messages.length > 0 && !isSending && !apiError && (
              <div className="connection-notice">
                <Check size={14} />
                Connected to the migration assistant API.
              </div>
            )}
          </div>

          <div className="suggestion-area">
            <span className="suggestion-label">
              SUGGESTED TOPICS
            </span>

            <button
              onClick={() =>
                selectTopic(
                  "I need help understanding UAE visa options."
                )
              }
            >
              <ShieldCheck size={15} />
              Visa options
            </button>

            <button
              onClick={() =>
                selectTopic(
                  "I want to find housing in Dubai."
                )
              }
            >
              <House size={15} />
              Finding housing
            </button>

            <button
              onClick={() =>
                selectTopic(
                  "I need help finding a job in the UAE."
                )
              }
            >
              <BriefcaseBusiness size={15} />
              Employment
            </button>
          </div>

          <div className="chat-input-area">
            <form
              className="chat-input-wrap"
              onSubmit={(event) => {
                event.preventDefault();
                void sendMessage();
              }}
            >
              <input
                value={message}
                onChange={(event) =>
                  setMessage(event.target.value)
                }
                placeholder="Ask me anything..."
                aria-label="Message AI Assistant"
                disabled={isSending}
              />

              <button
                className="send-button"
                type="submit"
                disabled={!message.trim() || isSending}
                aria-label="Send message"
              >
                {isSending ? (
                  <LoaderCircle
                    size={17}
                    className="loading-spinner"
                  />
                ) : (
                  <Send size={17} />
                )}
              </button>
            </form>

            <p className="chat-disclaimer">
              AI guidance is informational and does not
              replace official advice.
            </p>
          </div>
        </aside>
      )}

      {!assistantOpen && (
        <button
          className="assistant-reopen"
          onClick={() => setAssistantOpen(true)}
          aria-label="Open AI Assistant"
          title="Open AI Assistant"
        >
          <Bot size={23} />
          <span>UMA AI</span>
          <ChevronRight size={15} />
        </button>
      )}
    </div>
  );
}

export default App;
