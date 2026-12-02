# Task 1: Amperity Writeback

## Purpose

Need to write customer details back to the Coles DWH (EDP), from Amperity.

This includes:
* The Amperity Id (Golden Id)
* The calculated attributes
* Audiences (campaign and audience membership)

This is the return direction (Amperity → Coles). The inbound direction (Coles → Amperity) is covered in Task 2. Together they make the bidirectional bridge described in WS1 and WS5.

**Why it matters:**
* **EDP is the system of record.** Amperity is the system of action. Anything Amperity calculates must come back to EDP, otherwise Amperity becomes another spoke whose calculations never return to the hub (the fragmentation problem WS5 is fixing)
* **Attribute ownership:** simple attributes (order count, last purchase date, total spend, category affinity) are calculated in Amperity. EDP needs them for analytics and reporting
* **Measurement:** campaign and audience membership in EDP lets sends to Responsys (Task 5) and Adobe Target (Task 4) be reconciled and measured, including control groups
* **Identity:** the Amperity ID doesn't reach EDP today (Current State Solution Overview, observation 5)

## Scope

**In scope:**
* The outbound share from Amperity to Coles Snowflake (Amperity Bridge for Snowflake)
* The EDP - Share In database in Coles Snowflake (DB_CORE_SHARE_IN_AMPERITY, Inbound Share schema)
* Landing the shared tables into EDP, with load history
* The data contract, PII classification and monitoring for the shared tables

**Out of scope:**
* The inbound share (EDP → Amperity). That's Task 2
* Defining the audiences themselves. Each use case (Tasks 3, 4, 5, 7) owns its audiences
* Analytics and reporting data marts built on the writeback data (WS5)
* Where holdout groups and strata numbers are calculated (WS1 decision; current lean is Snowflake, which would flow EDP → Amperity, not back)

## Architecture

### Current Architecture

#### Platforms

* Snowflake
  * Enterprise Data Platform (EDP)
  * Customer Data Hub (CDH)
    * CDH - Share Out
* Amperity
  * Amperity Platform
  * Snowflake
    * DB - Share In

#### Process

* Data warehouse is hub and spoke model
* EDP (Enterprise data platform) is the hub
* CDH (Customer data hub) is an incorrectly named spoke
* The hub and spoke are both in Snowflake
* There is another small database, from which the Coles data is shared to Amperity (customer profiles & transaction data)
* The share database is only a series of views, reading off the CDH
* Amperity has their own snowflake environment
* They have a small database to facilitate the inbound data share
* There is a secure data share between Coles Snowflake and Amperity Snowflake
* Amperity platform then picks up the data from the inbound share database
* **Nothing comes back from Amperity.** The Amperity ID, Amperity-calculated attributes and audience membership are not in EDP

#### Amperity daily workflow

Within Amperity, a daily workflow runs at **08:00 UTC**. In order, it:

1. Reads the Coles data (the inbound share, Task 2)
2. Updates the Customer profile tables
3. Runs the Stitch process
4. Runs other processes (such as building the proxy_id)
5. Updates the secure data share tables (the writeback in this task)

**Duration:** currently about **3 hrs 15 mins**, so the shared tables are refreshed at roughly 11:15 UTC. This is a current observation, not a guarantee, and will move with data volumes and any new processes added to the workflow.

**Timing dependency with Task 2:** the workflow reads the Coles data at the start, so the EDP update (the Coles pipelines feeding EDP - Share Out) must finish before 08:00 UTC. Whether that is done on a fixed schedule or triggered is an open question with Amperity (see Open Questions).

### Target Architecture

#### Platforms

* Snowflake (Coles)
  * Schema: Inbound Share
    * DB_CORE_SHARE_IN_AMPERITY: EDP - Share In, read-only (this task)
  * Schema: Core Data Tenant
    * DB_CORE_AMPERITY: Coles core Amperity database, landing tables with load history (this task)
    * Unified Customer Data Store (WS5), curated tables (database name TBC)
  * Schema: Outbound Share
    * EDP - Share Out (Task 2, database name TBC)
  * CDH
    * CDH - Share Out (disconnected under Task 2)
* Amperity
  * Amperity Platform
  * Snowflake
    * DB - Share In
    * DB - Share Out (this task)

#### Process

* Amperity runs its database (Stitch, then the customer 360 database) through the daily workflow (08:00 UTC, about 3 hrs 15 mins today). Updating the secure data share tables is the last step of that workflow
* The Amperity Bridge for Snowflake shares the selected tables from Amperity to Coles as a secure data share. Amperity is the provider and Coles is the consumer
* Coles mounts the share as DB_CORE_SHARE_IN_AMPERITY (EDP - Share In), read-only, in the Inbound Share schema
* An EDP pipeline copies the shared tables into DB_CORE_AMPERITY (Core Data Tenant) after each Amperity run, keeping load history
* EDP consumers (analytics, reporting, reconciliation) read from the EDP tables, never directly from the share

```
Coles Snowflake                                              Amperity

 [Schema: Outbound Share]
 EDP ──→ EDP - Share Out ──(secure data share)──────────→ DB - Share In ──→ Amperity Platform   (Task 2)

 [Schema: Inbound Share]
 DB_CORE_SHARE_IN_AMPERITY ←─(live secure share)───────── DB - Share Out ←── Amperity Platform   (this task)
   │ copy after each Amperity run
   ▼
 [Schema: Core Data Tenant]
 DB_CORE_AMPERITY (landing tables, load history)
   │
   ▼
 Unified Customer Data Store ──→ analytics / reporting
```

### Interim Architecture

#### Platforms

As per target, plus the CDH share, which keeps running until Task 2 completes.

#### Process

* All of the current state exists
* There are two new share databases within Coles Snowflake, linked directly to the EDP. One for outbound and one for inbound
* The Coles outbound database has a secure data share to the same Amperity inbound database (Task 2)
* Amperity has a new outbound database, to share data back to Coles
* There is a third data share for this outbound connection
* **The writeback is the same in interim and target.** It doesn't depend on the CDH migration, so it can be built early. The only interim effect is Amperity ID churn while Task 2 moves profile sources from CDH to EDP (see Key Considerations)

## Data Requirements

### Required data tables

The following tables are required to be written back to DWH:

| Table | Grain | Key | What it gives EDP | Notes |
|---|---|---|---|---|
| [Customer 360](https://docs.amperity.com/reference/data_tables.html#customer-360) | One row per Amperity ID (merged individual) | Amperity ID | Merged PII (name, email, phone, address, birthdate) and summary attributes (e.g. LTV, frequency, recency, predictions; varies by tenant) | Doesn't exist by default and must be added to the customer 360 database. Contains PII |
| [Customer Attributes](https://docs.amperity.com/reference/data_tables.html#customer-attributes) | One row per Amperity ID | Amperity ID | Contactable flags (global, email, phone, address, paid social), opted-in flags (email, SMS), employee, test account, purchaser and prospect flags, churn trigger, lifecycle status | Opt-in flags are only as good as the consent source. EDP doesn't treat them as the consent system of record |
| [Unified Coalesced](https://docs.amperity.com/reference/data_tables.html#unified-coalesced) | One row per source record | Datasource + PK | The crosswalk between each source record (Coles ID, Flybuys ID) and its Amperity ID | An Amperity ID can appear in many rows. Contains contact fields |
| [Campaign Recipients](https://docs.amperity.com/reference/data_tables.html#campaign-recipients) | One row per Amperity ID per campaign send | Not documented | Campaign, treatment, control flag, sub audience, segment, destination, launch and delivery time | Only covers campaigns sent from Amperity. Updated after the next database run (one day behind on a daily run) |
| [Unified Scores](https://docs.amperity.com/reference/data_tables.html#unified-scores) | One row per scored pair of source records (inferred, not stated in the docs) | Not documented (pair is identified by Source1 + PK1 + Source2 + PK2) | The Stitch match scores behind each link between source records: Amperity ID, Source1, PK1, Source2, PK2, Score (0.0 to 5.0), Match Category, Match Type. Explains why records were or weren't clustered under one Amperity ID | A Stitch QA table, not a default table: added via the Stitch QA or Customer 360 database template, or as a passthrough table. **Amperity says it "should not be used outside of the Customer 360 page" or to build queries, segments or downstream workflows.** Confirm with Amperity that sharing it is supported. No contact fields, but PK1/PK2 are source record keys. Volume could be large (no figures given). Refresh not documented |
| [Identity Graph](https://docs.amperity.com/operator/table_identity_graph.html) | One row per source record (inferred: built from Unified Coalesced, so the grain likely matches it) | Not documented (Amperity ID + Datasource + Customer Key) | Maps each data source and its coalesced key to the Amperity ID: Amperity ID, Datasource, Customer Key (`COALESCE(ck, pk)` from Unified Coalesced) | Added automatically by the Customer 360 database template, otherwise an optional SQL table to create. Narrower than Unified Coalesced (three columns, no contact fields), so a lighter-PII crosswalk. Same rules as Unified Coalesced: join on source keys, don't treat the Amperity ID as durable. Refresh not documented. Keep it out of the visual Segment Editor |
| Proxy_Id | One row per Amperity ID per Stitch job (inferred from the columns, to confirm) | Not documented (Amperity ID + Stitch job ID is the likely composite) | Maps each Amperity ID to a proxy ID, a Coles-facing identifier that is not the Amperity ID, tagged with the Stitch job that produced the mapping. Columns: `amperity_id` (string), `proxy_id` (string), `stitch_job_id` (string). Coles doesn't want a platform-specific ID as its primary customer key | Custom table built by Amperity for Coles, not a default Amperity table. No PII columns (IDs only). Needs to exist in the Amperity database before it can be shared. `stitch_job_id` lets EDP trace which Stitch run a mapping came from, which helps with Amperity ID churn monitoring and could serve as a run marker. Whether proxy_id is stable across Stitch runs, who generates it and how it is refreshed is undocumented. Not covered by Amperity's standard table docs, so the contract comes from Amperity and Coles |

**Possible additions (to confirm):**
* **Audience membership outside campaigns.** Campaign Recipients only records campaigns. Audiences sent as orchestrations (e.g. to Adobe Customer Attributes, Task 4) may not appear in it. If so, an audience membership table is needed (one row per profile per audience per run)
* **Unified Changes (PKs and Clusters).** Record which source records changed Amperity ID since the last Stitch run. Useful to monitor ID churn, especially during the Task 2 migration
* **Amperity-calculated attributes not in the tables above.** Simple attributes defined under the attribute ownership framework (WS1/WS5) may sit in custom tables. List them once ownership is agreed

### Identity and keys

* **The Amperity ID is not a durable key.** Amperity IDs can change between Stitch runs (Unified Changes tracks this). EDP must not use the Amperity ID as its primary customer key or store it as a long-term reference
* **Coles won't use a platform-specific ID as the primary customer key.** The Amperity ID is Amperity's code, so it stays a reference only. The Proxy_Id table is the custom Amperity-built table added to the writeback for this (exact role to confirm)
* **Join on the source keys.** EDP joins writeback data to its own customer records through Unified Coalesced, on Coles ID and Flybuys ID (the two Amperity user keys today)
* **Profiles are not merged for activation.** Customer 360 is one row per merged individual, but activation stays per profile (each Flybuys and Coles ID profile is contacted on its own). Customer 360 is for analytics only and doesn't change that rule
* **Keys must match.** The Coles ID and Flybuys ID in Unified Coalesced must match EDP's formats exactly (leading zeros, case, hashing). Same assumption as Task 2

### PII

* Customer 360 and Unified Coalesced carry PII. EDP already holds the source PII, so the default is **minimisation**: share IDs and attributes, and only the PII columns with a named use
* If Amperity's merged PII is shared, it is a second version of the customer's contact details (Amperity's best pick, not the source). Label it clearly so it isn't mistaken for the system of record
* Column-level PII classification and masking policies are applied in EDP before any consumer gets access

## Integration Design

### Share design

| Item | Proposal | To confirm |
|---|---|---|
| Mechanism | Amperity Bridge for Snowflake (outbound). Secure data share, no copy, no ETL on the Amperity side | Bridge is enabled on the Coles tenant |
| Provider | Amperity's Snowflake account (DB - Share Out) | Who in the Amperity platform team configures the bridge |
| Consumer | Coles Snowflake account, mounted as DB_CORE_SHARE_IN_AMPERITY (EDP - Share In) in the Inbound Share schema | Coles org and account name; ACCOUNTADMIN (or delegated role) to create the database from the share |
| Objects | The seven required tables, selected individually (not a whole schema) | Selecting a schema shares every table in it, including future ones. Select tables to keep control |
| Region | Same cloud and region as the Amperity tenant storage | Cross-region works but queries are slower. Amperity Support must confirm the account/region pair exists in their stack |
| Refresh | The share is live: no copy, so Coles sees a shared table as soon as Amperity updates it. The share update is the final step of the daily workflow (08:00 UTC start, about 3 hrs 15 mins today, so tables refresh around 11:15 UTC). The docs don't say when shared tables update relative to the database run | When tables update after a run; whether shared tables are replaced or updated in place; whether a completion signal or run timestamp is exposed (see Questions for Amperity) |
| Environments | Sandbox and production configured separately | Outbound bridge configuration isn't copied from production to sandbox |
| Cost | Amperity storage, Coles compute for queries and the landing pipeline (assumed, the bridge docs don't state who pays) | Who pays for what. Expected query volumes |

### Landing in EDP

The share is read-only, live and reflects only Amperity's latest run. EDP lands it before use:

1. **Wait for completion:** the share is live, so EDP could read a table while Amperity is still updating it. The landing job runs only once Amperity's run has finished and the shared tables are consistent. It checks a run timestamp or completion flag, not a fixed time. The daily workflow's duration (about 3 hrs 15 mins today) will drift, so a fixed delay after 08:00 UTC is fragile. What Amperity exposes for this is unconfirmed
2. **Copy:** each shared table is copied into a landing table in DB_CORE_AMPERITY (Core Data Tenant), with a load timestamp and the Amperity run ID
3. **Keep history:** snapshots are kept for an agreed retention, so attribute and membership changes can be analysed over time and Amperity ID changes can be traced
4. **Curate:** curated tables in the Unified Customer Data Store join writeback data to EDP customers on Coles ID and Flybuys ID
5. **Consume:** all consumers read the curated tables. Nothing reads directly from DB_CORE_SHARE_IN_AMPERITY

Reasons: the share only shows Amperity's current state, so history is lost without a copy, a share outage or revoke would otherwise break every consumer, and joins on EDP tables perform better.

### No loops

Amperity-calculated data written back to EDP must not flow back to Amperity through EDP Share Out (Task 2) as if it were source data. That creates a circular dependency where Amperity consumes its own output a run later. If an attribute is needed in both, the attribute ownership framework decides which system owns it, and only the owner calculates it.

## Consumers

| Consumer | Uses | Task |
|---|---|---|
| Adobe Target audience reconciliation | Audience membership vs Target match rate | Task 4 |
| Responsys send reconciliation | Campaign Recipients vs files delivered and PET loads | Task 5 |
| Trade offer measurement | Eligible list (from the Insights spoke) vs customers actually sent | Task 3 |
| Campaign measurement | Treatment vs control (Is Control) per campaign | WS1 holdout and strata |
| Analytics and reporting | Amperity-calculated attributes alongside EDP's complex attributes | WS5 |
| Customer Insights spoke | Join between the spoke's customer ID and Amperity's IDs | WS5 discovery |

## Key Considerations

* **Amperity ID churn during Task 2:** moving profile sources from CDH to EDP can change Stitch clusters and Amperity IDs. Consumers that join on source keys (Coles ID, Flybuys ID) aren't affected. Anything keyed on the Amperity ID would break. Monitor churn with Unified Changes during the migration
* **Per-profile rule:** writing back a merged Customer 360 must not lead to golden-ID dedupe downstream. Activation stays per profile
* **Freshness:** writeback is at least one Amperity database run behind. Campaign Recipients is a further run behind. It isn't suitable for real-time use (e.g. RNS, Task 7)
* **Schema changes:** if Amperity changes a column type, the bridge has to be edited, accepted and re-synced. Customer 360 summary attributes vary by tenant configuration, so changes in Amperity can change the shared schema without warning. The data contract and a schema-change check on the landing job cover this
* **Data types:** semi-structured columns (ARRAY, OBJECT, VARIANT, MAP) aren't supported by the bridge unless fully structured. Exclude or flatten them
* **Consent:** Customer Attributes opt-in and contactable flags are derived in Amperity. They are useful for analysis but consent decisions stay with the consent source
* **Deadline:** the writeback isn't on the critical path for the RTCDP decommission (March 17, 2027), but Tasks 4 and 5 rely on it for reconciliation once audiences cut over. Build it early
* **Ownership:** the scope matrix makes this joint. Amperity platform team owns the bridge and the source tables. Data team owns DB_CORE_SHARE_IN_AMPERITY (EDP - Share In), the landing pipeline (DB_CORE_AMPERITY) and the curated tables

## Acceptance Criteria

The writeback is ready when:

* The outbound bridge is configured in Amperity, in sandbox and production
* The share is mounted in Coles Snowflake as DB_CORE_SHARE_IN_AMPERITY (EDP - Share In), and the seven required tables are visible
* The landing job runs automatically after each Amperity run, and loads each table with a load timestamp and run ID
* Row counts in EDP match the shared tables for each load
* Coles IDs and Flybuys IDs in Unified Coalesced match EDP customer keys at an agreed rate
* PII classification and masking are applied before any consumer gets access
* Each table has a documented contract (schema, grain, key, refresh, owner)
* A broken or revoked share, late or failed Amperity run, or failed landing load raises an alert to an owner

## Dependencies

### Required

* Amperity: Bridge for Snowflake enabled, outbound bridge configured, Customer 360 table added to the database, Campaign Recipients populated (needs at least one campaign sent)
* Coles Snowflake admin: create DB_CORE_SHARE_IN_AMPERITY (EDP - Share In) from the share
* Data team: landing pipeline and curated tables in the Unified Customer Data Store (WS5)
* Privacy: classification and approval of the PII columns shared back

### Related

* Task 2: EDP to Amperity data share (the inbound direction; source changes affect Amperity IDs)
* Tasks 3, 4 and 5: consumers of campaign and audience membership
* WS1/WS5: attribute ownership framework (decides which Amperity-calculated attributes come back)

## Open Questions

* Is Amperity Bridge for Snowflake (outbound) enabled on the Coles tenant? Are there volume or frequency limits?
* Are the Coles Snowflake account and Amperity tenant storage in the same cloud and region?
* Does Amperity expose a run timestamp or completion signal the EDP landing job can wait on?
* When does a shared table update relative to the Amperity database run, and are tables replaced or updated in place? Could EDP read partial data mid-refresh? (see Questions for Amperity)
* Are audiences sent as orchestrations (not campaigns) recorded anywhere Amperity can share? If not, how is audience membership written back?
* Which PII columns from Customer 360 and Unified Coalesced does EDP actually need?
* Which Amperity-calculated attributes are in scope, and do any sit outside the seven required tables?
* Proxy_Id has three columns (amperity_id, proxy_id, stitch_job_id). What is its grain (one row per Amperity ID, or one per Amperity ID per Stitch job, i.e. history), what is its key, how often does it refresh, and which use case needs it?
* Is Proxy_Id stable across Stitch runs, and who generates and owns it (Amperity or Coles)? If Amperity generates it, does it still tie Coles to a platform-specific code?
* What history retention does EDP need for the landing tables?
* Should Unified Changes be shared to monitor Amperity ID churn?
* Amperity's docs say Unified Scores shouldn't be used outside the Customer 360 page or sent to downstream workflows. Is sharing it to EDP supported, and for what purpose (Stitch QA only)?
* Is Identity Graph needed alongside Unified Coalesced, given it carries the same crosswalk with fewer columns?
* Do the landing tables go in DB_CORE_AMPERITY (Core Data Tenant)? Which database and schema hold the curated Unified Customer Data Store tables?
* Who owns DB_CORE_SHARE_IN_AMPERITY (EDP - Share In) and approves new tables in the writeback?
* **Workflow triggering (open with Amperity, vendor):** do we run the EDP update on a schedule (assume 4 hrs is enough for the daily workflow and run the Coles pipelines at 07:00, ahead of the 08:00 UTC start), or can the daily workflow trigger it? Current duration is about 3 hrs 15 mins, which leaves limited headroom against a 4 hr assumption. Affects Task 2 as well
* **Writeback validation (open with Amperity, vendor):** does the writeback return anything (such as a metadata table or reconciliation key) that EDP can use to validate the data it receives? Examples: row counts per table, run ID, completion time

## Questions for Amperity

The outbound bridge page doesn't state refresh timing, completion signals or rebuild behaviour. These need an answer from Amperity (Support or the platform team) before the landing job is designed.

**Refresh timing**
1. After Amperity's Customer 360 database run finishes, when do the shared tables show the new data to Coles? Immediately as each table updates, or only after a separate step?
2. Is the outbound bridge a step in a scheduled workflow, or does it run on its own? How do we order it relative to the database run, orchestrations and campaigns?
3. The docs show "Save and sync" and a manual Sync for inbound bridges. Does anything equivalent apply to outbound, and what does it do?
4. Is there a typical or guaranteed run duration for Coles' database? Known so far: the daily workflow starts at 08:00 UTC and takes about 3 hrs 15 mins today. Is that duration expected to grow?

**Rebuild behaviour**
5. On each run, are shared tables replaced, truncated and reloaded, or updated in place?
6. Could Coles read an empty or partial table while a table is being refreshed? Is the swap atomic?
7. Are all tables updated together as one consistent set, or one at a time? Could Customer Attributes be a run ahead of Unified Coalesced?
8. Is there a way for a consumer to read a consistent snapshot across the seven tables?

**Completion signal**
9. Does Amperity expose a run ID, run timestamp or last-updated value per run or per shared table? Where (a table in the share, a metadata table, an API)?
10. Can a small control table (run ID, completion time, row counts) be built in the Customer 360 database and shared, refreshed last, so EDP can wait on it?
11. Is there an API, webhook or notification for database run and workflow completion or failure that could trigger the landing job?

**Failure and lateness**
12. If a database run fails or runs late, what do shared tables show: the previous run's data, or something partial? How is Coles told?
13. If the share is broken or revoked, how does Coles find out, and how is it restored?

**Schema changes**
14. When a column type changes, does the share break until the bridge is edited and accepted? Does the "edit, accept, save and sync" process apply to outbound, and how is Coles told?
15. Customer 360 summary attributes vary by tenant. Does adding or removing an attribute change the shared schema automatically?

**Scope and limits**
16. Is sharing Unified Scores supported, given the guidance that it is for Stitch QA only?
17. Proxy_Id (amperity_id, proxy_id, stitch_job_id): who builds and maintains it, is proxy_id stable across Stitch runs, does the table keep one row per Amperity ID or history per stitch_job_id, and can it be shared like the standard tables? Can stitch_job_id double as the run marker for the landing job (see question 9)?
18. Amperity recommends sharing secure views for inbound data. Does that apply to outbound, or are tables shared directly?
19. Are there volume or frequency limits on the outbound bridge?
20. Who pays for storage and for compute on the outbound share?
21. Confirm the Amperity account and region pair for Coles' Snowflake account, and that the outbound bridge is enabled on the tenant.

**Triggering and validation** (raised with Amperity, awaiting answers)
22. Should the EDP update run on a schedule (assuming 4 hrs is enough for the daily workflow, so the Coles pipelines run at 07:00 ahead of the 08:00 UTC start), or is there a way for the daily workflow to trigger it?
23. Does the writeback return anything that lets EDP validate the data, such as a metadata table or reconciliation key (row counts, run ID, completion time)?

## References

* [Amperity data tables](https://docs.amperity.com/reference/data_tables.html): Customer 360, Customer Attributes, Unified Coalesced, Campaign Recipients, Unified Changes
* [Customer 360 table](https://docs.amperity.com/operator/table_customer_360.html): not created by default; set up from the template
* [Campaign Recipients table](https://docs.amperity.com/operator/table_campaign_recipients.html): updated after the next database run
* [Amperity Bridge for Snowflake](https://docs.amperity.com/operator/bridge_snowflake.html): inbound and outbound secure data sharing, region and data type limits. Doesn't state refresh timing, completion signals or rebuild behaviour for outbound
* [Add an outbound bridge](https://docs.amperity.com/operator/bridge_snowflake.html#add-outbound-bridge): the section of the Snowflake bridge page on configuring the outbound bridge (Amperity to Coles)
* [Amperity Bridge overview](https://docs.amperity.com/reference/bridge.html)
