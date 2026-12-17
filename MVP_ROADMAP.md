# AI Migration Assistant --- UAE

## MVP Roadmap and Definition of Done

**Status:** Competition working draft \| **Version:** 0.1 \| **Date:**
26 November 2026\
**Starting maturity:** Concept and proposed architecture stage

## 1. Roadmap principles

The strategy is a hybrid platform: build a usable dashboard and a
genuinely working AI agent together, while limiting the first release to
a testable end-to-end journey.

-   Build in small, verifiable increments.
-   Keep implementation aligned with the Competition Summary Report &
    Solution Brief.
-   Do not describe planned capabilities as implemented.
-   Prioritize Dubai for detailed source coverage while designing for
    all seven emirates.
-   Prefer a narrow, reliable workflow over broad but unverified
    coverage.
-   Change status only when supported by code, tests, screenshots or
    reproducible demo evidence.
-   Require explicit user approval before consequential external
    actions.

## 2. MVP target

A newcomer planning a move to Dubai should be able to open the
application, describe a goal, answer necessary follow-up questions,
receive a personalized source-linked plan, review next steps and
document categories, save the plan, update task statuses and return to
the assistant with plan context preserved.

The architecture should represent all specialist domains, even if some
initially provide constrained navigation and checklist functions rather
than deep integrations.

## 3. Delivery phases

**Delivery model update:** Dashboard and backend are developed in parallel. The hybrid UI is not postponed until the agent is complete: build navigation, dashboard shell, plan/task views and assistant panel against a mock API first, then connect real endpoints incrementally. Backend contracts and frontend components evolve together.

### Phase 0 --- Product and technical baseline

**Objective:** Convert the competition concept into an
implementation-ready specification.

Work: - approve PRD, architecture, roadmap and data/security
documents; - define first Dubai newcomer journeys and supported guidance
boundaries; - establish source quality and citation rules; - define
repository conventions and development environments; - create
requirements-to-tests traceability.

Deliverables: approved working documents, repository skeleton, initial
backlog and source registry specification.

**Exit criteria:** MVP journey is bounded; every P0 requirement has a
verification method; open decisions are recorded; concept-stage status
is accurate.

### Phase 1A --- Hybrid dashboard shell (parallel with backend)

**Objective:** Make the product visible and testable early.

Work: implement the left navigation, central workspace, persistent right-side assistant panel, responsive layout, shared design tokens, empty/loading/error states and mock data for the Dubai newcomer journey.

Deliverables: navigable React/TypeScript dashboard, reusable layout components, mock API adapter and a clickable demo flow.

**Exit criteria:** All agreed MVP areas are navigable; the assistant panel and central plan view work together; mock data is clearly labelled and no mock result is represented as live government data.

### Phase 1B --- Backend and data foundation (parallel with dashboard)

**Objective:** Build the application foundation.

Work: - create FastAPI application and versioned API structure; -
configure PostgreSQL and schema migrations; - define user/profile,
assessment, session, plan, task and source models; - implement request
validation and structured errors; - establish
authentication/authorization approach; - add health endpoint and
configuration management; - test core models and API behavior.

Deliverables: running backend, database schema/migrations, API baseline,
`.env.example`, backend tests.

**Exit criteria:** App starts reproducibly; migrations run; invalid
requests return controlled errors; user data access is scoped and
tested; secrets are not committed.

### Phase 2 --- Official knowledge and retrieval foundation

**Objective:** Establish a small, reliable Dubai-first source set.

Work: - identify relevant official federal and Dubai authority
sources; - record owner, URL, topic, emirate scope, source type and
retrieval date; - verify access method and terms; - build permitted
retrieval adapters; - normalize retrieved content into evidence
records; - handle stale, unavailable and conflicting sources; - test
citations and attribution.

Deliverables: approved initial source registry, retrieval service,
source metadata model and evaluation tests.

**Exit criteria:** Material claims can be linked to source records;
source name/URL and retrieval date are returned; unavailable/conflicting
sources are flagged; no unsupported government API integration is
claimed.

### Phase 3 --- AI orchestrator and first specialist capabilities

**Objective:** Implement the working AI core.

Work: - select/configure an LLM provider after evaluation; - implement
intent classification and context handling; - implement typed and
validated tool schemas; - implement focused clarification; - implement
Residency & Visa, Documents and Government Services capabilities; -
implement constrained Housing guidance; - add source-grounded response
assembly; - record tool execution outcomes.

Deliverables: working orchestrator, first specialist capabilities,
tool-call tests and source-grounded response format.

**Exit criteria:** Supported requests route correctly; missing facts
trigger clarification or a stated limitation; material claims have
source references where available; tool failures never become fabricated
success.

### Phase 4 --- Personalized planning and progress engine

**Objective:** Turn guidance into a user-controlled roadmap.

Work: - define plan/task schemas; - implement task status transitions; -
represent verified dependencies; - attach source links to tasks; - save
and retrieve plans; - let users update progress; - refresh plans after
user changes without silently overwriting progress.

Deliverables: planning service, task APIs, progress tracking and
dashboard data contract.

**Exit criteria:** Tasks persist for authorized user; status updates
work; dashboard and assistant show consistent state; deadlines are not
invented; refresh preserves user-entered progress.

### Phase 5 --- Frontend dashboard and integration

**Objective:** Deliver the hybrid user experience.

Work: - implement the supplied design direction; - build navigation and
dashboard overview; - build AI assistant panel; - build migration
roadmap, task and document checklist views; - display source links and
update dates; - connect frontend to backend APIs; - implement loading,
empty, error and offline states; - add responsive layout and basic
accessibility.

Deliverables: functional web dashboard, integrated assistant, connected
roadmap/progress tracker and UI tests.

**Exit criteria:** User completes supported demo without developer
tools; assistant and dashboard stay synchronized; links work; errors are
understandable; live results are not replaced by hardcoded claims.

### Phase 6 --- Additional specialist coverage

**Objective:** Implement remaining domains at documented depth.

Work: add Employment, Healthcare, Finance & Settlement and Everyday
Settlement capabilities; expand verified source coverage; define
escalation for unsupported/high-impact cases.

Deliverables: all eight capability interfaces represented, expanded
source registry and capability tests.

**Exit criteria:** Each capability has input/output contract; boundaries
are respected; sourced claims are traceable; unsupported requests are
handled safely; depth is documented honestly.

### Phase 7 --- Testing, privacy, security and evaluation

**Objective:** Establish evidence that the prototype works as described
and handles data responsibly.

Work: - unit, integration and end-to-end tests; - evaluate source
correctness and unsupported-claim rate; - test authorization and
cross-user isolation; - review secrets, logs and error responses; - test
consent and deletion behavior where implemented; - conduct usability
tests with representative users; - obtain native-speaker review before
claiming Arabic/Russian readiness; - document unresolved risks.

Deliverables: test report, security/privacy review, source evaluation,
usability findings and issue register.

**Exit criteria:** Core journey passes reproducibly; no known critical
authorization flaw remains open for demo; source correctness is measured
on a defined set; limitations are visible; evidence matches submitted
build.

### Phase 8 --- Competition demonstration and submission

**Objective:** Prepare a truthful, reproducible competition package.

Work: - prepare English pitch deck; - record demo from actual running
build; - prepare architecture and user journey diagrams; - update
Summary Report and Solution Brief; - update Submission Checklist; -
verify applicant details, category and current deadline in official
portal; - check third-party licences and attributions; - remove secrets
and personal data from materials; - rehearse live demo.

Deliverables: working demo environment, pitch deck, demo video, updated
solution brief and evidence register.

**Exit criteria:** Demo is reproducible; claims match current build;
screenshots come from actual application; third-party resources are
attributed; current portal requirements are checked.

## 4. MVP scope matrix

  ---------------------------------------------------------------------------
  Product area            First MVP depth         Later expansion
  ----------------------- ----------------------- ---------------------------
  Dashboard               Functional overview,    Richer
                          next step, tasks,       personalization/analytics
                          progress                

  AI Assistant            Contextual chat and     More advanced workflows
                          tool calling            

  Orchestrator            Routing, clarification, Complex
                          consolidation           delegation/evaluation

  Residency & Visa        Dubai-first             Wider emirate/pathway
                          official-source         coverage
                          guidance                

  Documents               Checklists and          Secure document processing
                          missing-information     after review
                          flags                   

  Government Services     Official service        Verified integrations if
                          navigation              permitted

  Housing                 Research and setup      Provider integrations if
                          guidance                justified

  Employment              Basic source-backed     Deeper workflow support
                          navigation              

  Healthcare              Authoritative           Wider emirate coverage
                          information navigation  

  Finance & Settlement    General planning        Optional tools with advice
                          structure               boundaries

  Everyday Settlement     Practical checklists    Broader service discovery

  Progress Tracker        User-controlled task    Consent-based
                          statuses                reminders/calendar

  Languages               English                 Arabic and Russian after
                                                  review

  Geography               Detailed Dubai source   Verified expansion to other
                          set                     emirates
  ---------------------------------------------------------------------------

## 5. End-to-end demonstration scenario

**User request:** "I'm planning to move to Dubai. I haven't decided on
accommodation yet, and I need help understanding the residency process
and what I should prepare."

Expected flow: 1. User starts assessment. 2. Assistant asks necessary
questions, such as relevant residency context and arrival stage. 3.
Orchestrator selects relevant specialist capabilities. 4. Source layer
retrieves applicable official information from approved registry. 5.
Assistant explains known facts, uncertainties and details needing
verification. 6. Planning engine creates ordered, source-linked tasks.
7. Dashboard displays plan, next steps and document checklist. 8. User
updates task status. 9. Assistant uses updated plan context in
follow-up.

Demo must use the real running build. Any simulated external service
response must be clearly labelled as a simulation.

## 6. Release gates

  -----------------------------------------------------------------------
  Gate                                Required evidence
  ----------------------------------- -----------------------------------
  Code complete                       Reviewed code in repository

  API complete                        Working endpoint and API test

  Agent complete                      Tool-routing test and
                                      representative scenario

  Retrieval complete                  Source record, retrieval test and
                                      citation verification

  Dashboard complete                  Screenshot/video from actual build
                                      and UI test

  Security control complete           Implemented control and test/review
                                      evidence

  MVP complete                        Reproducible end-to-end journey and
                                      test report

  Competition-ready                   Demo, deck, evidence register and
                                      verified requirements
  -----------------------------------------------------------------------

## 7. Initial project status register --- 26 November 2026

  Item                          Status
  ----------------------------- ------------------------------------------
  Product concept               Defined in competition working draft
  Target audience               Defined: migrants and newcomers
  Geography                     Defined: all seven emirates, Dubai first
  Hybrid platform direction     Approved
  PRD                           Draft prepared
  Architecture                  Proposed
  Backend implementation        Not evidenced in project record
  Frontend implementation       Not evidenced in project record
  Working AI orchestrator       Not evidenced in project record
  Government integrations       Not implemented/verified
  User research                 Not yet evidenced
  Security/privacy validation   Not yet completed/evidenced
  Competition demo              Not yet recorded

## 8. Schedule and scope risks

-   Broad UAE coverage may exceed MVP capacity: mitigate with
    Dubai-first sources.
-   Source changes may invalidate guidance: use verification dates and
    re-checks.
-   Agent complexity may delay first journey: start with central
    orchestrator and constrained capabilities.
-   UI polish may distract from agent functionality: develop both
    against agreed API contracts.
-   Security may be left too late: define data/access controls before
    real user data.
-   Competition deadlines may change: verify official participant portal
    before submission.

------------------------------------------------------------------------

**Status note:** This is a proposed delivery plan. Phase completion
requires current implementation and test evidence.
