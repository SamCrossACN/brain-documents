# Event Collection: High Level Design Notes

Working note that gathers everything from the Event Collection workstream (WS3) needed to write the High Level Design (HLD). It consolidates [00 Workstream Overview.md](00%20Workstream%20Overview.md) and Tasks 1 to 23 in the `Notes/` sub-folder, plus the related Meta CAPI material ([WS1 Task 8](../01.%20CDP%20Consolidation/08%20Meta%20CAPI%20Migration.md), [Meta CAPI BRD](../../../Output/Markdown/Meta%20CAPI%20BRD.md)) and the event-related integration notes (F-01 to F-08, IP-01, IP-01a, IP-02, IP-03, IP-03a). Nothing here is new information; where a fact is unknown it is marked **TBC**.

Diagram: [Event Collection HLD.drawio](Event%20Collection%20HLD.drawio) (overview component diagram built from this note)

Related: [Project Overview](../../../Project%20Overview.md) | [HLD diagram guidelines](../../Guidelines/High%20Level%20Design%20Diagram.md)

---

## 1. Purpose and Business Context

- Replace the **Adobe Web SDK and Adobe Mobile SDK**, which are part of the Adobe RT CDP licence and stop on **March 17, 2027**
- Adobe SDK today: at most 10 configured events, used mainly for abandoned cart and abandoned browse journeys. The Web SDK also forwards events to the Meta Conversions API (CAPI)
- Future: a new event collection tool (**Snowplow or Rudderstack, decision pending**) feeding a **Kafka-first** architecture
- Supports Coles Plus Transformation by capturing behaviour (browsing, cart abandonment, purchases) to trigger timely offers and journeys

## 2. Scope

**In scope**
- Select, procure and set up the event collection tool
- Capture events from four external sources: supermarket website, Liquorland website, iOS app, Android app
- Design and build data layers (precursor to SDK work)
- Canonical event schema and governance
- Wrapper libraries (Java, Swift, Kotlin)
- APIM endpoint, Kafka topics, Kafka to Snowflake and Kafka to Braze integrations
- Internal event producers straight to Kafka (Coles ID, digital receipts, others TBC)
- Replace the Meta CAPI feed (Phase 1)
- Decommission the Adobe SDKs

**Out of scope**
- Adobe Analytics and Adobe Target on the supermarket website. They run on **legacy JavaScript snippets**, are not changing, and must not be removed by mistake
- Liquorland analytics and personalisation (unchanged)
- Adobe Launch itself (stays as the supermarket tag manager)
- RT CDP decommission (WS1)
- Braze journeys, content and campaigns (WS2)
- Offer logic and offer redemption tracking (WS4)
- Data models, attributes and reporting built on events (WS5)

## 3. Architecture Principles and Key Decisions

| Principle / decision | Detail | Status |
|---|---|---|
| Kafka first | External events: tool → APIM → Kafka. Internal events: straight to Kafka | Agreed (architecture principle) |
| Internal events bypass the tool | Cost (tools charge per event or user), simplicity (inside Coles infrastructure), control (own validation rules) | Agreed; final list of internal systems decided by the Event Collection lead (Task 16) |
| One canonical schema | Single source of truth for all events, all channels, both paths. Version-controlled repo | Framework in Task 3 |
| Data layer before SDK | Data layer must be designed and built before SDK implementation, not in parallel | Agreed (critical dependency) |
| Thin wrapper libraries | One per platform, generated from the schema, to reduce lock-in to the tool's own SDK | Task 7 |
| Common metadata envelope | Same envelope on every event so downstream systems treat all events the same way | Proposal (Task 3) |
| No golden ID in events | Events are keyed on profile ID (Coles ID or Flybuys ID) with the ID type carried alongside. Profiles are not merged | Agreed |
| Contingency: native forwarding | If Kafka-first isn't ready, the tool forwards directly to Meta CAPI etc. via native destinations. Needs sign-off from Event Collection lead, Integrations and Architecture | Decision point (Task 19) |
| Tool selection | Snowplow vs Rudderstack | **Pending** (Task 2, critical path) |
| Meta CAPI route | Option 1 (client → tool → Kafka → Meta CAPI) is the Coles preferred target. Option 2 (native destination) is interim and contingency. Option 7 (Amperity batch) optional backstop. Final purchase event source still open | Preferred route stated; purchase source **pending** (WS1 Task 8) |
| Pixel stays | Meta pixel remains on the website. CAPI is added alongside, not instead | Agreed |

## 4. Target Architecture (Logical View)

```
External sources                                                        Destinations
Supermarket web (AEM + Adobe Launch) ─┐
Liquorland web (Sitecore + GTM) ──────┤
iOS app (Swift) ──────────────────────┼─→ Event collection tool ──→ APIM ──┐
Android app (Kotlin) ─────────────────┘   (sources, validation,            │
                                           forwarding)                     ├─→ Kafka ──→ Snowflake (EDP)
Internal sources                                                           │          ──→ Braze
Coles ID ──→ Kafka producer ───────────────────────────────────────────────┤          ──→ Other destinations
Digital receipts ──→ Kafka producer ───────────────────────────────────────┘
Other internal (TBC)
```

Contingency path (Task 19): Event collection tool ──(native destination)──→ Meta CAPI (and others if needed), bypassing APIM and Kafka.

### Integration flows (from the Integration Register notes)

Target state (all new, automated unless noted):

| ID | From → To | Data / mechanism | Sending owner → receiving owner | Task |
|---|---|---|---|---|
| F-01 | Customer touchpoints → Event collection tool | Behavioural events, SDK via wrapper libraries | Platform group → Event Collection team | 6 to 11 |
| F-02 | Event collection tool → APIM event endpoint | Events over HTTPS, event forwarding | Event Collection team → Integrations | 12 |
| F-03 | APIM → Kafka | Validated events, APIM publishes. Invalid events to dead letter topic | Integrations → Integrations | 12, 13 |
| F-04 | Coles ID → Kafka | Profile events, Kafka producer (also WS1) | Coles ID platform team → Integrations | 17 |
| F-05 | Digital receipts → Kafka | Purchase events, Kafka producer | Digital receipts team → Integrations | 18 |
| F-06 | Kafka → EDP hub + Unified Customer Data Store | All events, Kafka to Snowflake integration (also WS1, WS5) | Integrations → Data team | 14 |
| F-07 | Kafka → Braze | Events in real time, Kafka to Braze integration (also WS2, WS4) | Integrations → Braze platform team | 15 |
| F-08 | Event collection tool → Meta (paid social) | CAPI events, native destination or via Kafka. **Marked inferred** in the register | Event Collection team → Paid Social | 20, WS1 T8 |

Current state (retired, replaced or kept):

| ID | From → To | Data / mechanism | Change |
|---|---|---|---|
| IP-01a | Customer touchpoints → Adobe Web / Mobile SDK | Web and app events. Mechanism not documented | Replace (by F-01) |
| IP-01 | Adobe Web / Mobile SDK → Adobe RT CDP | Max 10 events, real-time streaming. Also feeds registered-not-shopped and holdout/strata logic in RT CDP | Replace (by F-01 to F-03) |
| IP-02 | Adobe Web / Mobile SDK → Meta | Conversion events, server-side CAPI via SDK event forwarding. Ends March 17, 2027 | Replace (by F-08) |
| IP-03 | Meta pixel → Meta | Conversion and browsing events, browser-side | Keep |
| IP-03a | Supermarket website → Meta pixel | Browser events. **Marked inferred** | Keep |

Notes:
- IP-01 is more than abandoned cart and browse. RT CDP also hosts other real-time logic (registered not shopped, holdout and strata assignment). Where those live after RT CDP is a cross-workstream open item in the Project Overview
- F-08 and IP-03a are inferred flows in the register, so confirm them before drawing them on the HLD diagram

### Components and status

Status uses the six buckets from the [HLD diagram guidelines](../../Guidelines/High%20Level%20Design%20Diagram.md). Statuses marked "assumed" are my inference from the notes and need confirming.

| Component | Purpose | Owner / team | Status | Task |
|---|---|---|---|---|
| Event collection tool (Snowplow or Rudderstack) | Collect, validate and forward external events | Event Collection team | New | 2, 6 |
| Canonical event schema repo | Schema, envelope, naming, versioning | Owner TBC | New | 3 |
| Java wrapper | Server-side tracking in AEM and Sitecore | TBC | New | 7 |
| Swift wrapper | iOS app | iOS team | New | 7, 10 |
| Kotlin wrapper | Android app | Android team | New | 7, 11 |
| JavaScript SDK (browser) | Client-side events via Adobe Launch and GTM. Whether a JS wrapper is needed is open | TBC | New (assumed) | 7, 8, 9 |
| Supermarket data layer (AEM) | Exists. Audit and align to schema | AEM team | Modify | 4 |
| Liquorland data layer (Sitecore) | Does not exist. Design and build | Sitecore team | New | 5 |
| Adobe Launch | Supermarket tag manager. Loads new tool | Adobe Launch owner | Modify | 8 |
| Google Tag Manager | Liquorland tag manager. Loads new tool | GTM owner | Modify | 9 |
| App event capture layer (iOS, Android) | Mobile equivalent of a web data layer | iOS / Android teams | New | 10, 11 |
| APIM endpoint | Receives events from the tool, publishes to Kafka. Does not exist yet | Integrations team | New | 12 |
| Kafka topics, schema validation, dead letter topic | Event hub | Integrations team | New (assumed; Kafka platform TBC) | 13 |
| Kafka to Snowflake connector + EDP raw event tables | Land all events raw in EDP | Data team (WS5) / Snowflake admin | New | 14 |
| Kafka to Braze integration | Send events as custom events and purchases | WS2 / Integrations | New | 15 |
| Coles ID Kafka producer | Sign-up, authentication, profile updates | Coles ID platform team | New | 17 |
| Digital receipts Kafka producer | Online and offline purchases | Digital receipts team | New | 18 |
| Adobe Web SDK / Mobile SDK / Edge Network datastreams | Current collection and Meta CAPI forwarding | Adobe Launch owner / app teams | Decommission | 23 |
| Meta pixel | Stays on the website. Shares event_id with CAPI | Paid Social team | No modification | 20 |
| Amperity Meta CAPI destination (in-store purchases) | Existing daily batch feed of in-store purchases. Unaffected by Web SDK shutdown. Possible backstop (option 7) or Real Time Profile route (options 3, 6) | WS1 / Paid Social | No modification (unless option 3, 6 or 7 chosen) | WS1 T8 |
| Amperity audiences to Meta | Existing audience destination | WS1 | Out of scope (unchanged) | WS1 T8 |
| Product exclusion filter | Hard-coded in Adobe Launch today. Must be reproduced in the new route and held in one version-controlled place | TBC (Privacy, Merchandise, Paid Social) | New (requirement) | WS1 T8 |
| Adobe Analytics and Adobe Target snippets | Legacy JS snippets | n/a | Out of scope (must stay) | 4, 8, 23 |
| Braze, Snowflake EDP, Meta CAPI | Downstream platforms | WS2, WS5, WS1 | Out of scope for this HLD (owned by other workstreams) | n/a |

## 5. Channel Design

| Channel | Platform | Tag manager | Data layer | Wrapper | Phase |
|---|---|---|---|---|---|
| Supermarket website | AEM | Adobe Launch | Exists. Backend vs frontend generation **unknown** | Java (server-side), JS SDK via Launch (client-side) | 1 |
| Liquorland website | Sitecore | Google Tag Manager | **None**, must be built. Backend, frontend or hybrid TBC | Java (server-side), JS SDK via GTM (client-side) | 2 |
| iOS app | Swift | n/a | App event capture layer | Swift | 1 |
| Android app | Kotlin | n/a | App event capture layer | Kotlin | 1 |

Common to every channel:
- Identity: Coles ID when signed in, anonymous ID otherwise (Liquorland sign-in with Coles ID **TBC**)
- Consent check before sending (iOS also App Tracking Transparency)
- Per-environment configuration (dev, test, prod)
- The Adobe SDK and the new tool **run in parallel** until cutover. Check page performance with both loaded

**Data layer generation options (Liquorland, Task 5)**

| Option | Strengths | Weaknesses |
|---|---|---|
| Backend | Reliable page, product and user context. Not affected by front-end timing | Doesn't capture interactions (e.g. add to cart) alone |
| Frontend | Captures interactions | Depends on front-end code quality. Timing exposure |
| Hybrid | Covers both | Two places to maintain |

Recommendation from the notes: choose with the Sitecore team and match the supermarket approach where possible. Both data layers must use the same event and attribute names as the canonical schema, even if the container differs (Launch vs GTM `dataLayer`).

## 6. Canonical Event Schema and Governance

**Common metadata envelope (proposal, Task 3)**

| Field | Description | To confirm |
|---|---|---|
| event_id | Unique ID. For purchases, the order number (Meta deduplication) | Format |
| event_type | Event name from the canonical list | Naming convention |
| schema_version | Version of the event's schema | Versioning rules |
| timestamp | UTC, ISO 8601 | Also capture received time? |
| source | supermarket web, Liquorland web, iOS, Android, Coles ID, digital receipts | List of values |
| user_id | Profile ID when known | Which IDs are allowed |
| user_id_type | Coles ID or Flybuys ID | Whether needed |
| anonymous_id | Device or cookie ID when not signed in | External sources only |

**Governance**
1. Change proposed by pull request on the schema repo
2. Automated checks validate the schema and flag breaking changes
3. Non-breaking changes (new optional fields, new events) approved by the schema owner
4. Breaking changes (remove or rename fields, change types) need agreement from web (AEM and Sitecore), iOS, Android, Integrations and Data team
5. Version increased and released. Wrapper libraries rebuilt against it

**Other points**
- Schema marks PII fields so they can be hashed, masked or filtered consistently
- Task 3 builds the framework only. Event definitions come from the use case tasks (20, 21, 22)
- Three consumers (tool, wrappers, Kafka) may each have their own schema format or registry. Decide which is the master and generate the others from it

## 7. Event Routing and Integration Design

| Hop | Mechanism | Key design points | Task |
|---|---|---|---|
| Channel → tool | Tool SDK via wrapper | Schema validation in the wrapper before sending. Consent check | 7 to 11 |
| Tool → APIM | HTTPS, authenticated (webhook or forwarding destination, to confirm) | Payload is the canonical envelope. Single or batched TBC. Size for peak trading (e.g. Christmas). Low latency for real-time journeys | 12 |
| APIM → Kafka | Publish to topic(s) | Validation at APIM: full, basic or pass-through (TBC). Error and retry behaviour | 12 |
| Internal system → Kafka | Producer integration in each system | Schema validation before publishing. Retries, monitoring, alerting | 17, 18 |
| Kafka → Snowflake (EDP) | Kafka to Snowflake connector (e.g. Snowflake Kafka connector, TBC with Data team) | Raw landing tables with envelope. Non-breaking schema changes land without manual work. PII masking per EDP rules. Replay after failure | 14 |
| Kafka → Braze | Kafka Connect HTTP sink, custom consumer, or Braze-supported connector (TBC) | Map to Braze custom events and purchases. Match users on profile ID. Batch for rate limits | 15 |
| Kafka → Meta CAPI | Route built in WS1 Task 8 | See section 10 | WS1 T8 |

**Kafka design points (Task 13)**
- Topic strategy: **shared** (simple, one subscription) vs **split by source type** (separate validation and access rules, consumers may need several topics). Choice to be made with Integrations
- Partition by user ID so each customer's events stay in order (matters for abandoned cart, and sign-up before profile update)
- Retention long enough to replay after an outage. Limit for PII events TBC
- Invalid events go to a **dead letter topic**, not dropped
- Access control per producer and consumer. Restrict PII to what each destination needs
- Schema validation on both paths
- Monitoring and alerting with a named owner

**Tool setup design points (Task 6)**
- Environments: dev, test, prod. Test events must never reach production destinations
- One source per channel with its own credentials per environment. Web credentials are visible in the browser (use the tool's public-client setup). Server-side credentials (AEM, Sitecore) in a secrets store
- Invalid events: drop, quarantine or forward with a flag. **Quarantine preferred** so nothing is lost silently
- Data residency, retention, user access and roles, monitoring (throughput, validation failures, delivery failures)

## 8. Identity

- Events keyed on profile ID (Coles ID or Flybuys ID) with `user_id_type`. No golden ID in the event stream
- Online purchases may carry Coles ID, offline purchases Flybuys ID (TBC, Task 18)
- Anonymous users carry `anonymous_id` (external sources only). They can't be matched to a Braze user, which limits abandoned browse to signed-in customers unless Braze holds anonymous users
- Braze `external_id` (Coles ID, Flybuys ID or both) to be agreed with WS2

## 9. Tool Selection (Snowplow vs Rudderstack)

Decision is **pending** and on the critical path. Tasks 6 to 11 and Phase 1 can't start until it's made.

| Criterion | Why it matters |
|---|---|
| SDK coverage | Web (via Adobe Launch and GTM), Java server-side, Swift, Kotlin |
| Hand-off to APIM | Must deliver to an HTTP endpoint (webhook, forwarding or other) |
| Native destinations | Needed for the Task 19 fallback. Meta CAPI first, then Snowflake and Braze |
| Schema validation | Must validate against the canonical schema |
| Cost model | Per event or per user. Model external events only, with growth for Phases 2 and 3 |
| Hosting and data residency | SaaS or hosted in Coles' cloud. Australia hosting TBC |
| Identity and consent | Anonymous and known users, consent signals |
| Meta matching data | fbp/fbc cookies, client IP, user agent |
| Time to implement | Must leave time for a Meta CAPI parallel run |
| Support and skills | Vendor support in Australia, partner availability, internal skills |

Process: agree criteria and weighting (Architecture, Integrations, Data) → collect volumes (Task 1, Task 16) → demos and PoC if close → commercial comparison → decision and sign-off → procurement, security and privacy review.

## 10. Phased Delivery

| Phase | Use case | Channels | What WS3 provides |
|---|---|---|---|
| 1 (MVP) | Meta CAPI replacement | Supermarket (AEM), iOS, Android. Liquorland excluded | Tool, supermarket data layer with Phase 1 gaps closed (incl. order number on confirmation page), tool live on the three channels, APIM and Kafka route (or native forwarding), optionally digital receipt purchase events |
| 2 | Abandoned cart and abandoned browse | Adds Liquorland | Cart and browse events on all four channels, Kafka to Braze (Task 15) and EDP (Task 14), Liquorland data layer |
| 3 | Loyalty journey events | All four channels | Use case to be defined with the business. Reuse internal events (Coles ID, digital receipts) where they fit |

**Phase 1: Meta CAPI (Task 20, full design in WS1 Task 8 and Meta CAPI BRD)**
- Acceptance criterion: **no drop in Meta ad performance** vs today
- The current Web SDK → Meta CAPI feed stops March 17, 2027. The replacement must be deduplicated against the pixel and validated in a **parallel run** before then
- Pixel stays on the website. Pixel and CAPI events share an `event_id` (order number for purchases)
- Purchase and add to cart need explicit instrumentation whichever tool sends them
- Schema additions: view content, add to cart, initiate checkout, purchase (to confirm against Task 1 inventory), plus Meta matching data (fbp/fbc, client IP, user agent, hashed identifiers)
- Decided in WS1 Task 8, not here: purchase event source (client-side, Amperity or digital receipts), Kafka to Meta CAPI route, Meta SDK decision for apps, baseline and cutover criteria
- Scope may shrink if Amperity is chosen as purchase source (Option B in Task 20 / F-08 labelling)

*Option labelling differs between notes:* WS1 Task 8 numbers seven options (1 to 7). Task 20 and F-08 use A (tool), B (Amperity), C (digital receipts). The BRD uses A (tool forwarding) and B (server-side order or receipt events). Align the labels before the HLD is issued.

#### Meta CAPI design (WS1 Task 8 and BRD)

**Why it matters:** if nothing replaces the Web SDK feed, Coles falls back to the pixel alone, which is more exposed to ad blockers, tracking prevention and consent loss. Meta would receive fewer conversions with weaker match quality, which the BRD defines as failure.

**Current state**
- Web: Meta pixel fires browser-side straight to Meta. The Adobe Web SDK sends the same events to the Edge Network, which forwards them server-side to Meta CAPI. Whether an event_id is sent and dedup works today is **TBC**
- Apps: how events reach Meta today is TBC (Meta SDK, Adobe Mobile SDK forwarding, or none)
- Amperity already sends **in-store** purchases to Meta CAPI as a daily batch (purchase channel = InStore, quantity > 0, customer has email, last 3 days, consent via `Opted_In_HEMs_for_Digital_ads`, hashed email only, no SKU). It does **not** cover online purchases, so it doesn't replace the Web SDK feed
- Amperity audiences to Meta are separate and unchanged

**Options for the server-side feed (WS1 Task 8)**

| # | Route | Capture point | Notes |
|---|---|---|---|
| 1 | Client → Event Collection → Kafka → Meta CAPI | Client | **Coles preferred. Target architecture.** Near real time, full funnel, fbp/fbc and product data. Deadline risk is APIM and Kafka timing |
| 2 | Client → Event Collection → Meta CAPI (native destination) | Client | **Interim and contingency** if APIM and Kafka aren't ready. Same events and schema, so moving to option 1 needs no schema change. Lowest deadline risk of 1 to 3 |
| 3 | Client → Event Collection → Amperity Real Time Profile → Meta CAPI | Client | Adds a hop and an Amperity real-time dependency (unknown). Only worth it if Amperity adds consent, identity enrichment or exclusions |
| 4 | Digital receipts → Kafka → Meta CAPI | Server (receipt) | Guaranteed record, purchase only. Latency up to 24h. Probably no fbp/fbc |
| 5 | Server-side → Event Collection → Kafka → Meta CAPI | Server (backend) | Needs a backend change. Needs client to pass fbp/fbc, IP and user agent |
| 6 | Server-side → Event Collection → Amperity RTP → Meta CAPI | Server (backend) | As 3 plus a backend change |
| 7 | Amperity batch → scheduled Meta CAPI | Server (transaction data) | No new dependency, lowest overall deadline risk. Daily batch, no fbp/fbc, no SKU today. Hard to show non-degradation alone |

- A server-side option (4, 5, 7) can run **alongside** a client-side one (1 or 2) as a backstop. Meta deduplicates on event_id. Option 7 as backstop is optional and needs the order number as event_id plus consent for online orders
- Options 1 to 3 keep today's capture point and are the closest like-for-like. Options 4 to 7 gain a guaranteed record but lose funnel events and (unless passed through) browser identifiers

**Interim architecture (option 2)**
- Pixel stays. Tool captures events on web and app and sends them straight to Meta CAPI via its native destination, bypassing APIM and Kafka
- **Parallel run:** Adobe Web SDK feed and new feed run side by side with the same event_id, so nothing is counted twice. Parity is checked against baseline, then Web SDK forwarding is switched off
- Later, swap the native destination for the Kafka route with no schema change. Needs sign-off from Event Collection lead, Integrations and Architecture

**Identifiers sent for matching:** fbp/fbc cookies, client IP, user agent, hashed email and phone, external_id (hashed Coles ID). Which can be sent is subject to Privacy and consent, and directly drives Event Match Quality (EMQ). Apps also need app-specific fields (e.g. iOS ATT status). Whether apps keep or adopt the Meta SDK, or send via CAPI through the tool, is decided after mobile discovery.

**Deduplication:** Meta only dedups when pixel and CAPI share the same event_name **and** event_id within the dedup window (48 hours assumed, confirm with Meta account team). The order number is the shared event_id for purchases, so it must be on the order confirmation page and in the server-side source in the same format. Delayed receipt events (up to 24h) can still dedup within the window. Meta rejects events older than 7 days.

**Instrumentation:** the Meta pixel and SDKs do not capture grocery purchase, add to cart or checkout automatically. These must be explicitly instrumented whichever tool sends them.

**Product exclusions (requirement, reverse-engineered from Adobe Launch code)**
- Today a custom script filters the order's product array by a five-level merchandise hierarchy (`tradeProfitCentre`, `categoryGroup`, `category`, `subCategory`, `className`). Rules are partial-path prefix matches, exact and case-sensitive. About 81 rules: 1 at L1 (all `LIQUOR`), 7 at L3, 19 at L4, 54 at L5
- Exclusion is at line-item level. The order still goes to Meta with the remaining products. A product with a missing hierarchy is **kept** (fails open)
- Inferred groups (confirm with Privacy and Paid Social): alcohol and tobacco, medicines and health, non-merchandise lines (gift cards, discounts, bags, subscriptions), store operating expenses, other general merchandise (unclear reason)
- Key requirements for the new feed: exact parity with today; one version-controlled source of truth with an owner; applied before data leaves Coles, in the route; same matching semantics; `contents`, `content_ids`, `num_items` and `value` recalculated on retained products; defined behaviour when all products are excluded; agreed failure behaviour (fail-closed is safer for health and alcohol, but differs from today); payload carries the full five-level hierarchy; coverage across all product events and across web and apps; sample-order parity testing (one case per rule level, mixed basket, all-excluded, missing hierarchy, near-match); post-cutover monitoring of excluded line items per day (a drop to zero means the filter is broken)
- Design implication: option 4 (digital receipts) only works if the receipt exposes the same hierarchy. Option 7 sends no product data today, so exclusions don't apply unless that changes

**Cutover criteria:** the new feed must match or beat baseline before the Web SDK feed is switched off on: event completeness, Event Match Quality per event, server-side events received by Meta, latency (P50 and P95), campaign CPA and ROAS, attribution accuracy, and product exclusion parity. The **baseline must be captured from Meta Events Manager and Ads Manager before the parallel run starts**. All BRD baseline values are currently "?" (not captured).

**BRD scope and use cases**
- Scope: supermarket website and iOS and Android apps. Out of scope: Liquorland (Phase 2), other ad platforms (Google, TikTok), Conversions Lift Testing, historical backfill, Meta Catalog and Collection Ads
- Use cases: purchase tracking with product-level detail; add to cart and checkout events for retargeting (audience buildable within 24 hours); audience building and lookalikes
- Secondary objectives: prove the event collection architecture (schema, tool → APIM → Kafka routing, reuse across destinations) and build internal capability
- Constraints: parallel run before March 17, 2027; consent for Meta tracking in place; Privacy Act 1988 and Meta data processing terms. Assumptions: supermarket data layer complete by the end of design phase, Meta Business Account configured, Integrations deliver APIM and Kafka on schedule, dev teams have capacity
- System health KPIs (error rate, APIM uptime, end-to-end pipeline uptime) have targets TBC with Integrations

**Phase 2: Abandoned cart and browse (Task 21)**
- Flow: channels → tool → APIM → Kafka → Braze (and EDP). Braze triggers the journey when no purchase follows within the agreed window
- Key decision: where abandonment logic runs

| Option | How it works | To consider |
|---|---|---|
| Braze | Journey starts on add to cart or product view, exits on purchase | Simplest. Depends on Braze receiving purchases reliably |
| Stream processing | Service on Kafka detects abandonment, sends one event to Braze | More control. More to build and run |

- **Timing gap risk:** current journeys depend on RT CDP, which ends March 17, 2027. Options: bring supermarket and app part of Phase 2 forward and add Liquorland after; agree a pause with the business; find an interim
- Journeys only reach identified customers and must respect marketing consent per profile

**Phase 3: Loyalty journey events (Task 22)**
- Use case not yet defined. Boundary with WS4 offer events to confirm

## 11. Contingency and Readiness (Task 19)

Kafka-first is used for Phase 1 only if, by an agreed decision date:
- APIM endpoint is live in production and load tested
- Kafka topics, validation and access are live in production
- Kafka to Meta CAPI route is built and tested
- Monitoring and alerting are in place end to end
- Enough time remains for the full parallel run before March 17, 2027, allowing for the holiday code freeze

If no-go: tool uses native destinations (Meta CAPI first). Schema doesn't change, so switching back is a routing change only. Replace native destinations with the Kafka route one at a time with a check after each. Set a target date to avoid a permanent contingency.

## 12. Adobe SDK Decommission (Tasks 1 and 23)

**Baseline audit (Task 1):** event inventory, one row per event per channel (event, channel, trigger, fields, identifiers, destinations, used by, replaced by). Every event maps to a replacement task or is explicitly retired. Anything unmapped is lost on March 17, 2027. Also record monthly volumes per channel, Launch rules and datastreams referencing the Web SDK, and app versions containing the Mobile SDK.

**Decommission (Task 23)** starts only when:
- Every Task 1 event is replaced or retired
- Meta CAPI parallel run passed and new feed is live
- Abandoned cart and browse journeys moved, or a pause agreed
- Apps don't use the Adobe Mobile SDK for anything else (or that use is replaced)

Actions: remove Web SDK extension and rules from Launch, remove Edge Network datastreams and event forwarding, remove Mobile SDK from iOS and Android in an app release, confirm no consumers remain.

Cautions:
- Adobe Analytics and Target live in the same Launch property and **must stay**. Check each rule before removal
- Old app versions keep the Mobile SDK. Confirm behaviour when Adobe endpoints stop responding. Decide whether to force an update
- Keep a copy of the removed Launch configuration until after March 17, 2027

## 13. Non-Functional Considerations

| Area | Consideration |
|---|---|
| Performance | Page performance with both SDKs loaded in parallel. Acceptable impact TBC |
| Scalability | Size APIM, Kafka and Braze integration for peak trading, not average. Receipts include every in-store transaction |
| Latency | Real-time journeys need low end-to-end latency. Digital receipt latency unknown (real time, batch or up to 24 hours) |
| Reliability | Retries on all producers. Dead letter topic. Replay to destinations after outage. Quarantine invalid events in the tool |
| Security | Credential storage and rotation. Authenticated tool → APIM. Kafka access control per producer and consumer. Security review of the tool |
| Privacy and consent | Consent checked in the wrappers and respected by journeys. PII flagged in schema, masked in EDP, restricted in Kafka. App Tracking Transparency on iOS. Privacy review of the tool and PII fields |
| Data residency | Hosting and processing location of the tool. Australia hosting TBC |
| Observability | Monitoring and alerts with a named owner for tool, APIM, Kafka, producers, Snowflake connector and Braze integration |
| Environments | Dev, test and prod across tool, APIM and Kafka |
| Cost | Only external events go through the tool. Snowflake ingestion cost driven by volumes |
| Release cycle | Mobile SDK only live after app release and customer update. Track adoption of the new version |
| Change freeze | Holiday code and release freezes over Christmas (dates TBC) |

## 14. Critical Path and Dependencies

```
Task 1 Adobe SDK audit ─┐
                        ├─→ Task 2 Tool selection ─→ Task 6 Tool setup ─┐
Task 16 Internal disc. ─┘                                               ├─→ Tasks 8, 10, 11 (Phase 1 channels)
Task 3 Canonical schema ─→ Task 4 Supermarket data layer ─→ Task 8     │       │
                       ─→ Task 5 Liquorland data layer ─→ Task 9       │       ├─→ Task 20 Phase 1 Meta CAPI parallel run
                       ─→ Task 7 Wrappers ─────────────────────────────┘       │        │
Task 12 APIM ─┐                                                                 │        ▼
Task 13 Kafka ┴─→ Task 14 (EDP), Task 15 (Braze) ─→ Task 21 Phase 2 ─→ Task 22 Phase 3  Task 23 Decommission
Task 19 Readiness decision gates Kafka-first for Phase 1
```

Dependency summary (from the task notes):

| Task | Depends on |
|---|---|
| 2 Tool selection | 1, 16, Architecture, Integrations, Procurement, Security, Privacy |
| 3 Schema | 1, 2 (tool's schema format), Kafka schema registry format, dev team leads |
| 4 Supermarket data layer | 3, WS1 Task 8, AEM team, Launch owner |
| 5 Liquorland data layer | 3, 4, Sitecore team, GTM owner |
| 6 Tool setup | 2, 3, 12, Security |
| 7 Wrappers | 2, 3, 6, dev teams |
| 8 Supermarket implementation | 4, 6, 7, AEM team, Launch owner, Privacy |
| 9 Liquorland implementation | 5, 6, 7, Sitecore team, GTM owner, Privacy |
| 10, 11 Apps | 6, 7, app release schedule, Privacy |
| 12 APIM | Integrations, 2, 3, 13 |
| 13 Kafka | Integrations, 3 |
| 14 Kafka → Snowflake | 13, Data team (WS5), Snowflake admin |
| 15 Kafka → Braze | 13, WS2 (Braze instance, external_id, go-live), Integrations |
| 16 Internal discovery | System owners, Integrations, 3 |
| 17, 18 Producers | 13, 16, 3, owning team, Privacy (Coles ID PII) |
| 19 Contingency decision | 12, 13, 2, WS1 Task 8, freeze dates |
| 20 Phase 1 | WS1 Task 8, 2, 3, 4, 6, 8, 10, 11, 12, 13, 19 |
| 21 Phase 2 | 1, 3, 5, 8 to 11, 13, 14, 15, WS2 |
| 22 Phase 3 | 3, 8 to 11, 13, 15, 17, 18, WS2, WS4, loyalty and CRM teams |
| 23 Decommission | 1, 20, 21, app release schedules, Launch owner, WS1 |

## 15. Teams and SMEs

| Team | Role in HLD | Onshore SME | Offshore Architect |
|---|---|---|---|
| Event Collection team (lead) | Owns the workstream, tool, schema decisions | TBC | TBC |
| Integrations / API Management | APIM endpoint, Kafka provisioning and access | TBC | TBC |
| AEM development | Supermarket data layer and implementation | TBC | TBC |
| Sitecore development | Liquorland data layer and implementation | TBC | TBC |
| iOS development | iOS implementation | TBC | TBC |
| Android development | Android implementation | TBC | TBC |
| Coles ID platform | Kafka producer | TBC | TBC |
| Digital receipts | Kafka producer | TBC | TBC |
| Paid Social | Meta CAPI | TBC | TBC |
| Data team (Snowflake) | EDP landing | TBC | TBC |

## 16. Risks and Issues

| # | Risk | Impact | Mitigation from the notes |
|---|---|---|---|
| R1 | Tool decision is late | Shortens the Meta CAPI parallel run before March 17, 2027 | Treat as critical path. Set an owner and decision date |
| R2 | APIM endpoint doesn't exist and depends on Integrations lead time | Blocks Kafka-first for Phase 1 | Early engagement. Task 19 contingency |
| R3 | App releases and slow customer adoption | SDK not live in time for parallel run. Old versions keep the Adobe SDK | Plan release early. Track adoption. Consider forced update |
| R4 | Liquorland has no data layer | Blocks Liquorland implementation and Phase 2 | Plan Sitecore build early (Task 5) |
| R5 | Phase 2 lands after March 17, 2027 | Abandoned cart and browse journeys stop | Bring supermarket and app part forward, agree a pause, or find an interim |
| R6 | Digital receipt latency unknown | May not serve real-time journeys or Meta purchase Option C | Measure in Task 16 and 18 |
| R7 | Internal system owners' roadmaps | Producers late | Early commitment on timelines and SLAs |
| R8 | Holiday code freeze (dates TBC) | Compresses Phase 1 timeline | Confirm dates. Check against plan in Tasks 8, 12 |
| R9 | Hidden consumers of SDK data in RT CDP | Events retired wrongly | Check with RT CDP users before retiring any event |
| R10 | Removing Analytics or Target by mistake in Launch | Breaks legacy analytics and personalisation | Rule-by-rule check in Task 23 |
| R11 | Braze go-live date | Delays Task 15 and Phase 2 | Align with WS2 |
| R12 | Permanent contingency | Native forwarding never replaced | Target date for returning to Kafka-first |
| R13 | Meta baseline not captured (all BRD baseline values are "?") | Can't prove non-degradation or run cutover | Capture from Events Manager and Ads Manager before the parallel run starts |
| R14 | Product exclusions not reproduced | Restricted products (alcohol, medicines, etc.) reach Meta | Parity testing, single source of truth, daily excluded-item monitoring |
| R15 | Exclusion list is hard-coded and fails open | New sub-categories not excluded. Missing hierarchy sends product | Move to one version-controlled list. Decide fail-closed with Privacy |
| R16 | Pixel may send unfiltered product data directly to Meta | Exclusions bypassed on the pixel path | Check whether pixel events are filtered today |
| R17 | Order number not available client-side or not in matching format between pixel, tool and receipts | Double counting or failed dedup | Confirm on confirmation page and receipt. Agree format |
| R18 | Fbp/fbc, IP and user agent not passed through by the chosen tool or by server-side sources | Lower EMQ, degradation | Make it a Task 2 criterion. Check for options 4 to 7 |
| R19 | Amperity real-time capability unknown (options 3, 6) | Route not viable or adds deadline risk | Confirm RTP capability, latency, volume and licence |
| R20 | Option labelling inconsistent across notes (1 to 7, A to C) | Confusion on which decision is made | Align labels |

## 17. Open Questions

**Cross-cutting and decisions**
- Snowplow vs Rudderstack: who owns the decision and by what date?
- What is the Task 19 decision date?
- Is APIM needed, or can the tool write to Kafka directly? (WS3 overview routes via APIM)
- What are the holiday code freeze dates?
- Should WS1 Task 8 (Meta CAPI migration) move into this workstream?
- Which purchase event source has WS1 Task 8 chosen?

**Tool and hosting**
- Does either tool deliver to an APIM endpoint as a standard destination?
- Does the chosen tool have a native Meta CAPI destination that meets the BRD?
- Must the tool be hosted in Australia?
- Who administers the tool day to day? What retention is allowed for raw events? How are invalid events handled?
- Expected event volumes per phase and per channel?

**Schema and governance**
- Who owns the canonical schema and data layer governance across both sites?
- JSON Schema or YAML? Which is master: repo, tool registry or Kafka registry? Which Kafka schema format (JSON Schema, Avro)?
- Which profile IDs can appear in `user_id`, and is `user_id_type` needed?

**Data layers and channels**
- Is the supermarket data layer generated on the backend or frontend? What does it capture? Do the legacy Analytics and Target snippets read it? Who owns it? Is the order number available client-side on the confirmation page?
- Liquorland data layer: architecture, timeline, owner, backend/frontend/hybrid?
- Do Liquorland customers sign in with Coles ID? Is the Adobe SDK on Liquorland today?
- Are web events tracked server-side (Java), client-side (JavaScript) or both? Is a JavaScript wrapper needed? Who builds and maintains the wrappers?
- Acceptable page performance impact?
- App release schedule up to March 17, 2027? Typical adoption speed? Is the Meta SDK in the apps? Do the apps use the Adobe Mobile SDK for anything beyond RT CDP?

**Kafka and downstream**
- Shared topic or split by source type? Which Kafka platform and schema registry? Retention for PII events? Who monitors Kafka?
- Where is schema validation done: APIM, Kafka or both? Peak volumes? Who in Integrations owns the endpoint and what's the lead time?
- Preferred Snowflake connector? Latency EDP needs? Where do raw event tables live and who owns them?
- Preferred Braze integration method? Braze `external_id`? Should anonymous events create Braze users? Braze go-live date?

**Internal sources**
- Which internal systems feed Kafka directly? Volume, latency, existing producer capability, owner, SLA for each?
- Digital receipts: actual generation latency? Which ID on online vs offline receipts? Are receipts generated for unidentified customers, and are those needed?
- Coles ID: which authentication events are needed (every sign-in or only some)? Which profile fields can be in profile update events?

**Use cases**
- Where do abandoned cart and browse journeys run today (RT CDP, Responsys or elsewhere)? What windows are used today? Where should abandonment logic run? Is Phase 2 before March 17, 2027?
- Phase 3: which loyalty journeys, who owns the use case, which events come from channels vs internal systems, timing?

**Adobe SDK**
- Which events are configured and which go to Meta CAPI with which parameters and identifiers?
- How do old app versions behave after Adobe endpoints stop? Should an update be forced?

**Meta CAPI (WS1 Task 8 and BRD)**
- Which fields, events and product exclusions does the RT CDP forwarding send today? (capture the payload from Events Manager)
- Which funnel events does the Web SDK forward? Is pixel-only acceptable for them?
- Does the current feed send an event_id and is dedup with the pixel working? Current EMQ per key event? Meta's current dedup window (48 hours assumed)?
- Do the apps send events to Meta today, and how (Meta SDK or Adobe Mobile SDK)?
- Does Amperity have a real-time capability (Real Time Profile or streaming) that can send to Meta CAPI? Latency, volume, licence?
- Options 5 and 6: which backend system can emit server-side events, who owns it, and can the client pass fbp/fbc, IP and user agent?
- Option 7: can the batch run more often than daily, and can phone, Coles ID, product data and an event_id be added?
- What would Amperity add in options 3 and 6 that the tool or Kafka route can't (consent, identity, exclusions)?
- Does the existing in-store feed send an event_id? How does Meta dedup the overlapping 3-day lookback? Are in-store and online events in the same Meta dataset, and does Paid Social want that?
- Does Privacy approve the identifiers sent (hashed email, phone, Coles ID)?
- Who owns the product exclusion list and where does it come from? Is the pixel filtered today? Is `value` calculated before or after the filter? What happens today when all products are excluded? Is `merchandiseHeir` available in the new payload in the same format? Should matching move to fail-closed? Is Liquorland covered by the same list? Are exclusions applied to app events, and how?
- What are `LBI MERCH` and the kitchenware exclusions for, and are they still wanted?
- Current Meta campaign metrics (CPA, ROAS, completeness, latency) and Paid Social confidence in measurement?
- Does the Meta pixel itself send product data that needs filtering?

## 18. Source Notes

| Topic | Source |
|---|---|
| Workstream overview | [00 Workstream Overview](00%20Workstream%20Overview.md) |
| Task 1 Adobe SDK audit | [01 Adobe SDK Audit](Notes/01%20Adobe%20SDK%20Audit.md) |
| Task 2 Tool selection | [02 Event Collection Tool Selection](Notes/02%20Event%20Collection%20Tool%20Selection.md) |
| Task 3 Canonical schema | [03 Canonical Event Schema](Notes/03%20Canonical%20Event%20Schema.md) |
| Task 4 Supermarket data layer | [04 Supermarket Data Layer](Notes/04%20Supermarket%20Data%20Layer.md) |
| Task 5 Liquorland data layer | [05 Liquorland Data Layer](Notes/05%20Liquorland%20Data%20Layer.md) |
| Task 6 Tool setup | [06 Event Collection Tool Setup](Notes/06%20Event%20Collection%20Tool%20Setup.md) |
| Task 7 Wrapper libraries | [07 Wrapper Libraries](Notes/07%20Wrapper%20Libraries.md) |
| Task 8 Supermarket web | [08 Supermarket Web Implementation](Notes/08%20Supermarket%20Web%20Implementation.md) |
| Task 9 Liquorland web | [09 Liquorland Web Implementation](Notes/09%20Liquorland%20Web%20Implementation.md) |
| Task 10 iOS | [10 iOS App Implementation](Notes/10%20iOS%20App%20Implementation.md) |
| Task 11 Android | [11 Android App Implementation](Notes/11%20Android%20App%20Implementation.md) |
| Task 12 APIM | [12 APIM Endpoint](Notes/12%20APIM%20Endpoint.md) |
| Task 13 Kafka | [13 Kafka Topics](Notes/13%20Kafka%20Topics.md) |
| Task 14 Kafka → Snowflake | [14 Kafka Snowflake Integration](Notes/14%20Kafka%20Snowflake%20Integration.md) |
| Task 15 Kafka → Braze | [15 Kafka Braze Integration](Notes/15%20Kafka%20Braze%20Integration.md) |
| Task 16 Internal sources | [16 Internal Sources Discovery](Notes/16%20Internal%20Sources%20Discovery.md) |
| Task 17 Coles ID producer | [17 Coles ID Kafka Producer](Notes/17%20Coles%20ID%20Kafka%20Producer.md) |
| Task 18 Digital receipts producer | [18 Digital Receipts Kafka Producer](Notes/18%20Digital%20Receipts%20Kafka%20Producer.md) |
| Task 19 Contingency | [19 Kafka Readiness Contingency](Notes/19%20Kafka%20Readiness%20Contingency.md) |
| Task 20 Phase 1 | [20 Phase1 Meta CAPI](Notes/20%20Phase1%20Meta%20CAPI.md) |
| Task 21 Phase 2 | [21 Phase2 Abandoned Cart Browse](Notes/21%20Phase2%20Abandoned%20Cart%20Browse.md) |
| Task 22 Phase 3 | [22 Phase3 Loyalty Journey Events](Notes/22%20Phase3%20Loyalty%20Journey%20Events.md) |
| Task 23 Decommission | [23 Adobe SDK Decommission](Notes/23%20Adobe%20SDK%20Decommission.md) |
| Meta CAPI design, options, product exclusions, cutover | [WS1 Task 8: Meta CAPI Migration](../01.%20CDP%20Consolidation/08%20Meta%20CAPI%20Migration.md) |
| Meta CAPI business requirements, KPIs, use cases | [Meta CAPI BRD](../../../Output/Markdown/Meta%20CAPI%20BRD.md) (compiled copy in Output/Markdown) |
| Target-state flows F-01 to F-08 | [F-01](../../Integrations/Target%20State/F-01%20Customer%20touchpoints%20to%20Event%20collection%20tool.md), [F-02](../../Integrations/Target%20State/F-02%20Event%20collection%20tool%20to%20APIM.md), [F-03](../../Integrations/Target%20State/F-03%20APIM%20to%20Kafka.md), [F-04](../../Integrations/Target%20State/F-04%20Coles%20ID%20to%20Kafka.md), [F-05](../../Integrations/Target%20State/F-05%20Digital%20receipts%20to%20Kafka.md), [F-06](../../Integrations/Target%20State/F-06%20Kafka%20to%20EDP.md), [F-07](../../Integrations/Target%20State/F-07%20Kafka%20to%20Braze.md), [F-08](../../Integrations/Target%20State/F-08%20Event%20collection%20tool%20to%20Meta.md) |
| Current-state flows | [IP-01](../../Integrations/Current%20State/IP-01%20Adobe%20SDK%20to%20RT%20CDP.md), [IP-01a](../../Integrations/Current%20State/IP-01a%20Customer%20touchpoints%20to%20Adobe%20SDK.md), [IP-02](../../Integrations/Current%20State/IP-02%20Adobe%20SDK%20to%20Meta.md), [IP-03](../../Integrations/Current%20State/IP-03%20Meta%20pixel%20to%20Meta.md), [IP-03a](../../Integrations/Current%20State/IP-03a%20Supermarket%20website%20to%20Meta%20pixel.md) |
