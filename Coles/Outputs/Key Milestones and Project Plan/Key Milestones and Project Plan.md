# Key Milestones and Project Plan

**Workstream:** Event Collection | **Date:** 2026-12-01 | **Status:** Draft

## Summary

The plan gets the Event Collection MVP into production in the **Web FE release on 2 Feb 2027** (cut-off 29 Jan). The indicative target date is 10 Feb 2027, and the last Web FE slot before it is 9 Feb (cut-off 5 Feb), so two fix slots remain after 2 Feb. That leaves about six weeks for CX Spine end-to-end testing and a Meta CAPI parallel run before the Adobe RT CDP licence ends on **17 Mar 2027**.

- Fixed dates are marked **Fixed**. All other dates are *proposed*, worked back from the release calendar. They need agreeing with the Event Collection lead and the teams.
- Owners are teams, not individuals.
- **MVP (assumed):** Purchase and Identity event tracking on the supermarket website, iOS and Android. Events flow from the event collection tool through APIM and Kafka into Amperity. Meta CAPI parity is also required before 17 Mar.
- **Time available:** 1 Dec to 2 Feb is 63 days. About four weeks of that is production release time (7 Jan to 2 Feb), because production is frozen from 23 Nov 2026 to 4 Jan 2027. The fix slots to 9 Feb add another week.
- **Release vehicle (assumed):** the event collection changes to the site (data layer, Adobe Launch tag, tool SDK) are front-end changes, so they ship in **Web FE** releases. A **GQL** release is needed only if the front end needs data that the existing GraphQL responses don't return (see open question 10).
- **Release cadence:** Web FE deploys twice a week (cut-off Tue, deploy Thu, or cut-off Fri, deploy Tue). GQL deploys weekly (cut-off Mon, deploy Wed). From 7 Jan to 2 Feb there are 8 Web FE deployments. No iOS, Android or Adobe Launch dates are in the calendar. We assume Launch changes follow the Web FE windows.

## 1. One-page milestone summary

### Fixed constraints

| Date | Constraint |
|---|---|
| 23 Nov 2026 to 4 Jan 2027 | Christmas freeze. No production deployments. Already in force |
| 10 Feb 2027 | **Indicative MVP target date.** The release that delivers it is Web FE. The last slot on or before it is cut-off 5 Feb, deploys 9 Feb. This plan targets the earlier 2 Feb deployment (cut-off 29 Jan) to keep fix slots |
| **17 Mar 2027** | **Adobe RT CDP licence ends.** Last Web FE slot before it is cut-off 12 Mar, deploys 16 Mar |
| 22 Mar to 4 Apr 2027 | Easter freeze. The calendar still lists releases on 23 to 25 Mar, so this needs confirming |

### Key milestones

| # | Date *(proposed unless Fixed)* | Milestone | Owner |
|---|---|---|---|
| M1 | Tue 8 Dec | MVP scope, CX Spine needs and owners confirmed. APIM requirements sent to Integrations. Amperity asked how events get in | Event Collection lead, Programme |
| M2 | Fri 11 Dec | iOS and Android release slots and store review times known. Meta baseline capture started | App teams, Paid Social |
| **M3** | **Fri 18 Dec** | **Tool decision made** (Snowplow vs Rudderstack), contract started. Integrations lead time for APIM confirmed. Web fallback viability known | Event Collection lead, Integrations |
| M4 | Fri 18 Dec | Adobe SDK audit and supermarket data layer audit complete, including whether any required field needs a GQL or AEM backend change. Canonical schema framework agreed. Order number confirmed on confirmation page | AEM team, Event Collection team |
| M5 | Mon 4 Jan | Non-production in place: tool dev and test, APIM and Kafka dev and test, first wrapper versions | Event Collection team, Integrations |
| **M6** | **Mon 11 Jan** | **Kafka-first go/no-go.** Production tool setup and credentials | Event Collection lead, Integrations, Architecture |
| M7 | Fri 15 Jan | Kafka to Amperity route built and tested in test | Integrations, WS1 |
| M8 | Tue 19 Jan | Tool tag and data layer fixes deployed to production in parallel with the Adobe SDK (Web FE cut-off 19 Jan, deploys 21 Jan). Events flow, with no change to customers | AEM team, Launch owner |
| M9 | Fri 22 Jan | App builds submitted for store review | App teams |
| M10 | Wed 27 Jan | Load test at peak volume passed. Product exclusion sample order parity test passed. Security and privacy sign-offs | Integrations, Privacy, Security |
| **M11** | **Fri 29 Jan** | **Code complete.** Web FE cut-off 29 Jan | Dev teams |
| M12 | Mon 1 Feb | Release go/no-go | Event Collection lead, Programme |
| **M13** | **Tue 2 Feb** | **MVP released to production** in the Web FE release (deploys 2 Feb). Fix slots: Web FE 4 Feb and 9 Feb. Indicative target date is 10 Feb | All |
| M14 | Fri 5 Mar | Cutover decision once parity with the Meta baseline is proven | Event Collection lead, Paid Social |
| M15 | Fri 12 Mar | Last Web FE cut-off before 17 Mar (deploys 16 Mar). Adobe Web SDK removal in it. App SDK removal already released | Launch owner, app teams |
| **M16** | **Wed 17 Mar (Fixed)** | **RT CDP licence ends. Adobe SDKs and Meta CAPI forwarding stop** | WS1, all |

### Critical path

The critical path is the chain of steps where a slip moves the 2 Feb release day for day. Float is my assessment and needs checking with the teams.

| # | Step | Dates | Depends on | Owner | Float |
|---|---|---|---|---|---|
| 1 | **Tool decision (Snowplow vs Rudderstack).** Contract started. Security and privacy reviews run in parallel | 1 to 18 Dec (M3) | Evaluation criteria, event volumes from the Adobe SDK audit | Event Collection lead, Architecture, Procurement | None |
| 2 | **Dev and test tool setup:** sources per channel, credentials, canonical schema loaded, tool connected to the dev and test APIM endpoint | 14 Dec to 4 Jan (M5) | Step 1. Needs a vendor trial or sandbox to start before the contract is signed | Event Collection team | None |
| 3 | **Wrapper libraries, first versions:** Java (AEM server-side), Swift, Kotlin, and JavaScript if needed. Typed events from the schema, validation and consent check | 14 Dec to 4 Jan (M5) | Step 1 (they wrap the chosen tool's SDK). Step 2 for dev credentials. Canonical schema v1 | Dev teams | None. Only the schema-generated builders can start before the decision |
| 4 | **Production tool setup:** production sources and credentials, secrets store, schema, access and roles, monitoring. Native Meta CAPI destination configured too if the go/no-go is no-go | 5 to 11 Jan | Steps 2 and 3. Signed contract. Security approval of credential storage | Event Collection team, Security | Low |
| 5 | **Kafka-first go/no-go** against the readiness criteria | Mon 11 Jan (M6) | Step 4. Status of APIM, Kafka, the Kafka to Meta CAPI route and the Kafka to Amperity route | Event Collection lead, Integrations, Architecture | None |
| 6 | **Production APIM endpoint and Kafka live,** and a production test event from the tool reaches Kafka | By 15 Jan | Integrations build (parallel track A below). Step 4 | Integrations, Event Collection team | Low |
| 7 | **Web FE release of data layer fixes** (including the order number) | Cut-off 8 Jan, deploys 12 Jan | Data layer gaps closed in test. Data layer audit complete on 18 Dec (M4) | AEM team | Low |
| 8 | *If needed:* **GQL or AEM backend change** for any field the front end can't get today | GQL cut-off 11 Jan deploys 13 Jan, or cut-off 18 Jan deploys 20 Jan at the latest | Data layer audit result (M4) | AEM team, GQL team | None if needed, otherwise not on the path |
| 9 | **Web FE release of the tool tag in Launch and wrappers,** running in parallel with the Adobe SDK. Check Analytics and Target are unaffected | Cut-off 19 Jan, deploys 21 Jan (M8) | Steps 3, 4, 6 and 7 (and 8 if needed). Production consent check agreed with Privacy | AEM team, Launch owner | Low. Next slot is 26 Jan, which leaves little time for step 10 |
| 10 | **Prove it in production:** load test at peak, alerts and replay, product exclusion parity test on sample orders, security and privacy sign-offs | 22 to 27 Jan (M10) | Step 9. Parallel tracks A and B | Integrations, Privacy, Security, Paid Social | Low |
| 11 | **Code complete** (Web FE cut-off) | Fri 29 Jan (M11) | Step 10 | Dev teams | None |
| 12 | **Release go/no-go,** then **MVP released in the Web FE release** | Mon 1 Feb (M12), Tue 2 Feb (M13) | Step 11 | Event Collection lead, Programme | None |
| 13 | **Fix slots** | Web FE 4 Feb and 9 Feb (last slot before the indicative 10 Feb) | Step 12 | Dev teams | This is the only buffer |

**Parallel tracks that must join the path** (a slip in any of these stops a step above):

| Track | What | Needed by | Joins at |
|---|---|---|---|
| A | APIM endpoint, Kafka topics and dead letter topic: dev and test by 4 Jan, production by 15 Jan | 15 Jan | Steps 5, 6 and 9 |
| B | Kafka to Amperity route (Purchase and Identity events): built and tested | 15 Jan (M7) | Steps 5 and 10 |
| C | Apps: SDK integration and event capture layer, builds submitted to the stores | 22 Jan (M9, placeholder until release dates are known) | The MVP release. The largest unknown |
| D | Infrastructure design: hosting, network, secrets store, observability, capacity | 18 Dec | Steps 2 and 4 |
| E | Meta baseline captured and exclusion list owner named | Before the parallel run starts on 2 Feb | The post-release parallel run |

**After release:** CX Spine E2E and the Meta parallel run (2 Feb to 5 Mar), then the cutover decision (5 Mar, M14), then Adobe Web SDK removal in the Web FE release with cut-off 12 Mar, deploying 16 Mar (M15), and the licence ending on 17 Mar (M16).

## 2. Golden path plan

Each stage lists what must happen for the next stage to start. Durations are proposed and need checking against team capacity.

### Stage 1: Mobilise and decide (1 to 18 Dec)

| Activity | Dates | Owner | Output |
|---|---|---|---|
| Confirm MVP scope, definition of CX Spine and what its E2E needs | 1 to 8 Dec | Programme, Event Collection lead | Scope agreed (M1) |
| Send APIM requirements: canonical envelope, authentication, throughput for peak, validation point. Ask for a lead time and a named owner. Ask whether the tool can write to Kafka directly | 1 to 8 Dec | Event Collection lead, Integrations | Lead time (M1, M3) |
| Ask Amperity how Kafka events get in. Ask for real-time product features to be enabled. Confirm licence, cost and lead time | 1 to 11 Dec | WS1, Amperity | Kafka to Amperity route chosen |
| Adobe SDK audit: every event, channel and consumer | 1 to 18 Dec | Event Collection team | Event inventory (M4) |
| Supermarket data layer audit and order number check | 1 to 18 Dec | AEM team | Gaps list, including any field that needs a GQL or AEM backend change (M4) |
| Canonical schema framework, including Purchase and Identity events | 1 to 18 Dec | Event Collection team | Schema v1 (M4) |
| Tool selection: agree criteria, vendor demos, PoC if close, commercials. Procurement, security and privacy reviews in parallel | 1 to 18 Dec | Event Collection lead, Architecture, Procurement | Decision (M3) |
| Book app release slots. Confirm store review time | 1 to 11 Dec | iOS and Android teams | Slots (M2) |
| Start Meta baseline capture. Name the exclusion list owner | 1 to 11 Dec | Paid Social, Privacy | Baseline plan (M2) |
| Test the Amperity SDK web fallback in a non-production Launch property | 7 to 18 Dec | Launch owner, WS1 | Fallback viability known (M3) |
| Infrastructure design: hosting, network, secrets, observability, capacity | 1 to 18 Dec | Infrastructure Architect | Infrastructure design |

**Gate G1, 18 Dec:** tool decided, APIM lead time known, route to Amperity chosen. If not, invoke the fallbacks in section 3.

### Stage 2: Build non-production over the freeze (14 Dec to 4 Jan)

Production is frozen, but non-production environments can be built. Christmas leave and capacity over this period are **TBC**.

| Activity | Dates | Owner | Output |
|---|---|---|---|
| Tool setup in dev and test: sources, credentials, schema loaded | 14 Dec to 4 Jan | Event Collection team | Environments live (M5) |
| APIM endpoint and Kafka topics (including dead letter topic) in dev and test | 14 Dec to 4 Jan | Integrations | Test events reach Kafka (M5) |
| Wrapper libraries first versions (Java, JavaScript if needed, Swift, Kotlin) | 14 Dec to 4 Jan | Dev teams | Wrappers v1 (M5) |
| Data layer Phase 1 gaps closed in test, including order number | 14 Dec to 4 Jan | AEM team | Ready for production release |
| App event capture layer and SDK integration in feature branches | 14 Dec to 4 Jan | App teams | Builds in progress |

### Stage 3: Integrate and go live in parallel (5 to 22 Jan)

| Activity | Dates | Owner | Output |
|---|---|---|---|
| Kafka-first go/no-go against the readiness criteria | 11 Jan | Event Collection lead, Integrations, Architecture | Route decided (M6) |
| Production tool setup and credentials. Secrets in the secrets store | 5 to 11 Jan | Event Collection team, Security | Production ready |
| APIM and Kafka in production | by 15 Jan | Integrations | Endpoint live |
| Kafka to Amperity route built and tested | 5 to 15 Jan | Integrations, WS1 | Route tested (M7) |
| *If needed:* GQL or AEM backend change for missing fields (for example order number, merchandise hierarchy, user IDs). GQL cut-off 11 Jan deploys 13 Jan, or cut-off 18 Jan deploys 20 Jan at the latest, so the 21 Jan Web FE release can use it | 11 to 20 Jan | AEM team, GQL team | Backend data available |
| Web FE release of data layer fixes (cut-off 8 Jan, deploys 12 Jan) | 8 to 12 Jan | AEM team | Data layer in production |
| Web FE release of tool tag in Launch, parallel with the Adobe SDK (cut-off 19 Jan, deploys 21 Jan). Check Analytics and Target unaffected | 19 to 21 Jan | AEM team, Launch owner | Live in parallel (M8) |
| Submit app builds to the stores | by 22 Jan | App teams | Submitted (M9) |

### Stage 4: Prove and release (22 Jan to 2 Feb)

| Activity | Dates | Owner | Output |
|---|---|---|---|
| Load test at peak volume. Alerts and replay tested | 22 to 27 Jan | Integrations | Test passed (M10) |
| Sample order parity test on product exclusions | 22 to 27 Jan | Privacy, Paid Social | Parity passed (M10) |
| Security and privacy sign-offs | by 27 Jan | Security, Privacy | Approved (M10) |
| Code complete: Web FE cut-off 29 Jan | 29 Jan | Dev teams | Code complete (M11) |
| Release go/no-go | 1 Feb | Event Collection lead, Programme | Decision (M12) |
| **MVP released** (Web FE deploys 2 Feb) | **2 Feb** | All | **MVP live (M13)** |
| Fix slots: Web FE 4 Feb (cut-off 2 Feb) and 9 Feb (cut-off 5 Feb). 9 Feb is the last slot before the indicative 10 Feb date | 2 to 9 Feb | Dev teams | Buffer |

### Stage 5: Test, cut over and decommission (2 Feb to 17 Mar)

| Activity | Dates | Owner | Output |
|---|---|---|---|
| CX Spine E2E testing | 2 Feb to 5 Mar | Test team | E2E results |
| Meta parallel run against the baseline (length TBC) | 2 Feb to 5 Mar | Paid Social, Event Collection team | Parity report |
| Cutover decision | 5 Mar | Event Collection lead, Paid Social | Decision (M14) |
| Remove Adobe SDKs: apps in an app release, web in Launch (Web FE cut-off 12 Mar, deploys 16 Mar). Check each Launch rule so Analytics and Target stay | by 16 Mar | App teams, Launch owner | SDKs removed (M15) |
| RT CDP licence ends | 17 Mar | WS1 | Decommissioned (M16) |

## 3. Fallback triggers

If a gate is missed, use the matching fallback, in this order.

| Gate | If missed | Fallback |
|---|---|---|
| G1, 18 Dec: no tool decision | Tool setup and wrappers can't start | Web first, using the Amperity Event Streams SDK from Launch. Apps follow later |
| G1, 18 Dec: no APIM lead time | Kafka-first at risk | Use the tool's native Meta CAPI destination for the MVP, or the web-first Amperity SDK route |
| M6, 11 Jan: Kafka readiness criteria not met | Kafka-first no-go | Use the tool's native Meta CAPI destination. Decide the route to Amperity separately |
| M7, 15 Jan: no Kafka to Amperity route | MVP data can't reach Amperity | Web-first Amperity SDK route for web. Use the existing Snowflake purchase and identity data, with a 24-hour delay |
| M9, 22 Jan: no app slot or builds not submitted | Apps miss the MVP release | Release web first, apps in a later release before 17 Mar |
| M11, 29 Jan: code not complete | 2 Feb release at risk (fix slots to 9 Feb remain) | Limit MVP events to the minimum. Defer exclusion improvements and wrapper generation |
| Nothing lands | | Amperity daily batch for purchases only (last resort) |

## 4. Risks to the plan

| # | Risk |
|---|---|
| 1 | **Time squeeze.** The freeze leaves about 4 weeks of production release time before the 2 Feb release. The two fix slots (4 and 9 Feb) are the only buffer, and 9 Feb is the last Web FE slot before the indicative 10 Feb date |
| 2 | **Shared post-release window.** The Meta parallel run and CX Spine E2E share about 6 weeks after the 2 Feb release. The length of a valid parallel run is TBC. If it needs most of those weeks, any slip in the release shortens it directly |
| 3 | **No Amperity route.** No Kafka to Amperity route is documented today. M7 depends on a decision with Amperity in December |
| 4 | **Holiday capacity.** Capacity over the Christmas period is not confirmed |
| 5 | **App release unknowns.** App release dates and store review time are unknown (M2) |
| 6 | **Easter freeze.** The overlap with the release calendar needs confirming |
| 7 | **Backend dependency.** If the site needs data from GQL or AEM backend that it doesn't have today, that release must go first. GQL has one slot a week, and the data layer audit (M4) decides this by 18 Dec |

## 5. Open questions

| # | Question | Owner |
|---|---|---|
| 1 | Do Adobe Launch changes follow the Web FE release windows? | Launch owner |
| 2 | What are the iOS and Android release dates and store review time? | App teams |
| 3 | Who owns the tool decision, and is 18 Dec achievable? | Event Collection lead |
| 4 | What is Integrations' lead time for APIM and Kafka topics? | Integrations |
| 5 | How do Purchase and Identity events get from Kafka into Amperity? | WS1, Amperity |
| 6 | What does CX Spine E2E need from event collection? | Programme |
| 7 | How long must the Meta parallel run be? | Paid Social |
| 8 | Is there team capacity over 23 Dec to 4 Jan? | Dev leads |
| 9 | Which Easter freeze dates apply? | Programme |
| 10 | Does the MVP need a GQL or AEM backend change, or is it a Web FE release only? Which release vehicle do the dev leads expect for the data layer, Launch tag and any server-side tracking? | AEM team, Dev leads |
