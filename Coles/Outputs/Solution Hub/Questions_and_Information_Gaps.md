# Questions and information gaps

Written while building the Solution Hub (14 Nov 2026). It lists what would make the hub, and the underlying information files, more complete and more consistent. Answering these will mostly mean small edits to the project files or to `_build/data/*.json`, then a rebuild.

The two problems the hub is meant to solve are **who owns each component** and **where it sits in the solution**. Section A is the biggest gap for the first problem. Section B is what the build tracker needs before it shows anything.

Sections:
1. Ownership
2. Build tracking
3. Inconsistencies and proposed changes to the source files
4. Assumptions the hub makes (please confirm or correct)
5. Questions that block the critical path and are not yet in the Jira list
6. Questions about how the hub should work

## 1. Ownership

The documents name **teams**, not people. The only person named anywhere is the lead enterprise architect. So every component currently shows its named owner as TBC.

| # | Question | Where the answer goes |
|---|---|---|
| A1 | Who is the named, accountable person for each of the 31 components? (At minimum, one per platform: Amperity, Snowflake/EDP, Adobe RT CDP and Target, Braze, Responsys, Eagle Eye, event collection, APIM and Kafka, the web and mobile teams.) | `components.json` → `named_owner`; the Key People table in `00_Project_Overview.md` |
| A2 | Who leads each of the 22 teams listed on the Owners page that currently have no named people? | `teams.json` → `people` |
| A3 | Seven components have **no owning team at all** in the documents: Peak AI, Adobe Analytics (legacy at.js), Audience API, Offer execution system, Manual offer creation, Topsort and the E-Commerce Management Center (HCL Commerce). Who owns each? | `components.json` → `owner` |
| A4 | The Audience API (Registered Not Shopped) is proposed but has no host and no owner (AEM backend, APIM or serverless). Who decides, and who would run it? | WS1 Task 7 Key Decisions; `components.json` |
| A5 | Are "Event Collection team", "Event Collection lead" and "Platform Team (Event Collection)" the same group? The scope matrix and the task files use all three. | `Platform_vs_Data_Team_Scope_Matrix.md` |
| A6 | Who owns Adobe Launch, Google Tag Manager and Adobe Target administration? The task files mention an "Adobe Launch owner" and a "GTM owner", but the scope matrix doesn't list them. | Scope matrix; `teams.json` |
| A7 | Who is the **business** owner for each use case (Registered Not Shopped, trade offers, holdout and strata, Meta ad performance)? The technical teams are named; the business owners are not. | Task files (new "Business owner" line) |
| A8 | Issue ISS-1 (Amperity stitching) has `Owner: TBC`. Who owns it? | `Issues/01_ISS1_Stitching_Concerns.md` |

The scope matrix also needs tidying: the Platform column is blank for the WS4 Snowflake offer analytics rows and for all WS5 rows. It does not cover Coles ID, digital receipts, the Audience API, Peak AI, Flybuys, Topsort or HCL Commerce.

## 2. Build tracking

Nothing in the documents says how far any task has got, so the tracker starts empty (every item shows "Not yet tracked").

| # | Question | Where the answer goes |
|---|---|---|
| B1 | What is the programme start date, and when does the 4-month design phase end? Only 17 March 2027 is dated. What are the other milestones (design sign-off, parallel runs, cutovers, go-lives)? | `00_Project_Overview.md`; `status.json` target dates |
| B2 | What are the holiday code and release freeze dates? Several tasks depend on them (Meta CAPI parallel run, app releases). | Overview "Critical Dates" |
| B3 | **WS2, WS4 and WS5 have no task breakdown.** Only WS1 (8 tasks) and WS3 (23 tasks) have task files, so those three workstreams can only be tracked at component level. Can task files be created for them? (Starting points are in the "Scope" section of each workstream file: for example for WS2, Braze setup, Amperity to Braze, template migration, preference centre, Responsys decommission and orphaned lists.) | New folders `02_WS2_…`, `04_WS4_…`, `05_WS5_…` |
| B4 | Do the stages **Discovery, Design, Build, Test / parallel run, Live** fit how the teams work? For decommission items the hub uses **Cutover plan, Parallel run, Switched off**. | `status.json` |
| B5 | Who updates the status, how often, and from what source (Jira, stand-up, delivery lead)? | Process, not a file |
| B6 | Task files have no owner, estimate or target date. Can an `Owner`, `Target date` and `Status` line be added to the task template? | Task files |
| B7 | Dependencies are currently read from the "Dependencies" section by looking for "Task N" mentions. Should each task have an explicit "Depends on: WS3 T3, WS1 T2" line so the dependency picture is exact? | Task files |

## 3. Inconsistencies and proposed changes to the source files

These are places where two documents disagree, or where one document is behind another.

| # | What I found | Proposed change |
|---|---|---|
| C1 | **Peak AI route.** `Current_State_Solution_Overview.md` (IP-06) says Peak AI sends a batch file to RT CDP. WS1 Task 6 says Peak AI connects to the CDH spoke, the audience list is shared with the CLC team through PSG in EDP, and the CLC team export a CSV and import it into RT CDP by hand. | Update IP-06 to the Task 6 route (Peak AI to CDH, CLC team, manual CSV, RT CDP). Mode becomes manual, and the CLC team is the owner of that step. |
| C2 | **Registered Not Shopped.** `01_WS1_CDP_Consolidation.md` and the project overview treat "where does this audience live after RT CDP" as an open decision. WS1 Task 7 already proposes Amperity real-time with a server-side Audience API. | Mark the decision as "proposed (Task 7)" in WS1, WS4 and the overview's cross-workstream open items, or record what is still undecided. |
| C3 | **Meta CAPI source.** The overview and WS3 describe Meta CAPI as Phase 1 of event collection (event collection tool). WS1 Task 8 proposes sending the server-side purchase event from Amperity (Option B), which wouldn't depend on the tool. | Record the decision state. If Option B is chosen, WS3 Task 20 would carry funnel events only. The hub's flow F-08 would change. |
| C4 | **Task 8 and Task 20 overlap.** WS1 Task 8 (Meta CAPI migration) and WS3 Task 20 (Phase 1, Meta CAPI) describe the same use case. Task 20 points back to Task 8. | State which task is accountable for the outcome and which only supplies inputs. |
| C5 | **Identity wording.** The scope matrix lists "Real-time identity resolution and golden ID creation" for Amperity. Issue ISS-1 says Stitch runs daily (about 10 minutes). | Change to "Identity resolution (daily Stitch) and golden ID creation". |
| C6 | **Digital receipts** is a component with its own task (WS3 Task 18) but isn't in the current-state components or integration paths. | Add it to `Current_State_Solution_Overview.md` with an integration path ID. |
| C7 | **No future-state integration register.** Current-state paths have IDs (IP-01 to IP-19); future-state flows have none, so tasks can't refer to them precisely. | Adopt the F-nn IDs the hub uses on the Integrations page (a draft is there), or create a future-state overview document. |
| C8 | **Offer execution system** appears in the overview and WS4 but is not in the current-state components table, and has no owner. | Add it to the current-state document. |
| C9 | **Responsys profile tables.** WS1 Task 5 describes a Flybuys profile table and a Coles ID profile table in Responsys (unmerged). The overview and current-state document don't mention them. | Add to the Responsys section of the current-state document. |
| C10 | **Key People** in the overview lists one person. | Fill in once A1 and A2 are answered. |
| C11 | **Interim and final states are mixed.** The target-state view combines interim items (Amperity to Responsys, the CDH bridge running in parallel) with end-state items (Braze, the EDP bridge alone). | See question F1. |

## 4. Assumptions the hub makes (please confirm or correct)

Each is also shown as an "Assumption to confirm" note on the component's page.

**Scope status chosen where the documents don't say**

| Component | Status I chose | Why |
|---|---|---|
| Kafka | Modify | Already exists; new topics, producers and access are added |
| EDP hub + Unified Customer Data Store | New | The data store is new; the hub already exists |
| Customer Insights spoke | Modify | Gets a new automated output feed; logic and ownership stay |
| Peak AI | Modify | Its connection moves from CDH to EDP |
| Flybuys | Out of scope | External partner; only the integration route is in question |
| Adobe Target | Modify | Stays, but its audience source and integration change |
| Meta (paid social) | Modify | The server-side feed changes; Meta itself is external |
| Topsort | No modification | Unchanged |
| Meta pixel | No modification | Stays on the website |
| Offer execution system, Manual offer creation | Decommission | Inferred from "Replace with Eagle Eye" (IP-18) |
| Responsys FTP staging folder | Decommission | The manual retrieve-clean-re-upload step is retired |
| Responsys FTP import folders, Profile Extension Tables | Modify | Reused for the Amperity feed until Braze is live |
| 4 orphaned Responsys lists | Future | Rehoming is deferred until after Braze go-live |
| Digital receipts, Coles ID, websites, mobile app | Modify | Each gets a Kafka producer or the new event collection tool |

**Owners assumed** (from the scope matrix and task files): Adobe platform team for RT CDP, the Adobe SDK and Adobe Target; Paid Social for Meta and the pixel; Responsys team for all Responsys components; Data team for EDP and CDH.

**Flows I inferred** (shown in italics with "(inferred)" on the hub):
- F-08 Event collection tool to Meta CAPI (may be replaced by Amperity under Option B)
- F-26 Eagle Eye to EDP (offer exposure and redemption events)
- F-27 Flybuys to EDP (the documents say "via EDP, TBC")
- F-29 Audience API to Adobe Target (really via the website data layer and a Launch bridge)
- IP-03a Supermarket website to Meta pixel

Please also check the layout itself: which platform each component is grouped under, and the rows (Sources, Collection and integration, Data foundation, Decisioning and engagement, Activation). The Audience API is drawn inside the Amperity group for space, but it is a Coles-hosted component.

## 5. Questions that block the critical path and are not yet in the Jira list

`Discovery_Questions_Jira.csv` has 36 questions, almost all about WS1. The task files hold about 140 more in their "Open Questions" sections (all listed on the hub's Open questions page). These look the most important to get into Jira, because the answer decides whether work can start or the date holds.

| # | Question | Task |
|---|---|---|
| E1 | By what date will Snowplow vs Rudderstack be decided? Tasks 6 to 11 and Phase 1 can't start until it is. | WS3 T2 |
| E2 | Who in Integrations owns the APIM endpoint, and what is their lead time? | WS3 T12 |
| E3 | Which Kafka platform and schema registry does Coles use, and what retention is allowed for events carrying PII? | WS3 T13 |
| E4 | By when must the Kafka-first readiness decision be made so the contingency (native forwarding) is still possible for Phase 1? | WS3 T19 |
| E5 | Does the Amperity contract include Real-time Profiles? What is the cost, and how long does enablement take? | WS1 T7 |
| E6 | Can the Coles ID platform publish to Kafka, and on what timeline and SLA? | WS3 T16, T17 |
| E7 | What is the real latency of digital receipt generation (real time, batch, up to 24 hours)? | WS3 T18, WS1 T8 |
| E8 | When does Braze go live, and what is the `external_id` decision? Phase 2 and Task 15 depend on both. | WS2, WS3 T15 |
| E9 | Is the Adobe Web SDK on the Liquorland website today? Is the Meta SDK in the mobile apps? | WS3 T1 |
| E10 | What are the Meta baseline metrics (event match quality, event_id use), and when will they be captured? Non-degradation can't be proven without them. | WS1 T8 |
| E11 | Is the Responsys PET import a scheduled Connect job or manual, and can Amperity deliver into PETs? | WS1 T5 (already in Jira) |
| E12 | What are the iOS and Android release schedules around the holiday freeze? | WS3 T10, T11, T23 |

## 6. Questions about how the hub should work

| # | Question |
|---|---|
| F1 | Should the home page also have an **interim (17 March 2027)** view, separate from the final target? Today the "target" view mixes the two. |
| F2 | Do you want a RAG (red/amber/green) indicator on each component as well as the build stage? If so, who sets it? |
| F3 | Should named people appear on the overview diagram boxes once they are known, or only on the component pages? |
| F4 | Should the question list be filtered to what is still open? Today every question in the files is listed; there is no "answered" flag. A convention such as moving answered questions to a "Resolved" heading would let the hub drop them. |
| F5 | Should the hub include the other diagrams or documents you plan to add (for example the interim-state and target-state PNGs)? |
