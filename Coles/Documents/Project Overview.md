# Coles MarTech Stack Modernisation: Project Overview

## Purpose

Coles is modernising its enterprise MarTech stack, which has largely stayed unchanged for several years. The programme consolidates legacy systems, uplifts the core marketing platforms, and centralises fragmented customer data into one modern ecosystem.

- **Duration:** 12 months, starting with a 4-month design phase that covers all workstreams at once
- **Hard deadline:** Adobe RT CDP licence renewal on **March 17, 2027**. Adobe RT CDP and the Adobe Web SDK must be decommissioned by this date
- **Note:** The deadline applies to the Adobe RT CDP decommission, not to the full Amperity uplift, which can continue after March

## Business Driver: Coles Plus Transformation

The programme exists to enable **Coles Plus Transformation**.

**Coles Plus today:**
- Paid membership subscription
- Benefits: free delivery on online orders, priority click-and-collect queue

**Coles Plus Transformation (new):**
- Adds **value-based offers** to the membership
- Offer types: dollars-off specific products, spend-ladder offers (e.g. spend $300 in a month → $30 off the next shop), category promotions
- Goal: higher customer lifetime value through personalised, data-driven offers
- Sits alongside the existing Flybuys points-based loyalty programme

**Why the stack must change:** The current stack can't support the data speed, personalisation and offer execution this needs.

| Need | Enabled by |
|---|---|
| Capture behaviour (browsing, cart abandonment, purchases) to trigger timely offers | Event collection (Snowplow or Rudderstack) |
| Single view of the customer across Coles and Flybuys | EDP + Amperity |
| Spend-ladder logic, offer eligibility, offer delivery across channels | Eagle Eye |
| Deliver offers by email, push and in-app at the right moment | Braze |

## Loyalty Context

- Flybuys is run by an external partner. It is points-based, with points earned and redeemed across multiple vendors
- Flybuys data (points balance, redemption history, earning activity) already flows into Coles systems and into Amperity
- Amperity already stitches Coles ID and Flybuys ID into a golden customer ID. This is a consolidation, not a greenfield CDP build

## Customer Touchpoints

| Touchpoint | Platform | Tag management | Data layer |
|---|---|---|---|
| Supermarket website | AEM | Adobe Launch | Exists (backend vs frontend unknown) |
| Liquorland website | Sitecore | Google Tag Manager | None, must be built |
| Mobile app (consolidated, mainly supermarket, includes liquor) | iOS (Swift), Android (Kotlin) | n/a | To be confirmed |

Current communications are batched through Responsys.

## Stack Summary

| Capability | Current | Future |
|---|---|---|
| CDP | Adobe RT CDP + Amperity (both running) | Amperity only |
| CEP | Responsys | Braze |
| Event collection | Adobe SDK | Snowplow or Rudderstack (decision pending) |
| Offer management | Simple offers created manually and imported into the offer execution system | Eagle Eye |
| Data | Fragmented Snowflake hub-and-spoke | Unified Customer Data Store in Snowflake (EDP) |

## Architecture Principles

- **Snowflake EDP is the system of record.** It is the single source of truth for customer data, analytics and reporting
- **Amperity is the system of action.** It is used for audience creation and activation
- **Attribute split:** Simple attributes (order count, last purchase date) are calculated in Amperity. Complex attributes (propensity, churn, LTV) are calculated in Snowflake
- **Bidirectional EDP ↔ Amperity bridge:** Profiles and attributes flow in. Golden ID, Amperity-calculated attributes and audience membership flow back
- **Kafka first:** External events go through the event collection tool → APIM → Kafka. Internal events go straight to Kafka, to keep event collection licence costs down

## Key People

| Name | Organisation | Role on Coles |
| --- | --- | --- |
| Rajan Kumar | Accenture | Client Lead |
| Luke Higgins | Accenture | Lead Enterprise Architect |
| Ronnie | Accenture | Project Lead |
| David Grinberg | Accenture | Lead Architect |
| Natalia | Accenture | Project Delivery Manager |
| Sam Cross | Accenture | Stream Lead - Event Collection |
| Moumita | Accenture | Stream Lead - RTCDP Decom/CDP Uplift |
| Heath | Accenture | Stream Lead - Data |
| Thomas | Accenture | Stream Lead - CEP |
| Sheena | Coles | Project Lead |
| Katia | Coles | Project Delivery Manager |
| Oakley | Coles | Business Owner |
| Mitch | Coles |   |
| Julia Chan | Coles | Lead Architect |

## Workstreams

| # | Workstream | Summary | File |
|---|---|---|---|
| 1 | CDP Consolidation | Decommission Adobe RT CDP and consolidate into Amperity | 01_WS1_CDP_Consolidation.md |
| 2 | CEP Uplift | Replace Responsys with Braze | 02_WS2_CEP_Uplift.md |
| 3 | Event Collection | Replace the Adobe SDK with Snowplow or Rudderstack; Meta CAPI is Phase 1 | 03_WS3_Event_Collection.md |
| 4 | Offer Management | Greenfield Eagle Eye implementation | 04_WS4_Offer_Management.md |
| 5 | Data Uplift | Unified Customer Data Store in EDP, bidirectional Amperity bridge | 05_WS5_Data_Uplift.md |

Supporting documents:
- **Current_State_Solution_Overview.md:** every current component and integration path
- **Meta CAPI BRD.md:** business requirements for the Meta CAPI replacement
- **Platform vs Data Team Scope Matrix.md:** who does what across platform and data teams
- **Discovery_Questions_Jira.csv:** open questions for Jira import

## Key Integration Points (Future)

- **Amperity ↔ EDP:** customer data in; golden ID, attributes and audience membership back
- **Amperity → Braze:** customer profiles and segments
- **Amperity → Adobe Target:** audiences via Adobe Customer Attributes
- **Amperity → Eagle Eye:** customer identity and attributes for offers
- **Eagle Eye → Braze:** offers for delivery
- **Event collection → Kafka → downstream:** interaction data to Snowflake, Braze and others

## Critical Dates and Constraints

- **March 17, 2027:** Adobe RT CDP and Adobe Web SDK decommissioned
- **Design phase:** 4 months, all workstreams in parallel
- **Holiday period:** Code and release freezes expected over Christmas (dates TBC)

## Cross-Workstream Open Items

- Event collection tool decision (Snowplow vs Rudderstack)
- Attribute ownership framework (Amperity vs Snowflake)
- Where real-time audiences live after Adobe RT CDP (registered not shopped, holdout assignment for new customers)
- Orphaned Responsys customer records: rehoming plan (deferred until after Braze go-live)
- Holiday freeze dates
- Project management layer (dependencies, deliverables, timelines) to be added later
