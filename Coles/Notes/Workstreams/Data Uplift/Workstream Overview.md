# Workstream 5: Data Uplift

## Summary

Build a Unified Customer Data Store in the Snowflake EDP hub, replace the CDH spoke, and upgrade the Amperity bridge from one-way to bidirectional. Runs in parallel with the tool workstreams and mainly feeds the CDP.

## Teams and SMEs

| Team | Onshore SME | Offshore Architect |
|---|---|---|
| Data team (Snowflake) | TBC | TBC |
| Customer Insights team | TBC | TBC |
| Amperity platform team | TBC | TBC |

## Current State

**Snowflake hub-and-spoke:**
- The hub is the Enterprise Data Platform (EDP)
- Many spokes have degraded. Data is loaded straight into spokes without returning to the hub, and calculations done in spokes never come back
- The result is heavy fragmentation inside the warehouse

**Current feed to Amperity:**
- EDP hub → Customer Data Hub (CDH) spoke. Despite the name, CDH is a spoke, not a hub
- Views in CDH are sent over a secure, one-way Snowflake-to-Snowflake bridge into Amperity's Snowflake instance
- Amperity reads from that instance

**Customer Insights spoke:**
- Owned by the Customer Insights team
- Builds trade offer eligible lists
- Its inputs, data products and schemas are largely unknown

**Orphaned customer records:**
- Four customer lists in Responsys from legacy systems that are now offline
- Still used for marketing
- Need a new home before Responsys is decommissioned (decision deferred)

## Future State

- A **Unified Customer Data Store** in EDP becomes the system of record for customer data
- The CDH spoke is decommissioned
- **Bidirectional bridge** between EDP and Amperity:
  - **EDP → Amperity:** profiles, transactions, pre-calculated (complex) attributes, trade offer eligible lists (interim)
  - **Amperity → EDP:** golden ID, Amperity-calculated attributes, campaign and audience membership flags
- Complex attributes (propensity, churn, LTV) are calculated in Snowflake
- Likely home for holdout group and strata assignment (pending the Workstream 1 decision)

## Scope

- Design and build the Unified Customer Data Store
- Move CDH contents back into EDP
- Upgrade the bridge from one-way to bidirectional
- Golden ID and attribute writeback from Amperity
- **Interim:** automated Customer Insights spoke → EDP feed of trade offer eligible lists
- Attribute ownership framework (with Workstream 1)
- Decommission the CDH spoke after the EDP bridge is validated

## Transition

- The CDH bridge and the new EDP bridge run in parallel during migration
- The CDH bridge and spoke are switched off once the EDP bridge is validated

## Out of Scope (Deferred)

- Rehoming the orphaned Responsys records
- Full consolidation of the Customer Insights spoke into EDP. This is the long-term goal, scheduled after March 2027

## Discovery Questions

- How will the bidirectional bridge and golden ID writeback be configured, and what are the volume and frequency limits?
- What schema and schedule should the spoke → EDP eligible list feed use?
- Does the spoke's customer ID join cleanly to Amperity's golden ID?
- Which attributes are currently calculated where, and which should move?
- What exactly does CDH contain today, and what consumes it besides Amperity and RT CDP?
