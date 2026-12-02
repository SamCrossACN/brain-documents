# High Level Design: Event Collection (Workstream 3)

| | |
|---|---|
| **Version** | 0.1 |
| **Status** | Draft |
| **Author** | TBC |
| **Last updated** | 2026-11-25 |

Built from [High Level Design Notes](High%20Level%20Design%20Notes.md) and [Event Collection HLD.drawio](Event%20Collection%20HLD.drawio), using the HLD template. Anything not stated in the source notes is marked **TBC**. Ratings and priorities marked *(proposed)* are my judgement, not taken from the notes, and need validating.

## 1. Overview

### 1.1 Business Objective

**Problem / opportunity:** Coles collects customer behaviour events (browse, cart, purchase) with the Adobe Web and Mobile SDK. The SDK is part of the Adobe RT CDP licence and stops on **March 17, 2027**. It carries at most 10 configured events, used mainly for abandoned cart and abandoned browse journeys, and it also forwards conversion events to the Meta Conversions API (CAPI). Coles Plus Transformation needs timely, personalised offers triggered by behaviour, which the current set-up can't support.

**Desired outcome:** A new event collection tool (Snowplow or Rudderstack, decision pending) captures events from the supermarket website, Liquorland website, iOS app and Android app, and sends them through a Kafka-first architecture to Snowflake (EDP), Braze and other destinations. Internal Coles events (Coles ID, digital receipts) go straight to Kafka. The Adobe SDKs are then decommissioned without losing any capability.

**Success measures:**
* Meta ad performance does not degrade: event completeness, Event Match Quality, server-side events received, latency (P50, P95), CPA, ROAS and attribution accuracy match or beat the baseline, proven in a parallel run before March 17, 2027
* Every event in the Adobe SDK inventory is replaced or explicitly retired, with an owner's agreement
* Events from every source land in EDP and reach Braze in testing, within an agreed latency (target TBC)
* Abandoned cart and abandoned browse journeys run on the new route with volumes and conversion in line with today
* The Adobe Web SDK and Mobile SDK are removed, and Adobe Analytics and Adobe Target still work

### 1.2 High Level Business Requirements

Priorities are *(proposed)*.

| ID | Requirement | Priority (Must / Should / Could) |
|---|---|---|
| BR-01 | Replace Adobe SDK event collection before March 17, 2027 | Must |
| BR-02 | Replace the Meta CAPI feed with no degradation in Meta ad performance, deduplicated against the pixel and validated in a parallel run before March 17, 2027 | Must |
| BR-03 | Capture events from the supermarket website, Liquorland website, iOS app and Android app (phased: supermarket, iOS, Android first; Liquorland in Phase 2) | Must |
| BR-04 | Route events Kafka-first (tool > APIM > Kafka) to Snowflake EDP, Braze and other destinations | Must |
| BR-05 | Define every event once in a canonical, versioned schema with governance, shared by external and internal events | Must |
| BR-06 | Move abandoned cart and abandoned browse journeys to the new route (Phase 2), including Liquorland | Must |
| BR-07 | Send internal events (Coles ID, digital receipts) straight to Kafka to keep event collection licence cost down | Should |
| BR-08 | Respect consent and privacy: marketing consent per profile, PII handling, and reproduce the Meta product exclusions | Must |
| BR-09 | Support loyalty journey events across all four channels (Phase 3, use case to be defined) | Should |
| BR-10 | Decommission the Adobe SDKs without removing Adobe Analytics or Adobe Target | Must |

#### Out of Scope

* Adobe Analytics and Adobe Target on the supermarket website. They run on legacy JavaScript (at.js) snippets, are not changing, and must not be removed by mistake
* Liquorland analytics and personalisation (unchanged)
* Adobe Launch itself (stays as the supermarket tag manager) and the Meta pixel (stays on the website)
* RT CDP decommission and rehoming of RT CDP logic (WS1)
* Braze journeys, content and campaigns (WS2)
* Offer logic and offer redemption tracking (WS4)
* Data models, attributes and reporting built on the events in Snowflake (WS5)
* Server-side conversion tracking for other ad platforms (Google, TikTok), Meta Conversions Lift Testing, historical backfill into Meta, Meta Catalog and Collection Ads (per the Meta CAPI BRD)

### 1.3 Key Stakeholders

Only one named stakeholder appears in the source notes. Other rows are teams listed in the workstream overview, with SMEs TBC. Involvement is TBC for all.

| Name | Role / Team | Involvement (Sponsor / Owner / Approver / Consulted / Informed) |
|---|---|---|
| Luke Higgins | Accenture, Lead Enterprise Architect | TBC |
| TBC | Event Collection team (lead) | TBC (the lead decides internal sources, signs off tool selection and contingency) |
| TBC | Integrations / API Management team | TBC (builds APIM, provisions Kafka) |
| TBC | AEM development team, Adobe Launch owner | TBC |
| TBC | Sitecore development team, GTM owner | TBC |
| TBC | iOS development team, Android development team | TBC |
| TBC | Coles ID platform team | TBC |
| TBC | Digital receipts team | TBC |
| TBC | Paid Social team | TBC |
| TBC | Data team (Snowflake) | TBC |
| TBC | Architecture, Privacy, Security, Procurement | TBC (sign-offs) |
| TBC | WS2 (Braze), WS1 (RT CDP, Meta CAPI migration), WS4 (offers) | TBC |

## 2. Current State

**Summary:** The Adobe Web SDK (supermarket website, through Adobe Launch) and Adobe Mobile SDK (iOS and Android) stream up to 10 events to Adobe RT CDP in real time. RT CDP runs the abandoned cart and abandoned browse journeys and other real-time logic (registered not shopped audience, holdout and strata assignment). The Web SDK also forwards conversion events server-side to Meta CAPI through Edge Network event forwarding, alongside the Meta pixel running in the browser. Coles ID events (sign-up, registration, profile updates) also go to RT CDP. The Liquorland website (Sitecore, Google Tag Manager) has no data layer and is not known to send events to RT CDP (TBC). Kafka exists as an enterprise platform but isn't known to carry MarTech events, and there is no APIM endpoint for event collection. Amperity separately sends in-store purchases to Meta CAPI as a daily batch and audiences to Meta, both unaffected.

### 2.1 Current State Diagram

No event-collection-specific current state diagram exists yet. Use these:

* Enterprise current state: [Current State Architecture.png](../../Current%20State%20Solution/Current%20State%20Architecture.png), with paths IP-01 to IP-19 described in [Current State Solution](../../Current%20State%20Solution/Current%20State%20Solution.md)
* The current-state strip (Adobe SDK, RT CDP, Meta flows) at the bottom of the target diagram, in [Event Collection HLD.drawio](Event%20Collection%20HLD.drawio)

![Current state diagram](../../Current%20State%20Solution/Current%20State%20Architecture.png)

**Diagram source:** `Notes/Current State Solution/Current State Architecture.png` (enterprise level). Event-collection paths: IP-01, IP-01a, IP-02, IP-03, IP-03a, IP-04.

| Current path | From > To | Data | Future |
|---|---|---|---|
| IP-01a | Customer touchpoints > Adobe Web / Mobile SDK | Web and app events (mechanism not documented) | Replace |
| IP-01 | Adobe SDK > Adobe RT CDP | Max 10 events, real-time | Replace with tool > APIM > Kafka |
| IP-02 | Adobe Web SDK > Meta CAPI | Conversion events, server-side forwarding | Replace before March 17, 2027 |
| IP-03 | Meta pixel > Meta | Conversion and browsing events, browser-side | Keep |
| IP-04 | Coles ID > Adobe RT CDP | Sign-up, registration, profile updates | Replace with Coles ID > Kafka |

### 2.2 Known Constraints

| ID | Constraint | Type (Technical / Commercial / Regulatory / Timeline / Resource) | Source / Owner |
|---|---|---|---|
| C-01 | Adobe RT CDP licence renewal on March 17, 2027. The Web SDK, Mobile SDK and Meta CAPI forwarding stop that day | Timeline | Project Overview |
| C-02 | The Meta CAPI replacement must be live, deduplicated and validated in a parallel run before March 17, 2027 | Timeline | Meta CAPI BRD |
| C-03 | Holiday code and release freezes over Christmas (dates TBC) | Timeline | Project Overview |
| C-04 | The design phase is 4 months with all workstreams in parallel | Timeline | Project Overview |
| C-05 | The tool decision (Snowplow vs Rudderstack) gates tool setup, wrappers, channel implementation and Phase 1 | Timeline | Task 2 |
| C-06 | The APIM event endpoint doesn't exist. Integrations owns design, build and lead time (TBC) | Resource | Task 12 |
| C-07 | The data layer must be designed and built before SDK implementation, not in parallel | Technical | WS3 overview |
| C-08 | The Liquorland website has no data layer and needs a new build in Sitecore | Technical | Task 5 |
| C-09 | Mobile SDK changes only reach customers through app releases and updates | Technical | Tasks 10, 11 |
| C-10 | Event collection tools charge per event or per user, so internal events bypass the tool | Commercial | WS3 overview |
| C-11 | Privacy Act 1988 and Meta data processing terms apply. Consent must be in place for Meta tracking | Regulatory | Meta CAPI BRD |
| C-12 | Identity: events are keyed on Coles ID or Flybuys ID. There is no golden ID in the event stream and profiles aren't merged | Technical | Task 3 |
| C-13 | The Meta pixel stays. Pixel and CAPI events must share event_name and event_id to deduplicate | Technical | Meta CAPI BRD |
| C-14 | Adobe Analytics and Target share the Adobe Launch property and run on legacy snippets that must stay | Technical | Task 23 |
| C-15 | Hosting and data residency for the tool (Australia hosting TBC) | Regulatory | Task 2 |

### 2.3 Impact Analysis

Impact ratings are *(proposed)*.

| Area affected | Description of impact | Impact (High / Medium / Low) | Mitigation / Action |
|---|---|---|---|
| Meta paid social | Server-side CAPI feed is replaced. Degradation hits ad measurement, optimisation and audiences | High | Capture baseline first. Parallel run with shared event_id. Cutover criteria. Product exclusion parity testing |
| Abandoned cart and browse journeys | Move from RT CDP to Braze via Kafka. Stop on March 17, 2027 if Phase 2 lands late | High | Bring supermarket and app Phase 2 forward, agree a pause, or find an interim |
| Other RT CDP real-time logic | Registered not shopped, holdout and strata assignment have no confirmed home | High | Tracked as a cross-workstream open item, not solved in WS3. Confirm owner in WS1 |
| Supermarket website (AEM, Adobe Launch) | Data layer aligned to the schema. Launch loads the new tool alongside the Adobe SDK | Medium | Check Analytics and Target are unaffected. Check page performance with both loaded |
| Liquorland website (Sitecore, GTM) | New data layer build. Tool loaded through GTM | High | Plan Sitecore build early. Check existing GTM tags |
| iOS and Android apps | New SDK in an app release. Old versions keep the Adobe SDK | Medium | Release early. Track adoption. Decide whether to force an update |
| Coles ID and digital receipts | Each adds a Kafka producer | Medium | Early commitment on timeline and SLA. Privacy approval of PII fields |
| Integrations team | New APIM endpoint and Kafka topics | High | Engage early. Size for peak trading |
| Data team (Snowflake) | New raw event tables and connector | Medium | Agree landing design, ownership and latency |
| WS2 (Braze) | Receives events. Depends on Braze go-live and external_id decision | Medium | Align timeline and identity decision |
| Privacy and consent | New identifiers sent to Meta. New PII flows through Kafka | High | Privacy sign-off on identifiers, PII fields and consent point |
| Customers | No intended change to the customer experience. Journeys must keep respecting consent | Low | Parallel runs before cutover |

## 3. Target State

**Summary:** A new event collection tool captures events from the four external channels through thin wrapper libraries (Java, Swift, Kotlin) that follow one canonical event schema. The tool sends events to a new APIM endpoint, which publishes them to Kafka. Internal systems (Coles ID, digital receipts) publish directly to Kafka through their own producers, bypassing the tool. Kafka validates events against the schema, sends invalid ones to a dead letter topic, and fans events out to Snowflake EDP (raw landing), Braze (real-time journeys) and Meta CAPI. Delivery is phased: Phase 1 replaces the Meta CAPI feed (supermarket, iOS, Android), Phase 2 moves abandoned cart and browse (adds Liquorland), Phase 3 adds loyalty journey events (all four channels). If Kafka isn't ready for Phase 1, the tool's native destinations forward events to Meta CAPI as an interim, switching back to Kafka later with no schema change. The Adobe SDKs and their Edge Network forwarding are then decommissioned.

### 3.1 Target State Diagram

The diagram is a draw.io file. A PNG export isn't available yet, so it isn't embedded here.

**Diagram source:** [Event Collection HLD.drawio](Event%20Collection%20HLD.drawio)

Text outline of the diagram:

```
Customer touchpoints ──→ Event collection tool ──→ APIM ──┐
(supermarket web, Liquorland web,   (Snowplow or            ├─→ Kafka ──→ Braze
 iOS, Android)                       Rudderstack)           │          ──→ EDP raw event tables
Canonical schema ──────────────────→ (validation)           │          ──→ Meta CAPI (inferred route)
Coles ID ──→ Kafka producer ────────────────────────────────┤
Digital receipts ──→ Kafka producer ────────────────────────┘
Tool ──(native destination, interim/contingency, inferred)──→ Meta CAPI
Meta pixel ──→ Meta     Adobe SDK ──→ RT CDP and Meta (decommission)
```

**Status of components** (assumptions in italics, to confirm):

| Component | Status |
|---|---|
| Event collection tool, canonical schema, APIM endpoint, Kafka topics, EDP raw event tables | New |
| Supermarket website, Liquorland website, iOS app, Android app | *Modify* |
| Coles ID, digital receipts (add Kafka producer) | *Modify* |
| Meta pixel | *No modification* |
| Braze, Meta CAPI | *Out of scope* for WS3 (owned by WS2 and Paid Social) |
| Adobe Web SDK, Adobe Mobile SDK, Adobe RT CDP | Decommission |

Items not drawn: Adobe Analytics and Target snippets, tag managers and wrapper libraries as separate boxes, Amperity's in-store Meta feed, monitoring.

**Meta CAPI route options** (full comparison in [WS1 Task 8](../01.%20CDP%20Consolidation/08%20Meta%20CAPI%20Migration.md)):

| Route | Role |
|---|---|
| 1. Client > event collection tool > Kafka > Meta CAPI | **Coles preferred. Target architecture** |
| 2. Client > event collection tool > Meta CAPI (native destination) | Interim and contingency if APIM and Kafka aren't ready |
| 7. Amperity batch > scheduled Meta CAPI | Optional server-side backstop alongside 1 or 2 |
| 3, 4, 5, 6 | Not preferred. Amperity Real Time Profile or server-side variants |

The purchase event source (client-side, Amperity or digital receipts) is still open in WS1 Task 8.

### 3.2 Interface Details

Inbound and outbound are from the point of view of the event collection solution. Volumes, history and several attributes are TBC because they aren't in the notes. Data classification is shown only where the notes state it.

Internal hops (tool > APIM, F-02, and APIM > Kafka, F-03) are described in 3.3.

#### Inbound

| ID | Source > Destination | Data / payload | Method (API / file / share / event) | Push / Pull | Trigger mechanism | Frequency | Delta / Full | Data volumes | Data classification | History required | Owner |
|---|---|---|---|---|---|---|---|---|---|---|---|
| IN-01 (F-01) | Customer touchpoints > Event collection tool | Behavioural events in the canonical envelope | Event (tool SDK through wrapper libraries) | Push | User actions on site or app | Real-time | Delta (events) | TBC (Adobe audit, Task 1) | TBC. Carries user_id and anonymous_id | TBC | Platform group > Event Collection team |
| IN-02 (F-04) | Coles ID > Kafka | Sign-up, authentication, profile update events | Event (Kafka producer) | Push | Coles ID events | Real-time (SLA TBC) | Delta | TBC (authentication may be high volume) | Contains PII on profile updates. Fields TBC with Privacy | TBC | Coles ID platform team > Integrations |
| IN-03 (F-05) | Digital receipts > Kafka | Online and offline purchase events | Event (Kafka producer) | Push | Receipt generation | TBC (real time, batch or up to 24 hours) | Delta | TBC (every in-store transaction) | TBC | TBC | Digital receipts team > Integrations |

#### Outbound

| ID | Source > Destination | Data / payload | Method (API / file / share / event) | Push / Pull | Trigger mechanism | Frequency | Delta / Full | Data volumes | Data classification | History required | Owner |
|---|---|---|---|---|---|---|---|---|---|---|---|
| OUT-01 (F-06) | Kafka > EDP raw event tables | All events as received, with envelope | Event (Kafka to Snowflake connector, to confirm with Data team) | TBC | New event on topic | Latency target TBC | Delta (raw landing) | TBC | PII fields masked per EDP rules | Replay after failure required | Integrations > Data team |
| OUT-02 (F-07) | Kafka > Braze | Events mapped to Braze custom events and purchases | API (Kafka Connect HTTP sink, custom consumer or Braze connector, TBC) | TBC | New event on topic | Real-time | Delta | TBC | TBC | None stated | Integrations > Braze platform team |
| OUT-03 (F-08, inferred) | Kafka > Meta CAPI | Server-side conversion events with matching data | API (route built in WS1 Task 8) | TBC | New event on topic | Near real time | Delta | TBC | Hashed email and phone, hashed Coles ID, fbp/fbc, IP, user agent (Privacy approval pending) | None stated | Event Collection team > Paid Social |
| OUT-04 (F-08, interim) | Event collection tool > Meta CAPI | Same events through the tool's native destination | API (native destination) | Push | Event received by tool | Near real time | Delta | TBC | As OUT-03 | None stated | Event Collection team > Paid Social |

### 3.3 Data Flow

| Step | From | To | Description | Trigger / schedule |
|---|---|---|---|---|
| 1 | Data layer (AEM, Sitecore) and app event capture layer (iOS, Android) | Wrapper library | Pages and screens produce events using canonical event and attribute names | User action |
| 2 | Wrapper library (Java server-side, Swift, Kotlin; JavaScript SDK in browser through Adobe Launch and GTM) | Event collection tool | Adds the envelope (event_id, event_type, schema_version, timestamp, source, user_id, anonymous_id), validates against the schema, checks consent, sends | Event |
| 3 | Event collection tool | Tool validation | Validates against the loaded schema. Invalid events are dropped, quarantined or flagged (quarantine proposed) | Event |
| 4 | Event collection tool | APIM event endpoint | HTTPS, authenticated delivery of events (webhook or forwarding destination, to confirm). Size for peak trading | Event |
| 5 | APIM | Kafka | Publishes to the right topic. Validation at APIM is full, basic or pass-through (TBC) | Event |
| 6 | Coles ID, digital receipts | Kafka (internal topic) | Producers validate and publish, with retries and alerting. Partitioned by user ID so a customer's events stay in order | Source event |
| 7 | Kafka | Dead letter topic | Events failing schema validation are held for fix and replay, not dropped | Validation failure |
| 8 | Kafka | EDP raw event tables | Connector lands every event raw, with the envelope. PII masked per EDP rules | New event |
| 9 | Kafka | Braze | Events mapped to Braze custom events and purchases, matched on profile ID. Batched for rate limits | New event |
| 10 | Braze | Customer | Abandoned cart or browse journey triggers when no purchase follows within the agreed window (Phase 2). Logic sits in Braze or in a stream processor (open decision) | Event plus window |
| 11 | Kafka (target) or tool native destination (interim) | Meta CAPI | Server-side conversion events with matching identifiers. Product exclusions applied first. Pixel and CAPI share event_id (order number for purchases) | Event |
| 12 | Meta | Deduplication | Meta deduplicates pixel and CAPI events on event_name and event_id within its window (48 hours assumed) | At Meta |

### 3.4 Data Model

The notes define the event envelope and the destinations, but not the EDP table design (owned by the Data team, WS5).

| Entity / table | Grain | Key | Description | PII (Y / N) |
|---|---|---|---|---|
| Canonical event (envelope) | One event | event_id (order number for purchases) | event_type, schema_version, timestamp (UTC ISO 8601), source, user_id, user_id_type (Coles ID or Flybuys ID), anonymous_id. Event-specific payload is defined by use case tasks 20 to 22 | TBC. user_id and anonymous_id are identifiers. Schema marks PII fields |
| Purchase, add to cart, view content, initiate checkout events (Phase 1 additions, to confirm against the Task 1 inventory) | One event | event_id | Product-level detail including the five-level merchandise hierarchy (`tradeProfitCentre`, `categoryGroup`, `category`, `subCategory`, `className`), plus Meta matching data | Y (hashed email, phone, external_id, IP) |
| Coles ID events | One identity event | event_id, keyed on Coles ID | Sign-up, authentication, profile updates | Y (profile updates) |
| Digital receipt events | One purchase | event_id (order number for online) | Online and offline purchases. Online may be keyed on Coles ID, offline on Flybuys ID | TBC |
| Kafka topics (shared or split by source type, TBC) and dead letter topic | One message | Partition key: user ID | Transport of the envelope | TBC |
| EDP raw event tables | One event as received | event_id | Raw landing for internal and external events. Location and ownership TBC | TBC |
| Product exclusion list | One rule (partial hierarchy path) | Hierarchy path | About 81 rules today (1 at L1, 7 at L3, 19 at L4, 54 at L5). Must move to one version-controlled source | N |

**Relationships:** Every event, internal or external, carries the same envelope. Events are keyed on the profile ID (Coles ID or Flybuys ID) with the ID type alongside. There is no golden ID, and Flybuys and Coles ID profiles stay separate. A purchase event_id equals the order number, which ties the pixel event, the CAPI event and the digital receipt together. Products in a purchase carry the merchandise hierarchy used for exclusions.

### 3.5 Non-Functional Requirements

#### SLA / OLA

No SLA or OLA targets are agreed in the notes. Targets below come from the Meta CAPI BRD where it states them, otherwise TBC.

| ID | Type (SLA / OLA) | Measure | Target | Owner |
|---|---|---|---|---|
| NFR-01 | SLA | Meta event completeness (% of transactions where Meta receives the purchase) | At or above baseline (baseline not captured) | Paid Social, Data team |
| NFR-02 | SLA | Meta Event Match Quality per event | At or above baseline | Paid Social |
| NFR-03 | SLA | Meta event latency P50 and P95 | At or below baseline | Event Collection team |
| NFR-04 | SLA | Campaign CPA and ROAS | CPA no increase, ROAS at or above baseline | Paid Social |
| NFR-05 | OLA | End-to-end latency, tool to Braze, for real-time journeys | TBC (low latency required) | Integrations, WS2 |
| NFR-06 | OLA | Kafka to EDP landing latency | TBC | Data team |
| NFR-07 | OLA | APIM throughput and rate limits | Sized for peak trading (for example Christmas). Figure TBC | Integrations |
| NFR-08 | OLA | APIM uptime and end-to-end pipeline uptime | TBC with Integrations | Integrations |
| NFR-09 | OLA | Coles ID and digital receipts producer SLA | TBC. Owners commit during Task 16 | Coles ID team, digital receipts team |
| NFR-10 | OLA | Event processing error rate | TBC with Integrations | Integrations |
| NFR-11 | OLA | Kafka retention | Long enough to replay after an outage. PII event limit TBC | Integrations |

#### Observability

Owners and thresholds are TBC. The notes require monitoring and alerts with a named owner at each layer.

| Area | Approach | Alert / threshold | Owner / responder |
|---|---|---|---|
| Logging | Log delivery and validation outcomes in the tool, APIM, producers and connectors. Keep dead letter events for replay | TBC | TBC |
| Monitoring | Tool: throughput, validation failures, delivery failures. APIM, Kafka, producers, Snowflake connector and Braze integration monitored. Meta route monitored. Daily count of excluded product line items | A drop to zero excluded items means the filter is broken | TBC |
| Alerting | Persistent producer or delivery failures raise an alert. Braze rate limit and retry failures alert. Parallel-run parity reports vs baseline | TBC | TBC (named owner per layer required) |
| Dashboards | Adoption of the new app release, per-channel event volumes, parity vs baseline during the parallel run | TBC | TBC |

#### Data Quality

| Check (completeness / accuracy / timeliness / uniqueness / consistency) | Where applied | Threshold | Action on failure |
|---|---|---|---|
| Accuracy: event conforms to the canonical schema | Wrappers, tool, Kafka (and APIM if chosen) | 100% of accepted events | Quarantine in the tool. Dead letter topic in Kafka. Fix and replay |
| Completeness: envelope fields populated | Wrappers, tool, Kafka | TBC | As above |
| Completeness: Meta purchase events received vs transactions | Meta route, parallel run | At or above baseline | Block cutover until parity |
| Uniqueness: pixel and CAPI share event_name and event_id | Web, tool, Meta | No double counting | Fix event_id (order number) before cutover |
| Consistency: order number matches between confirmation page, tool and receipt | Data layer, receipts producer | 100% match | Fix source or format |
| Accuracy: product exclusion parity | Meta route | Zero excluded products reach Meta. Retained products match the current feed on the sample order test | Block cutover. Fix filter |
| Consistency: Kafka vs EDP row counts | Kafka to Snowflake connector | Within an agreed tolerance (TBC) | Replay |
| Timeliness: events within latency target | Tool, APIM, Kafka, EDP | TBC | Alert and investigate |
| Consistency: consent respected | Wrappers, Meta route, journeys | 100% of events for consented profiles only | Suppress event or journey |

### 3.6 Established Patterns

Coles enterprise standards and reference architectures aren't listed in the notes. Rows below are the architecture principles in the Project Overview and the workstream design. Confirm against Coles enterprise patterns with Architecture.

| Pattern / standard | How it is applied | Deviation (Y / N) and rationale |
|---|---|---|
| Kafka first | External events go tool > APIM > Kafka. Internal events go straight to Kafka | N |
| Snowflake EDP is the system of record | Every event lands raw in EDP | N |
| Canonical schema, generated wrappers | One version-controlled schema. Wrappers and builders generated from it | N |
| Dead letter topic | Invalid events held for replay | N |
| Partition by user ID | Keeps a customer's events in order | N |
| Pixel plus server-side CAPI (Meta recommended hybrid) | Pixel stays. CAPI added with shared event_id | N |
| Internal events bypass the event collection tool | Cost, simplicity and control | Y. Deliberate, to control per-event licence cost |
| Native destination forwarding (Meta CAPI) | Interim and contingency only | Y. Protects the March 17, 2027 deadline if APIM and Kafka aren't ready. Switch-back date TBC |
| APIM in front of Kafka | Tool delivers over authenticated HTTPS | TBC. Some tools can write to Kafka directly. Architecture to confirm |

## 4. Technical Debt

Owners and target dates are TBC unless the notes give one.

| ID | Description | Origin (Inherited / Introduced) | Impact if not addressed | Proposed remediation | Owner | Target date |
|---|---|---|---|---|---|---|
| TD-01 | Interim native destination to Meta CAPI that bypasses APIM and Kafka | Introduced (only if Task 19 says no-go) | Permanent contingency, two routes to maintain | Replace with the Kafka route one destination at a time, with a check after each | TBC | TBC (a target date is required) |
| TD-02 | Adobe SDK and new SDK running in parallel on web and apps | Introduced | Page performance cost and duplicate events | Remove Adobe SDK in Task 23 once parity is proven | TBC | Before March 17, 2027 |
| TD-03 | Old app versions keep the Adobe Mobile SDK | Inherited | Old versions may misbehave once Adobe endpoints stop | Test behaviour. Decide whether to force an update | TBC | Before March 17, 2027 |
| TD-04 | Product exclusion list hard-coded in the tag manager, matched on exact strings, fails open | Inherited | New sub-categories not excluded. Restricted products could reach Meta | Move to one version-controlled list with an owner. Consider fail-closed matching | TBC | TBC |
| TD-05 | Liquorland has no data layer | Inherited | Blocks Liquorland events | Build in Task 5 | Sitecore team | Before Phase 2 |
| TD-06 | Adobe Analytics and Target stay on legacy at.js snippets in the same Launch property | Inherited | Risk of accidental removal. No path off legacy snippets | Rule-by-rule check in Task 23. Leave unchanged | TBC | n/a |
| TD-07 | Possible Amperity batch backstop (option 7) with less data than the RT CDP feed | Introduced (only if adopted) | Gaps in match data and latency | Use only as a backstop, not the main route | TBC | TBC |
| TD-08 | RT CDP hosts real-time logic with no confirmed new home | Inherited | Functional gap at decommission | Rehome in WS1 | WS1 | Before March 17, 2027 |

## 5. RAID Log

Likelihood and impact are *(proposed)*.

### 5.1 Risks

| ID | Risk | Likelihood (H / M / L) | Impact (H / M / L) | Mitigation | Owner | Status |
|---|---|---|---|---|---|---|
| R-01 | Tool decision is late, shortening the Meta CAPI parallel run | M | H | Critical path. Name an owner and decision date | TBC | Open |
| R-02 | APIM endpoint doesn't exist and depends on Integrations lead time | H | H | Engage early. Task 19 contingency | TBC | Open |
| R-03 | App releases and slow customer adoption mean the SDK isn't live in time. Old versions keep Adobe SDK | M | H | Release early. Track adoption. Consider forced update | iOS and Android teams | Open |
| R-04 | Liquorland has no data layer, blocking Liquorland and Phase 2 | M | M | Plan Sitecore build early | Sitecore team | Open |
| R-05 | Phase 2 lands after March 17, 2027 and abandoned cart and browse journeys stop | M | H | Bring supermarket and app part forward, agree a pause, or find an interim | TBC | Open |
| R-06 | Digital receipt latency is unknown, limiting real-time use and Meta purchase option 4 | M | M | Measure in Tasks 16 and 18 | Digital receipts team | Open |
| R-07 | Internal system owners' roadmaps delay producers | M | M | Early commitment on timelines and SLAs | Event Collection lead | Open |
| R-08 | Holiday code freeze compresses Phase 1 | H | M | Confirm dates. Check against Tasks 8 and 12 | TBC | Open |
| R-09 | Hidden consumers of SDK data in RT CDP, so events retired wrongly | M | M | Check with RT CDP users before retiring any event | RT CDP owner | Open |
| R-10 | Analytics or Target removed by mistake in Launch | L | H | Rule-by-rule check in Task 23 | Adobe Launch owner | Open |
| R-11 | Braze go-live date delays Task 15 and Phase 2 | M | M | Align with WS2 | WS2 | Open |
| R-12 | Contingency becomes permanent | M | M | Target date for returning to Kafka-first | Event Collection lead | Open |
| R-13 | Meta baseline not captured, so non-degradation can't be proven | H | H | Capture from Events Manager and Ads Manager before the parallel run | Paid Social, Data team | Open |
| R-14 | Product exclusions not reproduced, so restricted products reach Meta | M | H | Parity testing, single source of truth, daily monitoring | TBC | Open |
| R-15 | Exclusion list fails open and is hard-coded | M | M | Version-controlled list. Decide fail-closed with Privacy | TBC | Open |
| R-16 | Meta pixel may send unfiltered product data directly to Meta | M | H | Check whether pixel events are filtered today | Paid Social | Open |
| R-17 | Order number unavailable client-side or in a different format across pixel, tool and receipts | M | H | Confirm on confirmation page and receipt. Agree format | AEM team, digital receipts team | Open |
| R-18 | Chosen tool or server-side sources can't pass fbp/fbc, IP and user agent | M | H | Make it a Task 2 criterion | Event Collection lead | Open |
| R-19 | Amperity real-time capability unknown (Meta options 3 and 6) | M | M | Confirm capability, latency, volume and licence | WS1 | Open |
| R-20 | Option labels are inconsistent across notes (1 to 7, A to C) | H | L | Align labels | Author | Open |

### 5.2 Assumptions

| ID | Assumption | Validated by | Date validated | Status |
|---|---|---|---|---|
| A-01 | The supermarket data layer is complete and available by the end of the design phase | AEM team | | Unvalidated |
| A-02 | Integrations provides Kafka topics and the APIM endpoint on schedule | Integrations | | Unvalidated |
| A-03 | Development teams (AEM, iOS, Android) have capacity during the design phase | Dev leads | | Unvalidated |
| A-04 | Coles has a Meta Business Account with the permissions needed for CAPI | Paid Social | | Unvalidated |
| A-05 | No major changes to the supermarket website or app architecture during implementation | Dev leads | | Unvalidated |
| A-06 | Meta's deduplication window is 48 hours | Meta account team | | Unvalidated |
| A-07 | Option 1 (client > tool > Kafka > Meta CAPI) is the target route and option 2 is the interim | Event Collection lead, Integrations, Architecture | | Unvalidated |
| A-08 | The Kafka to Meta CAPI flow and tool to Meta flow, shown as inferred in the register, are correct | Event Collection lead | | Unvalidated |
| A-09 | Adobe Analytics and Target are not affected by the data layer changes | AEM team, Launch owner | | Unvalidated |
| A-10 | The Adobe Web SDK is not on the Liquorland website today | Adobe Launch and GTM owners | | Unvalidated |
| A-11 | Anonymous events can't be matched to a Braze user, so abandoned browse is limited to signed-in customers unless Braze holds anonymous users | WS2 | | Unvalidated |
| A-12 | A 24-hour digital receipt delay stays inside Meta's dedup window and the 7-day rejection limit | Meta account team | | Unvalidated |
| A-13 | Status of components marked as assumed in the diagram (Modify, New, Out of scope) | Event Collection lead | | Unvalidated |

### 5.3 Issues

Owners and due dates are TBC.

| ID | Issue | Impact | Action | Owner | Due date | Status |
|---|---|---|---|---|---|---|
| I-01 | Tool decision (Snowplow vs Rudderstack) is pending | Blocks tool setup, wrappers, channel work and Phase 1 | Agree owner and decision date. Run Task 2 | TBC | TBC | Open |
| I-02 | The APIM event endpoint doesn't exist | Blocks Kafka-first route | Raise requirements with Integrations. Agree lead time | TBC | TBC | Open |
| I-03 | The Adobe SDK event list and schemas aren't documented | Can't prove like-for-like replacement | Complete Task 1 audit | TBC | TBC | Open |
| I-04 | Meta baseline metrics are all "?" in the BRD | Can't set success thresholds | Capture baseline before parallel run | TBC | TBC | Open |
| I-05 | Supermarket data layer generation (backend or frontend) is unknown | Can't plan Phase 1 data layer work | Complete Task 4 audit | AEM team | TBC | Open |
| I-06 | Option labels differ between WS1 Task 8, Task 20, F-08 and the BRD | Unclear which decision is made | Align labels in the notes | TBC | TBC | Open |
| I-07 | Owners and SMEs for every team are unknown | Can't assign actions | Confirm names | TBC | TBC | Open |
| I-08 | Holiday code freeze dates unknown | Can't finalise Phase 1 timeline | Confirm dates | TBC | TBC | Open |

### 5.4 Dependencies

| ID | Dependency | Direction (Depends on / Depended on by) | Owner | Needed by | Status |
|---|---|---|---|---|---|
| D-01 | APIM design, build and operation, and Kafka provisioning and access | Depends on | Integrations team | Before Phase 1 parallel run (date TBC) | Not started (TBC) |
| D-02 | Tool selection, contract, security and privacy review | Depends on | Event Collection lead, Procurement, Security, Privacy | TBC | Pending |
| D-03 | Meta CAPI migration design and cutover criteria (WS1 Task 8) | Depends on | WS1 | Before parallel run | In progress (TBC) |
| D-04 | Braze instance, external_id decision and go-live date | Depends on | WS2 | Before Phase 2 | TBC |
| D-05 | EDP landing design, ownership and connector | Depends on | Data team (WS5), Snowflake admin | TBC | TBC |
| D-06 | Coles ID and digital receipts timelines and SLAs | Depends on | Coles ID team, digital receipts team | Before Phase 3 and receipts-based options | TBC |
| D-07 | iOS and Android release schedule up to March 17, 2027 | Depends on | App teams | TBC | TBC |
| D-08 | Privacy approval of identifiers, PII fields, consent rules and App Tracking Transparency | Depends on | Privacy | Before build | TBC |
| D-09 | Meta baseline metrics from Events Manager and Ads Manager | Depends on | Paid Social, Data team | Before parallel run | TBC |
| D-10 | Holiday code freeze dates | Depends on | TBC | TBC | TBC |
| D-11 | Rehoming of other RT CDP real-time logic (registered not shopped, holdout and strata) | Depended on by (Task 23 and decommission) | WS1 | Before March 17, 2027 | TBC |
| D-12 | WS4 offer events boundary with loyalty events | Depends on | WS4 | Before Phase 3 | TBC |
| D-13 | Loyalty and CRM teams to define Phase 3 use case | Depends on | Loyalty and CRM teams | Before Phase 3 | TBC |
| D-14 | Adobe RT CDP decommission plan | Depended on by (Task 23) | WS1 | March 17, 2027 | TBC |
| D-15 | Event collection capability for WS2 journeys, WS5 data models and WS1 Meta CAPI | Depended on by | WS2, WS5, WS1 | TBC | TBC |
