# Event Collection: MVP Release Mitigation Strategies

**Status:** Draft working note. Dates marked *(proposed)* are my suggestions, not agreed. Anything not in the source notes is marked **TBC**.

Related: [High Level Design](../High%20Level%20Design.md) | [High Level Design Notes](../High%20Level%20Design%20Notes.md) | [Event Collection HLD.drawio](../Event%20Collection%20HLD.drawio) | [WS3 Overview](../Workstream%20Overview.md)

## 1. The Constraint

| Date | Milestone | Source |
|---|---|---|
| **Feb 10, 2027** | Event Collection MVP released to production | Stated by you |
| Feb 10 to Mar 17, 2027 | End-to-end testing for the CX Spine, and the Meta CAPI parallel run | Stated by you for E2E. Parallel run is required by the Meta CAPI BRD |
| **Mar 17, 2027** | Adobe RT CDP licence ends. Web SDK, Mobile SDK and the Meta CAPI forwarding stop | Project Overview |

- From today (Nov 26, 2026) to Feb 10 is **76 days (about 11 weeks)**. From Feb 10 to Mar 17 is **35 days (5 weeks)**
- Holiday code and release freezes over Christmas are expected, dates **TBC**. That takes weeks out of the 11 available
- The tool decision (Snowplow vs Rudderstack) is still pending and gates tool setup, wrappers and all channel work
- "CX Spine" isn't defined anywhere in the notes. I've assumed it is the end-to-end customer experience flow that the event collection MVP feeds. **Please confirm what it covers and what it needs from event collection** (see section 7)

## 2. What "MVP" Means Here

I've taken MVP to be **Phase 1** in the workstream overview. Confirm this.

| In the MVP (assumed) | Not in the MVP (assumed) |
|---|---|
| Event collection tool selected, contracted, set up in dev, test and prod (Tasks 2, 6) | Phase 2 abandoned cart and browse, and Liquorland (Tasks 5, 9, 21) |
| Canonical schema framework and wrapper libraries (Tasks 3, 7) | Phase 3 loyalty journey events (Task 22) |
| Supermarket data layer audit with Phase 1 gaps closed, including order number on the confirmation page (Task 4) | Kafka to Braze (Task 15) unless CX Spine needs it |
| Tool live on supermarket website, iOS and Android (Tasks 8, 10, 11) | Kafka to Snowflake (Task 14) unless CX Spine needs it |
| Meta CAPI feed replacing the Web SDK forwarding, via Kafka (Tasks 12, 13) or the native destination if Task 19 says no-go (Tasks 19, 20) | Internal producers (Tasks 16 to 18) unless CX Spine needs them, or digital receipts is chosen for Meta purchase events |
| Adobe SDK inventory (Task 1), because every event must be replaced or retired | Adobe SDK removal (Task 23). Happens after cutover and before Mar 17 |

**Key tension:** Phase 1 is a Meta CAPI replacement, but you've said the MVP release unblocks CX Spine E2E testing. If CX Spine needs events reaching EDP or Braze, those integrations (Tasks 14, 15) and possibly the internal producers must join the MVP, which widens scope against the same date.

## 3. Mitigation Principles

1. **Protect the critical path, not the whole scope.** The critical path to Feb 10 is: tool decision, then tool setup, then wrappers, then supermarket web, iOS and Android, with the data layer and the route to Meta running alongside
2. **Decide early, with a default.** Every open decision gets an owner and a date, and a default that applies if nobody decides
3. **Take the lowest-risk route first.** Use the native destination interim route (Meta option 2) as the default for the MVP unless APIM and Kafka are proven ready, then move to the Kafka route later with no schema change
4. **Cut scope before moving the date.** Section 5 lists the levers in order
5. **Start the long-lead items now.** App releases, Integrations lead time, Privacy and Security reviews and Procurement all take calendar time that can't be compressed late
6. **Prove parity early.** Capture the Meta baseline and test with sample orders before the release, not after

## 4. Risk by Risk Mitigation

Owners are **TBC** throughout, because the notes name no individuals. The first column links to the risk in the [High Level Design](../High%20Level%20Design.md#51-risks).

| Risk | Early warning sign | Primary mitigation | Fallback if it still slips | Decide by (proposed) |
|---|---|---|---|---|
| **R-01 Tool decision late** | No named decision owner. Demos or PoC not scheduled by early December | Name a decision owner and date now. Use the Task 2 criteria and weight the ones that protect the date: Meta CAPI native destination, fbp/fbc passthrough, APIM delivery, time to implement. Run procurement, security and privacy reviews in parallel with the demos, not after | If the scores are close, pick on time to implement and the native Meta destination. Don't extend the PoC | Mid December 2026 |
| **R-02 APIM endpoint doesn't exist, Integrations lead time unknown** | No Integrations owner or lead time confirmed by end of November | Send requirements to Integrations this week: payload (canonical envelope), authentication, throughput, validation point. Ask for a firm lead time and a named owner. Check whether the chosen tool can write to Kafka directly | **Task 19 contingency:** use the tool's native Meta CAPI destination for the MVP and move to Kafka later. Make the go/no-go call early enough that native destination setup still fits | Task 19 decision date, early January 2027 |
| **R-03 App releases and customer adoption** | No app release slot before Feb 10. Release calendar unknown | Get the iOS and Android release schedules now and book a slot that lands the SDK well before Feb 10 (store review time **TBC**). Ship the SDK in the earliest release possible, even if only with the Phase 1 events. Track adoption from day one | If the apps miss the window, ship web first, run the parallel run on web, and keep the Adobe Mobile SDK feed for the apps until the app release lands. Note this risks app Meta events after Mar 17 | Release slot booked by mid December 2026 |
| **R-08 Holiday freeze** | Freeze dates unconfirmed | Confirm dates this week. Plan all code merges and releases that need production change around them. Front-load build before the freeze and keep the freeze for testing and approvals | Reduce the number of production changes needed in January | Dates confirmed by early December 2026 |
| **R-13 Meta baseline not captured** | Events Manager and Ads Manager access not arranged | Ask Paid Social and the Data team to capture the baseline now, so it predates the parallel run. All BRD baseline values are "?" today | Capture a shorter baseline window and agree it with Paid Social, accepting lower confidence in the parity call | Captured before parallel run starts |
| **R-14, R-15 Product exclusions** | No named owner for the exclusion list | Name an owner (Privacy, Merchandise or Paid Social) now. Reproduce the current logic exactly in the new route for the MVP. Defer fail-closed matching and list consolidation to after cutover unless Privacy insists | If exactness can't be proven, restrict the MVP to events without product data until it can | Owner named by early December 2026 |
| **R-16 Pixel may send unfiltered product data** | Not yet checked | Check this week whether the pixel path is filtered today. If not, record it as an existing issue, not an MVP blocker | Raise it with Privacy as a separate item | Mid December 2026 |
| **R-17 Order number not available or inconsistent** | Not yet checked on the confirmation page | Confirm in the Task 4 audit that the order number is available client-side in the same format the pixel uses | If not available client-side, add it to the confirmation page as a Phase 1 data layer fix. If still blocked, use digital receipts (option 4) as a supplementary backstop | Task 4 audit complete, mid December 2026 |
| **R-18 Tool can't pass fbp/fbc, IP and user agent** | Vendor can't demonstrate it in the demo | Make it a pass/fail criterion in Task 2. Test it in the PoC | Eliminate the tool, or add a server-side proxy step if the tool lacks it | During tool selection |
| **R-07 Internal owners' roadmaps** | Owners not engaged | Only relevant if CX Spine needs Coles ID or receipts events. If it does, get owner commitment on timeline and SLA in December | Defer the producers. Use client-side events for the MVP | Early December 2026 |
| **R-11 Braze go-live date** | WS2 date unknown | Only relevant if CX Spine needs Braze. Confirm the WS2 date and external_id decision | Defer Kafka to Braze out of the MVP | Early December 2026 |
| **R-05 Phase 2 after Mar 17** | Phase 2 plan not dated | Not an MVP risk, but the MVP date drives it. Decide now whether to bring supermarket and app Phase 2 forward or agree a pause with the business | Agree a pause with the business, or find an interim for abandoned cart and browse | January 2027 |
| **R-10 Analytics or Target removed by mistake** | n/a until Task 23 | Don't touch Launch rules for Analytics and Target in the MVP. Test they are unaffected in the supermarket web release | Roll back the Launch change | Before release |
| **Parallel running page performance** | Page performance test not set | Agree the performance limit up front. Load both SDKs in test and measure | Load the new tool asynchronously or reduce events | Before release |

## 5. Scope Levers (in order of preference)

If the date is at risk, pull these in order. Each needs sign-off from the Event Collection lead.

| Order | Lever | Effect | Cost or risk |
|---|---|---|---|
| 1 | Use the native destination route (Meta option 2) for the MVP and defer APIM and Kafka to after release | Removes APIM, Kafka and Integrations from the critical path. Same events and schema, so moving to Kafka later needs no schema change | Two routes to maintain for a while (tech debt TD-01). Needs Event Collection lead, Integrations and Architecture sign-off |
| 2 | Release web first, apps in a later release | Web is not tied to store releases | App Meta events stay on the Adobe Mobile SDK until the app release. Must land before Mar 17 |
| 3 | **Release web first via Tag Manager, apps in a later release.** If the Event Collection tool can't be implemented in time, use **Amperity's Event Streams SDK** to send web events from the existing tag manager (Adobe Launch on the supermarket website) | Removes the dependency on the tool decision, tool setup, wrappers and APIM and Kafka for web. Needs only a tag manager change on the existing site, with no AEM code release and no app store release. Apps follow in a later release | See the lever 3 detail below. Events land in Amperity, not Kafka or EDP, so it departs from Kafka-first. Several capabilities are unconfirmed (**TBC**) |
| 4 | Limit MVP events to the minimum for Meta (view content, add to cart, initiate checkout, purchase) and the CX Spine need | Less data layer and wrapper work | Anything not covered must be retired or moved later (nothing may be left unmapped on Mar 17) |
| 5 | Defer product exclusion improvements (fail-closed, list consolidation) and reproduce today's logic only | Keeps the MVP to parity | Inherited weaknesses stay (TD-04) |
| 6 | Defer wrapper generation from the schema. Hand-write for the MVP events | Faster first release | Platform drift risk. Plan the generated version after release |
| 7 | Use the Amperity batch backstop (Meta option 7) for purchases only | No new dependency. Lowest deadline risk | Daily batch, no fbp/fbc, hard to show non-degradation alone |

### Lever 3 detail: Release web first via Tag Manager (Amperity Event Streams SDK)

**Idea:** A fallback for the web channel if the Event Collection tool isn't implemented in time. Instead of the tool, the existing tag manager loads Amperity's Event Streams SDK and sends web events to Amperity. Apps follow in a later release, once the tool (or another route) is ready.

**Sources (Amperity documentation, saved copies):**
* [Amperity Event Streams SDK, overview](../../../Attachments/Amperity%20Event%20Streams%20SDK%20-%20Reference.pdf) ([live page](https://docs.amperity.com/reference/event_streams_sdk.html))
* [How the SDK works](../../../Attachments/How%20the%20SDK%20works%20-%20Reference.pdf)
* [Collector endpoint](../../../Attachments/Collector%20endpoint%20-%20Reference.pdf)

Only these three pages were provided. The pages "Set up an event stream", "Install and configure the SDK", "Manage write keys", "Troubleshoot the SDK", "Event streams and event types" and the Real-time API aren't in the Brain yet, so anything they would answer stays open below.

**What the documentation confirms**

| Topic | What the documentation says |
|---|---|
| What it is | A JavaScript library installed on a website to collect browser events, such as page views, product views and purchases |
| Flow | Website SDK sends each event to an Amperity **collector** using a **write key**. The collector sends it to the **Real-time API**, which delivers it to a **real-time event stream** in Amperity |
| Enablement | Before creating an event stream you must **contact your Amperity representative to enable real-time product features** |
| Browser only | Use the SDK for events from customers' browsers. Use the Real-time API for events from servers or another tool, such as another customer data platform. So **it does not cover the iOS and Android apps** |
| What the SDK builds | Event name, the properties you provide, an anonymous visitor ID, a unique event ID, and context about the page and browser |
| Delivery | One request per event, sent as it happens, with no batching. The collector forwards immediately and doesn't queue, change, enrich or batch events |
| Retries | The SDK resends events the collector can't accept (dropped connection, Amperity busy) with growing waits, and saves unsent events for the next page. It doesn't resend on client errors such as an unknown write key |
| Per-event results | The collector returns accepted, retry or rejected for each event. A downstream timeout is 5 seconds. Stream modes: Drop (accepted then discarded) and Reject |
| Deduplication | Resending an accepted event doesn't apply it twice **when its event type uses the event ID to deduplicate** |
| Limits | Request body up to 1 MiB. Each event up to 64 KiB |
| Authentication | The write key in the request path is the only credential. No API key or token. **Write keys aren't restricted to website origins, so anyone holding a write key can send events to its stream** |
| Request format | `POST {collector-url}/api/collect/v1/{write-key}/events`. JSON body with an `events` array. The SDK sends `text/plain` so browsers skip a preflight request |

**Trigger to invoke it** *(proposed)*: the tool decision, contract or setup misses its gate (mid December for the decision, before the freeze for dev and test environments), or the supermarket web implementation (Task 8) isn't on track for code complete by late January.

**Why it helps**
* Uses the tag manager that already exists on the supermarket website (Adobe Launch), so there is no new site code release and no dependency on wrapper libraries
* Amperity is already in place as the system of action and stitches Coles ID and Flybuys ID
* Keeps web moving while the tool decision, APIM and app releases are resolved

**What must be proven first**

"Documentation" shows what the three pages above say. "Status" is my reading of them.

| Question | What the documentation says | Status | Owner |
|---|---|---|---|
| Is the SDK available to Coles? | Needs your Amperity representative to enable real-time product features. Licence and cost aren't covered | **Open.** Raise with the Amperity representative now. Enablement lead time is unknown | WS1, Amperity |
| Can it run from the existing tag manager (Adobe Launch)? | It's a JavaScript library "installed on your website". Launch isn't mentioned. The install page isn't in the Brain | **Open.** Likely possible, but unconfirmed. Get the "Install and configure the SDK" page | Adobe Launch owner, WS1 |
| Can it send online purchase and funnel events to Meta CAPI? | The SDK delivers events to an Amperity event stream. Sending from the stream to Meta isn't covered. Amperity's existing Meta CAPI feed today is the in-store daily batch | **Open, and the key risk.** The route from event stream to Meta CAPI must be confirmed, with latency | WS1, Paid Social |
| Does it carry Meta matching data (fbp/fbc, client IP, user agent, hashed email and phone)? | The SDK adds only event name, your properties, an anonymous ID, an event ID and page and browser context. The collector **doesn't add fields**, so it won't add client IP | **Open, at risk.** fbp/fbc and hashed identifiers would have to be passed as properties from the tag manager. Whether browser context includes user agent isn't stated | WS1, Paid Social, AEM team |
| What latency does it give? | Sent immediately per event, no batching or queueing. No latency figures. Downstream timeout is 5 seconds | **Open.** Probably near real time. Measure P50 and P95 against the Meta baseline | WS1, Amperity |
| Can it share the event ID with the pixel (order number for purchases)? | The SDK builds a unique event ID. Whether you can set it yourself isn't stated. Deduplication on resend depends on the event type using the event ID | **Open.** Must be settable to the order number so Meta deduplicates the pixel and server events | AEM team, WS1 |
| Where is consent enforced? | Not mentioned | **Open.** Apply consent in the tag manager before the SDK fires, and in the downstream route (the `Opted_In_HEMs_for_Digital_ads` gating is a candidate) | Privacy, WS1 |
| Can the product exclusions be applied? | The collector doesn't change events, so exclusions must happen **before** the SDK sends | **Open.** The filter would have to run in the tag manager or data layer, as it does today in Launch custom code | Privacy, Paid Social |
| Does it carry identified users (Coles ID)? | Only an anonymous visitor ID is mentioned. Identity handling isn't covered | **Open.** Confirm whether Coles ID or hashed email can be attached and stitched in Amperity | WS1 |
| Do events also reach EDP and Braze? | Events go to an Amperity event stream. Other destinations aren't covered | **Open.** Under this lever events land in Amperity, not Kafka. If the CX Spine needs EDP or Braze, a route from Amperity is required | You, WS5 |
| Does adding the SDK tag to the Launch property affect Analytics and Target? | Not covered | **Open.** Test in a non-production Launch property first | Adobe Launch owner |
| Does it cover the apps? | No. It is browser-only. Servers and other tools use the Real-time API | **Confirmed: no.** Apps need a separate route in a later release. Lever 2 applies | App teams |
| Is the write key a security risk? | The write key in the URL is the only credential, not tied to an origin, and visible in the browser | **Confirmed risk.** Anyone with a write key can send events, so fake events could pollute the stream. Agree controls with Security (key rotation, filtering by event type, monitoring for unexpected volume) | Security, WS1 |
| Is the event size a problem? | 64 KiB per event, 1 MiB per request | **Low risk.** Purchase events with many products should still fit. Check the largest baskets | AEM team |

**Costs and risks**
* **Departs from Kafka-first.** Events go to Amperity, not through APIM and Kafka, so EDP and Braze don't get them by default. This is new tech debt alongside TD-01 and needs Event Collection lead, Integrations and Architecture sign-off
* **A second collection path** has to be retired or reconciled when the tool arrives, with a plan so web events aren't duplicated
* **Schema:** events won't be validated against the canonical schema unless they are mapped to it. Plan the mapping so switching to the tool needs no downstream change
* **Liquorland** is still excluded from Phase 1, so this lever doesn't affect it
* **Apps stay exposed:** they keep the Adobe Mobile SDK feed until their later release, which must land before Mar 17
* **Overlap with lever 2:** lever 2 releases web first (with the tool), lever 3 does the same using Amperity's SDK if the tool isn't ready. If lever 3 is used, lever 2 is implied for the apps

**Assessment so far:** the documentation shows the SDK is a simple, immediate, browser-side path with built-in retries and resend-safe delivery. That makes it a plausible web fallback. It does **not** show that events can get from Amperity's event stream to Meta CAPI with matching data, and the collector doesn't add client IP, so Meta match quality is the main risk to non-degradation. Until that route is confirmed, treat lever 3 as a candidate, not a proven fallback. It is stronger as a way to keep **web events flowing into Amperity** than as a proven replacement for the Meta feed.

**Decisions and actions needed first (early December)**
1. Ask the Amperity representative to enable real-time product features, and confirm licence, cost and lead time
2. Ask Amperity how an event stream feeds Meta CAPI (and EDP), with latency and which matching fields it supports
3. Get the "Install and configure the SDK", "Set up an event stream", "Event streams and event types" and "Manage write keys" pages into the Brain, and update the table above
4. Ask the Adobe Launch owner to confirm the SDK can load through Launch, and to test it in a non-production property
5. Agree write key handling with Security

**Don't cut:** schema validation, consent checks, the shared event_id for deduplication, the Meta baseline, and the parity test. These protect non-degradation.

## 6. Proposed Backward Plan

All dates are *(proposed)*, to be agreed with the Event Collection lead. Durations beyond the stated dates are **TBC**.

| By | Gate | Needs |
|---|---|---|
| End Nov 2026 | Confirm MVP scope, CX Spine needs, freeze dates, owners. Send APIM requirements to Integrations | Event Collection lead |
| Early Dec 2026 | Start the Adobe SDK audit (Task 1) and the supermarket data layer audit (Task 4). Capture the Meta baseline. Book app release slots. Name the exclusion list owner | AEM team, Paid Social, app teams |
| Mid Dec 2026 | **Tool decision made and contract in progress.** Schema framework (Task 3) agreed. Order number confirmed | Architecture, Integrations, Procurement |
| Before the freeze | Dev and test environments of the tool live. Wrapper libraries first versions. Data layer Phase 1 gaps closed in test | Dev teams |
| Early Jan 2027 | **Task 19 go/no-go** on Kafka-first vs native destination. Production tool setup and credentials | Event Collection lead, Integrations, Architecture |
| Mid Jan 2027 | Supermarket web implementation and apps in release candidates. Sample order parity test on exclusions | Dev teams, Privacy |
| Late Jan 2027 | Code complete. App store submissions (store review time TBC). Security and privacy sign-offs | App teams, Security, Privacy |
| **Feb 10, 2027** | **MVP released** | All |
| Feb 10 to Mar 17 | CX Spine E2E testing. Meta parallel run against baseline. Decommission checklist for Task 23 | Test team, Paid Social |
| Before Mar 17 | Cutover once parity is proven. Remove Adobe SDKs (Task 23) | Event Collection lead |

**Squeeze:** the Meta parallel run and CX Spine E2E share the 5 weeks after the release. The length of a valid parallel run is **TBC**. If it needs most of the 5 weeks, the release date is effectively earlier than Feb 10 for Meta purposes.

## 7. Decisions and Information Needed

| # | Question | Why it matters | Owner |
|---|---|---|---|
| 1 | What is the CX Spine, and what does its E2E testing need from event collection (events, destinations, channels)? | Decides whether Tasks 14, 15 and the internal producers join the MVP | You |
| 2 | Is MVP exactly Phase 1 (Meta CAPI on supermarket, iOS, Android)? | Defines scope against the date | Event Collection lead |
| 3 | What are the holiday code and release freeze dates? | Cuts weeks from the plan | TBC |
| 4 | Who decides the tool, and by what date? | Critical path | TBC |
| 5 | What is Integrations' lead time for the APIM endpoint and Kafka topics? | Decides default route for the MVP | Integrations |
| 6 | What are the iOS and Android release schedules and store review times? | Decides whether apps can make Feb 10 | App teams |
| 7 | How long must the Meta parallel run be? | Decides how much of the 5 weeks it consumes | Paid Social, Data team |
| 8 | Who owns the product exclusion list? | Parity requirement | Privacy, Merchandise or Paid Social |
| 9 | Can the CX Spine E2E run on the native destination route, or does it need Kafka? | Decides if the lever 1 default is acceptable | You |

## 8. Triggers to Escalate

Escalate to the Event Collection lead and programme if any of these happen *(proposed)*:

* No tool decision by mid December 2026
* No Integrations lead time for APIM by end of December 2026
* No app release slot booked before Feb 10 by mid December 2026
* Freeze dates cover most of January
* The Meta baseline can't be captured before the release
* The sample order parity test fails on product exclusions
* Task 19 is no-go and native destination setup isn't started the same week
