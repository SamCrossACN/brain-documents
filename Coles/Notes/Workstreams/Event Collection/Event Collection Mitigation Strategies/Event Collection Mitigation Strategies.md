# Event Collection Mitigation Strategies

| | |
|---|---|
| **Version** | 0.1 |
| **Status** | Draft |
| **Author** | TBC |
| **Last updated** | 2026-11-26 |
| **Workstream** | WS3 Event Collection |
| **Key reference** | [Event Collection: MVP Release Mitigation Strategies](../MVP%20Release%20Mitigation%20Strategies/MVP%20Release%20Mitigation%20Strategies.md) |

Dates marked *(proposed)* are suggestions and haven't been agreed. Statements the source notes don't support are marked **TBC** or **assumed**. Owners are **TBC** because the source notes name no individuals.

## 1. Summary

The Event Collection MVP has to be released to production by **February 10, 2027**. That leaves five weeks (35 days) for end-to-end testing of the CX Spine and the Meta CAPI parallel run before the Adobe RT CDP licence ends on **March 17, 2027**, when the Adobe Web SDK, Adobe Mobile SDK and the Meta CAPI forwarding stop.

From today to the release date there are 76 days (about 11 weeks), and the Christmas code and release freezes (dates **TBC**) will take part of that. The Snowplow vs Rudderstack decision is still open, the APIM endpoint doesn't exist, and the app releases depend on store release cycles. The date is achievable only if the long-lead items start now and scope is cut in a controlled order if they slip.

**The strategy in brief**
1. **Protect the critical path, not the whole scope.** Tool decision, then tool setup, wrappers and the supermarket web, iOS and Android implementations, with the data layer and the route to Meta running alongside
2. **Default to the lowest-risk route.** Use the tool's native Meta CAPI destination for the MVP and move to the Kafka route later. This takes APIM, Kafka and the Integrations team off the critical path with no schema change
3. **Decide early, with a default.** Each open decision gets an owner, a date and a default that applies if no one decides
4. **Cut scope before moving the date,** using the eight levers in section 6, in order
5. **Never cut the safeguards** that protect Meta ad performance: schema validation, consent checks, the shared event_id, the Meta baseline and the parity test

**Decisions needed this week:** confirm what the CX Spine needs from event collection, confirm the freeze dates, name the tool decision owner, and ask Integrations for an APIM lead time.

## 2. Context and Constraints

| Date | Milestone | Source |
|---|---|---|
| **Feb 10, 2027** | Event Collection MVP released to production | Programme target |
| Feb 10 to Mar 17, 2027 | End-to-end testing for the CX Spine, and the Meta CAPI parallel run | E2E from the programme target. Parallel run required by the Meta CAPI BRD |
| **Mar 17, 2027** | Adobe RT CDP licence ends. Web SDK, Mobile SDK and Meta CAPI forwarding stop | Project Overview |

Constraints that shape the mitigations:
* **The Meta CAPI feed must be replaced, deduplicated against the pixel and validated in a parallel run before March 17.** Meta ad performance must not degrade (Meta CAPI BRD)
* **The tool decision gates** tool setup, wrapper libraries and all channel implementation (Task 2)
* **The APIM event endpoint doesn't exist.** Integrations designs, builds and runs it, and their lead time is unknown (Task 12)
* **The data layer must be built before SDK implementation,** not in parallel (WS3 overview)
* **Mobile SDK changes only reach customers through app releases and updates** (Tasks 10, 11)
* **Holiday freezes** are expected, dates **TBC**
* **"CX Spine"** isn't defined in the Brain. This document treats it as the end-to-end customer experience flow that the event collection MVP feeds. Its needs from event collection are an open question (section 9)

## 3. MVP Scope

MVP is taken to be **Phase 1** of the workstream. This is **assumed** and needs confirming.

| In the MVP (assumed) | Not in the MVP (assumed) |
|---|---|
| Event collection tool selected, contracted, set up in dev, test and prod (Tasks 2, 6) | Phase 2 abandoned cart and browse, and Liquorland (Tasks 5, 9, 21) |
| Canonical schema framework and wrapper libraries (Tasks 3, 7) | Phase 3 loyalty journey events (Task 22) |
| Supermarket data layer audit with Phase 1 gaps closed, including order number on the confirmation page (Task 4) | Kafka to Braze (Task 15), unless the CX Spine needs it |
| Tool live on supermarket website, iOS and Android (Tasks 8, 10, 11) | Kafka to Snowflake (Task 14), unless the CX Spine needs it |
| Meta CAPI feed replacing the Web SDK forwarding, via Kafka (Tasks 12, 13) or the native destination if Task 19 says no-go (Tasks 19, 20) | Internal producers (Tasks 16 to 18), unless the CX Spine needs them or digital receipts is chosen for Meta purchase events |
| Adobe SDK inventory (Task 1), because every event must be replaced or retired | Adobe SDK removal (Task 23). Happens after cutover and before March 17 |

**Key tension:** Phase 1 is a Meta CAPI replacement, but the MVP release is also meant to unblock CX Spine testing. If the CX Spine needs events to reach EDP or Braze, Tasks 14 and 15 and possibly the internal producers must join the MVP. That widens scope against the same date.

## 4. Mitigation Principles

1. **Protect the critical path, not the whole scope**
2. **Decide early, with a default** that applies if nobody decides
3. **Take the lowest-risk route first.** Native destination for the MVP, Kafka route later (Meta option 2, then option 1)
4. **Cut scope before moving the date,** in the order in section 6
5. **Start the long-lead items now:** app releases, Integrations lead time, Privacy and Security reviews, Procurement
6. **Prove parity early.** Capture the Meta baseline and test with sample orders before the release, not after

## 5. Risk Mitigation Register

Risk IDs match the risk log in the HLD notes ([24 High Level Design Notes](../High%20Level%20Design/High%20Level%20Design%20Notes.md)).

| Risk | Early warning sign | Primary mitigation | Fallback if it still slips | Decide by (proposed) |
|---|---|---|---|---|
| **R-01 Tool decision late** | No named decision owner. Demos or PoC not scheduled by early December | Name a decision owner and date now. Use the Task 2 criteria and weight the ones that protect the date: native Meta CAPI destination, fbp/fbc passthrough, APIM delivery, time to implement. Run procurement, security and privacy reviews in parallel with the demos | If scores are close, pick on time to implement and the native Meta destination. Don't extend the PoC | Mid December 2026 |
| **R-02 APIM endpoint doesn't exist, Integrations lead time unknown** | No Integrations owner or lead time by end of November | Send requirements to Integrations this week: payload (canonical envelope), authentication, throughput, validation point. Ask for a firm lead time and a named owner. Check whether the chosen tool can write to Kafka directly | **Task 19 contingency:** use the tool's native Meta CAPI destination for the MVP and move to Kafka later. Make the go/no-go call early enough that native destination setup still fits | Task 19 decision, early January 2027 |
| **R-03 App releases and customer adoption** | No app release slot before Feb 10. Release calendar unknown | Get the iOS and Android release schedules now and book a slot that lands the SDK well before Feb 10 (store review time **TBC**). Ship the SDK in the earliest release possible, even with only the Phase 1 events. Track adoption from day one | Ship web first and run the parallel run on web. Keep the Adobe Mobile SDK feed for the apps until their release lands (risks app Meta events after March 17) | Release slot booked by mid December 2026 |
| **R-08 Holiday freeze** | Freeze dates unconfirmed | Confirm dates this week. Plan all merges and releases that need production change around them. Front-load build before the freeze and keep the freeze for testing and approvals | Reduce the number of production changes needed in January | Dates confirmed by early December 2026 |
| **R-13 Meta baseline not captured** | Events Manager and Ads Manager access not arranged | Ask Paid Social and the Data team to capture the baseline now, so it predates the parallel run. All BRD baseline values are "?" today | Capture a shorter baseline window and agree it with Paid Social, accepting lower confidence in the parity call | Before the parallel run starts |
| **R-14, R-15 Product exclusions** | No named owner for the exclusion list | Name an owner (Privacy, Merchandise or Paid Social). Reproduce the current logic exactly in the new route for the MVP. Defer fail-closed matching and list consolidation unless Privacy insists | If exactness can't be proven, restrict the MVP to events without product data until it can | Owner named by early December 2026 |
| **R-16 Pixel may send unfiltered product data** | Not yet checked | Check this week whether the pixel path is filtered today. If not, record it as an existing issue, not an MVP blocker | Raise it with Privacy as a separate item | Mid December 2026 |
| **R-17 Order number not available or inconsistent** | Not yet checked on the confirmation page | Confirm in the Task 4 audit that the order number is available client-side in the format the pixel uses | If not available client-side, add it to the confirmation page as a Phase 1 data layer fix. If still blocked, use digital receipts (option 4) as a backstop | Task 4 audit complete, mid December 2026 |
| **R-18 Tool can't pass fbp/fbc, IP and user agent** | Vendor can't demonstrate it | Make it a pass/fail criterion in Task 2. Test it in the PoC | Eliminate the tool, or add a server-side proxy step if the tool lacks it | During tool selection |
| **R-07 Internal owners' roadmaps** | Owners not engaged | Only relevant if the CX Spine needs Coles ID or receipts events. If it does, get owner commitment on timeline and SLA in December | Defer the producers and use client-side events for the MVP | Early December 2026 |
| **R-11 Braze go-live date** | WS2 date unknown | Only relevant if the CX Spine needs Braze. Confirm the WS2 date and external_id decision | Defer Kafka to Braze out of the MVP | Early December 2026 |
| **R-05 Phase 2 after March 17** | Phase 2 plan not dated | Not an MVP risk, but the MVP date drives it. Decide whether to bring supermarket and app Phase 2 forward or agree a pause with the business | Agree a pause with the business, or find an interim for abandoned cart and browse | January 2027 |
| **R-10 Analytics or Target removed by mistake** | n/a until Task 23 | Don't touch Launch rules for Analytics and Target in the MVP. Test they are unaffected in the supermarket web release | Roll back the Launch change | Before release |
| **Parallel running page performance** | Page performance test not set | Agree the performance limit up front. Load both SDKs in test and measure | Load the new tool asynchronously or reduce events | Before release |

## 6. Scope Levers

If the date is at risk, pull these levers in order. Each needs sign-off from the Event Collection lead.

<table>
<colgroup><col style="width:70px"><col><col><col></colgroup>
<thead>
<tr><th data-colwidth="70">Order</th><th>Lever</th><th>Effect</th><th>Cost or risk</th></tr>
</thead>
<tbody>
<tr><td data-colwidth="70">1</td><td>Use the native destination route (Meta option 2) for the MVP and defer APIM and Kafka to after release</td><td>Removes APIM, Kafka and Integrations from the critical path. Same events and schema, so moving to Kafka later needs no schema change</td><td>Two routes to maintain for a while (tech debt TD-01). Needs Event Collection lead, Integrations and Architecture sign-off</td></tr>
<tr><td data-colwidth="70">2</td><td>Release web first, apps in a later release</td><td>Web isn't tied to store releases</td><td>App Meta events stay on the Adobe Mobile SDK until the app release, which must land before March 17</td></tr>
<tr><td data-colwidth="70">3</td><td><strong>Release web first via Tag Manager, apps in a later release.</strong> If the Event Collection tool can't be implemented in time, use Amperity's Event Streams SDK to send web events from the existing tag manager (Adobe Launch on the supermarket website)</td><td>Removes the dependency on the tool decision, tool setup, wrappers and APIM and Kafka for web. Needs only a tag manager change, with no AEM code release and no app store release</td><td>See section 7. Events land in Amperity, not Kafka or EDP, so it departs from Kafka-first. Several capabilities are unconfirmed</td></tr>
<tr><td data-colwidth="70">4</td><td><strong>Use the purchase and identity data already in Snowflake.</strong> Feed the CX Spine and use cases from the existing Snowflake data until the event collection platform is live</td><td>Removes the tool, APIM, Kafka and app releases from the critical path for purchase and identity data. The data already exists, so CX Spine E2E testing can start on batch data</td><td>The data is batch updated every 24 hours, so use cases can't run in real time until the platform is implemented. See the notes below</td></tr>
<tr><td data-colwidth="70">5</td><td>Limit MVP events to the minimum for Meta (view content, add to cart, initiate checkout, purchase) and the CX Spine need</td><td>Less data layer and wrapper work</td><td>Anything not covered must be retired or moved later. Nothing may be left unmapped on March 17</td></tr>
<tr><td data-colwidth="70">6</td><td>Defer product exclusion improvements (fail-closed, list consolidation) and reproduce today's logic only</td><td>Keeps the MVP to parity</td><td>Inherited weaknesses stay (TD-04)</td></tr>
<tr><td data-colwidth="70">7</td><td>Defer wrapper generation from the schema. Hand-write for the MVP events</td><td>Faster first release</td><td>Platform drift risk. Plan the generated version after release</td></tr>
<tr><td data-colwidth="70">8</td><td>Use the Amperity batch backstop (Meta option 7) for purchases only</td><td>No new dependency. Lowest deadline risk</td><td>Daily batch, no fbp/fbc, hard to show non-degradation alone</td></tr>
</tbody>
</table>

**Don't cut:** schema validation, consent checks, the shared event_id for deduplication, the Meta baseline and the parity test.

**Notes on lever 4 (Snowflake batch data)**
* **What it gives:** purchase and identity data that already exists in Snowflake, with no new collection build. Batch use cases and CX Spine E2E testing can proceed on it
* **What it doesn't give:** real-time. Data refreshes every 24 hours, so any use case that needs real-time (for example abandoned cart or browse journeys, and real-time audiences) waits for the platform
* **Meta CAPI:** a 24-hour batch has the same limits as lever 8 (no fbp/fbc, delayed events), so it doesn't replace the Meta feed on its own. The Meta parallel run still needs a route before March 17
* **To confirm (TBC):**
  * How Snowflake data reaches the CX Spine and Amperity (the existing EDP and Amperity bridge is a likely route)
  * Whether the Snowflake purchase and identity data covers everything the CX Spine E2E needs, including online and app purchases and identity coverage
  * Which use cases can accept a 24-hour delay and which can't
  * The exact refresh time each day, to plan test windows
* **Exit:** when the platform is live, switch the use cases from Snowflake batch to the real-time feed and retire the interim route, so purchases aren't counted twice

## 7. Lever 3: Release Web First via Tag Manager (Amperity Event Streams SDK)

### 7.1 Concept

A fallback for the web channel if the Event Collection tool isn't implemented in time. Instead of the tool, the existing tag manager loads Amperity's Event Streams SDK and sends web events to Amperity. Apps follow in a later release.

**Trigger to invoke it** *(proposed)*: the tool decision, contract or setup misses its gate (mid December for the decision, before the freeze for dev and test environments), or the supermarket web implementation (Task 8) isn't on track for code complete by late January.

**Why it helps:** it uses the tag manager that already exists, so there is no new site code release and no dependency on wrapper libraries. Amperity is already in place and stitches Coles ID and Flybuys ID. It keeps web moving while the tool decision, APIM and app releases are resolved.

### 7.2 What Amperity's documentation confirms

Source documents (saved in the Brain):
* [Amperity Event Streams SDK](../../../Attachments/Amperity%20Event%20Streams%20SDK%20-%20Reference.pdf)
* [How the SDK works](../../../Attachments/How%20the%20SDK%20works%20-%20Reference.pdf)
* [Collector endpoint](../../../Attachments/Collector%20endpoint%20-%20Reference.pdf)

| Topic | What the documentation says |
|---|---|
| What it is | A JavaScript library installed on a website to collect browser events, such as page views, product views and purchases |
| Flow | The SDK sends each event to an Amperity collector using a write key. The collector forwards it to the Real-time API, which delivers it to a real-time event stream |
| Enablement | Amperity must enable real-time product features before an event stream can be created. Contact your Amperity representative |
| Browser only | Use the SDK for browser events. Servers and other tools use the Real-time API. **The SDK doesn't cover the iOS and Android apps** |
| What the SDK builds | Event name, your properties, an anonymous visitor ID, a unique event ID, and context about the page and browser |
| Delivery | One request per event, sent as it happens, with no batching. The collector forwards immediately and doesn't queue, change, enrich or batch events |
| Retries | The SDK resends events the collector can't accept, with growing waits, and saves unsent events for the next page. It doesn't resend on client errors such as an unknown write key |
| Deduplication | A resent, accepted event isn't applied twice when its event type uses the event ID to deduplicate |
| Limits | 1 MiB per request, 64 KiB per event. Downstream timeout is 5 seconds |
| Authentication | The write key in the request path is the only credential. It isn't restricted to website origins, so anyone holding it can send events to the stream |

Pages not yet in the Brain: Set up an event stream, Install and configure the SDK, Manage write keys, Troubleshoot the SDK, Event streams and event types, and the Real-time API.

### 7.3 What must be proven before relying on it

| Question | What the documentation says | Status | Owner |
|---|---|---|---|
| Is the SDK available to Coles? | Needs Amperity to enable real-time product features. Licence and cost aren't covered | **Open.** Raise with the Amperity representative now. Lead time unknown | WS1, Amperity |
| Can it run from Adobe Launch? | A JavaScript library installed on a website. Launch isn't mentioned | **Open.** Likely, but unconfirmed | Adobe Launch owner, WS1 |
| Can it send online purchase and funnel events to Meta CAPI? | Events go to an Amperity event stream. Onward delivery to Meta isn't covered. Amperity's current Meta CAPI feed is the in-store daily batch | **Open, and the key risk.** The route from event stream to Meta CAPI, with latency, must be confirmed | WS1, Paid Social |
| Does it carry Meta matching data (fbp/fbc, client IP, user agent, hashed email and phone)? | The collector doesn't add fields, so it won't add client IP. The SDK adds page and browser context | **Open, at risk.** fbp/fbc and hashed identifiers would have to be passed as properties from the tag manager | WS1, Paid Social, AEM team |
| What latency does it give? | Sent immediately per event. No latency figures | **Open.** Measure P50 and P95 against the Meta baseline | WS1, Amperity |
| Can the event ID be set to the order number? | The SDK builds a unique event ID. Whether you can set it isn't stated | **Open.** Needed for deduplication with the pixel | AEM team, WS1 |
| Where is consent enforced? | Not mentioned | **Open.** Apply consent in the tag manager before the SDK fires, and in the downstream route | Privacy, WS1 |
| Can the product exclusions be applied? | The collector doesn't change events | **Open.** The filter must run before the SDK sends, in the tag manager or data layer | Privacy, Paid Social |
| Does it carry identified users (Coles ID)? | Only an anonymous visitor ID is mentioned | **Open.** Confirm whether Coles ID or hashed email can be attached and stitched in Amperity | WS1 |
| Do events also reach EDP and Braze? | Events go to an Amperity event stream only | **Open.** If the CX Spine needs EDP or Braze, a route from Amperity is required | WS5, CX Spine owner |
| Does adding the SDK tag to Launch affect Analytics and Target? | Not covered | **Open.** Test in a non-production Launch property first | Adobe Launch owner |
| Does it cover the apps? | No. It is browser-only | **Confirmed: no.** Apps need a separate route. Lever 2 applies | App teams |
| Is the write key a security risk? | The write key is the only credential, isn't tied to an origin, and is visible in the browser | **Confirmed risk.** Fake events could pollute the stream. Agree controls with Security (key rotation, event type filtering, volume monitoring) | Security, WS1 |
| Is the event size a problem? | 64 KiB per event, 1 MiB per request | **Low risk.** Check the largest baskets | AEM team |

### 7.4 Costs and risks of invoking the lever

* **Departs from Kafka-first.** Events go to Amperity, not through APIM and Kafka, so EDP and Braze don't get them by default. This is new tech debt alongside TD-01 and needs Event Collection lead, Integrations and Architecture sign-off
* **A second collection path** has to be retired or reconciled when the tool arrives, so web events aren't duplicated
* **Schema:** events aren't validated against the canonical schema unless mapped to it. Plan the mapping so a later switch to the tool needs no downstream change
* **Apps stay exposed:** they keep the Adobe Mobile SDK feed until their later release, which must land before March 17
* **Liquorland** is excluded from Phase 1, so the lever doesn't affect it
* **Overlap with lever 2:** if lever 3 is used, lever 2 is implied for the apps

### 7.5 Assessment

The documentation shows the SDK is a simple, immediate, browser-side path with built-in retries and resend-safe delivery, which makes it a plausible web fallback. It does **not** show that events can get from an Amperity event stream to Meta CAPI with matching data, and the collector doesn't add client IP, so Meta match quality is the main risk to non-degradation. Until that route is confirmed, lever 3 is a **candidate fallback, not a proven one**. It is stronger as a way to keep web events flowing into Amperity than as a proven replacement for the Meta feed.

### 7.6 Actions needed first (early December 2026)

1. Ask the Amperity representative to enable real-time product features, and confirm licence, cost and lead time
2. Ask Amperity how an event stream feeds Meta CAPI (and EDP), with latency and the matching fields supported
3. Add the remaining Amperity documentation pages to the Brain and update the table in 7.3
4. Ask the Adobe Launch owner to confirm the SDK can load through Launch and to test it in a non-production property
5. Agree write key handling with Security

## 8. Proposed Backward Plan

All dates are *(proposed)*, to be agreed with the Event Collection lead. Durations beyond the stated dates are **TBC**.

| By | Gate | Needs |
|---|---|---|
| End Nov 2026 | Confirm MVP scope, CX Spine needs, freeze dates, owners. Send APIM requirements to Integrations | Event Collection lead |
| Early Dec 2026 | Start the Adobe SDK audit (Task 1) and the supermarket data layer audit (Task 4). Capture the Meta baseline. Book app release slots. Name the exclusion list owner. Start the lever 3 actions in 7.6 | AEM team, Paid Social, app teams, WS1 |
| Mid Dec 2026 | **Tool decision made and contract in progress.** Schema framework (Task 3) agreed. Order number confirmed. Lever 3 viability known | Architecture, Integrations, Procurement |
| Before the freeze | Dev and test environments of the tool live. Wrapper libraries first versions. Data layer Phase 1 gaps closed in test | Dev teams |
| Early Jan 2027 | **Task 19 go/no-go** on Kafka-first vs native destination. Production tool setup and credentials | Event Collection lead, Integrations, Architecture |
| Mid Jan 2027 | Supermarket web implementation and apps in release candidates. Sample order parity test on exclusions | Dev teams, Privacy |
| Late Jan 2027 | Code complete. App store submissions (store review time TBC). Security and privacy sign-offs | App teams, Security, Privacy |
| **Feb 10, 2027** | **MVP released** | All |
| Feb 10 to Mar 17 | CX Spine E2E testing. Meta parallel run against the baseline. Decommission checklist for Task 23 | Test team, Paid Social |
| Before Mar 17 | Cutover once parity is proven. Remove Adobe SDKs (Task 23) | Event Collection lead |

**Squeeze:** the Meta parallel run and CX Spine E2E share the five weeks after the release. The length of a valid parallel run is **TBC**. If it needs most of those weeks, the release date is effectively earlier than February 10 for Meta purposes.

## 9. Decisions and Information Needed

| # | Question | Why it matters | Owner |
|---|---|---|---|
| 1 | What is the CX Spine, and what does its E2E testing need from event collection (events, destinations, channels)? | Decides whether Tasks 14, 15 and the internal producers join the MVP | Programme |
| 2 | Is MVP exactly Phase 1 (Meta CAPI on supermarket, iOS, Android)? | Defines scope against the date | Event Collection lead |
| 3 | What are the holiday code and release freeze dates? | Cuts weeks from the plan | TBC |
| 4 | Who decides the tool, and by what date? | Critical path | TBC |
| 5 | What is Integrations' lead time for the APIM endpoint and Kafka topics? | Decides the default route for the MVP | Integrations |
| 6 | What are the iOS and Android release schedules and store review times? | Decides whether apps can make Feb 10 | App teams |
| 7 | How long must the Meta parallel run be? | Decides how much of the five weeks it consumes | Paid Social, Data team |
| 8 | Who owns the product exclusion list? | Parity requirement | Privacy, Merchandise or Paid Social |
| 9 | Can the CX Spine E2E run on the native destination route, or does it need Kafka? | Decides whether lever 1 is acceptable | Programme |
| 10 | Can Amperity's Event Streams SDK feed Meta CAPI with matching data, and what are the licence, cost and lead time? | Decides whether lever 3 is a real fallback | WS1, Amperity |
| 11 | Which CX Spine E2E tests and use cases can run on the 24-hour Snowflake purchase and identity data, and which need real time? | Decides whether lever 4 can carry the E2E testing if the platform slips | Programme, WS5 |

## 10. Escalation Triggers

Escalate to the Event Collection lead and the programme if any of these happen *(proposed)*:

* No tool decision by mid December 2026
* No Integrations lead time for APIM by end of December 2026
* No app release slot booked before February 10 by mid December 2026
* Freeze dates cover most of January
* The Meta baseline can't be captured before the release
* The sample order parity test fails on product exclusions
* Task 19 is no-go and native destination setup isn't started the same week
* Amperity can't confirm a route from event stream to Meta CAPI by mid December 2026 (lever 3 stops being a viable fallback)

## 11. Assumptions

| ID | Assumption | Status |
|---|---|---|
| A-1 | MVP is Phase 1 of the workstream | Unvalidated |
| A-2 | The CX Spine is the end-to-end customer experience flow that the MVP feeds | Unvalidated |
| A-3 | Moving from the native destination route to the Kafka route later needs no schema change (per WS1 Task 8 and Task 19) | Unvalidated |
| A-4 | Dates marked proposed can be agreed with the Event Collection lead and teams | Unvalidated |
| A-5 | Meta option 1 (client, tool, Kafka, Meta CAPI) is the target route and option 2 (native destination) is the interim | Unvalidated |

## 12. References

* Key reference: [Event Collection: MVP Release Mitigation Strategies](../MVP%20Release%20Mitigation%20Strategies/MVP%20Release%20Mitigation%20Strategies.md)
* [24 High Level Design Notes](../High%20Level%20Design/High%20Level%20Design%20Notes.md) and [Event Collection HLD diagram](../High%20Level%20Design/Event%20Collection%20HLD.drawio)
* [WS3 Workstream Overview](../Workstream%20Overview.md)
* [WS1 Task 8: Meta CAPI Migration](../../CDP%20Consolidation/Meta%20CAPI%20Migration/Meta%20CAPI%20Migration.md)
* [Meta CAPI BRD](../../../../Output/Markdown/Meta%20CAPI%20BRD.md)
* Amperity documentation: [Event Streams SDK](../../../Attachments/Amperity%20Event%20Streams%20SDK%20-%20Reference.pdf), [How the SDK works](../../../Attachments/How%20the%20SDK%20works%20-%20Reference.pdf), [Collector endpoint](../../../Attachments/Collector%20endpoint%20-%20Reference.pdf)
