# AI Migration Assistant --- UAE

## Product Requirements Document (PRD)

**Status:** Competition working draft \| **Version:** 0.1 \| **Date:**
26 November 2026\
**Maturity:** Concept and proposed architecture stage\
**Applicant model:** Individual applicant\
**Geography:** All seven UAE emirates; Dubai is the first detailed
implementation region\
**Primary language:** English \| **Planned additional languages:**
Arabic and Russian

## 1. Product overview

AI Migration Assistant --- UAE is a proposed hybrid digital platform
combining a user-facing migration dashboard with a multi-agent AI
assistant. It is intended to help migrants and newcomers understand and
navigate practical settlement steps in the United Arab Emirates.

The product is for people with different backgrounds and circumstances,
not only employees, students, families, entrepreneurs or investors. It
should identify the user's situation before presenting pathway-specific
guidance and must not assume that one migration route applies to
everyone.

The initial detailed implementation focuses on Dubai. The architecture
is intended to support all seven emirates through modular authority,
service and knowledge-source configurations.

**Status boundary:** This PRD describes planned requirements. It does
not claim that the application, agents, integrations, workflows,
security controls or validation activities have already been
implemented.

## 2. Problem

Moving to a new country involves connected decisions and administrative
processes. Information is distributed across government portals, service
providers and private sources. Requirements may vary by personal
circumstances, emirate, residency route, sponsor, employer and time.

Newcomers may struggle to determine what applies to them, what to do
first, which tasks depend on others, which documents may be needed,
which authority is responsible and whether information is current.

The product coordinates information into a personalized, ordered,
source-linked settlement plan.

## 3. Vision and value proposition

**Vision:** Make settling in the UAE easier to understand and manage
through one coordinated, multilingual, source-aware AI experience.

**Value proposition:** Translate a broad goal such as "prepare to move
to Dubai" into a personalized plan; identify missing information;
explain relevant steps in plain language; link to authoritative sources;
and let users track progress.

This is a value hypothesis to validate through user research and
task-based testing, not a proven market outcome.

## 4. Goals and boundaries

### MVP goals

1.  Provide a functional newcomer dashboard.
2.  Collect only information needed for the user's stated goal.
3.  Use a central orchestrator to interpret requests and coordinate
    specialist capabilities.
4.  Generate personalized, ordered checklists and plans.
5.  Provide source-linked guidance from an initial curated set of
    official UAE sources.
6.  Identify missing information and communicate uncertainty.
7.  Let users save and update tasks in a user-controlled progress
    tracker.
8.  Demonstrate a reproducible end-to-end journey.

### Out of scope for the initial MVP

-   Making immigration, legal, medical or financial decisions for users.
-   Guaranteeing eligibility, approval, processing times or government
    outcomes.
-   Submitting applications, signing documents, paying fees or
    contacting authorities automatically.
-   Claiming direct government API integrations unless access and
    permission are verified.
-   Storing passport or identity-document images by default.
-   Equally deep production coverage of all seven emirates at launch.
-   Claiming all specialist domains are independent production-grade
    agents with live integrations.
-   Claiming unverified commercial partnerships, revenue or user
    numbers.

## 5. Target users and market

**Primary users:** Migrants and newcomers planning to move to, or
recently arrived in, the UAE.

**Geography:** Abu Dhabi, Dubai, Sharjah, Ajman, Ras Al Khaimah,
Fujairah and Umm Al Quwain. Dubai is the first detailed implementation
region.

**Languages:** English for the competition version and initial
experience. Arabic and Russian are planned. Localization must preserve
official meaning and terminology.

**Potential scenarios:** planning before arrival; recently arrived;
already living in the UAE; employment; family relocation; study;
freelancing or entrepreneurship; investment or longer-term residency
exploration; and other circumstances not captured by preset categories.
These are scenario types, not assumptions about eligibility.

## 6. Core user journey

1.  **Intake:** User provides goal, intended/current emirate, arrival
    stage and relevant non-sensitive circumstances.
2.  **Assessment:** Orchestrator identifies known facts, unknowns and
    necessary follow-up questions.
3.  **Planning:** Specialist capabilities assemble an ordered checklist
    and timeline where reliable timing information exists.
4.  **Guidance:** System explains steps in plain language and links to
    relevant official authorities or services.
5.  **Document readiness:** Document capability identifies likely
    document categories and missing information, subject to source
    verification.
6.  **Progress:** User marks tasks complete, revisits the plan and
    requests updates when circumstances change.
7.  **Escalation:** Ambiguous, high-impact or legally sensitive
    questions are referred to the relevant authority or qualified
    professional.

## 7. Functional requirements

Priority: **P0** = required for first end-to-end MVP; **P1** = next
increment; **P2** = later enhancement.

### 7.1 Intake and profile

  ----------------------------------------------------------------------------
  ID                Requirement        Priority          Acceptance criteria
  ----------------- ------------------ ----------------- ---------------------
  FR-001            Start a migration  P0                User can begin
                    assessment.                          without irrelevant
                                                         fields.

  FR-002            Capture            P0                Values are available
                    intended/current                     to planning workflow.
                    emirate and                          
                    arrival stage.                       

  FR-003            Ask follow-ups     P0                Questions are
                    only when answers                    relevant and minimize
                    materially affect                    sensitive data.
                    guidance.                            

  FR-004            Distinguish        P0                Plan labels
                    user-provided                        missing/unconfirmed
                    facts from                           information.
                    assumptions and                      
                    unknowns.                            

  FR-005            Allow user to      P1                Changes can be saved
                    review and correct                   and used to refresh a
                    profile.                             plan.
  ----------------------------------------------------------------------------

### 7.2 AI assistant and orchestration

  ------------------------------------------------------------------------
  ID                Requirement        Priority          Acceptance
                                                         criteria
  ----------------- ------------------ ----------------- -----------------
  FR-010            Provide contextual P0                English response
                    AI chat.                             uses relevant
                                                         session context.

  FR-011            Classify requests  P0                Test trace
                    and select                           records selected
                    specialist                           capability and
                    capabilities.                        rationale.

  FR-012            Preserve relevant  P0                User need not
                    conversation and                     repeat known
                    plan context.                        information.

  FR-013            Identify missing   P0                Ask clarification
                    information before                   or state
                    pathway-specific                     limitation.
                    guidance.                            

  FR-014            Distinguish        P0                Material sourced
                    sourced facts,                       claims are
                    explanations and                     traceable.
                    recommendations.                     

  FR-015            Never claim an     P0                No fabricated
                    external action                      submission,
                    succeeded without                    payment or
                    confirmation.                        government
                                                         status.
  ------------------------------------------------------------------------

### 7.3 Migration plan and tasks

  -----------------------------------------------------------------------
  ID                Requirement       Priority          Acceptance
                                                        criteria
  ----------------- ----------------- ----------------- -----------------
  FR-020            Generate a        P0                Tasks match goal
                    personalized                        and known
                    checklist.                          circumstances.

  FR-021            Support not       P0                User can update
                    started, in                         status.
                    progress,                           
                    completed and                       
                    needs review                        
                    statuses.                           

  FR-022            Attach            P0                Task shows source
                    explanatory notes                   and verification
                    and source links.                   date when
                                                        available.

  FR-023            Represent         P1                Dependencies are
                    verified task                       shown only when
                    dependencies.                       supported.

  FR-024            Refresh plans     P1                Affected tasks
                    after user                          are identified;
                    changes.                            progress is not
                                                        silently
                                                        overwritten.

  FR-025            Do not invent     P0                Dates are sourced
                    deadlines.                          or user-entered
                                                        only.
  -----------------------------------------------------------------------

### 7.4 Specialist capability scope

  -----------------------------------------------------------------------
  Capability              MVP responsibility      Priority
  ----------------------- ----------------------- -----------------------
  Residency & Visa        Retrieve and explain    P0
                          relevant official       
                          information; identify   
                          missing facts.          

  Documents               Source-aware checklists P0
                          and missing-information 
                          flags.                  

  Government Services     Route users to relevant P0
                          federal/emirate         
                          authority pages.        

  Housing                 Housing research and    P0
                          setup guidance with     
                          relevant sources.       

  Employment              General                 P1
                          employment-process      
                          navigation.             

  Healthcare              Navigate authoritative  P1
                          healthcare/insurance    
                          information.            

  Finance & Settlement    General settlement and  P1
                          cost-planning           
                          structure; no           
                          individualized          
                          financial advice.       

  Everyday Settlement     Practical orientation   P1
                          and service checklists. 
  -----------------------------------------------------------------------

All eight domains should have architectural interfaces. Some may
initially be constrained workflows or tool-backed modules rather than
autonomous agents.

### 7.5 Sources, dashboard and progress

  --------------------------------------------------------------------------------
  ID                Requirement              Priority          Acceptance criteria
  ----------------- ------------------------ ----------------- -------------------
  FR-030            Support material         P0                Source name and
                    administrative claims                      link are returned.
                    with source references                     
                    where available.                           

  FR-031            Record                   P0                Source metadata
                    retrieval/verification                     includes
                    dates.                                     timestamp/date.

  FR-032            Distinguish official     P0                Source type is
                    from secondary sources.                    stored and exposed
                                                               where useful.

  FR-033            Flag conflicting or      P0                Assistant
                    outdated information.                      communicates
                                                               uncertainty.

  FR-034            Prioritize relevant      P0                Approved initial
                    official UAE sources.                      source registry
                                                               exists.

  FR-040            Show migration overview  P0                Dashboard displays
                    and current plan.                          plan and progress.

  FR-041            Show next recommended    P0                Next-step card
                    tasks.                                     links to a task.

  FR-042            Provide access to AI     P0                User can continue
                    assistant.                                 journey in chat.

  FR-043            Allow user to            P0                Changes persist for
                    view/update tasks.                         authorized user.

  FR-044            Show document checklist  P1                Categories and
                    status.                                    user-controlled
                                                               status visible.

  FR-045            Support configurable     P1                User can
                    reminders after consent                    configure/disable
                    and implementation.                        reminders.
  --------------------------------------------------------------------------------

## 8. Non-functional requirements

-   **Usability:** Newcomers can understand the next suggested step
    without knowing UAE administrative structures.
-   **Traceability:** Source-backed claims are traceable to source
    records and retrieval dates.
-   **Reliability:** Retrieval/model failures do not produce fabricated
    results.
-   **Security:** Authentication, authorization, encryption and secure
    configuration are required before real-user deployment.
-   **Privacy:** Collect only data necessary for the requested function.
-   **Accessibility:** Readable contrast, keyboard navigation and
    responsive layouts.
-   **Maintainability:** Country, emirate, authority and source
    configuration are modular.
-   **Extensibility:** Additional emirates, languages and capabilities
    can be added without rewriting the orchestrator.

## 9. Dashboard information architecture

Proposed navigation: Dashboard; AI Assistant; My Documents; Visa &
Residency; Find Housing; Government Services; My Progress; Settings;
Help & Support.

Dashboard components: welcome/journey summary; progress indicator; next
recommended step; quick actions; task overview; source-aware information
card; persistent AI assistant access.

Visual direction follows the supplied reference: dark navy sidebar,
light blue/white workspace, clear cards, restrained blue accents and
dedicated assistant panel. This is a design direction, not evidence of
an implemented UI.

## 10. Validation and success measures

No results are claimed as achieved. Proposed validation:

  -----------------------------------------------------------------------
  Hypothesis              Method                  Measure
  ----------------------- ----------------------- -----------------------
  Users struggle to       Task-based usability    Task completion; time
  identify next step.     tests.                  to identify next step.

  Coordinated plan        Compare prototype with  User-reported clarity;
  improves clarity.       self-guided process.    missed-step rate.

  Citations improve       Expert review of        Source correctness;
  trust.                  answers.                unsupported-claim rate.

  Clarification improves  Scenario tests with     Relevant-question rate;
  relevance.              varied profiles.        correction rate.

  Localization improves   Native-speaker review   Comprehension and task
  accessibility.          and user testing.       success.
  -----------------------------------------------------------------------

## 11. Risks and mitigations

  -----------------------------------------------------------------------
  Risk                                Mitigation
  ----------------------------------- -----------------------------------
  Requirements change.                Record source dates; re-verify and
                                      flag stale content.

  Rules vary by emirate/circumstance. Capture relevant context; separate
                                      federal and emirate-specific
                                      sources.

  LLM makes unsupported claims.       Retrieval grounding, uncertainty
                                      labels and tests.

  User mistakes guidance for legal    Clear boundaries, escalation and
  advice.                             authority links.

  Personal data is exposed.           Minimize data; consent, access
                                      controls, encryption and retention
                                      limits.

  Scope becomes too large.            Dubai-first end-to-end journey;
                                      expand incrementally.
  -----------------------------------------------------------------------

## 12. MVP Definition of Done

The MVP is demonstrable when: 1. User completes intake for a supported
scenario. 2. Orchestrator interprets the request and selects relevant
capabilities. 3. System retrieves information from the curated initial
official-source set. 4. Assistant generates a personalized plan and
identifies unknowns. 5. User views and updates tasks in the dashboard.
6. Assistant and dashboard show consistent plan state. 7. Material
sourced claims show references and retrieval/verification dates. 8.
Errors, missing sources and uncertainty are handled transparently. 9.
Automated tests cover core API, planning and source handling. 10. A
reproducible end-to-end demo runs from the actual application.

## 13. Open decisions

Final LLM provider/model and hosting; authentication approach; exact
Dubai journeys and source list; permitted external APIs; reminder
mechanism; retention/deletion periods; localization process; and
legal/security review requirements remain to be selected and tested.

------------------------------------------------------------------------

**Status note:** This PRD is a planning document. Requirements are
targets, not statements of implemented functionality.
