# Coles MarTech Stack Modernisation: Platform vs Data Team Scope Matrix

## Overview

This document outlines the division of responsibility across all five workstreams between **Platform Teams** (tool-specific implementation teams) and the **Data Team** (Snowflake/data warehouse ownership).

---

## Workstream 1: CDP Consolidation

### Platform: Amperity

| Task | Platform Team (Amperity) | Data Team (Snowflake) |
|------|--------------------------|----------------------|
| Amperity instance configuration and governance | ✓ | |
| Audience creation and segmentation logic | ✓ | |
| Real-time identity resolution and golden ID creation | ✓ | |
| Audience activation rules (send to Braze, etc.) | ✓ | |
| Amperity data lineage and documentation | ✓ | |
| Design and build Snowflake ↔ Amperity bridge (bidirectional) | ✓ | ✓ |
| Customer data ingestion from EDP to Amperity (profiles, attributes) | | ✓ |
| Calculated attributes writeback from Amperity to Snowflake (golden ID, audience membership flags) | ✓ | ✓ |
| Simple attribute calculation (order count, last purchase date) in Amperity | ✓ | |
| **Interim:** Activate spoke-built eligible lists as-is (no eligibility re-derivation) | ✓ | |
| **Target state:** Build trade offer audiences / eligible lists in Amperity | ✓ | |
| Amperity → Responsys destination (PET import), switched to Braze after go-live | ✓ | |
| Amperity → Adobe Target destination via Adobe Customer Attributes (customer ID alignment with at.js) | ✓ | |
| | | |

### Platform: Adobe RT CDP (Decommission)

| Task | Platform Team (Adobe) | Data Team (Snowflake) |
|------|----------------------|----------------------|
| Audit and document all current inbound sources (CDH, Peak AI, Customer Insights spoke, Adobe SDK, Coles ID) | ✓ | ✓ |
| Establish cutover plan for each inbound source | ✓ | ✓ |
| Validate data parity during parallel run (Adobe RT CDP vs Amperity) | ✓ | ✓ |
| Decommission Adobe RT CDP on/after March 17, 2027 | ✓ | |
| Migrate Adobe Target personalisation rules (out of scope for this project; flag for future) | — | — |

### Platform: Data Lake / Snowflake (EDP Hub)

| Task | Platform Team | Data Team (Snowflake) |
|------|---------------|----------------------|
| Design unified customer data store schema (replaces CDH spoke) | | ✓ |
| Build ETL pipelines: inbound sources → unified customer data store | | ✓ |
| Data quality checks and validation | | ✓ |
| Master data management (MDM) and identity resolution (upstream of Amperity) | | ✓ |
| Simple attribute calculation (order count, last purchase date) | | ✓ |
| Complex attribute calculation (propensity, churn, LTV) | | ✓ |
| Manage CDH spoke in parallel during transition | | ✓ |
| Decommission CDH spoke after EDP bridge validated | | ✓ |

### Platform: Customer Insights Spoke

| Task | Platform Team (Customer Insights) | Data Team (Snowflake) |
|------|-----------------------------------|----------------------|
| Audit and document current data sources, products, and dependencies | ✓ | ✓ |
| Design spoke → EDP hub integration (preferred path) OR spoke → Amperity bridge (contingency) | ✓ | ✓ |
| Maintain spoke during transition (dual activation: marketing + e-commerce) | ✓ | |
| Migrate trade offer audiences to EDP hub (future consolidation) | | ✓ |
| Document trade offer eligibility logic and manual Responsys CSV cleaning rules | ✓ | ✓ |
| Land all trade offer input attributes in EDP and make them available to Amperity | | ✓ |
| **Interim:** Keep eligible list creation in the spoke; move manual Responsys cleaning rules upstream into the spoke | ✓ | |
| **Interim:** Build automated spoke → EDP Hub feed for eligible lists (schema, schedule, customer ID join) | ✓ | ✓ |
| **Interim:** Pass eligible lists from EDP to Amperity via the bidirectional bridge | | ✓ |
| Reconcile Amperity audiences against e-commerce eligible lists (if logic is duplicated) | ✓ | ✓ |
| E-commerce management center (HCL Commerce) integration (out of scope) | — | — |

---

## Workstream 2: CEP Uplift

### Platform: Braze

| Task | Platform Team (Braze) | Data Team (Snowflake) |
|------|----------------------|----------------------|
| Braze instance configuration and workspace setup | ✓ | |
| Audience import from Amperity integration (automated) | ✓ | ✓ |
| Campaign template and journey builder setup | ✓ | |
| Preference center and consent management | ✓ | |
| Braze event tracking and custom attributes | ✓ | |
| Performance reporting and dashboards in Braze | ✓ | |
| Braze data export to Snowflake for unified analytics | ✓ | ✓ |

### Platform: Responsys (Decommission)

| Task | Platform Team (Responsys) | Data Team (Snowflake) |
|------|--------------------------|----------------------|
| Maintain Responsys during transition (orphaned record migration) | ✓ | |
| Identify and migrate orphaned customer lists (4 legacy offline lists) post-go-live | ✓ | ✓ |
| Decommission Responsys after orphaned records migrated | ✓ | |

---

## Workstream 3: Event Collection

### Platform: Event Collection Tool (Snowplow or Rudderstack — TBD)

| Task | Platform Team (Event Collection) | Data Team (Snowflake) |
|------|----------------------------------|----------------------|
| Select and procure event collection tool | ✓ | |
| Tool instance configuration and SDK credential management | ✓ | |
| Canonical event schema design (JSON Schema / YAML) — version-controlled repo | ✓ | ✓ |
| Language-specific wrapper libraries (Java for AEM/Sitecore, Swift iOS, Kotlin Android) | ✓ | ✓ |
| SDK implementation in AEM (supermarket website) | ✓ | |
| SDK implementation in Sitecore (Liquorland website) | ✓ | |
| SDK implementation in iOS app | ✓ | |
| SDK implementation in Android app | ✓ | |
| Event forwarding destinations (APIM → Kafka, native Meta CAPI, etc.) | ✓ | ✓ |
| Event validation and testing (schema compliance, payload integrity) | ✓ | ✓ |
| SDK governance: breaking change review process, schema versioning | ✓ | ✓ |

### Platform: APIM / Kafka Infrastructure

| Task | Platform Team (Integrations / API Management) | Data Team (Snowflake) |
|------|----------------------------------------------|----------------------|
| APIM endpoint design and provisioning | ✓ | |
| Kafka topic creation and access control | ✓ | |
| Event routing rules (which events to which destinations) | ✓ | ✓ |
| Monitoring and alerting for APIM and Kafka | ✓ | |

### Platform: Data Layer (Web & Mobile)

| Task | Platform Team (Frontend / Mobile) | Data Team (Snowflake) |
|------|-----------------------------------|----------------------|
| Supermarket (AEM): audit current data layer (backend vs frontend) | ✓ | |
| Supermarket (AEM): build/enhance data layer if needed | ✓ | |
| Liquorland (Sitecore): design and build data layer from scratch | ✓ | |
| iOS app: build/enhance data layer for event capture | ✓ | |
| Android app: build/enhance data layer for event capture | ✓ | |
| Data layer schema definition and documentation | ✓ | ✓ |

### Platform: Meta CAPI Integration

| Task | Platform Team (Event Collection / Paid Social) | Data Team (Snowflake) |
|------|----------------------------------------------|----------------------|
| Meta pixel configuration and deduplication setup | ✓ | |
| Meta CAPI endpoint configuration and event mapping | ✓ | |
| Native Meta SDK integration in iOS and Android apps (if applicable) | ✓ | |
| Validation and parallel run (old Web SDK feed vs new CAPI feed) | ✓ | ✓ |
| Server-side digital receipt events to Meta (future Phase 1b) | | ✓ |
| Meta event performance monitoring and reporting | ✓ | |

---

## Workstream 4: Offer Management

### Platform: Eagle Eye

| Task | Platform Team (Eagle Eye) | Data Team (Snowflake) |
|------|--------------------------|----------------------|
| Eagle Eye instance configuration | ✓ | |
| Offer creation and campaign management | ✓ | |
| Promotion engine setup and rule logic | ✓ | |
| Integration with Amperity for audience eligibility | ✓ | ✓ |
| Integration with e-commerce system for offer presentation at purchase | ✓ | |
| Integration with Braze for offer communication | ✓ | ✓ |
| Offer redemption tracking and event capture | ✓ | ✓ |
| Offer performance reporting | ✓ | |

### Platform: Snowflake (Offer Analytics)

| Task | Platform Team | Data Team (Snowflake) |
|------|---------------|----------------------|
| | | Build offer performance data models |
| | | Track offer exposure, uptake, and redemption |
| | | Attribute offer impact to customer lifetime value |

---

## Workstream 5: Data Uplift

### Platform: Snowflake (EDP Hub & Unified Customer Data Store)

| Task | Platform Team | Data Team (Snowflake) |
|------|---------------|----------------------|
| | | Audit current hub-and-spoke architecture |
| | | Design unified customer data store (replaces CDH spoke) |
| | | ETL: inbound data sources → unified customer data store |
| | | Data quality frameworks and SLAs |
| | | Customer master data (identity, demographics, purchase history) |
| | | Simple attributes (order count, last purchase date, churn risk) |
| | | Complex attributes (propensity models, LTV, segmentation scores) |
| | | Calculated attribute ownership framework (Amperity vs Snowflake) |
| | | Bidirectional bridge: Snowflake → Amperity (profiles, attributes) |
| | | Bidirectional bridge: Amperity → Snowflake (golden ID, audience flags) |
| | | Analytics and reporting data marts |
| | | Decommission CDH spoke after validation |
| | | Data governance, lineage, and metadata management |

---

## Cross-Workstream Dependencies

| Dependency | Owner(s) | Impact |
|------------|---------|--------|
| Canonical event schema finalized | Event Collection + Data Team | Blocks all SDK implementations |
| Data layer complete (Sitecore) | Frontend + Data Layer Team | Blocks Liquorland SDK implementation |
| Snowflake EDP hub design complete | Data Team | Blocks Amperity bridge and CDP consolidation |
| APIM endpoint + Kafka topics provisioned | Integrations | Blocks event routing and Braze/Meta integration |
| Amperity ↔ Snowflake bridge design | Amperity + Data Team | Blocks audience activation to Braze |
| Meta CAPI baseline metrics established | Paid Social + Data Team | Blocks non-degradation validation |
| Braze instance ready for Amperity integration | Braze + Amperity | Blocks CEP uplift go-live |
| Eagle Eye instance + Amperity integration | Eagle Eye + Amperity | Blocks offer management go-live |

---

## Notes

- **Platform Teams** are responsible for tool-specific configuration, implementation, and maintenance.
- **Data Team** is responsible for Snowflake architecture, ETL, data quality, attributes, analytics, and all data-related logic.
- **Shared ownership** (✓ in both columns) indicates dependencies or tight collaboration.
- **Out of scope** items (marked with —) are flagged for future initiatives or other projects.
- This matrix is current as of the design phase; task ownership may shift during build and launch phases.

