# Task 2: EDP to Amperity Data Share

## Purpose

This task outlines the new secure data share from the Enterprise Data Platform (EDP) to Amperity. It replaces the current share from the Customer Data Hub (CDH) spoke.

**Rule from now on:** any new data requirement for Amperity flows through the EDP share. Nothing new is added to the CDH share.

* **Interim state:** the CDH share and the EDP share run side by side
* **Target state:** everything in CDH that isn't already in EDP is migrated to EDP. Amperity reads only from the EDP share, and the CDH share is disconnected

This is the inbound direction (Coles → Amperity). The return direction (Amperity → EDP) is covered in Task 1.

New data requirements already identified in other tasks:
* Task 3: Trade offer eligible lists (from the Insights Spoke, via a temp table in EDP)
* Task 6: PeakAI recommender output
* Task 7: Registered not shopped attributes (Coles ID registration date, lifetime orders across all channels)
* Task 8: Order number in transaction data (shared event_id for Meta CAPI, if Option B is chosen)

## Architecture

### Current Architecture

#### Platforms

* Snowflake (Coles)
  * Enterprise Data Platform (EDP)
  * Customer Data Hub (CDH), acting as a spoke
  * CDH share database (views only)
    * CDH - Share Out
* Amperity
  * Snowflake (Amperity)
    * DB - Share In
  * Amperity Platform

#### Process

* EDP (hub) feeds CDH (spoke)
* The CDH share database is a set of views reading off CDH (customer profiles and transactions, online and offline)
* A secure data share connects the CDH share database to Amperity's Snowflake account
* Amperity reads from its inbound share database into the Amperity Platform
* This is a one-way bridge. Nothing comes back from Amperity

### Target Architecture

#### Platforms

* Snowflake (Coles)
  * Enterprise Data Platform (EDP), including the Unified Customer Data Store (WS5)
  * EDP share databases
    * EDP - Share Out (this task)
    * EDP - Share In (Task 1)
* Amperity
  * Snowflake (Amperity)
    * DB - Share In
    * DB - Share Out (Task 1)
  * Amperity Platform

#### Process

* All customer data Amperity needs is held in EDP: profiles, transactions, pre-calculated attributes and audience inputs
* The EDP Share Out database exposes this data as secure views
* A secure data share connects EDP Share Out to Amperity's Snowflake account
* Amperity reads from its inbound share database into the Amperity Platform
* The CDH share is disconnected. CDH is decommissioned under WS5

```
EDP ──→ EDP - Share Out ──(secure data share)──→ Amperity DB - Share In ──→ Amperity Platform
EDP ←── EDP - Share In  ←─(secure data share)─── Amperity DB - Share Out   (Task 1)
```

### Interim Architecture

#### Platforms

* Snowflake (Coles)
  * Enterprise Data Platform (EDP)
  * Customer Data Hub (CDH), acting as a spoke
  * CDH share database
    * CDH - Share Out
  * EDP share databases
    * EDP - Share Out
    * EDP - Share In (Task 1)
* Amperity
  * Snowflake (Amperity)
    * DB - Share In
    * DB - Share Out (Task 1)
  * Amperity Platform

#### Process

* The CDH share keeps running unchanged. Existing Amperity feeds (profiles and transactions) are not touched on day one
* The new EDP share is created alongside it
* All new data requirements (Tasks 3, 5, 6 and 7) go through the EDP share only
* CDH objects are moved over one at a time (see Migration Approach). Each object comes from **one** share at a time, so Amperity never ingests the same data twice
* Once every object is served from EDP and validated, the CDH share is disconnected

```
INTERIM
CDH ──→ CDH - Share Out ──(secure share)──→ Amperity (existing objects, until migrated)
EDP ──→ EDP - Share Out ──(secure share)──→ Amperity (new requirements and migrated objects)

TARGET
EDP ──→ EDP - Share Out ──(secure share)──→ Amperity (everything)
```

## Share Design

| Item | Proposal | To confirm |
|---|---|---|
| Provider | Coles Snowflake account, EDP Share Out database | Owner of the share database (Data Platform team) |
| Consumer | Amperity's Snowflake account | Amperity account locator, cloud and region |
| Objects | Secure views only, no direct table grants | Naming convention, schema per domain |
| Schemas | Split by domain, e.g. `customer`, `transaction`, `attribute`, `audience_input` | Agreed with Amperity and the Data team |
| Contract | Each view has a documented schema, primary key, customer key, refresh time and owner | Where the data contract is held |
| Customer key | The same customer keys used today in the CDH share (Coles ID, Flybuys ID) | That keys match exactly between CDH and EDP versions |
| Freshness | The share is live (no copy). Freshness = EDP refresh time + Amperity ingest schedule | Amperity ingest schedule per object |
| Access control | Least privilege. Row filtering and masking policies applied in the views | PII classification per column, consent filtering |

**How the Amperity side works:** Snowflake mounts each inbound share as its own read-only database in the consumer account. The EDP share will appear in Amperity's account as a separate database from the CDH share. Amperity then needs a source configured for each, or a view layer over both. Confirm the approach with Amperity.

**Cross-region:** a direct share only works when both accounts are in the same cloud and region. If Amperity's Snowflake account is elsewhere, the share needs a listing with cross-cloud auto-fulfilment, or database replication. This affects cost and freshness, so confirm early.

## Data Governance

Adding data to the EDP share follows one process, so the share doesn't become a second CDH:

1. Request: the consuming task or team states the use case and the data needed
2. Source check: the data must exist in EDP. If it only exists in CDH or another spoke, it's migrated to EDP first (or, for interim audience inputs, landed in an EDP temp table as per Task 3)
3. Privacy: column-level PII classification and consent rules confirmed before the view is shared
4. Contract: schema, key, refresh time and owner documented
5. Build: secure view in EDP Share Out
6. Amperity: source configured and ingested, then validated

## Migration Approach (CDH → EDP)

For each object in the CDH share:

1. **Inventory:** list every view in the CDH share, its upstream lineage in CDH, its refresh schedule and its other consumers (besides Amperity)
2. **Classify:**
   * **Already in EDP:** build the equivalent view in EDP Share Out
   * **CDH only:** migrate the data product (and its logic) into EDP, under the WS5 Unified Customer Data Store design
   * **Not needed:** retire it. Confirm Amperity doesn't use it
3. **Keep the contract:** where possible, the EDP view keeps the same name, columns and data types as the CDH view, to minimise rework in Amperity
4. **Validate in parallel:** load the EDP version into an Amperity sandbox and compare it with the CDH version (see Cutover Criteria)
5. **Switch:** re-point the Amperity production source from the CDH object to the EDP object
6. **Remove:** drop the object from the CDH share
7. **Disconnect:** once the CDH share is empty, revoke the share. CDH decommission continues under WS5

Suggested order: low-risk objects and new requirements first, customer profiles last, because profiles drive identity resolution.

## Key Considerations

* **Identity resolution:** profiles and identifiers drive Amperity Stitch. A change in source (even small differences in formatting, nulls or deduplication) can change clusters and Amperity IDs. That affects the golden ID writeback (Task 1) and every downstream audience. Compare Stitch output in a sandbox before switching profiles
* **No double ingestion:** if the same profiles or transactions arrive from both shares at once, Amperity will treat them as separate records. Each object must have exactly one live source
* **Hidden CDH logic:** CDH views may hold business logic (filters, derivations, joins) that isn't documented. It must be found during inventory and rebuilt in EDP, or it's lost
* **Other CDH consumers:** CDH may serve consumers other than Amperity (e.g. Peak.AI today, Task 6). Disconnecting the Amperity share doesn't decommission CDH, but the migration must not break them
* **Deadline:** new requirements for the RTCDP decommission (March 17, 2027) depend on the EDP share being live first. The share itself is quick to set up. Migrating CDH content is the long part and can continue after March 2027 if needed
* **Cost:** with a direct share, Amperity pays the compute to query the data and Coles pays for storage. Replication (if cross-region) adds cost on the Coles side
* **Performance:** complex secure views can be slow to query at Amperity's ingest volumes. Materialise heavy logic in EDP tables and keep the shared views simple

## Cutover Criteria

For each object, before the CDH version is removed:

* Row counts match within an agreed tolerance for the same snapshot
* Customer key coverage matches (same keys present, same formats)
* Column-level checks match (null rates, distinct counts, sums on key measures)
* For profile objects: Stitch output in the sandbox matches production within an agreed tolerance (cluster counts, Amperity ID churn)
* Downstream audiences built on the object have the same membership within tolerance
* Freshness meets the agreed schedule

Before the CDH share is disconnected:

* Every CDH object is migrated, retired or confirmed as not used
* Amperity production reads nothing from the CDH share database

## Dependencies

* WS5: Unified Customer Data Store design in EDP, and CDH migration
* Coles Snowflake admin: create the EDP Share Out database and the share
* Amperity: accept the share, configure sources, provide a sandbox for parallel validation
* Task 1: Amperity writeback (the return share, set up alongside this one)
* Tasks 3, 5, 6 and 7: new data requirements
* Privacy: classification and approval of shared columns

## Open Questions

* What is Amperity's Snowflake account cloud and region? Is it the same as Coles'?
* What exactly is in the CDH share today (views, columns, volumes, refresh)?
* Which CDH views contain logic that doesn't exist in EDP?
* What else consumes CDH besides Amperity and RTCDP?
* Can Amperity ingest the same domain from two share databases during the interim, and how does it switch sources per object?
* Should the EDP views keep the CDH contract exactly, or is this the time to redesign the schema?
* Who owns the EDP Share Out database and approves new objects?
* What refresh schedule does each new requirement need (e.g. trade offer lists against campaign lead times)?
