# High Level Design: Meta CAPI Migration

| | |
|---|---|
| **Version** | 0.1 |
| **Status** | Draft |
| **Author** | |
| **Last updated** | 2026-11-16 |

> Built from Meta CAPI BRD.md, WS1 Task 8, WS3 Task 20 and the integration register (IP-02, IP-03, F-08). Items marked **TBC** are open in those sources. Nothing here has been confirmed with the teams named.

## 1. Overview

### 1.1 Business Objective

**Problem / opportunity:** Conversion events reach Meta Conversions API (CAPI) today through event forwarding in the Adobe Web SDK. The Web SDK is part of the Adobe RT CDP licence and is decommissioned on **17 March 2027**, which stops this server-side feed. Without a replacement, Meta falls back to the pixel alone, which is more exposed to ad blockers, tracking prevention and consent loss.

**Desired outcome:** A replacement server-side feed to Meta CAPI, deduplicated against the pixel and proven in a parallel run, live before the Web SDK is switched off. This is a like-for-like replacement. It is also Phase 1 (MVP) of the event collection programme (WS3).

**Success measures:**
* No degradation in Meta ad performance compared with today (primary acceptance criterion)
* Event completeness, Event Match Quality (EMQ), server-side events received, latency (P50, P95), CPA, ROAS and attribution accuracy each at or better than the current baseline
* Targets are TBC until the baseline is captured from Meta Events Manager and Ads Manager

### 1.2 High Level Business Requirements

| ID | Requirement | Priority (Must / Should / Could) |
|---|---|---|
| BR-01 | Replace the Web SDK to Meta CAPI server-side feed before 17 March 2027 | Must |
| BR-02 | No degradation of Meta ad measurement, optimisation or audience performance (see cutover criteria) | Must |
| BR-03 | Pixel and CAPI events are deduplicated using a shared event_name and event_id (order number for purchases) | Must |
| BR-04 | Capture a performance baseline before the parallel run, and prove parity in a parallel run before cutover | Must |
| BR-05 | Cover the supermarket website (AEM), iOS app and Android app | Must |
| BR-06 | Send the identifiers Meta needs for matching (hashed email and phone, external_id, fbp/fbc, client IP, user agent), subject to Privacy and consent approval | Must |
| BR-07 | Send purchase, add to cart, initiate checkout and view content events with product-level detail. Final list TBC against what the Web SDK forwards today | Should |
| BR-08 | Reuse the same canonical events for other destinations (EDP, Braze) | Could |

#### Out of Scope

* Liquorland website (Phase 2)
* CAPI or server-side tracking for other ad platforms (Google, TikTok and others)
* Conversions Lift Testing and attribution modelling
* Historical backfill into Meta (forward-looking events only)
* Meta Catalog, Collection Ads and other Meta tools
* Amperity audience sends to Meta (Amperity's Meta destination is unchanged)
* Meta pixel changes (the pixel stays as is)
* Adobe Analytics and Adobe Target on legacy JavaScript snippets (unaffected by the Web SDK decommission)

### 1.3 Key Stakeholders

| Name | Role / Team | Involvement (Sponsor / Owner / Approver / Consulted / Informed) |
|---|---|---|
| TBC | Paid Social team | Owner (receiving side of the feed), Approver of parity |
| TBC | Event Collection team (lead) | Owner (sending side), Approver |
| TBC | Integrations / API Management team | Consulted (APIM, Kafka provisioning) |
| TBC | Adobe platform team (RT CDP) | Consulted (Web SDK decommission) |
| TBC | AEM development team | Consulted (data layer, order number on confirmation page) |
| TBC | iOS and Android development teams | Consulted (app SDK, Meta SDK decision) |
| TBC | Amperity platform team | Consulted (if purchase source is Amperity) |
| TBC | Digital receipts team | Consulted (if purchase source is digital receipts) |
| TBC | Data team (Snowflake) | Consulted (baseline metrics, EDP) |
| TBC | Privacy | Approver (identifiers sent to Meta) |
| TBC | Architecture | Approver (contingency route sign-off) |
| TBC | Analytics and Measurement | Consulted (baseline and validation) |

## 2. Current State

**Summary:** The Meta pixel fires browser-side events directly to Meta. In parallel, the Adobe Web SDK sends the same events to the Adobe Edge Network, and event forwarding sends them server-side to Meta CAPI. Meta deduplicates the two (whether an event_id is sent and dedup works today is TBC). How the mobile apps send events to Meta is TBC. Amperity separately sends audiences to Meta through its native destination.

### 2.1 Current State Diagram

Text diagram for now. A draw.io version can follow (see Guidelines/High Level Design Diagram.md).

```
                         ┌─ Meta pixel (browser) ────────────────────────────────┐
Supermarket website ─────┤                                                       ├──→ Meta
(AEM, Adobe Launch,      └─ Adobe Web SDK ──→ Adobe Edge Network ──→ event       │   (Events Manager,
 data layer)                                                         forwarding ─┘    Ads Manager)
                                                                      (server-side CAPI)

iOS / Android apps ──→ Adobe Mobile SDK ──→ ?  (Meta SDK, forwarding or none: TBC) ──→ Meta

Amperity ──→ Meta (Facebook) destination, audiences only   (unchanged)
```

**Diagram source:** TBC (to build in draw.io)

### 2.2 Known Constraints

| ID | Constraint | Type (Technical / Commercial / Regulatory / Timeline / Resource) | Source / Owner |
|---|---|---|---|
| C-01 | Web SDK and its Meta CAPI forwarding stop on 17 March 2027 (RT CDP licence end) | Timeline | Adobe platform team |
| C-02 | Replacement must be live, deduplicated and validated in a parallel run before that date. Holiday code freeze dates may shrink the build window (TBC) | Timeline | Event Collection team |
| C-03 | Phase 1 covers supermarket website, iOS and Android only | Resource | BRD |
| C-04 | Data must comply with the Privacy Act 1988 and Meta's data processing terms. Consent for Meta tracking must be in place | Regulatory | Privacy |
| C-05 | Identifiers sent to Meta determine EMQ, and are limited by Privacy and consent decisions | Regulatory | Privacy |
| C-06 | Meta deduplicates only on same event_name and event_id within its window (48 hours assumed, confirm with Meta). Events older than 7 days are rejected | Technical | Meta |
| C-07 | The Meta pixel and app SDKs don't automatically capture grocery purchase or add to cart. These need explicit instrumentation | Technical | Meta |
| C-08 | APIM endpoint doesn't exist yet. APIM and Kafka must be provisioned by the Integrations team | Technical | Integrations team |
| C-09 | Event collection tool (Snowplow or Rudderstack) not yet selected | Technical | WS3 Task 2 |
| C-10 | The baseline is not yet captured, so success targets are TBC | Technical | Paid Social, Data team |

### 2.3 Impact Analysis

| Area affected | Description of impact | Impact (High / Medium / Low) | Mitigation / Action |
|---|---|---|---|
| Meta ad performance | Loss of the server-side feed would lower event coverage and match quality, reducing measurement and optimisation | High | Replacement feed, baseline, parallel run, cutover criteria |
| Supermarket website | Data layer must hold the events and the order number on the confirmation page. Event collection tool added | Medium | WS3 Tasks 4 and 8 |
| iOS and Android apps | Event collection tool SDK added. Meta SDK decision pending. Needs app releases in time for the parallel run | High | WS3 Tasks 10 and 11, mobile discovery |
| Meta pixel | No change, but must share event_id with the new feed | Low | Align event_id with pixel owner |
| Adobe Web SDK | Forwarding switched off after parity is proven | Medium | Cutover criteria, WS3 Task 23 |
| Amperity | If purchase source is Amperity, it sends purchase events to CAPI and its transaction data must include the order number | Medium | Decision in section 3.6 |
| Integrations (APIM, Kafka) | New endpoint and topics needed for the Kafka route | Medium | WS3 Tasks 12, 13 and contingency in Task 19 |
| Privacy and consent | Sign-off needed on identifiers sent to Meta, including from Amperity if used | Medium | Privacy review |
| Paid Social team | Baseline capture, parallel run validation and possible temporary double reporting | Medium | Agreed validation plan |

## 3. Target State

**Summary:** The Meta pixel stays on the website. A new event collection tool captures the events on web and app, and they go through APIM into Kafka and on to Meta CAPI. Pixel and CAPI events share an event_id so Meta deduplicates them. The purchase event source is an open decision, with the proposal to send it from Amperity. If the Kafka route isn't ready in time, the tool's native Meta destination is used as an interim.

### 3.1 Target State Diagram

```
Supermarket website ──→ Meta pixel (stays) ───────────────────────────────────→ Meta
(AEM + Adobe Launch +                                                            ▲
 aligned data layer)  ──┐                                                        │ CAPI
iOS / Android apps    ──┴─→ Event collection tool ──→ APIM ──→ Kafka ──→ CAPI route
                          (Snowplow or Rudderstack)              │
                                                                 ├──→ EDP (Snowflake)
                                                                 └──→ Braze / other

Purchase event (proposed):  Amperity transaction data ──→ Meta CAPI destination ──→ Meta
Purchase event (option C):  Digital receipts ──→ Kafka ──→ Meta CAPI
Interim:                    Event collection tool ──native Meta destination──→ Meta
```

**Diagram source:** TBC (to build in draw.io)

### 3.2 Interface Details

#### Inbound

| ID | Source system | Data / payload | Method (API / file / share / event) | Frequency | Owner |
|---|---|---|---|---|---|
| IN-01 | Supermarket website (AEM, data layer) | view content, add to cart, initiate checkout, purchase, with product detail, fbp/fbc, hashed IDs | Event collection tool SDK | Real time | AEM team |
| IN-02 | iOS and Android apps | Same events, with app-specific fields (e.g. iOS ATT status) | Event collection tool SDK (or Meta SDK, TBC) | Real time | iOS and Android teams |
| IN-03 | Event collection tool | Canonical events | API call to APIM | Real time | Event Collection team |
| IN-04 | APIM | Canonical events | Kafka topic | Real time | Integrations team |
| IN-05 | Amperity transaction data (proposed purchase source) | Purchase transactions with order number and hashed identifiers | Within Amperity, then destination | Batch, schedule TBC | Amperity platform team |
| IN-06 | Digital receipts (option C) | Purchase events | Kafka producer | TBC (up to 24 hours) | Digital receipts team |

#### Outbound

| ID | Target system | Data / payload | Method (API / file / share / event) | Frequency | Owner |
|---|---|---|---|---|---|
| OUT-01 | Meta CAPI | Funnel and purchase events with matching identifiers and event_id | Kafka to CAPI route (target), or tool native destination (interim) | Near real time | Event Collection team |
| OUT-02 | Meta CAPI | Purchase events (if Amperity is chosen) | Amperity Meta CAPI destination (TBC it exists) | Batch | Amperity platform team |
| OUT-03 | EDP (Snowflake) | Same canonical events | Kafka to Snowflake | Near real time | Data team |
| OUT-04 | Braze and other destinations | Same canonical events | Kafka | Near real time | Integrations team |

### 3.3 Data Flow

| Step | From | To | Description | Trigger / schedule |
|---|---|---|---|---|
| 1 | Customer | Website or app | Customer views, adds to cart, checks out or purchases | User action |
| 2 | Meta pixel | Meta | Browser-side event with event_id (unchanged) | User action |
| 3 | Data layer / app | Event collection tool | Event captured with matching data and the shared event_id | User action |
| 4 | Event collection tool | APIM, then Kafka | Event validated against the canonical schema and published | Real time |
| 5 | Kafka | Meta CAPI | Server-side event sent with same event_name and event_id as the pixel | Real time |
| 6 | Meta | Meta | Deduplicates pixel and CAPI events | On receipt |
| 7 | Kafka | EDP, Braze, other | Same event reused downstream | Real time |
| 8 | Amperity (if chosen) | Meta CAPI | Purchase transactions sent with order number as event_id | Batch, must land inside the dedup window |
| 9 | Interim only | Event collection tool, then Meta | Native destination bypasses APIM and Kafka | Real time |

### 3.4 Data Model

| Entity / table | Grain | Key | Description | PII (Y / N) |
|---|---|---|---|---|
| Canonical event | One row per event | event_id | Event name, timestamp, source, channel, user identifiers, event payload | Y |
| Purchase event | One per order | Order number (event_id) | Order value, currency, product SKUs, categories, quantities | Y (with identifiers) |
| Funnel event | One per interaction | event_id | View content, add to cart, initiate checkout with product detail | Y |
| Meta matching parameters | Attached to each event | n/a | Hashed email and phone, hashed Coles ID (external_id), fbp/fbc, client IP, user agent | Y |

**Relationships:** Canonical event schema is defined in WS3 Task 3 and versioned. Phase 1 adds the four event types, explicit instrumentation of purchase and add to cart, the shared event_id, and the Meta matching parameters. Field-level mapping to Meta CAPI parameters is TBC.

### 3.5 Non-Functional Requirements

#### SLA / OLA

| ID | Type (SLA / OLA) | Measure | Target | Owner |
|---|---|---|---|---|
| NFR-01 | SLA | Event completeness (% of transactions where Meta receives the purchase) | At or above baseline (TBC) | Paid Social, Event Collection |
| NFR-02 | SLA | Event latency P50 and P95 | At or below baseline (TBC) | Event Collection |
| NFR-03 | OLA | APIM endpoint uptime | TBC with Integrations | Integrations team |
| NFR-04 | OLA | End-to-end pipeline uptime, capture to Meta | TBC with Integrations | Integrations, Event Collection |
| NFR-05 | SLA | Event Match Quality per key event | At or above baseline (TBC) | Paid Social |
| NFR-06 | OLA | Purchase events (Amperity or receipts) delivered inside Meta's dedup window | Within 48 hours (to confirm with Meta) | Amperity or Digital receipts team |

#### Observability

| Area | Approach | Alert / threshold | Owner / responder |
|---|---|---|---|
| Logging | Log each event sent to CAPI with event_id and response code | TBC | Event Collection team |
| Monitoring | Meta Events Manager: events received, EMQ, dedup rate. Pipeline: error rate, lag | EMQ or volume drop vs baseline | Paid Social, Event Collection |
| Alerting | Alert on failed CAPI sends, Kafka consumer lag, APIM errors | TBC | Integrations, Event Collection |

#### Data Quality

| Check (completeness / accuracy / timeliness / uniqueness / consistency) | Where applied | Threshold | Action on failure |
|---|---|---|---|
| Completeness: required fields populated | Schema validation at tool and APIM | TBC | Reject or quarantine, alert |
| Uniqueness / consistency: event_id matches pixel (order number) | Parallel run comparison with Meta dedup reporting | No double counting | Fix mapping before cutover |
| Timeliness: event sent inside dedup window | Pipeline monitoring | Under 48 hours (TBC) | Alert, investigate |
| Accuracy: value, currency, products match the order | Parallel run reconciliation against order data | TBC | Fix before cutover |
| Consistency: identifiers hashed in Meta's required format | Pre-send validation | 100% | Block send |

### 3.6 Established Patterns

| Pattern / standard | How it is applied | Deviation (Y / N) and rationale |
|---|---|---|
| Kafka-first event routing (WS3) | Events go tool, APIM, Kafka, then fan out to Meta, EDP and Braze | Y, interim: tool native Meta destination if Kafka isn't ready. Needs sign-off from Event Collection lead, Integrations and Architecture |
| Canonical event schema, versioned (WS3 Task 3) | One schema for all channels and destinations | N |
| Meta hybrid setup (pixel plus CAPI) | Pixel stays, CAPI added, deduplicated by event_id | N |
| Parallel run before cutover | Old and new feeds run together, parity checked against baseline | N |

**Key decision: purchase event source (open).** Options: (A) client side via the event collection tool, (B) Amperity (proposed), (C) digital receipts via Kafka.
* Pixel and Web SDK both capture purchases client-side today, so option A repeats that and stays exposed to the same blockers and consent loss
* B and C are true server-side with a guaranteed record, but are batch or delayed and lack fbp/fbc, IP and user agent (B)
* B takes the purchase off the critical path of the event collection tool selection, but covers purchases only. Funnel events then need a separate decision (pixel only, or server-side via the tool)
* The decision is owned in WS1 Task 8. See Output/08 Meta CAPI Purchase Event Decision.html

## 4. Technical Debt

| ID | Description | Origin (Inherited / Introduced) | Impact if not addressed | Proposed remediation | Owner | Target date |
|---|---|---|---|---|---|---|
| TD-01 | Interim native Meta destination bypasses APIM and Kafka | Introduced (if contingency used) | Feed not aligned to Kafka-first, harder to reuse events | Swap to Kafka route after cutover, no schema change | Event Collection team | TBC |
| TD-02 | Client-side purchase capture twice (pixel plus tool) if option A is chosen | Introduced | No gain in resilience, double exposure to blockers | Move purchase to a server-side source (B or C) | Event Collection, Paid Social | TBC |
| TD-03 | Data layer origin (backend or frontend) undocumented | Inherited | Risk of gaps in events and order number | Document in WS3 Task 4 | AEM team | TBC |
| TD-04 | Supermarket Adobe Launch and legacy snippets remain | Inherited | Dependence on Adobe tooling outside the licence change | Out of scope for this task | TBC | TBC |

## 5. RAID Log

### 5.1 Risks

| ID | Risk | Likelihood (H / M / L) | Impact (H / M / L) | Mitigation | Owner | Status |
|---|---|---|---|---|---|---|
| R-01 | Replacement not live and validated before 17 March 2027 | M | H | Early start, contingency route, parallel run plan | Event Collection team | Open |
| R-02 | Meta performance degrades after cutover | M | H | Baseline, parallel run, cutover criteria, no cutover without parity | Paid Social | Open |
| R-03 | Double counting if event_id is not shared with the pixel | M | H | Order number as event_id, test in parallel run | Event Collection, Paid Social | Open |
| R-04 | Lower EMQ if fbp/fbc, IP, user agent are not passed (especially via Amperity) | M | M | Confirm tool can pass them, confirm EMQ impact with Meta | Event Collection, Paid Social | Open |
| R-05 | Batch or delayed purchase events outside dedup window cause double counting | L | H | Confirm window with Meta, monitor latency | Amperity or Digital receipts team | Open |
| R-06 | APIM and Kafka not provisioned in time | M | M | Contingency native destination (WS3 Task 19) | Integrations team | Open |
| R-07 | Tool selection or app releases slip, blocking the parallel run | M | H | Track on critical path, decide purchase source early | Event Collection team | Open |
| R-08 | Privacy declines some identifiers | L | H | Early Privacy review | Privacy | Open |
| R-09 | Holiday code freeze shortens the build window | M | M | Confirm dates, plan around them | Event Collection team | Open |

### 5.2 Assumptions

| ID | Assumption | Validated by | Date validated | Status |
|---|---|---|---|---|
| A-01 | Meta deduplication window is 48 hours | Meta account team | | Unvalidated |
| A-02 | Coles has a Meta Business Account with CAPI permissions | Paid Social | | Unvalidated |
| A-03 | Supermarket data layer will be complete by the end of design | AEM team | | Unvalidated |
| A-04 | Kafka topics and APIM endpoint delivered on schedule | Integrations team | | Unvalidated |
| A-05 | Development teams have capacity for the SDK work | Dev team leads | | Unvalidated |
| A-06 | No major website or app architecture changes during implementation | Dev team leads | | Unvalidated |
| A-07 | Order number is available client-side on the order confirmation page | AEM team | | Unvalidated |

### 5.3 Issues

| ID | Issue | Impact | Action | Owner | Due date | Status |
|---|---|---|---|---|---|---|
| I-01 | Current baseline (events, EMQ, latency, CPA, ROAS) not captured | Can't set targets or prove parity | Capture from Events Manager and Ads Manager before the parallel run | Paid Social, Data team | TBC | Open |
| I-02 | Events and parameters the Web SDK forwards today are unknown | Can't confirm like-for-like scope | Audit via WS3 Task 1 | Event Collection team | TBC | Open |
| I-03 | Purchase event source undecided | Blocks design of the purchase flow | Decide in WS1 Task 8 | TBC | TBC | Open |
| I-04 | Mobile app current method of sending to Meta unknown | Mobile design can't be settled | Mobile discovery | iOS and Android teams | TBC | Open |
| I-05 | Whether the current feed sends an event_id and dedup works is unknown | Risk of double counting persists | Check in Events Manager | Paid Social | TBC | Open |

### 5.4 Dependencies

| ID | Dependency | Direction (Depends on / Depended on by) | Owner | Needed by | Status |
|---|---|---|---|---|---|
| D-01 | Event collection tool selection (WS3 Task 2) | Depends on | WS3 | TBC | Open |
| D-02 | Supermarket data layer documented and confirmed with Adobe Launch (WS3 Task 4) | Depends on | AEM team | TBC | Open |
| D-03 | Tool on website, iOS and Android (WS3 Tasks 8, 10, 11) | Depends on | Dev teams | Before parallel run | Open |
| D-04 | APIM endpoint and Kafka topics (WS3 Tasks 12, 13) | Depends on | Integrations team | Before parallel run | Open |
| D-05 | Meta baseline metrics | Depends on | Paid Social, Data team | Before parallel run | Open |
| D-06 | Privacy and consent sign-off on identifiers | Depends on | Privacy | Before build | Open |
| D-07 | Holiday code freeze dates | Depends on | TBC | TBC | Open |
| D-08 | Adobe Web SDK decommission (WS3 Task 23) | Depended on by | Adobe platform team | After parity proven, before 17 March 2027 | Open |
