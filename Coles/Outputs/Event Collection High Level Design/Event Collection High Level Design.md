# High Level Design: Event Collection (Workstream 3)

| **Initiative Context** |   |
| --- | --- |
| Project/Program | Coles MarTech Stack Modernisation, Workstream 3 (WS3) Event Collection |
| Supplier | New: event collection tool vendor (Snowplow or Rudderstack, decision pending). Existing: Amperity, Braze, Meta, Snowflake, Adobe (Web SDK, Mobile SDK and RT CDP are being removed). Supplier governance level TBC |
| **Business & Technology Impact** |   |
| Domain(s)\* | TBC. Customer and marketing technology. Also touches digital channels (AEM, Sitecore, iOS, Android), integration (APIM, Kafka), identity (Coles ID), data (Snowflake EDP) and paid media |
| Service Capability Impact | TBC against the Group Service Framework. Candidate areas: customer behaviour data collection, customer data and identity, marketing activation, paid media measurement |
| IT Platform & Coles App ID | TBC. LeanIX entries needed for the new event collection tool, the APIM event endpoint and the new Kafka topics |
| **Strategic & Architecture Alignment** |   |
| Alignment to 10 Commandments & Architecture Guardrails\* | **TBC** Not yet assessed by Architecture. Design follows the Kafka-first principle and the Snowflake EDP system of record. Deviations are listed in Solution Principles |
| Target Blueprint Alignment\* | **NEW TECH** The event collection tool is a new platform. Blueprint link TBC |
| **Risk, Security & Regulatory Impact** |   |
| Confidentiality | **TBC** Events carry identifiers (Coles ID, Flybuys ID, anonymous ID, hashed email and phone) so at least INTERNAL USE with PI handling. Level to be set with Privacy |
| Risk | Residual operational risk if deployed: the pipeline sits on the path for Meta conversion tracking and for abandoned cart and browse journeys. Silent event loss, duplicate events, restricted products reaching Meta, and removing Adobe Analytics or Target by mistake. See Risks. Risk Team involvement TBC |
| Recovery Order | **TBC** Milestone TBC with the contact in the template. The solution is not customer-facing, but Meta tracking and Braze journeys stop if it's down |
| SOCI | **TBC** Not assessed. Primary function is data collection and marketing activation, not ordering or payment, which suggests NO |
| CKT / Essential 8 | **TBC** |
| Customer Data | **YES** The solution captures, processes and stores customer data. Entry in FY26 Customer Data Applications TBC |
| Cyber Assessment | **NO** Not yet done. Security review of the tool is a Task 2 gate |
| **Governance & Traceability** |   |
| Document Type | **HLD** |
| Tech Debt | **YES** See Tech Debt below (TD-01 to TD-08). Registry IDs TBC |

# Initiative Background

Coles collects customer behaviour events (browse, cart, purchase) with the Adobe Web SDK and Adobe Mobile SDK. These are part of the Adobe RT CDP licence, which ends on **March 17, 2027**. The SDKs carry at most 10 configured events, used mainly for abandoned cart and abandoned browse journeys, and the Web SDK forwards conversion events to the Meta Conversions API (CAPI) through Adobe Edge Network. Coles Plus Transformation needs timely, behaviour-triggered offers and journeys that the current set-up can't support.

WS3 replaces this with a new event collection tool feeding a Kafka-first platform: external events go tool, then APIM, then Kafka. Internal Coles events (Coles ID, digital receipts) go straight to Kafka. Kafka fans out to Snowflake EDP, Braze, Meta CAPI and Amperity. The Adobe SDKs and their forwarding are then removed.

**Key dates**

| Date | Milestone |
|---|---|
| Feb 10, 2027 | MVP release to production, so CX Spine end-to-end testing and the Meta CAPI parallel run can use it |
| Feb 10 to Mar 17, 2027 | CX Spine E2E testing, Meta CAPI parallel run, cutover and decommission checklist |
| Mar 17, 2027 | Adobe RT CDP licence ends. Web SDK, Mobile SDK and Meta CAPI forwarding stop |

**MVP definition (proposed)**: Purchase and Identity event tracking on the supermarket website, iOS app and Android app, flowing from the event collection tool, through APIM and Kafka, into Amperity. Meta CAPI parity is also needed before March 17. "CX Spine" is not defined in the source notes. This HLD treats it as the end-to-end customer experience flow the MVP feeds (to confirm).

**Delivery phases**

| Phase | Use case | Channels |
|---|---|---|
| 1 (MVP) | Meta CAPI replacement, Purchase and Identity events | Supermarket website, iOS, Android |
| 2 | Abandoned cart and abandoned browse | Adds Liquorland website |
| 3 | Loyalty journey events (use case to be defined) | All four channels |

## Assumptions

| ID | Assumption | Validated by | Status |
| --- | --- | --- | --- |
| A-01 | The supermarket data layer is complete and available by the end of the design phase | AEM team | Unvalidated |
| A-02 | Integrations provides Kafka topics and the APIM endpoint on schedule | Integrations | Unvalidated |
| A-03 | AEM, iOS and Android teams have capacity during the design phase | Dev leads | Unvalidated |
| A-04 | Coles has a Meta Business Account with the permissions needed for CAPI | Paid Social | Unvalidated |
| A-05 | No major changes to the supermarket website or app architecture during implementation | Dev leads | Unvalidated |
| A-06 | Meta's deduplication window is 48 hours | Meta account team | Unvalidated |
| A-07 | Option 1 (client, tool, Kafka, Meta CAPI) is the target route and option 2 (tool native destination) is the interim | Event Collection lead, Integrations, Architecture | Unvalidated |
| A-08 | Flows marked inferred in the integration register (Kafka to Meta CAPI, tool to Meta, supermarket site to pixel) are correct | Event Collection lead | Unvalidated |
| A-09 | Adobe Analytics and Target are not affected by the data layer changes | AEM team, Launch owner | Unvalidated |
| A-10 | The Adobe Web SDK is not on the Liquorland website today | Launch and GTM owners | Unvalidated |
| A-11 | Anonymous events can't be matched to a Braze user, so abandoned browse is limited to signed-in customers unless Braze holds anonymous users | WS2 | Unvalidated |
| A-12 | A 24-hour digital receipt delay stays inside Meta's dedup window and the 7-day rejection limit | Meta account team | Unvalidated |
| A-13 | Events can reach Amperity from Kafka, most likely through a consumer calling Amperity's Real-time API *(inferred)* | Amperity, Integrations | Unvalidated |
| A-14 | MVP is Phase 1, narrowed to Purchase and Identity events | Event Collection lead | Unvalidated |

## Scope

### In Scope

* Select, procure and set up the event collection tool, including hosting and environments
* Capture events from the supermarket website, Liquorland website, iOS app and Android app
* Supermarket data layer changes, Liquorland data layer build, and the iOS and Android event capture layer
* Canonical event schema, governance repo and code generation
* Wrapper libraries (Java, Swift, Kotlin, and a JavaScript wrapper if needed)
* APIM event endpoint, Kafka topics, schema validation, dead letter topic and replay
* Kafka integrations to Snowflake EDP, Braze, Meta CAPI and Amperity
* Internal producers to Kafka (Coles ID, digital receipts, others TBC)
* Replace the Meta CAPI feed, including the product exclusion filter
* Infrastructure for all of the above: hosting, environments, secrets, network and access, observability, CI/CD and packaging, capacity, backup and recovery
* Decommission the Adobe Web SDK, Mobile SDK and Edge Network forwarding

### Out of Scope

| Scope Exclusion | Rationale | Decision Owner |
|---|---|---|
| Adobe Analytics and Adobe Target on the supermarket website | Run on legacy at.js snippets in the same Launch property. Unchanged. Must not be removed by mistake | AEM team, Launch owner |
| Liquorland analytics and personalisation | Unchanged | TBC |
| Adobe Launch itself and the Meta pixel | Stay in place. Launch gets configuration changes only | Launch owner, Paid Social |
| RT CDP decommission and rehoming of other RT CDP logic (registered not shopped, holdout and strata) | Owned by WS1. Dependency only | WS1 |
| Braze journeys, content and campaigns | Owned by WS2 | WS2 |
| Offer logic and redemption tracking | Owned by WS4 | WS4 |
| Data models, attributes and reporting built on EDP events | Owned by WS5 | WS5 |
| Meta CAPI route design, baseline and cutover criteria | Decided in WS1 Task 8. WS3 delivers the route components | WS1 |
| Google and TikTok server-side tracking, Meta Conversions Lift Testing, historical backfill, Meta Catalog and Collection Ads | Out of scope in the Meta CAPI BRD | Paid Social |
| Amperity in-store purchase feed to Meta and Amperity audiences to Meta | Unchanged, unaffected by the Web SDK shutdown | WS1 |

### Key Stakeholders

Only one person is named in the source notes. All other names are TBC.

| Group | Who | Team | Role |
|---|---|---|---|
| Business / Product | TBC | | Business Sponsor |
| Business / Product | TBC | Paid Social | Meta CAPI owner |
| Project Team | TBC | Event Collection team | Workstream lead. Decides internal sources, signs off tool selection and contingency |
| Project Team | TBC | | Business Analyst |
| Technology & Engineering | Luke Higgins | Accenture, Enterprise Architecture | Lead Enterprise Architect |
| Technology & Engineering | TBC | Tech Architecture | Solution Architect |
| Technology & Engineering | TBC | Tech Architecture | Infrastructure Architect |
| Technology & Engineering | TBC | Integrations / API Management | APIM and Kafka owner |
| Technology & Engineering | TBC | AEM development, Adobe Launch owner | Supermarket web |
| Technology & Engineering | TBC | Sitecore development, GTM owner | Liquorland web |
| Technology & Engineering | TBC | iOS and Android development | Apps |
| Technology & Engineering | TBC | Coles ID platform, Digital receipts | Kafka producers |
| Technology & Engineering | TBC | Data team (Snowflake) | EDP landing |
| Technology & Engineering | TBC | WS1 (RT CDP, Amperity, Meta CAPI migration), WS2 (Braze), WS4 (offers), WS5 (data) | Dependent workstreams |
| Risk & Compliance | TBC | Security Delivery | Security Specialist |
| Risk & Compliance | TBC | Privacy | Privacy Manager |
| Risk & Compliance | TBC | Procurement | Tool contract |

## Key Requirements

### Summary Business Requirements

Priorities are *(proposed)*.

| ID | Requirement | Priority |
|---|---|---|
| BR-01 | Replace Adobe SDK event collection before March 17, 2027 | Must |
| BR-02 | Replace the Meta CAPI feed with no degradation in Meta ad performance, deduplicated against the pixel and validated in a parallel run | Must |
| BR-03 | Capture events from the supermarket website, Liquorland website, iOS app and Android app (supermarket, iOS and Android first) | Must |
| BR-04 | Route events Kafka-first to Snowflake EDP, Braze, Meta CAPI, Amperity and other destinations | Must |
| BR-05 | Define every event once in a canonical, versioned schema shared by external and internal events | Must |
| BR-06 | Capture Purchase and Identity events on supermarket web and apps and deliver them to Amperity for the MVP | Must |
| BR-07 | Move abandoned cart and abandoned browse journeys to the new route (Phase 2) | Must |
| BR-08 | Send internal events (Coles ID, digital receipts) straight to Kafka to keep licence cost down | Should |
| BR-09 | Respect consent and privacy, including marketing consent per profile and the Meta product exclusions | Must |
| BR-10 | Support loyalty journey events on all four channels (Phase 3) | Should |
| BR-11 | Decommission the Adobe SDKs without removing Adobe Analytics or Adobe Target | Must |

### Non Functional Requirements

No targets are agreed in the notes for most items. Meta targets come from the Meta CAPI BRD. Everything else is **TBC** with the named owner.

#### Availability

| ID | Requirement | Target | Owner |
|---|---|---|---|
| NFR-01 | APIM event endpoint and end-to-end pipeline uptime | TBC | Integrations |
| NFR-02 | Event collection tool availability (vendor SLA or self-hosted target) | TBC. Set in Task 2 | Event Collection lead |
| NFR-03 | Event processing error rate | TBC | Integrations |

#### RTO/RPO

| ID | Requirement | Target | Owner |
|---|---|---|---|
| NFR-04 | Recovery after an outage: events replayable from Kafka to every destination. Retention long enough to cover the outage. Retention limit for PII events | TBC | Integrations |
| NFR-05 | Tool downtime: client behaviour when the tool is unreachable (retry, queue or drop) | TBC. Define in wrappers | Event Collection team |
| NFR-06 | RTO and RPO for APIM, Kafka, tool and connectors | TBC. Align to Recovery Order milestone | Infrastructure Architect |

#### Throughput

| ID | Requirement | Target | Owner |
|---|---|---|---|
| NFR-07 | APIM, Kafka, connectors and Braze integration sized for peak trading (for example Christmas), not average | Figure TBC. Volumes from the Adobe audit (Task 1) and internal discovery (Task 16) | Integrations |
| NFR-08 | Digital receipts producer carries every in-store transaction | Volume TBC | Digital receipts team |
| NFR-09 | Braze API rate limits respected at peak | TBC | Integrations, WS2 |

#### Response time

| ID | Requirement | Target | Owner |
|---|---|---|---|
| NFR-10 | Meta event latency P50 and P95 | At or below baseline (baseline not yet captured) | Event Collection team |
| NFR-11 | End-to-end latency, tool to Braze, for real-time journeys | TBC. Low latency required | Integrations, WS2 |
| NFR-12 | Kafka to EDP landing latency | TBC | Data team |
| NFR-13 | Page performance with both the Adobe SDK and the new tool loaded | Limit TBC | AEM team |

#### Meta performance targets (from the Meta CAPI BRD)

| ID | Measure | Target |
|---|---|---|
| NFR-14 | Event completeness (% of transactions received by Meta) | At or above baseline |
| NFR-15 | Event Match Quality per event | At or above baseline |
| NFR-16 | Campaign CPA and ROAS | CPA no increase, ROAS at or above baseline |
| NFR-17 | Product exclusion parity | Zero excluded products reach Meta. Retained products match the current feed |

#### Privacy

* New identifiers go to Meta (hashed email, hashed phone, hashed Coles ID, fbp/fbc, IP address, user agent) and PI flows through Kafka and into Amperity, EDP and Braze. A PIA is needed. Status TBC
* Consent is checked in the wrappers before sending and respected by journeys. iOS also needs App Tracking Transparency
* The schema marks PII fields so they can be hashed, masked or filtered consistently. EDP masks PII per its rules. Kafka consumer access is limited to the fields each destination needs
* The tool is hosted and processes data in a location still to be confirmed (Australia hosting TBC)
* The Solution Architect updates the PI Register in ServiceNow once the design is agreed. See Appendix A

#### Data Retention and Storage

* Retention in the tool (raw events), Kafka (replay window, PII limit) and EDP raw tables is TBC. Checklist in Appendix B
* Quarantined and dead letter events need a defined retention and an owner

#### Data Migration

* No historical backfill into Meta (out of scope). No migration of historical Adobe SDK events is planned in the notes (TBC)
* Product exclusion rules (about 81 today) move from a script in Adobe Launch to one version-controlled source

#### Accessibility

* Not applicable. No user interface is delivered by WS3. Wrappers add no visible UI. Consent UI is existing and out of scope

## Risks

Likelihood and impact are *(proposed)*. Mitigations come from the source notes unless marked new.

| No. | Risk Description | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| RISK01 | Tool decision (Snowplow vs Rudderstack) is late, shortening the Meta CAPI parallel run | M | H | Name an owner and decision date. Critical path. Weight time to implement |
| RISK02 | APIM endpoint doesn't exist and depends on Integrations lead time | H | H | Engage Integrations now with requirements. Task 19 contingency (tool native destination for the MVP) |
| RISK03 | App releases and slow customer adoption mean the new SDK isn't live in time. Old versions keep the Adobe SDK | M | H | Book release slots now. Track adoption. Consider a forced update. Web first as a fallback |
| RISK04 | Liquorland has no data layer, blocking Liquorland and Phase 2 | M | M | Plan the Sitecore build early |
| RISK05 | Phase 2 lands after March 17, 2027 and abandoned cart and browse journeys stop | M | H | Bring supermarket and app Phase 2 forward, agree a pause, or find an interim |
| RISK06 | Digital receipt latency unknown, limiting real-time use and Meta purchase option 4 | M | M | Measure in Tasks 16 and 18 |
| RISK07 | Internal system owners' roadmaps delay producers | M | M | Early commitment on timeline and SLA |
| RISK08 | Holiday code freeze compresses Phase 1 | H | M | Confirm dates. Front-load build. Keep freeze for testing |
| RISK09 | Hidden consumers of Adobe SDK data in RT CDP, so events are retired wrongly | M | M | Complete the Task 1 audit. Explicit retire or defer decision per event |
| RISK10 | Analytics or Target removed by mistake in Launch | L | H | Rule-by-rule check. Don't touch Launch rules for them before decommission |
| RISK11 | Braze go-live date delays the Braze integration and Phase 2 | M | M | Align with WS2 |
| RISK12 | Contingency (native destination) becomes permanent | M | M | Set a date to return to Kafka-first |
| RISK13 | Meta baseline not captured, so non-degradation can't be proven | H | H | Capture from Events Manager and Ads Manager before the parallel run |
| RISK14 | Product exclusions not reproduced, so restricted products reach Meta | M | H | Parity testing, single source of truth, daily excluded-item monitoring |
| RISK15 | Exclusion list fails open and is hard-coded | M | M | Version-controlled list. Decide fail-closed with Privacy |
| RISK16 | Meta pixel may send unfiltered product data directly to Meta | M | H | Check whether pixel events are filtered today |
| RISK17 | Order number unavailable client-side or in a different format across pixel, tool and receipts | M | H | Confirm on the confirmation page and receipt. Agree format |
| RISK18 | Chosen tool or server-side sources can't pass fbp/fbc, IP and user agent | M | H | Pass/fail criterion in tool selection. Test in PoC |
| RISK19 | Amperity real-time capability unknown (Meta options 3 and 6) | M | M | Confirm capability, latency, volume and licence |
| RISK20 | No defined Kafka to Amperity route, so MVP Purchase and Identity events can't reach Amperity *(new)* | M | H | Agree the route with Amperity and Integrations. Likely a Kafka consumer calling Amperity's Real-time API (to confirm). Fallback: web events via Amperity Event Streams SDK, or Snowflake batch data |
| RISK21 | Identity events not stitched: anonymous ID can't be linked to Coles ID in Amperity *(new)* | M | H | Define identity events in the schema. Test the link with WS1 |
| RISK22 | Events lost silently between layers (validation drops, DLQ not monitored) *(new)* | M | H | Quarantine in tool, DLQ with alert and replay owner, daily count reconciliation |
| RISK23 | Infrastructure not sized or built in time: environments, network access, secrets, capacity *(new)* | M | H | Infrastructure Architect engaged now. Infrastructure requirements in Solution to be confirmed per layer |
| RISK24 | Option labels are inconsistent across the notes (1 to 7, A to C) | H | L | Align labels |

## Dependencies

| ID | Project | Dependency / Impact | Timeframe | Contact | References | Remarks |
|---|---|---|---|---|---|---|
| WS3-DEP01 | Integrations | APIM design, build and operation. Kafka provisioning, access and schema registry | Before MVP release (Feb 10, 2027) | Integrations team | Task 12, Task 13 | Not started. Lead time unknown |
| WS3-DEP02 | Procurement, Security, Privacy | Tool selection, contract, security and privacy review | Decision mid Dec 2026 *(proposed)* | Event Collection lead | Task 2 | Gates tool setup and all channel work |
| WS3-DEP03 | WS1 | Meta CAPI migration design, baseline and cutover criteria. Amperity ingestion route for the MVP. Rehoming of other RT CDP logic. RT CDP decommission plan | Before parallel run | WS1 | WS1 Task 8 | Kafka to Amperity route not defined |
| WS3-DEP04 | WS2 | Braze instance, external_id decision and go-live date | Before Phase 2 | WS2 | Task 15 | |
| WS3-DEP05 | WS5, Data team | EDP raw landing design, ownership, connector and Snowflake admin | TBC | Data team | Task 14 | |
| WS3-DEP06 | Coles ID, Digital receipts | Producer timelines and SLAs | Before Phase 3 and receipt-based options | Owning teams | Tasks 17, 18 | |
| WS3-DEP07 | App teams | iOS and Android release schedule to March 17, 2027 | Slots booked mid Dec 2026 *(proposed)* | App teams | Tasks 10, 11 | Store review time TBC |
| WS3-DEP08 | Privacy | Approval of identifiers, PII fields, consent rules and App Tracking Transparency | Before build | Privacy | | |
| WS3-DEP09 | Paid Social, Data team | Meta baseline from Events Manager and Ads Manager | Before parallel run | Paid Social | Meta CAPI BRD | All baseline values are "?" today |
| WS3-DEP10 | Programme | Holiday code freeze dates | End Nov 2026 | TBC | | |
| WS3-DEP11 | WS4 | Boundary between offer events and loyalty events | Before Phase 3 | WS4 | Task 22 | |
| WS3-DEP12 | Infrastructure | Hosting, environments, network, secrets store, observability onboarding | Before tool setup | Infrastructure Architect | Solution, Infrastructure View | New |
| WS3-DEP13 | Programme | Definition of CX Spine and what its E2E testing needs from event collection | End Nov 2026 | Programme | | Decides if EDP and Braze routes join the MVP |

## Key Decisions

Recommendations are shown only where the source notes state one. Otherwise they are **TBC**.

| ID | Name | Description | Options | Recommendation and Rationale |
|---|---|---|---|---|
| KDD1 | Event collection tool | Which tool collects external events | 1. Snowplow. 2. Rudderstack | TBC. Decide on the Task 2 criteria. Weight time to implement, Meta matching data pass-through, APIM hand-off and native Meta CAPI destination |
| KDD2 | APIM in front of Kafka | Does the tool deliver through APIM or write to Kafka directly | 1. Tool to APIM to Kafka. 2. Tool to Kafka directly | Option 1 is the documented design. Option 2 depends on tool support. Architecture to confirm |
| KDD3 | Kafka-first vs native destination for the MVP | Task 19 go/no-go by early Jan 2027 *(proposed)* | 1. Kafka-first (tool, APIM, Kafka, Meta CAPI). 2. Tool native Meta CAPI destination, then move to Kafka | Option 1 is the Coles-preferred target. Option 2 is the interim and contingency, same schema so moving later is a routing change. Use option 2 if Kafka readiness criteria aren't met |
| KDD4 | Kafka topic strategy | Shared topic vs split by source type | 1. Shared. 2. Split by source type | TBC with Integrations. Shared is simpler. Split gives separate validation and access rules |
| KDD5 | Where schema validation runs | APIM, Kafka or both | 1. Full at APIM. 2. Basic at APIM, full in Kafka. 3. Pass-through to Kafka | TBC. Validation is required on both external and internal paths |
| KDD6 | Kafka to Braze method | How events reach Braze | 1. Kafka Connect HTTP sink. 2. Custom consumer. 3. Braze-supported connector | TBC with WS2 and Integrations |
| KDD7 | Kafka to Snowflake connector | How events land in EDP | 1. Snowflake Kafka connector. 2. Other | TBC with the Data team. The Snowflake Kafka connector is the example in the notes |
| KDD8 | Kafka to Amperity route (MVP) | How Purchase and Identity events reach Amperity | 1. Kafka consumer calling the Amperity Real-time API *(inferred)*. 2. Via EDP and the existing Snowflake to Amperity bridge. 3. Other | TBC. Needs Amperity and Integrations input. Amperity's documentation says servers and other tools use the Real-time API |
| KDD9 | Meta purchase event source | Client-side tool, Amperity batch or digital receipts | Meta options 1 to 7 (see Solution) | Option 1 preferred, option 2 interim, option 7 optional backstop. Final purchase source open in WS1 Task 8 |
| KDD10 | Web fallback if the tool is late | Use Amperity's Event Streams SDK from the existing tag manager for web, apps later | 1. Wait for the tool. 2. Amperity Event Streams SDK via Adobe Launch (browser only) | Contingency only. Events land in Amperity, not Kafka or EDP. Route to Meta CAPI unproven. Needs Event Collection lead, Integrations and Architecture sign-off |
| KDD11 | Interim data source for CX Spine | Use the purchase and identity data already in Snowflake until the platform is live | 1. Wait for the platform. 2. Use Snowflake data (24-hour batch) | Contingency only. Use cases can't run in real time until the platform is live |
| KDD12 | Abandonment logic location | Where abandoned cart and browse is detected | 1. Braze journey. 2. Stream processor on Kafka | TBC. Braze is simplest if it receives purchases reliably |
| KDD13 | Web tracking approach | Server-side (Java), client-side (JavaScript) or both. Is a JavaScript wrapper needed | 1. Server-side. 2. Client-side. 3. Both | TBC. Meta needs fbp/fbc, IP and user agent, available only in the browser or the web request |
| KDD14 | Tool hosting | SaaS vs hosted in Coles' cloud, Australian residency | 1. Vendor SaaS. 2. Self-hosted in Coles cloud | TBC. Drives the infrastructure scope and data residency |

## References

| # | Reference | Location | Remarks |
|---|---|---|---|
| REF-1 | Project Site | TBC | |
| REF-2 | Business Requirements: Meta CAPI BRD | Coles Confluence (page link TBC) | Meta performance baselines, KPIs, use cases and scope |
| REF-3 | Meta CAPI Migration HLD | Coles Confluence (page link TBC) | Meta CAPI route options 1 to 7, product exclusions, cutover criteria. Detail behind the Meta routes in this document |
| REF-4 | Event Collection Mitigation Strategies | Coles Confluence (page link TBC) | MVP release fallbacks (Plans A to H) summarised under Delivery Fallbacks |
| REF-5 | Platform vs Data Team Scope Matrix | Coles Confluence (page link TBC) | Split of responsibilities between the platform and data teams |
| REF-6 | Infrastructure Design | TBC | Not yet written. Required to complete the Infrastructure View in this document |
| REF-7 | Operations Requirements | TBC | |
| REF-8 | Amperity documentation: Event Streams SDK, How the SDK works, Collector endpoint | https://docs.amperity.com/reference/event_streams_sdk.html | Public vendor documentation. Basis for the web fallback (Plan D) |
| REF-9 | Enterprise Principles | https://colesgroup.atlassian.net/wiki/spaces/DARCH/pages/6086493659/Enterprise+Principles | Architecture principles alignment |
| REF-10 | Information Classification Guide | https://colesgroup.atlassian.net/wiki/spaces/DEDG/pages/237079977/Information+Classification+Guide | Needed to complete the Data Assessment |
| REF-11 | FY26 Customer Data Applications | https://colesgroup.atlassian.net/wiki/spaces/DARCH/pages/5920721605/FY26+Customer+Data+Applications | Registration of the customer data design |

## Outstanding Items

* Tool decision owner and date (KDD1)
* Hosting model for the tool (KDD14) and infrastructure design for every layer
* Kafka platform, schema registry and retention. Topic strategy (KDD4)
* Kafka to Amperity route (KDD8)
* Event volumes by channel and phase (Tasks 1 and 16)
* Names of owners and SMEs for every team
* Holiday freeze dates, app release schedules, store review time
* Meta baseline, product exclusion list owner, definition of CX Spine
* Data classification and approvals (Data Assessment) and PIA status
* A PNG export of the updated component and integration diagrams. The draw.io file needs updating to match this version

# Solution

## Solution Principles

| ID | Theme | Principle | Description | Rationale | Implications |
|---|---|---|---|---|---|
| WS3_SP_01 | Integration | Kafka first | External events go tool, APIM, Kafka. Internal events go straight to Kafka | Kafka is the enterprise hub. One route for all destinations | Needs the APIM endpoint and Kafka topics before the target route works. Native destination is the contingency |
| WS3_SP_02 | Data | Snowflake EDP is the system of record | Every event lands raw in EDP | Reprocessing and reporting | New raw tables and a connector |
| WS3_SP_03 | Data | One canonical schema | One version-controlled schema for all events, channels and paths, with a common envelope | Stops drift. Downstream treats all events the same | Schema repo, CI checks, generated wrappers |
| WS3_SP_04 | Integration | Internal events bypass the tool | Coles ID and digital receipts publish straight to Kafka | Tool is charged per event or user. Own validation. Inside Coles infrastructure | Deliberate deviation: two ingestion paths to govern |
| WS3_SP_05 | Architecture | Thin wrappers over the tool SDK | One wrapper per platform, generated from the schema | Limits lock-in to the tool | Wrapper builds per platform. App changes ship in app releases |
| WS3_SP_06 | Delivery | Data layer before SDK | Data layer is designed and built before SDK implementation | Critical dependency | Data layer work starts first |
| WS3_SP_07 | Data | No golden ID in events | Events are keyed on profile ID (Coles ID or Flybuys ID) with the ID type alongside | Profiles are not merged in the stream | Identity stitching happens downstream in Amperity |
| WS3_SP_08 | Reliability | No silent loss | Invalid events are quarantined or sent to a dead letter topic, never dropped, and can be replayed | Meta and journeys depend on completeness | Needs alerting, ownership and replay tooling |
| WS3_SP_09 | Privacy | Consent and PII control | Consent checked before sending. PII marked in the schema, masked in EDP, restricted in Kafka | Privacy Act 1988, Meta terms | Privacy sign-off on fields and consent point |
| WS3_SP_10 | Delivery | Parallel run before cutover | Adobe SDK and new feed run side by side with a shared event_id until parity is proven | Meta ad performance must not degrade | Both SDKs loaded for a period. Baseline captured first |
| WS3_SP_11 | Infrastructure | Environments are isolated | Dev, test and prod for the tool, APIM and Kafka. Test events never reach production destinations | Safety | Per-environment credentials and endpoints |

## Solution Overview

The diagram below is a text outline of the full target architecture. The draw.io file in the workstream folder shows the overview and is being updated to include the infrastructure layer and every component in the Impacted Components table.

```
 CHANNELS (change)                 COLLECTION (new)              INTEGRATION (new)                   DESTINATIONS
 ----------------                 ----------------              -----------------                   ------------
 Supermarket web (AEM)  --+
   data layer, Launch     |   wrappers (Java / JS)
 Liquorland web (Sitecore)|--> Swift / Kotlin wrappers --> Event collection --HTTPS--> APIM event --> Kafka ------> Braze (Phase 2)
   data layer, GTM        |   + tool SDKs                  tool (Snowplow or            endpoint        |  topics    -> EDP raw tables (Snowflake)
 iOS app (Swift)          |                                Rudderstack)                (new)           |  schema    -> Meta CAPI (Phase 1)
 Android app (Kotlin)  ---+                                validation, quarantine                      |  validation-> Amperity (MVP, route TBC)
                                                                                                       |  dead letter topic
 INTERNAL (change)                                                                                     |
 Coles ID  --- Kafka producer (new) ------------------------------------------------------------------+
 Digital receipts --- Kafka producer (new) -----------------------------------------------------------+

 Contingency: tool --(native destination)--> Meta CAPI (bypasses APIM and Kafka)
 Contingency: Adobe Launch --(Amperity Event Streams SDK, web only)--> Amperity
 Contingency: Snowflake (24-hour batch) --> CX Spine and Amperity
 Remove: Adobe Web SDK, Mobile SDK, Edge Network forwarding to Meta, RT CDP feeds
 Keep: Meta pixel (shared event_id), Adobe Analytics and Target (at.js), Amperity in-store Meta feed

 INFRASTRUCTURE (new): tool hosting, APIM gateway, Kafka cluster and registry, Kafka Connect runtime,
   secrets store, network and access control, observability, CI/CD and package repositories, environments
```

## Impacted Components

Impact Type is New, Modify (existing component changes), Remove or No change. TIME Status (Tolerate, Invest, Migrate, Eliminate) is *(proposed)* and needs confirming with Architecture. Technology is TBC where the notes don't say.

### Channels and tag management

| Comp ID | Component | Description | Technology | Team | Impact Type | TIME Status | Impact Remarks/Links |
|---|---|---|---|---|---|---|---|
| C01 | Supermarket website | Loads the new tool through Launch and calls the Java wrapper server-side. Runs the Adobe SDK and new tool in parallel until cutover | AEM | AEM team | Modify | Invest | Phase 1. Check page performance with both loaded |
| C02 | Supermarket data layer | Audit and align to the canonical schema. Close Phase 1 gaps, including order number on the confirmation page. Backend or frontend generation unknown | AEM | AEM team | Modify | Invest | Phase 1. Must precede SDK work |
| C03 | Adobe Launch (supermarket tag manager) | Load the new tool's JavaScript SDK. Host the product exclusion logic until it is moved. Remove Web SDK extension and rules at decommission | Adobe Launch | Launch owner | Modify | Tolerate | Analytics and Target rules must not change |
| C04 | Liquorland website | Loads the tool through GTM and calls the Java wrapper | Sitecore | Sitecore team | Modify | Invest | Phase 2 |
| C05 | Liquorland data layer | Does not exist. Design and build (backend, frontend or hybrid) using the canonical names | Sitecore | Sitecore team | New | Invest | Phase 2. Same event and attribute names as the supermarket |
| C06 | Google Tag Manager (Liquorland) | Load the tool's JavaScript SDK | GTM | GTM owner | Modify | Tolerate | Phase 2 |
| C07 | iOS app | Add the tool SDK through the Swift wrapper and event capture layer. Remove the Adobe Mobile SDK. Add consent and App Tracking Transparency | Swift | iOS team | Modify | Invest | Phase 1. Reaches customers only through an app release. Old versions keep Adobe SDK |
| C08 | Android app | As iOS, with the Kotlin wrapper | Kotlin | Android team | Modify | Invest | Phase 1. As above |
| C09 | App event capture layer | Mobile equivalent of a web data layer. Produces canonical events | Swift, Kotlin | iOS, Android teams | New | Invest | Phase 1 |

### Collection and schema

| Comp ID | Component | Description | Technology | Team | Impact Type | TIME Status | Impact Remarks/Links |
|---|---|---|---|---|---|---|---|
| C10 | Event collection tool | Receives events from four sources. Validates against the schema. Quarantines invalid events. Delivers to APIM. Native destinations held for the contingency | Snowplow or Rudderstack (TBC) | Event Collection team | New | Invest | Critical path. One source per channel per environment |
| C11 | Tool JavaScript SDK | Client-side events in the browser through Launch and GTM. Passes fbp/fbc, user agent | Vendor SDK | Event Collection team | New | Invest | Whether a JavaScript wrapper is also needed is open (KDD13) |
| C12 | Java wrapper | Server-side tracking in AEM and Sitecore. Typed builders, envelope, validation, consent check | Java, Maven (example) | TBC | New | Invest | Generated from the schema |
| C13 | Swift wrapper | iOS wrapper | Swift, Swift Package Manager (example) | iOS team | New | Invest | |
| C14 | Kotlin wrapper | Android wrapper | Kotlin, Gradle (example) | Android team | New | Invest | |
| C15 | Canonical event schema repository | Schema and common envelope. Pull-request governance, automated breaking-change checks, versioning. Generates wrappers and validation config | Version-controlled repo, JSON Schema or YAML (TBC) | Owner TBC | New | Invest | One master. Tool, wrappers and Kafka registry generated from it |
| C16 | Product exclusion filter | Today a script in Launch, matching a five-level hierarchy. New home: one version-controlled list applied before data leaves Coles, in the route | TBC | Owner TBC (Privacy, Merchandise or Paid Social) | New (in route). Remove from Launch after cutover | Invest | About 81 rules. Fails open today. Parity test needed |

### Integration platform

| Comp ID | Component | Description | Technology | Team | Impact Type | TIME Status | Impact Remarks/Links |
|---|---|---|---|---|---|---|---|
| C17 | APIM event endpoint | HTTPS endpoint for the tool. Authentication, throughput limits, validation (level TBC), publish to Kafka, error and retry behaviour | APIM | Integrations | New | Invest | Doesn't exist today. Integrations designs, builds and runs it |
| C18 | Kafka topics | External topic(s) and internal topic(s). Partition by user ID. Retention for replay. Access per producer and consumer | Kafka (platform TBC) | Integrations | New | Invest | Kafka exists as an enterprise platform. New topics and access |
| C19 | Dead letter topic | Holds events that fail schema validation for fix and replay | Kafka | Integrations | New | Invest | Alert and named owner needed |
| C20 | Schema registry and validation | Validates events against the canonical schema on both paths. Format (JSON Schema or Avro) TBC | Kafka schema registry (TBC) | Integrations | New (or Modify if one exists) | Invest | Platform TBC |
| C21 | Kafka consumer runtime | Hosts the connectors and consumers below (Kafka Connect or custom services) | Kafka Connect or custom (TBC) | Integrations | New (or Modify) | Invest | Infrastructure sizing needed |
| C22 | Kafka to Snowflake connector | Lands every event raw with its envelope. Handles schema changes. Replay | Snowflake Kafka connector (example, TBC) | Integrations, Data team | New | Invest | Phase 2, or MVP if CX Spine needs EDP |
| C23 | EDP raw event tables | Raw landing for internal and external events | Snowflake | Data team (WS5) | New | Invest | Location and owner TBC. PII masked per EDP rules |
| C24 | Kafka to Braze integration | Maps events to Braze custom events and purchases. Matches users on profile ID. Rate limits | Kafka Connect HTTP sink, custom consumer or Braze connector (TBC) | Integrations, WS2 | New | Invest | Phase 2 |
| C25 | Kafka to Meta CAPI route | Server-side conversion events with matching data. Applies the product exclusion filter. Shares event_id with the pixel | TBC (built in WS1 Task 8) | Event Collection team, Paid Social | New | Invest | Phase 1. Inferred flow in the register |
| C26 | Kafka to Amperity route | Delivers Purchase and Identity events to Amperity for the MVP | Consumer calling Amperity Real-time API *(inferred, TBC)* | Integrations, WS1 | New | Invest | No documented route today. Key MVP gap |
| C27 | Dead letter replay and reconciliation tooling | Replays fixed events. Reconciles Kafka, EDP and Amperity counts | TBC | Integrations, Data team | New | Invest | |

### Internal sources

| Comp ID | Component | Description | Technology | Team | Impact Type | TIME Status | Impact Remarks/Links |
|---|---|---|---|---|---|---|---|
| C28 | Coles ID Kafka producer | Sign-up, authentication and profile update events. Validation, retries, alerting | Coles ID platform, Kafka producer | Coles ID platform team | Modify (add producer) | Invest | PII on profile updates. Timing TBC |
| C29 | Digital receipts Kafka producer | Online and offline purchase events. Latency unknown | Digital receipts platform, Kafka producer | Digital receipts team | Modify (add producer) | Invest | Optional purchase source for Meta (option 4) |

### Existing platforms and destinations

| Comp ID | Component | Description | Technology | Team | Impact Type | TIME Status | Impact Remarks/Links |
|---|---|---|---|---|---|---|---|
| C30 | Braze | Receives events for real-time journeys | Braze | WS2 | Modify (receives new events) | Invest | Owned by WS2. external_id decision needed |
| C31 | Amperity | Receives MVP Purchase and Identity events. Stitches Coles ID and Flybuys ID | Amperity | WS1 | Modify (new input) | Invest | Real-time product features may need enabling (to confirm with Amperity) |
| C32 | Snowflake EDP hub | Hosts the raw event tables | Snowflake | Data team | Modify | Invest | |
| C33 | Meta CAPI endpoint | Receives server-side conversions from the new route | Meta | Paid Social | Modify (new sender) | Invest | Pixel and CAPI deduplicate on event_name and event_id |
| C34 | Meta pixel (supermarket website) | Browser events. Must carry the same event_id as CAPI | Meta pixel | Paid Social, AEM team | No change (event_id alignment TBC) | Tolerate | Confirm whether the pixel is filtered today |
| C35 | Amperity in-store purchase feed to Meta, and audiences to Meta | Existing daily batch and audiences | Amperity | WS1 | No change | Tolerate | Optional backstop (option 7) if adopted |
| C36 | Adobe Analytics and Adobe Target (at.js) | Legacy analytics and personalisation | Adobe | AEM team | No change | Tolerate | Must stay. Rule-by-rule check at decommission |

### To be removed

| Comp ID | Component | Description | Technology | Team | Impact Type | TIME Status | Impact Remarks/Links |
|---|---|---|---|---|---|---|---|
| C37 | Adobe Web SDK | Web event collection through Launch | Adobe Web SDK | Launch owner | Remove | Eliminate | After parallel run passes. Keep a copy of the Launch config until after Mar 17 |
| C38 | Adobe Mobile SDK | App event collection | Adobe Mobile SDK | iOS, Android teams | Remove | Eliminate | Removed in an app release. Old versions keep it. Test behaviour when Adobe endpoints stop |
| C39 | Adobe Edge Network datastreams and Meta CAPI event forwarding | Server-side forwarding to Meta | Adobe Edge Network | Launch owner | Remove | Eliminate | Stops Mar 17, 2027 regardless |
| C40 | Adobe RT CDP event feeds | Streaming from the SDKs and Coles ID events into RT CDP | Adobe RT CDP | WS1 | Remove (RT CDP decommission is WS1) | Eliminate | Other RT CDP logic must be rehomed in WS1 |

### Contingency components (only if invoked)

| Comp ID | Component | Description | Technology | Team | Impact Type | TIME Status | Impact Remarks/Links |
|---|---|---|---|---|---|---|---|
| C41 | Tool native destinations | Tool forwards directly to Meta CAPI, bypassing APIM and Kafka | Tool feature | Event Collection team | New (temporary) | Tolerate | TD-01. Needs sign-off. Set a date to return to Kafka |
| C42 | Amperity Event Streams SDK via Launch | Browser-only SDK sends web events to an Amperity event stream through the existing tag manager | Amperity JS SDK | WS1, Launch owner | New (temporary) | Tolerate | Web only. Route to Meta CAPI unproven. Write key security |
| C43 | Snowflake purchase and identity batch data | Existing data, refreshed every 24 hours, feeds CX Spine testing and use cases | Snowflake | Data team | No change (used as interim source) | Tolerate | No real-time use cases until the platform is live |

## Infrastructure View

Since this is a new platform, infrastructure needs a named design. The source notes list the requirements below but don't yet give technology, sizing or owners. Rows marked *(inferred)* come from the requirements and need confirming with the Infrastructure Architect. Nothing below is a decision.

| ID | Layer | What is needed | Impact Type | Environments | Owner | Open points |
|---|---|---|---|---|---|---|
| INF-01 | Event collection tool hosting | Vendor SaaS or hosted in Coles' cloud. Collector endpoints for web and app, schema validation, quarantine. Australian data residency TBC | New | Dev, test, prod | Event Collection team, Infrastructure | Hosting model (KDD14). Residency. Availability SLA |
| INF-02 | Tool credentials | One source per channel per environment with its own write key. Browser keys are public, so use the tool's public-client setup. Server-side keys (AEM, Sitecore) in a secrets store | New | Dev, test, prod | Security, Event Collection team | Secrets store product and rotation process |
| INF-03 | APIM gateway | New event API product. Authenticated tool-to-APIM calls. Rate limits and throttling sized for peak. Error responses | New | Dev, test, prod | Integrations | Auth method. Single vs batched events. Lead time |
| INF-04 | Kafka | New topics, partitions keyed on user ID, retention for replay, ACLs per producer and consumer, dead letter topic | New topics on existing platform | Dev, test, prod | Integrations | Kafka platform. Retention limit for PII. Capacity for peak |
| INF-05 | Schema registry | Registry or equivalent for validation on both paths | New or Modify | Dev, test, prod | Integrations | Existing registry? Format |
| INF-06 | Consumer runtime | Compute to run Kafka Connect or consumers for Snowflake, Braze, Meta CAPI and Amperity. Scaling, restart, deployment *(inferred)* | New | Dev, test, prod | Integrations | Platform. Sizing |
| INF-07 | Snowflake | Raw event schema and tables. Connector user, role and warehouse. Masking policies for PII | New | Dev, test, prod | Data team, Snowflake admin | Landing location. Cost from ingestion volume |
| INF-08 | Network and access | Connectivity from tool to APIM. APIM to Kafka. Kafka to Braze, Meta, Amperity and Snowflake. IP allow-lists where destinations need them *(inferred)* | New | All | Infrastructure, Security | Egress path to Meta, Braze and Amperity |
| INF-09 | Identity and access | User access and roles in the tool. Producer and consumer access in Kafka. PII access limited to what each destination needs | New | All | Security | Role model |
| INF-10 | Observability | Logging, monitoring, alerting and dashboards for tool, APIM, Kafka, producers, connectors, Braze and Meta routes. Named owner per layer. Daily count of excluded product line items | Modify (onboard new components) | All | Integrations, Event Collection team | Monitoring stack. Alert thresholds. On-call |
| INF-11 | CI/CD and packaging | Pipelines to publish wrappers (Maven, Swift Package Manager, Gradle as examples), generate code from the schema and run breaking-change checks | New | Build | Dev teams, Platform | Pipeline tooling. Repo hosting |
| INF-12 | Environment separation | Test events must never reach production destinations. Each destination has a non-production target | New | Dev, test | All | Non-prod Braze, Meta test, non-prod Amperity |
| INF-13 | Capacity and performance | Size APIM, Kafka, connectors and the Braze integration for peak trading. Load test at peak | New | Test, prod | Integrations | Peak volume figure |
| INF-14 | Resilience, backup and recovery | Retries on every producer. Kafka retention and replay after outage. Dead letter replay. Recovery Order milestone | New | Prod | Infrastructure Architect | RTO, RPO, Recovery Order |
| INF-15 | Release and change windows | Holiday code and release freezes. App store release cycle | n/a | Prod | Programme | Freeze dates |

## Impacted Streams

| Stream / team | What changes | Components |
|---|---|---|
| WS3 Event Collection team | Tool, schema, wrappers, tool config, Meta CAPI route, Task 19 decision, decommission | C10 to C16, C25, C37 to C41 |
| AEM / supermarket web | Data layer, Launch config, Java wrapper, pixel event_id, order number | C01 to C03, C34 |
| Sitecore / Liquorland | New data layer, GTM config, Java wrapper | C04 to C06 |
| iOS and Android | New SDK, capture layer, consent and ATT, remove Adobe Mobile SDK | C07 to C09, C13, C14, C38 |
| Integrations / API Management | APIM endpoint, Kafka topics, registry, DLQ, consumer runtime, connectors | C17 to C21, C24, C26, C27, INF-03 to INF-06 |
| Data team (WS5) | EDP raw tables, connector, masking | C22, C23, C32 |
| Coles ID platform | Kafka producer | C28 |
| Digital receipts | Kafka producer | C29 |
| WS1 (CDP consolidation, Amperity, Meta CAPI migration) | Amperity input route, Meta route, baseline, cutover, RT CDP decommission | C25, C26, C31, C35, C40 |
| WS2 (Braze) | Receives events, external_id, go-live | C24, C30 |
| WS4 (offers) | Boundary between offer events and loyalty events | None directly |
| Paid Social | Baseline, parallel run, exclusions, event_id | C16, C25, C33, C34 |
| Privacy, Security, Architecture, Procurement | Reviews and sign-offs | All |
| Infrastructure | Hosting, network, secrets, observability, CI/CD, capacity, recovery | INF-01 to INF-15 |

## New/Modified Services and Interfaces

Delivery Phase: MVP is Phase 1 narrowed to Purchase and Identity events. Teams listed are sender then receiver.

### Target state integrations

| ID | Integration Name | Data Entity (L1/L2) Changes | Impact / Status | Source System/ Component | Destination System/ Component | End to End Flow | Integration Type | Delivery Phase | Team | Impact Remarks/links |
|---|---|---|---|---|---|---|---|---|---|---|
| I01 | Touchpoints to event collection tool (F-01) | Behavioural events in the canonical envelope (new) | New | C01, C04, C07, C08 | C10 | Page or screen event, wrapper adds envelope, validates, checks consent, tool SDK sends | Event, SDK over HTTPS | 1 (Liquorland in 2) | Platform group to Event Collection team | MVP: Purchase and Identity events |
| I02 | Tool to APIM (F-02) | Canonical envelope (new) | New | C10 | C17 | Authenticated HTTPS delivery, webhook or forwarding destination | API | 1 | Event Collection team to Integrations | Single or batched TBC. Size for peak |
| I03 | APIM to Kafka (F-03) | Validated events to topics. Invalid to dead letter | New | C17 | C18, C19 | APIM publishes to topic. Validation level TBC | Event publish | 1 | Integrations | |
| I04 | Coles ID to Kafka (F-04) | Sign-up, authentication, profile events (new) | New | C28 | C18 | Producer validates and publishes. Partition by user ID | Event (Kafka producer) | TBC (3, or earlier if CX Spine needs) | Coles ID team to Integrations | PII on profile updates |
| I05 | Digital receipts to Kafka (F-05) | Online and offline purchase events (new) | New | C29 | C18 | Producer validates and publishes | Event (Kafka producer) | TBC | Digital receipts team to Integrations | Latency unknown |
| I06 | Kafka to EDP (F-06) | All events landed raw (new tables) | New | C18 | C23 via C22 | Connector reads topics, lands with envelope, PII masked | Connector | 2, or MVP if CX Spine needs | Integrations to Data team | Replay after failure |
| I07 | Kafka to Braze (F-07) | Events mapped to Braze custom events and purchases | New | C18 | C30 via C24 | Consumer maps, batches for rate limits, matches on profile ID | API | 2 | Integrations to WS2 | Anonymous users can't be matched |
| I08 | Kafka to Meta CAPI (F-08 target) | Conversion events with matching data (new) | New | C18 | C33 via C25 | Consumer applies exclusion filter, sends with event_id | API | 1 | Event Collection team to Paid Social | Inferred flow. Built in WS1 Task 8 |
| I09 | Kafka to Amperity (MVP) | Purchase and Identity events into Amperity (new input) | New | C18 | C31 via C26 | Consumer calls Amperity Real-time API *(inferred)* | API (TBC) | 1 (MVP) | Integrations to WS1 | Route undefined. Real-time features may need enabling |
| I10 | Schema repo to wrappers, tool, Kafka registry | Generated builders and validation config | New | C15 | C10, C12 to C14, C20 | CI generates artefacts from one master schema | CI pipeline | 1 | Event Collection team | Which format is master is open |
| I11 | Dead letter topic to fix and replay | Failed events | New | C19 | C18 | Alert, fix, replay | Operational | 1 | Integrations | Named owner needed |
| I12 | Application and platform telemetry to monitoring | Logs, metrics, alerts | Modify | C10, C17, C18, C21, C28, C29 | Monitoring stack | Collect and alert | Telemetry | 1 | Integrations | Owner per layer |

### Contingency and fallback integrations (only if invoked)

| ID | Integration Name | Data Entity (L1/L2) Changes | Impact / Status | Source System/ Component | Destination System/ Component | End to End Flow | Integration Type | Delivery Phase | Team | Impact Remarks/links |
|---|---|---|---|---|---|---|---|---|---|---|
| I13 | Tool native destination to Meta CAPI (F-08 interim) | Same events and schema | New (temporary) | C10 | C33 | Tool forwards direct, bypassing APIM and Kafka | API (native) | 1 (contingency) | Event Collection team to Paid Social | TD-01 |
| I14 | Adobe Launch to Amperity event stream (Event Streams SDK) | Web purchase and identity events into Amperity | New (temporary) | C03, C42 | C31 | Browser SDK posts one event per request to the Amperity collector with a write key | Event, SDK over HTTPS | 1 web only | WS1, Launch owner | Browser only. Doesn't add client IP. Route to Meta unproven |
| I15 | Snowflake to CX Spine and Amperity (existing batch data) | None (existing data, 24-hour refresh) | No change | C43 | C31, CX Spine | Existing batch updates, used as interim source | Snowflake share or bridge (TBC) | MVP fallback | Data team | No real-time use cases |
| I16 | Amperity batch to Meta CAPI (option 7) | Purchases only | No change or Modify | C31 | C33 | Scheduled batch backstop | Batch API | 1 (optional) | WS1 | Daily. No fbp/fbc |

### Existing integrations kept, changed or removed

| ID | Integration Name | Data Entity (L1/L2) Changes | Impact / Status | Source System/ Component | Destination System/ Component | End to End Flow | Integration Type | Delivery Phase | Team | Impact Remarks/links |
|---|---|---|---|---|---|---|---|---|---|---|
| I17 | Meta pixel to Meta (IP-03) | Add or confirm shared event_id with CAPI | No change (event_id TBC) | C34 | C33 | Browser to Meta | Browser tag | 1 | Paid Social | Keep |
| I18 | Touchpoints to Adobe Web and Mobile SDK (IP-01a) | n/a | Remove | C01, C07, C08 | C37, C38 | Replaced by I01 | SDK | After parallel run | Launch owner, app teams | Mechanism not documented |
| I19 | Adobe SDK to RT CDP (IP-01) | Up to 10 events | Remove | C37, C38 | C40 | Replaced by I01 to I03, I06, I07 | Streaming | Before Mar 17, 2027 | WS1, Launch owner | RT CDP logic beyond events is WS1 |
| I20 | Adobe Web SDK to Meta CAPI (IP-02) | Conversion events | Remove | C39 | C33 | Replaced by I08 or I13 | Event forwarding | Before Mar 17, 2027 | Launch owner, Paid Social | Stops Mar 17 regardless |
| I21 | Coles ID to RT CDP (IP-04) | Sign-up, registration, profile | Remove | Coles ID | C40 | Replaced by I04 | Events | Before Mar 17, 2027 | Coles ID team, WS1 | |
| I22 | Product exclusion script in Launch to Meta | Hierarchy-based filter | Remove (after move) | C03 | C33 | Replaced by C16 in the route | Script | With I08 cutover | Paid Social | Parity test first |

## Data Assessment

Classification levels, approvals and entity names against the LeanIX data objects are **TBC**. The classifications below show only that the data is personal information, per the notes. Approval status is not started for all rows.

| Entity | Key Fields | Classification | Data Provider System/s | Consuming System/s | Business process / capability | Usage Rationale | Approval Status |
|---|---|---|---|---|---|---|---|
| Behavioural event (envelope) | event_id, event_type, schema_version, timestamp, source, user_id, user_id_type, anonymous_id | PI, level TBC | Websites, apps (via C10) | Kafka, EDP, Braze, Amperity, Meta (subset) | Customer behaviour collection | Journeys, audiences, conversion tracking | Not started |
| Purchase event | Order number (event_id), products with five-level merchandise hierarchy, value, hashed email and phone, hashed Coles ID, fbp/fbc, IP, user agent | PI, level TBC | Websites, apps, digital receipts | Meta CAPI, Amperity, EDP | Paid media measurement, MVP | Meta conversions and CX Spine | Not started. Privacy approval pending |
| Identity event | user_id, user_id_type (Coles ID or Flybuys ID), anonymous_id | PI, level TBC | Websites, apps, Coles ID | Amperity, EDP | Identity resolution | Stitch anonymous and known profiles | Not started |
| Coles ID profile event | Sign-up, authentication, profile update fields | PI, level TBC | Coles ID | Kafka, EDP, Braze | Customer identity | Journeys and EDP | Not started. Field list TBC with Privacy |
| Digital receipt event | Order number, products, channel, ID (Coles ID online, Flybuys ID offline, TBC) | PI, level TBC | Digital receipts | Kafka, EDP, Meta (option 4) | Purchase record | Purchase events | Not started |
| Product exclusion list | Hierarchy path rules (about 81) | Not PI | Launch script today, new repo | Meta CAPI route | Privacy and Meta compliance | Keep restricted products out of Meta | Owner TBC |
| Quarantined and dead letter events | As the original event | PI, level TBC | Tool, Kafka | Replay tooling | Reliability | Fix and replay | Retention and access TBC |

## Key Sequence Diagrams

Sequences are shown as numbered steps in tables.

### SD1: MVP purchase event (Kafka-first)

| Step | From | To | Action |
|---|---|---|---|
| 1 | Customer | Supermarket site or app | Completes an order |
| 2 | Confirmation page data layer or app capture layer | Wrapper or tool SDK | Purchase event with order number as event_id |
| 3 | Wrapper | Wrapper | Adds envelope, validates against schema, checks consent. Applies the product exclusion filter if the event is bound for Meta |
| 4 | Wrapper | Event collection tool | Sends event |
| 5 | Event collection tool | Event collection tool | Validates. Invalid goes to quarantine |
| 6 | Event collection tool | APIM | Authenticated HTTPS delivery |
| 7 | APIM | Kafka | Publishes to topic, partitioned by user ID. Invalid to dead letter topic |
| 8 | Kafka consumer (Amperity route) | Amperity | Delivers event (route to confirm) |
| 9 | Kafka consumer (Meta route) | Meta CAPI | Sends with matching data and the same event_id as the pixel |
| 10 | Meta | Meta | Deduplicates pixel and CAPI on event_name and event_id |

### SD2: Identity event

| Step | From | To | Action |
|---|---|---|---|
| 1 | Customer | Site or app | Signs in or registers |
| 2 | Data layer or app capture layer | Wrapper | Identity event with user_id, user_id_type and anonymous_id |
| 3 | Wrapper, tool, APIM | Kafka | As SD1 steps 3 to 7 |
| 4 | Kafka consumer | Amperity | Delivers event |
| 5 | Amperity | Amperity | Links anonymous ID to Coles ID and to Flybuys ID (rule to confirm with WS1) |

### SD3: Invalid event and replay

| Step | From | To | Action |
|---|---|---|---|
| 1 | Producer (tool or internal) | Validation | Event fails the schema |
| 2 | Validation | Quarantine (tool) or dead letter topic (Kafka) | Event held, alert raised |
| 3 | Named owner | Schema or source | Fixes the cause |
| 4 | Replay tooling | Kafka | Replays the held events. Destinations deduplicate on event_id |

### SD4: Contingency, Kafka not ready (Task 19 no-go)

| Step | From | To | Action |
|---|---|---|---|
| 1 | Wrapper | Event collection tool | Same events and schema as SD1 |
| 2 | Event collection tool | Meta CAPI | Native destination sends directly, bypassing APIM and Kafka |
| 3 | Event collection tool | Adobe parallel run | Adobe Web SDK feed and new feed run with the same event_id until parity is proven |
| 4 | Later | Route switch | Replace the native destination with the Kafka route. No schema change |

### SD5: Cutover and decommission

| Step | From | To | Action |
|---|---|---|---|
| 1 | Paid Social | Meta baseline | Baseline captured before the parallel run |
| 2 | Parallel run | Parity report | Completeness, EMQ, latency, CPA, ROAS, exclusion parity compared with baseline |
| 3 | Event Collection lead | Cutover | Approves once parity is met and Task 1 events are replaced or retired |
| 4 | Launch owner | Launch | Removes Web SDK extension, rules, Edge Network datastreams and forwarding. Leaves Analytics and Target |
| 5 | App teams | App release | Removes Adobe Mobile SDK |
| 6 | WS1 | RT CDP | Decommissioned Mar 17, 2027 |

## Delivery Fallbacks (MVP Feb 10, 2027)

Pull in order. Each needs Event Collection lead sign-off. Plans match the Event Collection Mitigation Strategies document.

| Plan | What changes | Components and integrations affected | Cost or risk |
|---|---|---|---|
| A (baseline) | Tool, APIM, Kafka, Amperity and Meta. Web, iOS, Android | C10 to C26 | Needs tool decision, APIM and app release slots |
| B | Tool native Meta CAPI destination for the MVP. Kafka later | C41, I13. Defers C17 to C19 for Meta | Two routes (TD-01) |
| C | Web first, apps later | C07, C08 deferred | Apps keep the Adobe Mobile SDK until release, before Mar 17 |
| D | Web first via the existing tag manager and Amperity Event Streams SDK | C42, I14 | Events land in Amperity only. Meta route unproven. Apps not covered |
| E | Use existing Snowflake purchase and identity data (24-hour batch) | C43, I15 | No real-time use cases until the platform is live |
| F | Limit MVP events to Meta's minimum plus CX Spine needs | Fewer wrapper and data layer changes | Unmapped events must be retired or moved |
| G | Defer product exclusion improvements. Reproduce today's logic | C16 | Inherited weaknesses stay (TD-04) |
| H | Defer wrapper generation. Hand-write for MVP events | C12 to C15 | Drift risk |
| Last resort | Amperity daily batch for purchases only (option 7) | C35, I16 | No fbp/fbc. Hard to show non-degradation alone |

## Established Patterns and Deviations

| Pattern / standard | How it is applied | Deviation |
|---|---|---|
| Kafka first | External events tool, APIM, Kafka. Internal events direct | No |
| Snowflake EDP system of record | Raw landing of every event | No |
| Canonical schema with generated wrappers | One master schema | No |
| Dead letter topic and replay | Invalid events held | No |
| Partition by user ID | Keeps order per customer | No |
| Pixel plus server-side CAPI | Pixel stays, CAPI added with shared event_id | No |
| Internal events bypass the tool | Control licence cost and validation | Yes. Deliberate |
| Native destination forwarding | Interim and contingency only | Yes. Protects Mar 17. Switch-back date TBC |
| APIM in front of Kafka | Authenticated HTTPS from tool | TBC. Some tools write to Kafka directly. Architecture to confirm |
| Enterprise patterns for monitoring, secrets, CI/CD, hosting | TBC | TBC. Infrastructure Architect to confirm |

## Technical Debt

Owners and target dates are TBC unless stated.

| ID | Description | Origin | Impact if not addressed | Proposed remediation | Owner | Target date |
|---|---|---|---|---|---|---|
| TD-01 | Interim native destination to Meta CAPI bypassing APIM and Kafka | Introduced (only if Task 19 is no-go) | Permanent contingency, two routes | Replace with the Kafka route one destination at a time | TBC | TBC. Date required |
| TD-02 | Adobe SDK and new SDK in parallel on web and apps | Introduced | Page performance cost, duplicate events | Remove Adobe SDK at decommission | TBC | Before Mar 17, 2027 |
| TD-03 | Old app versions keep the Adobe Mobile SDK | Inherited | Misbehaviour when Adobe endpoints stop | Test. Decide whether to force an update | TBC | Before Mar 17, 2027 |
| TD-04 | Product exclusion list hard-coded in Launch, exact-string match, fails open | Inherited | Restricted products could reach Meta | One version-controlled list with owner. Consider fail-closed | TBC | TBC |
| TD-05 | Liquorland has no data layer | Inherited | Blocks Liquorland events | Build in Phase 2 | Sitecore team | Before Phase 2 |
| TD-06 | Analytics and Target on legacy at.js in the same Launch property | Inherited | Accidental removal risk | Rule-by-rule check. Leave unchanged | TBC | n/a |
| TD-07 | Amperity batch backstop with less data than the RT CDP feed | Introduced (only if adopted) | Gaps in match data and latency | Backstop only | TBC | TBC |
| TD-08 | RT CDP real-time logic with no confirmed new home | Inherited | Functional gap at decommission | Rehome in WS1 | WS1 | Before Mar 17, 2027 |
| TD-09 | Web events sent to Amperity through the Event Streams SDK, outside Kafka *(only if invoked)* | Introduced | Second collection path, no schema validation, no EDP or Braze copy | Retire or reconcile when the tool arrives | TBC | TBC |
| TD-10 | Use cases running on 24-hour Snowflake batch data *(only if invoked)* | Introduced | No real-time use cases | Switch to the real-time feed when the platform is live | TBC | TBC |

# Appendices

## Appendix A - Privacy Checklist

- [ ] Have we completed a PIA for submission to the privacy council? Not started
- [ ] Have we confirmed what data needs to be collected to support the use cases? Purchase and Identity events for the MVP. Full list TBC with the Task 1 audit
- [ ] Describe who needs to access the data (incl. operations) and under what circumstances. TBC. Roles for the tool, Kafka consumers, EDP, Braze and Amperity
- [ ] Are these access patterns using pre-established patterns of access? TBC
- [ ] Do we have specific requirements around seeding production data into non-prod environments? Test events must never reach production destinations. Seeding TBC
- [ ] Describe the flows of the PI data. See Integrations I01 to I16 and the Data Assessment
- [ ] Are these patterns using pre-established patterns? TBC
- [ ] Describe the components that are storing PI data. Tool (raw events, quarantine), Kafka (retention, dead letter), EDP raw tables, Amperity, Braze, Meta
- [ ] Are these storage patterns using pre-established patterns? TBC

Last Updated: 2026-11-30

## Appendix B - Document and Storage Policy Checklist

Does the solution store or process data relating to any of the following areas:

- [ ] Company Records
- [ ] Financial Records
- [ ] Risk, Regulatory and Compliance Records
- [ ] Contracts and Legal Documentation
- [ ] Employee Records
- [ ] Insurance/ Safety/ OHS / WorkCover Records
- [ ] Tax Records
- [x] Personal Information
- [ ] Payment Card Industry (PCI) data. Not expected: events carry order numbers and products, not card data (to confirm)
- [ ] None of the above

Last Updated: 2026-11-30

Retention periods for the tool, Kafka and EDP raw tables are TBC and must conform to the Document Retention and Storage Policy.
