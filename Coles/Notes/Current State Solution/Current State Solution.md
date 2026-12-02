# Current State Solution Overview

**Status:** Draft, based on discovery to date. Items marked *TBC* need confirmation with system owners.
**Diagram:** Current State Architecture.png (integration path numbers match the table below)

## Purpose

This document records every component in the current MarTech landscape and every known integration path between them. It is the baseline for the future-state and interim-state designs, and for checking that nothing is lost when Adobe RT CDP is decommissioned on March 17, 2027.

---

## 1. Components

### Customer touchpoints

| Component | Platform | Notes |
|---|---|---|
| Supermarket website | AEM, Adobe Launch | Data layer exists (backend vs frontend TBC). Adobe Analytics and Target via legacy at.js |
| Liquorland website | Sitecore, Google Tag Manager | No data layer. Not currently sending events to Adobe RT CDP (TBC) |
| Mobile app | iOS (Swift), Android (Kotlin) | Consolidated app, mainly supermarket, includes liquor. Meta SDK presence TBC |

### Collection and tagging

| Component | Role | Future |
|---|---|---|
| Adobe Web SDK / Mobile SDK | Real-time events to RT CDP (max 10); forwards events to Meta CAPI | **Decommissioned** with RT CDP |
| Meta pixel | Browser-side events to Meta | Stays |
| Adobe Analytics (legacy at.js) | Web analytics | Out of scope, unchanged |
| Adobe Target (legacy at.js) | Personalisation and experimentation | Out of scope, unchanged. Receives audiences |

### Identity

| Component | Role |
|---|---|
| Coles ID | Central customer authentication across all touchpoints. Emits sign-up, registration and profile events |
| Flybuys | External loyalty partner. Data flows into Amperity (route TBC) |
| Amperity golden ID | Stitches Coles ID and Flybuys ID. Not yet written back to EDP |

### Customer data platforms

| Component | Role | Future |
|---|---|---|
| Adobe RT CDP | Real-time audiences, holdout and strata assignment, abandoned cart and browse journeys; feeds Target and Responsys | **Decommissioned** March 17, 2027 |
| Amperity | Identity resolution; audiences for retail and paid media (Facebook, Topsort) | Sole CDP |

### Logic that runs inside Adobe RT CDP today (must be rehomed)

| Logic | Type | Why it matters |
|---|---|---|
| Registered not shopped audience | Real-time | Stops an offer being accepted or shown more than once |
| Holdout groups and strata numbers | Assignment logic | Used for campaign control groups and measurement; continuity decision needed |
| Abandoned cart and browse | Event-driven journeys | Activation channel TBC |
| Attributes calculated in RT CDP | Mixed | List TBC |

### Snowflake data warehouse

| Component | Role | Future |
|---|---|---|
| EDP hub | Enterprise Data Platform | Hosts the Unified Customer Data Store (system of record) |
| CDH spoke | Customer Data Hub (a spoke despite its name); feeds Amperity and RT CDP | **Decommissioned** |
| Customer Insights spoke | Builds trade offer eligible lists | Stays for now; feeds EDP in interim |
| Other spokes | Degraded; data and calculations trapped | Consolidated over time |

### Activation and engagement

| Component | Role | Future |
|---|---|---|
| Responsys | Batched email. FTP staging folder, FTP import folder, Profile Extension Tables. Holds 4 orphaned legacy lists | Replaced by Braze; stays live for orphaned lists |
| Adobe Target | On-site personalisation | Stays; fed by Amperity |
| Meta | Paid social | Stays; fed by Amperity, pixel and new CAPI feed |
| Topsort | Paid media intermediary | Stays |

### Commerce and offers

| Component | Role | Future |
|---|---|---|
| E-Commerce Management Center (HCL Commerce) | Applies trade offers at purchase | Out of scope, unchanged |
| Offer execution system | Receives manually created simple offers | Eagle Eye introduced |

### Enterprise integration

| Component | Status |
|---|---|
| Kafka | Enterprise platform. Not known to carry MarTech events today |
| APIM | No endpoint for event collection yet; to be created |

---

## 2. Integration Paths

**Key:** Auto = automated, Manual = person in the loop, Semi = mixed

| ID | From → To | Mechanism | Mode | Content | Future | Unknowns |
|---|---|---|---|---|---|---|
| IP-01 | Website + app → Adobe RT CDP | Adobe Web / Mobile SDK, streaming | Auto, real-time | Max 10 events (abandoned cart and browse) | **Replace** with event collection tool → APIM → Kafka | Event list, schemas |
| IP-02 | Adobe Web SDK → Meta CAPI | SDK event forwarding (server-side) | Auto | Conversion events | **Replace** before Mar 17, 2027 (see Meta CAPI BRD) | Events sent, event_id, EMQ score |
| IP-03 | Supermarket site → Meta | Meta pixel (browser) | Auto | Conversion and browsing events | Keep | Confirm pixel events and dedup setup |
| IP-04 | Coles ID → Adobe RT CDP | Events | Auto | Sign-up, registration, profile updates | **Replace**: Coles ID → Kafka direct | Payload, mechanism |
| IP-05 | CDH spoke → Adobe RT CDP | Batch file | Auto (TBC) | Customer attributes | **Retire** | Attributes, schedule |
| IP-06 | Peak AI → Adobe RT CDP | Batch file | Auto (TBC) | Customer attributes | **Rehome** (to EDP or Amperity, TBC) | Attributes, schedule, consumers |
| IP-07 | Customer Insights spoke → Adobe RT CDP | Batch file | Manual | Trade offer eligible lists | **Replace**: spoke → EDP → Amperity (automated) | Schema, schedule |
| IP-08 | Customer Insights spoke → HCL Commerce | Batch file | Manual | Trade offer eligible lists | Keep (out of scope) | — |
| IP-09 | Adobe RT CDP → Adobe Target | Native destination | Auto | Audiences | **Replace**: Amperity → Adobe Customer Attributes → Target | Which audiences; customer ID used by at.js |
| IP-10 | Adobe RT CDP → Responsys FTP staging folder | CSV export | Auto | Audiences | **Replace**: Amperity → Responsys, later Braze | Frequency, contents |
| IP-11 | FTP staging → FTP import folder | Download, clean, re-upload | Manual | Cleaned audience | **Retire**; rules move upstream | Cleaning rules, owner |
| IP-12 | FTP import folder → Responsys PET | Responsys import | Auto or manual (TBC) | Audience records | Replaced with Amperity destination | Trigger, PETs, campaigns |
| IP-13 | EDP hub → CDH spoke | Snowflake internal | Auto | Profiles, transactions | **Retire** | — |
| IP-14 | CDH spoke → Amperity | One-way Snowflake-to-Snowflake bridge | Auto | Profiles, all supermarket transactions | Parallel run, then **retire**; replaced by bidirectional EDP bridge | — |
| IP-15 | Flybuys → Amperity | TBC | TBC | Points, redemptions, earning activity | Via EDP (TBC) | Route |
| IP-16 | Amperity → Meta (Facebook) | Native destination | Auto | Audiences | Keep | — |
| IP-17 | Amperity → Topsort | Native destination | Auto | Audiences | Keep | — |
| IP-18 | Manual offers → offer execution system | Manual import | Manual | Simple offers | **Replace** with Eagle Eye | Current offers, process |
| IP-19 | Responsys orphaned lists | Static lists in Responsys | — | 4 legacy customer lists | Rehoming deferred | Contents, usage |

Not shown in the diagram: IP-18 (manual offers), plus Adobe Analytics and Target legacy at.js on the supermarket site (out of scope, unchanged).

---

## 3. Observations

1. **RT CDP is the hub for everything real-time.** The registered not shopped audience, holdout and strata assignment, and abandoned journeys all run there. None of these has a confirmed future home yet. This is the biggest functional risk for March 17, 2027
2. **Manual steps carry undocumented business logic.** IP-07, IP-08 and IP-11 are manual, and IP-11 changes the data. Those rules must be captured before the process is replaced
3. **Two CDPs consume the same CDH data.** IP-05 and IP-14 both draw on CDH, so retiring CDH affects both. The parallel-bridge approach covers Amperity; RT CDP goes with the decommission
4. **The Meta server-side feed is tied to the Adobe licence.** IP-02 stops on March 17, 2027 regardless of other progress
5. **Identity is split.** Coles ID events go to RT CDP, while Coles ID + Flybuys stitching happens in Amperity. The golden ID doesn't reach EDP yet
6. **Unknown routes remain.** The Flybuys route (IP-15), the abandoned cart activation channel, and Peak AI consumers all need confirming

---

## 4. Next Steps

- Confirm each *TBC* with system owners and update this document
- Use this baseline to build the interim-state (March 17, 2027) and target-state integration maps, path by path
- Add an owner and a migration decision (keep, replace, retire, rehome) for every path to the scope matrix
