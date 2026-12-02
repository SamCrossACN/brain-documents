# Event Collection Mitigation Strategies

| | |
|---|---|
| **Purpose** | Jira comment: all mitigation strategies (Plan B, Plan C and so on) for the Event Collection MVP release |
| **Workstream** | WS3 Event Collection |
| **Status** | Draft |
| **Date** | 2026-11-26 |
| **Author** | TBC |

Dates marked *(proposed)* haven't been agreed. Owners are **TBC** unless a team is named, because the notes name no individuals.

## 1. Summary

The Event Collection MVP must reach production by **Feb 10, 2027**. That leaves 35 days (5 weeks) to Mar 17, 2027, when the Adobe RT CDP licence ends and the Adobe Web SDK, Mobile SDK and Meta CAPI forwarding stop. The five weeks are for CX Spine end-to-end testing and the Meta CAPI parallel run.

Today to Feb 10 is 76 days (about 11 weeks), less the Christmas code and release freezes (dates **TBC**). The tool decision (Snowplow vs Rudderstack) is open, the APIM endpoint doesn't exist, and app releases depend on store cycles.

**Approach:** protect the critical path, decide early with a default, and cut scope before moving the date. Never cut the safeguards: schema validation, consent checks, the shared event_id, the Meta baseline and the parity test.

**Decisions needed this week:** confirm what the CX Spine needs from event collection, confirm the freeze dates, name the tool decision owner, and ask Integrations for an APIM lead time.

## 2. The Plans

Plan labels are a proposed shorthand for the scope levers in the notes, in order of preference. Pull each one only after the one above it.

| Plan | What changes | Trigger *(proposed)* | Cost or risk |
|---|---|---|---|
| **Plan A (baseline)** | Event collection tool, then APIM, then Kafka, then Meta CAPI. Web, iOS and Android all in the MVP | n/a | Needs the tool decision, an APIM endpoint and app release slots |
| **Plan B** | Use the tool's **native Meta CAPI destination** for the MVP. Move to Kafka after release | Task 19 no-go in early Jan 2027, or no Integrations lead time by end of Dec 2026 | Two routes for a while (TD-01). Needs Event Collection lead, Integrations and Architecture sign-off. Set a date to move back |
| **Plan C** | **Release web first, apps later** | App release slot missed, or store review time too long | App Meta events stay on the Adobe Mobile SDK until the app release, which must land before Mar 17 |
| **Plan D** | **Web first via the existing tag manager**, using Amperity's Event Streams SDK, if the tool can't be implemented in time. Apps follow later | Tool decision, contract or setup misses its gate, or supermarket web (Task 8) isn't on track for code complete by late Jan | Events land in Amperity, not Kafka or EDP. Route to Meta CAPI unproven. See section 4 |
| **Plan E** | **Use the purchase and identity data already in Snowflake.** Feed the CX Spine and use cases from it until the platform is live | Platform won't be live in time for CX Spine E2E, or Plans B to D can't land | Data is batch updated every 24 hours, so use cases can't run in real time until the platform is implemented. See section 5 |
| **Plan F** | Limit MVP events to Meta's minimum (view content, add to cart, initiate checkout, purchase) plus CX Spine needs | Build still behind after Plans B to E | Anything not covered must be retired or moved later. Nothing may be left unmapped on Mar 17 |
| **Plan G** | Defer product exclusion improvements (fail-closed, list consolidation). Reproduce today's logic only | Privacy doesn't insist on the improvements | Inherited weaknesses stay (TD-04) |
| **Plan H** | Defer wrapper generation from the schema. Hand-write wrappers for the MVP events | Wrapper work is late | Platform drift risk. Plan the generated version after release |
| **Last resort** | Amperity daily batch for purchases only (Meta option 7) | Nothing else lands | No fbp/fbc. Hard to show non-degradation alone |

Plan B is the default if Kafka-first isn't proven ready. Task 19 readiness criteria for Plan A: APIM live in production and load tested, Kafka topics and validation live, Kafka to Meta CAPI route built and tested, monitoring in place, and enough time left for the full parallel run before Mar 17.

## 3. Risk Mitigations

**Scope of these risks:** the MVP only. That is **Purchase and Identity event tracking** on the supermarket website and the iOS and Android apps, flowing from the event collection tool, through APIM, then Kafka, and into Amperity, so Adobe RT CDP can be decommissioned on Mar 17, 2027. Meta CAPI, Braze, EDP landing, Liquorland, Phase 2 and 3 events and the internal producers (Coles ID, digital receipts) are out of scope here.

Rows marked **New** are MVP risks added in this document and don't have a risk code yet.

| # | Risk | Mitigation | Fallback | Decide by *(proposed)* |
|---|---|---|---|---|
| R-01 | Tool decision late | Name a decision owner and date. Weight the criteria that protect the date: delivery to APIM, web (through Adobe Launch), Swift and Kotlin SDK coverage, identity handling for anonymous and known users, schema validation, time to implement. Run procurement, security and privacy reviews in parallel with demos | If scores are close, pick on time to implement. Don't extend the PoC. Plan D for web | Mid Dec 2026 |
| R-02 | APIM endpoint missing, lead time unknown | Send requirements to Integrations this week: payload (the canonical envelope for purchase and identity events), authentication, throughput sized for peak trading, validation point. Ask for a firm lead time and named owner. Check whether the tool can write to Kafka directly | Plan D for web, which skips the tool, APIM and Kafka. For apps, ask whether the tool can deliver straight to Amperity as an interim (**TBC**), otherwise Plan C | Early Jan 2027 |
| New | Kafka to Amperity route not defined | The notes define Kafka to EDP, Braze and Meta, but not Kafka to Amperity. Ask Amperity and Integrations now how events get in. Amperity's documentation says servers and other tools use its Real-time API, so a Kafka consumer calling it is a likely route (**to confirm**). Ask Amperity to enable real-time product features, which must happen before an event stream can be created, and confirm licence, cost and lead time. Size for peak, handle 429 and 5xx retries, and keep events under 64 KiB | Plan D for web: browser events go straight to an Amperity event stream | Early Dec 2026 |
| New | Identity events undefined or not stitched | Define the identity events in the canonical schema (Task 3): user_id, user_id_type (Coles ID or Flybuys ID) and anonymous_id. Confirm with WS1 how Amperity links an anonymous ID to a Coles ID. Amperity's SDK documentation only mentions an anonymous visitor ID, so the link must be tested | Ship purchase events with whatever identifier is available, prioritise signed-in customers, and add anonymous stitching once the rule is agreed | Mid Dec 2026 |
| R-17 | Order number unavailable or inconsistent | Confirm in the Task 4 audit that the order number is available on the confirmation page, so it can be the purchase event_id. Confirm the Amperity event type deduplicates on event ID, so retries and resends don't double count a purchase | Add the order number to the confirmation page as a Phase 1 data layer fix | Mid Dec 2026 |
| R-09 | Hidden consumers of Adobe SDK data in RT CDP | Complete the Task 1 audit for the purchase and identity events RT CDP receives today. Check with RT CDP users what uses them. Give every other event an explicit retire or defer decision with the owner's agreement. Anything unmapped is lost on Mar 17 | Keep a list of unmapped events for a business decision before release | Mid Dec 2026 |
| R-03 | App releases and adoption | Get iOS and Android release schedules now. Book a slot well before Feb 10 (store review time **TBC**). Ship the SDK in the earliest release with purchase and identity events only. Track adoption from day one. Amperity's SDK is browser-only, so Plan D doesn't help apps | Plan C: ship web first and keep the Adobe Mobile SDK feed for apps until their release lands. The release must land before Mar 17 | Slot booked mid Dec 2026 |
| R-08 | Holiday freeze | Confirm dates this week. Front-load build before the freeze. Keep the freeze for testing and approvals | Reduce production changes needed in January | Early Dec 2026 |
| New | Consent and PII on purchase and identity events | Get Privacy to approve the identifiers and fields sent through Kafka into Amperity. Apply consent in the wrappers. Mark PII fields in the schema. Restrict Kafka consumer access to what Amperity needs | Send only the minimum fields needed and defer optional ones | Early Dec 2026 |
| New | Events lost silently | Events that fail validation go to the Kafka dead letter topic and never reach Amperity. Set alerts and a replay process with a named owner. Reconcile daily purchase counts in Amperity against order counts during testing | Replay from the dead letter topic before cutover | Before release |
| R-10 | Analytics or Target removed by mistake | Don't touch Launch rules for Analytics and Target in the MVP. Test they're unaffected | Roll back the Launch change | Before release |
| New | Page performance with both SDKs | Agree the performance limit up front. Load both SDKs in test and measure | Load the new tool asynchronously or reduce events | Before release |

## 4. Plan D Detail: Web First via Tag Manager (Amperity Event Streams SDK)

**Idea:** the existing tag manager (Adobe Launch on the supermarket website) loads Amperity's Event Streams SDK and sends web events to Amperity. No AEM code release, no app store release, no dependency on the tool, wrappers, APIM or Kafka for web. Amperity already stitches Coles ID and Flybuys ID.

**What Amperity's documentation confirms**
* A JavaScript library for browser events. **It doesn't cover the iOS and Android apps**
* Each event goes to an Amperity collector with a write key, then to the Real-time API and a real-time event stream
* One request per event, no batching. The SDK retries with growing waits and resends are safe when the event type deduplicates on event ID
* Limits: 1 MiB per request, 64 KiB per event
* The collector doesn't change or enrich events, so it won't add client IP
* The write key is the only credential and isn't tied to a website origin. Anyone holding it can send events

**What must be proven before relying on it**

| Question | Status | Owner |
|---|---|---|
| Is the SDK available to Coles? Needs Amperity to enable real-time product features. Licence, cost and lead time not covered | Open | WS1, Amperity |
| Can it run from Adobe Launch? | Open, likely | Adobe Launch owner, WS1 |
| Can it send online purchase and funnel events to Meta CAPI? | **Open, the key risk** | WS1, Paid Social |
| Does it carry fbp/fbc, client IP, user agent, hashed email and phone? | Open, at risk. Must be passed as properties from the tag manager | WS1, Paid Social, AEM team |
| Latency (P50, P95 against the Meta baseline) | Open | WS1, Amperity |
| Can the event ID be set to the order number, for deduplication with the pixel? | Open | AEM team, WS1 |
| Where is consent enforced? | Open. Apply in the tag manager before the SDK fires and downstream | Privacy, WS1 |
| Can product exclusions be applied? Must run before the SDK sends | Open | Privacy, Paid Social |
| Does it carry identified users (Coles ID)? | Open | WS1 |
| Do events also reach EDP and Braze? | Open, route from Amperity needed if the CX Spine requires it | WS5, CX Spine owner |
| Does adding the tag to Launch affect Analytics and Target? | Open. Test in a non-production property | Adobe Launch owner |
| Does it cover the apps? | **No.** Plan C applies to apps | App teams |
| Write key security | **Confirmed risk.** Agree key rotation, event type filtering and volume monitoring | Security, WS1 |
| Event size | Low risk. Check the largest baskets | AEM team |

**Costs of invoking Plan D**
* Departs from Kafka-first. New tech debt alongside TD-01. Needs Event Collection lead, Integrations and Architecture sign-off
* A second collection path must be retired or reconciled when the tool arrives, so web events aren't duplicated
* Events aren't validated against the canonical schema unless mapped to it. Plan the mapping so a later switch needs no downstream change
* Apps stay on the Adobe Mobile SDK until their later release, which must land before Mar 17
* Liquorland is out of Phase 1, so it isn't affected

**Assessment:** a plausible web fallback, but a **candidate, not a proven one**. The documentation doesn't show how events get from an Amperity event stream to Meta CAPI with matching data, and the missing client IP is the main risk to Meta match quality. It is stronger as a way to keep web events flowing into Amperity than as a proven Meta feed replacement.

**Actions first (early Dec 2026):**
1. Ask the Amperity representative to enable real-time product features, and confirm licence, cost and lead time
2. Ask how an event stream feeds Meta CAPI (and EDP), with latency and supported matching fields
3. Add the remaining Amperity documentation pages to the Brain
4. Ask the Adobe Launch owner to confirm the SDK loads through Launch and test it in a non-production property
5. Agree write key handling with Security

## 5. Plan E Detail: Use Existing Snowflake Data (24-hour batch)

**Idea:** purchase and identity data already exists in Snowflake. Use it for the CX Spine and for use cases until the event collection platform is implemented. It removes the tool, APIM, Kafka and app releases from the critical path for that data.

**The catch:** Snowflake is batch updated every 24 hours, so use cases can't run in real time until the platform is live. Anything needing real time (for example abandoned cart or browse journeys and real-time audiences) waits.

* **Meta CAPI:** a 24-hour batch has the same limits as the last resort (no fbp/fbc, delayed events), so it doesn't replace the Meta feed on its own. The parallel run still needs a route before Mar 17
* **To confirm (TBC):**
  * How Snowflake data reaches the CX Spine and Amperity (the existing EDP and Amperity bridge is a likely route)
  * Whether it covers everything CX Spine E2E needs, including online and app purchases and identity coverage
  * Which use cases accept a 24-hour delay and which don't
  * The daily refresh time, to plan test windows
* **Exit:** when the platform is live, switch use cases to the real-time feed and retire the interim route, so purchases aren't counted twice

## 6. MVP Scope (assumed)

MVP is taken to be **Phase 1**. Needs confirming.

| In the MVP | Not in the MVP |
|---|---|
| Tool selected, contracted, set up in dev, test, prod (Tasks 2, 6) | Phase 2 abandoned cart and browse, Liquorland (Tasks 5, 9, 21) |
| Schema framework and wrapper libraries (Tasks 3, 7) | Phase 3 loyalty events (Task 22) |
| Supermarket data layer audit and Phase 1 gaps, including order number (Task 4) | Kafka to Braze (Task 15) and Kafka to Snowflake (Task 14), unless the CX Spine needs them |
| Tool live on supermarket web, iOS, Android (Tasks 8, 10, 11) | Internal producers (Tasks 16 to 18), unless the CX Spine needs them |
| Meta CAPI feed via Kafka (Tasks 12, 13) or native destination (Tasks 19, 20) | Adobe SDK removal (Task 23), after cutover and before Mar 17 |
| Adobe SDK inventory (Task 1) | |

**Key tension:** Phase 1 is a Meta CAPI replacement, but the MVP is also meant to unblock CX Spine testing. If the CX Spine needs events in EDP or Braze, Tasks 14, 15 and possibly the internal producers join the MVP.

## 7. Proposed Backward Plan

| By | Gate |
|---|---|
| End Nov 2026 | Confirm MVP scope, CX Spine needs, freeze dates, owners. Send APIM requirements to Integrations |
| Early Dec 2026 | Start Adobe SDK audit (Task 1) and data layer audit (Task 4). Capture the Meta baseline. Book app release slots. Name the exclusion list owner. Start Plan D actions |
| Mid Dec 2026 | **Tool decision made, contract in progress.** Schema framework (Task 3) agreed. Order number confirmed. Plan D viability known |
| Before the freeze | Tool dev and test environments live. First wrapper versions. Data layer Phase 1 gaps closed in test |
| Early Jan 2027 | **Task 19 go/no-go** (Plan A vs Plan B). Production tool setup |
| Mid Jan 2027 | Web and apps in release candidates. Sample order parity test on exclusions |
| Late Jan 2027 | Code complete. App store submissions. Security and privacy sign-offs |
| **Feb 10, 2027** | **MVP released** |
| Feb 10 to Mar 17 | CX Spine E2E. Meta parallel run against the baseline. Decommission checklist (Task 23) |
| Before Mar 17 | Cutover once parity is proven. Remove Adobe SDKs (Task 23) |

**Squeeze:** the parallel run and CX Spine E2E share the five weeks. The length of a valid parallel run is **TBC**. If it needs most of those weeks, the effective release date for Meta is earlier than Feb 10.

## 8. Escalation Triggers *(proposed)*

Escalate to the Event Collection lead and the programme if:
* No tool decision by mid Dec 2026
* No Integrations lead time for APIM by end of Dec 2026
* No app release slot booked before Feb 10 by mid Dec 2026
* Freeze dates cover most of January
* The Meta baseline can't be captured before release
* The sample order parity test fails on product exclusions
* Task 19 is no-go and native destination setup isn't started that week
* Amperity can't confirm a route from event stream to Meta CAPI by mid Dec 2026 (Plan D stops being viable)

## 9. Open Questions

| # | Question | Owner |
|---|---|---|
| 1 | What is the CX Spine, and what does its E2E testing need from event collection? ("CX Spine" is undefined in the notes. Treated here as the end-to-end customer experience flow the MVP feeds) | Programme |
| 2 | Is MVP exactly Phase 1? | Event Collection lead |
| 3 | What are the holiday code and release freeze dates? | TBC |
| 4 | Who decides the tool, and by when? | TBC |
| 5 | What is Integrations' lead time for the APIM endpoint and Kafka topics? | Integrations |
| 6 | What are the iOS and Android release schedules and store review times? | App teams |
| 7 | How long must the Meta parallel run be? | Paid Social, Data team |
| 8 | Who owns the product exclusion list? | Privacy, Merchandise or Paid Social |
| 9 | Can CX Spine E2E run on the native destination route, or does it need Kafka? (Decides if Plan B is acceptable) | Programme |
| 10 | Can Amperity's Event Streams SDK feed Meta CAPI with matching data, and what are the licence, cost and lead time? | WS1, Amperity |
| 11 | Task 19 decision date, and does the chosen tool's native Meta CAPI destination meet WS1 Task 8 requirements? | Event Collection lead |
| 12 | Which CX Spine E2E tests and use cases can run on the 24-hour Snowflake purchase and identity data, and which need real time? (Decides if Plan E can carry E2E testing if the platform slips) | Programme, WS5 |

## 10. Assumptions

* MVP is Phase 1 of the workstream (unvalidated)
* Moving from the native destination to the Kafka route needs no schema change (unvalidated)
* Plan labels A to H and all *(proposed)* dates and triggers are suggestions to agree with the Event Collection lead
