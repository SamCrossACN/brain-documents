# Detailed Design

# **🎯 TL;DR**

\[Summarise what is being built, why it matters, the major components in scope, the delivery shape, and what this design is expected to make clear before Build begins.\]

**Problem Statement & Business Driver**

\[Describe the customer, business, or platform problem this design addresses.\]

**Success Metrics**

- \[Metric 1\]
- \[Metric 2\]
- \[Metric 3\]

**Constraints**

- \[Constraint 1\]
- \[Constraint 2\]
- \[Constraint 3\]

# ✂️ Migration & Cutover Strategy

\[Reference the agreed program migration and cutover approach. Explain only what this design must do to support that strategy.\]

| Cutover Consideration | Approach | Design Impact |
| --- | --- | --- |
| \[Traffic migration / feature flag / dark launch\] | \[Add details\] | \[Add details\] |
| \[Rollback approach\] | \[Add details\] | \[Add details\] |

# 👓 Scope & Boundaries

## Design Considerations & Assumptions

| Topic | Rationale | Description / Details |
| --- | --- | --- |
| \[In scope item\] | \[Why included\] | \[Add details\] |
| \[Out of scope item / assumption\] | \[Why excluded / assumed\] | \[Add details\] |

## E2E Coverage Map

\[Use this section to make sure the design covers the full end-to-end flow across domains, channels, and supporting services.\]

| Area | Component / Domain | Role in E2E Flow | Impact Type | Owning Team | Detailed Design Section Reference |
| --- | --- | --- | --- | --- | --- |
| \[Channel\] | \[Component\] | \[What it does in the overall flow\] | \[New / Change / No Change\] | \[Add team\] | \[Add section link\] |
| \[Service / Integration / Data / Ops\] | \[Component\] | \[What it does in the overall flow\] | \[New / Change / No Change\] | \[Add team\] | \[Add section link\] |

## Component Boundaries by Type

| Component Type | Included Components | Boundary Notes | Notable Exclusions |
| --- | --- | --- | --- |
| Channel | \[Web / App / SPA / BFF / GQL\] | \[Add details\] | \[Add details\] |
| Domain / Service / Integration / Platform | \[Add details\] | \[Add details\] | \[Add details\] |

# 🗼 High Level Design Reference

| Name | Driver / Owner | Reference Link |
| --- | --- | --- |
| \[HLD / Solution Overview / PRD / NFR / UX\] | \[Owner\] | [\[Insert link\]](https://example.com) |
| \[Related design artefact\] | \[Owner\] | [\[Insert link\]](https://example.com) |

# 🖇️ Requirement Coverage – Detailed Requirements

This Detailed Design page uses Jira as the source of truth for detailed requirements. Each epic and its acceptance criteria must be reviewed to confirm whether the design fully addresses the stated requirement. Where acceptance criteria are not covered, partially covered, or require further clarification, document the gap and link it to an action, design decision, or follow-up item.

## Coverage Status Definitions

<table>
<colgroup><col style="width:161px"><col></colgroup>
<thead>
<tr><th data-colwidth="161">Status</th><th>Meaning</th></tr>
</thead>
<tbody>
<tr><th data-colwidth="161">Covered</th><td>The design explicitly addresses the requirement and relevant acceptance criteria.</td></tr>
<tr><th data-colwidth="161">Partially Covered</th><td>The design addresses part of the requirement, but further detail, clarification, or decision is needed.</td></tr>
</tbody>
</table>

| Detailed Requirement (Jira Epic) | Associated HLD Component(s) | Covered in Detailed Design? | Gap / Action Required | Owner |
| --- | --- | --- | --- | --- |
| \[Epic\] | \[Components\] | \[Covered / Partially Covered / Not Covered / N/A\] | \[Add details\] | \[Add owner\] |
| \[Epic\] | \[Components\] | \[Covered / Partially Covered / Not Covered / N/A\] | \[Add details\] | \[Add owner\] |

# 🧱 E2E Delivery Decomposition

\[This section is added for end-to-end programs. Use it to break the design into manageable building blocks without losing the full-system view.\]

## End-to-End User / System Journeys in Scope

| Journey | Trigger | Participating Components | Outcome | Failure Sensitivity |
| --- | --- | --- | --- | --- |
| \[Journey name\] | \[What starts it\] | \[List components\] | \[Expected result\] | \[High / Medium / Low\] |
| \[Journey name\] | \[What starts it\] | \[List components\] | \[Expected result\] | \[High / Medium / Low\] |

# 🛡️ Non-Functional Requirements

See the relevant NFR source pages for authoritative baseline requirements. This section should explain how this design meets or relies on those baselines.

| NFR Area | Requirement / Baseline | How This Design Meets It | Owner / Dependency |
| --- | --- | --- | --- |
| Availability | \[Add requirement\] | \[Add design response\] | \[Add owner\] |
| Performance / Scalability / Resilience / Security | \[Add requirement\] | \[Add design response\] | \[Add owner\] |

# 📘 Solution Overview

## Design Principles

\[List the principles that govern this design.\]

## Context Boundaries

\[Describe the bounded contexts and how the solution respects deployment, ownership, observability, and testing boundaries.\]

## Dependency Map (Internal and Third-Party)

\[Provide the dependency view and key integration constraints.\]

| Dependency | Type | Owner | Contract / Interface | Timeout / Retry / Fallback | Sequencing Constraint |
| --- | --- | --- | --- | --- | --- |
| \[Dependency\] | \[Internal / External / Shared platform\] | \[Owner\] | \[API / Event / Batch / File\] | \[Add details\] | \[Add details\] |
| \[Dependency\] | \[Internal / External / Shared platform\] | \[Owner\] | \[API / Event / Batch / File\] | \[Add details\] | \[Add details\] |

## E2E Interaction Model

\[Added for multi-component initiatives. Summarise how channels, orchestration layers, domain services, integrations, and operational controls work together.\]

| Layer | Components | Responsibilities | Key Risks |
| --- | --- | --- | --- |
| Experience | \[UI / App / Web / BFF / GQL\] | \[Add details\] | \[Add details\] |
| Domain / Integration / Data / Operations | \[Add components\] | \[Add details\] | \[Add details\] |

# 🧩 Component Design

## Logical Components / Modules

Define the solution in terms of bounded contexts or domains. For each logical component, clearly describe its purpose, the capabilities it owns, the interfaces it exposes, and the data it produces or consumes.

## Responsibilities

For each component, explicitly define what it is responsible for and what it is not responsible for.

## Impacted Component(s)

| Component | Purpose | Responsibilities | Interfaces | Impact Type | Owning Team |
| --- | --- | --- | --- | --- | --- |
| \[Component\] | \[Purpose\] | \[Responsibilities\] | \[Interfaces\] | \[New / Change / No Change\] | \[Team\] |
| \[Component\] | \[Purpose\] | \[Responsibilities\] | \[Interfaces\] | \[New / Change / No Change\] | \[Team\] |

## Component Design Diagram/s

<table>
<colgroup><col style="width:198px"><col></colgroup>
<thead>
<tr><th data-colwidth="198">Parameters</th><th>Details</th></tr>
</thead>
<tbody>
<tr><th data-colwidth="198">Proposed Design</th><td>[Attach diagram]</td></tr>
<tr><th data-colwidth="198">Operational</th><td>[Add details]</td></tr>
</tbody>
</table>

## Business Rules & System Logic

| Business Rule | System Logic Translation | Processing, Validations, and Error Handling |
| --- | --- | --- |
| {{Rule}}  | {{Translation}}  | {{Handling}}  |
| {{Rule}}  | {{Translation}}  | {{Handling}}  |

## Component-by-Component Detail

\[Repeat the following block for each major component or component group in scope.\]

<table>
<colgroup><col style="width:222px"><col></colgroup>
<thead>
<tr><th data-colwidth="222">Field</th><th>Details</th></tr>
</thead>
<tbody>
<tr><td data-colwidth="222">Component Name</td><td>[Add component]</td></tr>
<tr><td data-colwidth="222">Purpose in E2E Flow</td><td>[Add details]</td></tr>
<tr><td data-colwidth="222">Inputs</td><td>[Add details]</td></tr>
<tr><td data-colwidth="222">Outputs</td><td>[Add details]</td></tr>
<tr><td data-colwidth="222">Key Logic / Validation</td><td>[Add details]</td></tr>
<tr><td data-colwidth="222">Dependencies</td><td>[Add details]</td></tr>
<tr><td data-colwidth="222">Failure Handling</td><td>[Add details]</td></tr>
<tr><td data-colwidth="222">Observability Expectations</td><td>[Add details]</td></tr>
</tbody>
</table>

# 🖥️ Interfaces & Schemas

## Interface Definitions / API

\[Document APIs by consumer-facing contract, service contract, or component contract as appropriate.\]

| API / Interface | Provider | Consumer | Purpose | Request / Response Notes | Validation / Error Mapping |
| --- | --- | --- | --- | --- | --- |
| \[API\] | \[Provider\] | \[Consumer\] | \[Purpose\] | \[Add notes\] | \[Add details\] |
| \[API\] | \[Provider\] | \[Consumer\] | \[Purpose\] | \[Add notes\] | \[Add details\] |

## Interface Definitions / Events and Messaging

| Topic / Event / Queue | Publisher | Consumer | Purpose | Schema / Key Fields | Volume / Throughput Notes |
| --- | --- | --- | --- | --- | --- |
| \[Topic / Event\] | \[Publisher\] | \[Consumer\] | \[Purpose\] | \[Add details\] | \[Add details\] |
| \[Topic / Event\] | \[Publisher\] | \[Consumer\] | \[Purpose\] | \[Add details\] | \[Add details\] |

## Interface Definitions / Batch, File, and Scheduled Processes

\[Added for E2E designs where non-API integrations matter.\]

| Process | Producer | Consumer | Trigger / Schedule | Format | Operational Notes |
| --- | --- | --- | --- | --- | --- |
| \[Batch / File / Cron\] | \[Producer\] | \[Consumer\] | \[Schedule\] | \[CSV / JSON / Parquet / Other\] | \[Add details\] |
| \[Batch / File / Cron\] | \[Producer\] | \[Consumer\] | \[Schedule\] | \[CSV / JSON / Parquet / Other\] | \[Add details\] |

## Data Models / Schema

| Entity / Schema | Purpose | Owner | Key Fields | Source of Truth |
| --- | --- | --- | --- | --- |
| \[Entity\] | \[Purpose\] | \[Owner\] | \[Fields\] | \[System\] |
| \[Entity\] | \[Purpose\] | \[Owner\] | \[Fields\] | \[System\] |

## Sequence Diagrams

\[Attach sequence diagrams for critical paths.\]

## Error Scenarios

| Scenario | Trigger | Expected Behaviour | Error Code / Mapping | User / Consumer Impact |
| --- | --- | --- | --- | --- |
| \[Scenario\] | \[Trigger\] | \[Behaviour\] | \[Code\] | \[Impact\] |
| \[Scenario\] | \[Trigger\] | \[Behaviour\] | \[Code\] | \[Impact\] |

## Data Lifecycle

| Data / Entity | Create | Update | Read / Use | Retention / Archive / Delete |
| --- | --- | --- | --- | --- |
| \[Entity\] | \[Add details\] | \[Add details\] | \[Add details\] | \[Add details\] |
| \[Entity\] | \[Add details\] | \[Add details\] | \[Add details\] | \[Add details\] |

## State Transition and Synchronisation Points

\[Added for E2E flows that move through multiple systems.\]

| Business State | Owning Component | Trigger to Transition | Downstream Sync Required | Recovery if Sync Fails |
| --- | --- | --- | --- | --- |
| \[State\] | \[Component\] | \[Trigger\] | \[Yes / No + details\] | \[Add details\] |
| \[State\] | \[Component\] | \[Trigger\] | \[Yes / No + details\] | \[Add details\] |

# 🔨 Testing Considerations

## Test Strategy

Define detailed test strategy, scope, phases, responsibilities, and environments.

| Ask | Link / Information | Why It Is Important |
| --- | --- | --- |
| Test Strategy for impacted components | \[Add link\] | \[Add rationale\] |
| Testing Scope | \[Add details\] | \[Add rationale\] |

## E2E Test and Mocking Strategy

\[Added for large programs where teams build in parallel.\]

| Area | What Can Be Mocked | What Must Be Integrated | Test Data / Seed Requirement | Owning Team |
| --- | --- | --- | --- | --- |
| \[Component / dependency\] | \[Add details\] | \[Add details\] | \[Add details\] | \[Add team\] |
| \[Component / dependency\] | \[Add details\] | \[Add details\] | \[Add details\] | \[Add team\] |

# 🔐 Security

## Data Classification

| Data Type | Classification | Notes |
| --- | --- | --- |
| \[Data\] | \[Classification\] | \[Add details\] |
| \[Data\] | \[Classification\] | \[Add details\] |

## Encryption (in transit & at rest)

| Asset | In Transit | At Rest |
| --- | --- | --- |
| \[Asset\] | \[Method\] | \[Method\] |
| \[Asset\] | \[Method\] | \[Method\] |

## Secrets

| Secret Type | Usage | Storage / Rotation Approach |
| --- | --- | --- |
| \[Secret\] | \[Usage\] | \[Approach\] |
| \[Secret\] | \[Usage\] | \[Approach\] |

## Authorisation and Authentication

| Interface / Component | Authentication | Authorisation | Notes |
| --- | --- | --- | --- |
| \[Interface\] | \[Method\] | \[Method\] | \[Add details\] |
| \[Interface\] | \[Method\] | \[Method\] | \[Add details\] |

# ⚙️ Operations

Detailed Design should define deltas from platform baseline, not restate platform boilerplate.

## Logging & Metrics

\[Metrics, tracing, dashboards, and operational visibility requirements.\]

## Deployment Approach

\[Path to production, environments, and pipelines.\]

## Backup Approach

\[Reference or add only solution-specific deltas.\]

## Maintenance & Support Approach

\[Reference or add only solution-specific deltas.\]

## Recovery Approach

\[Reference or add only solution-specific deltas.\]

## Operational Readiness Across Components

\[Added for E2E solutions to avoid gaps between teams.\]

| Area | Component(s) | Expectation | Owner | Notes |
| --- | --- | --- | --- | --- |
| Monitoring / Alerting / Runbooks | \[Components\] | \[Add details\] | \[Owner\] | \[Notes\] |
| On-call / Support / Recovery | \[Components\] | \[Add details\] | \[Owner\] | \[Notes\] |

# 🧑‍🤝‍🧑 Key Stakeholders

| Group | Who | Team | Role |
| --- | --- | --- | --- |
| Business / Product | \[Add name\] | \[Add team\] | \[Business Sponsor / Product Lead\] |
| Architecture / Engineering / Risk & Compliance | \[Add name\] | \[Add team\] | \[Role\] |

# ✅ Endorsement

| Stage | Who | Team | Role |
| --- | --- | --- | --- |
| Submission | \[Add name\] | \[Add team\] | Lead Engineer |
| Engineering Endorsement | \[Add name\] | \[Add team\] | Domain Principal Engineer |
| Architecture Endorsement | \[Add name\] | \[Add team\] | HLD Architect |
| Product Endorsement | \[Add name\] | \[Add team\] | Domain Product Lead |
| Product Traceability | \[Add name\] | \[Add team\] | Lead BA |
| E2E Design Consultation | \[Add name\] | \[Add cross-domain team\] | Dependent Domain / Shared Platform Review |

# 📋 Audit

| Activity | When Held | Participants | Resolutions / Call To Action | Assigned To | Due Date for Closure | Commentary |
| --- | --- | --- | --- | --- | --- | --- |
| \[Q&A / Walkthrough / Review\] | \[Add date\] | \[Participants\] | \[Resolution\] | \[Owner\] | \[Add date\] | \[Notes\] |
| \[Q&A / Walkthrough / Review\] | \[Add date\] | \[Participants\] | \[Resolution\] | \[Owner\] | \[Add date\] | \[Notes\] |

# ⚠️ Risks, Dependencies, Decisions, and Outstanding Items

\[Added so the detailed design can stand up as an E2E delivery artefact, not just a component description.\]

## Risks

| ID | Risk Description | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| \[RISK-01\] | \[Add description\] | \[Low / Medium / High\] | \[Low / Medium / High\] | \[Add mitigation\] | \[Owner\] |
| \[RISK-02\] | \[Add description\] | \[Low / Medium / High\] | \[Low / Medium / High\] | \[Add mitigation\] | \[Owner\] |

## Dependencies

| ID | Project / Team / Platform | Dependency / Impact | Contact | References | Remarks |
| --- | --- | --- | --- | --- | --- |
| \[DEP-01\] | \[Add dependency\] | \[Add impact\] | \[Contact\] | [\[Insert link\]](https://example.com) | \[Remarks\] |
| \[DEP-02\] | \[Add dependency\] | \[Add impact\] | \[Contact\] | [\[Insert link\]](https://example.com) | \[Remarks\] |

## Key Decisions

| ID | Name | Description | Options Considered | Recommendation and Rationale |
| --- | --- | --- | --- | --- |
| \[KDD-01\] | \[Decision name\] | \[Description\] | \[Options\] | \[Recommendation\] |
| \[KDD-02\] | \[Decision name\] | \[Description\] | \[Options\] | \[Recommendation\] |

## Outstanding Items

| Item | Description | Owner | Next Step |
| --- | --- | --- | --- |
| \[Item\] | \[Description\] | \[Owner\] | \[Next step\] |
| \[Item\] | \[Description\] | \[Owner\] | \[Next step\] |

# 🔗 Reference Links

| Name | Link | Why It Is Useful |
| --- | --- | --- |
| \[Reference\] | [\[Insert link\]](https://example.com) | \[Why useful\] |
| \[Reference\] | [\[Insert link\]](https://example.com) | \[Why useful\] |

# 📎 Appendices

## Appendix A - Privacy Checklist

- [ ] \[Have we completed a PIA for submission to the privacy council?\]
- [ ] \[Have we confirmed what data needs to be collected to support the use cases?\]
- [ ] \[Have we described who needs to access the data and under what circumstances?\]
- [ ] \[Have we described the flows of PI data?\]
- [ ] \[Have we described the components storing PI data?\]

## Appendix B - Document and Storage Policy Checklist

- [ ] \[Company Records\]
- [ ] \[Financial Records\]
- [ ] \[Risk, Regulatory and Compliance Records\]
- [ ] \[Contracts and Legal Documentation\]
- [ ] \[Employee Records\]
- [ ] \[Insurance / Safety / OHS / WorkCover Records\]
- [ ] \[Tax Records\]
- [ ] \[Personal Information\]
- [ ] \[Payment Card Industry data\]
- [ ] \[None of the above\]

## Appendix C - E2E Readiness Checklist

- [ ] \[All in-scope components are listed and linked to design sections\]
- [ ] \[All cross-team dependencies are identified\]
- [ ] \[Critical journeys have sequence diagrams\]
- [ ] \[Error and degradation paths are documented\]
- [ ] \[Operational readiness gaps are identified\]
- [ ] \[Requirement coverage gaps are tracked\]

