# Workstream 1: CDP Consolidation

## Summary

Consolidate the two running CDPs (Adobe RT CDP and Amperity) into Amperity, and decommission Adobe RT CDP by **March 17, 2027**. Amperity is already operational, so this is a consolidation, not a greenfield build.

## Teams and SMEs

| Team | Onshore SME | Offshore Architect |
|---|---|---|
| Amperity platform team | TBC | TBC |
| Adobe platform team (RT CDP, Target) | TBC | TBC |
| Data team (Snowflake) | TBC | TBC |
| Customer Insights team | TBC | TBC |
| Responsys team | TBC | TBC |
| Paid Social team | TBC | TBC |
| Coles ID platform team | TBC | TBC |
| CLC team | TBC | TBC |

## Current State

- Two CDPs run in parallel: Adobe Real-Time CDP (RT CDP) and Amperity
- Event collection uses the Adobe SDK, which is part of the RT CDP licence
- Amperity already stitches Coles ID and Flybuys ID into a golden customer ID. The identity graph is proven, and Flybuys data already enriches Amperity profiles
- RT CDP currently also runs real-time logic that has to be rehomed: the registered not shopped audience, and holdout group and strata number assignment (see the dedicated sections below)

## Future State

- Amperity is the only CDP
- Adobe RT CDP decommissioned by March 17, 2027
- Amperity is fed from the Unified Customer Data Store (EDP) over a bidirectional Snowflake-to-Snowflake bridge
- Amperity's golden ID, calculated attributes and audience membership are written back to EDP

## Scope

- Consolidate RT CDP data sources and destinations into Amperity
- Set up the new EDP → Amperity flow over the bidirectional bridge (built jointly with Workstream 5)
- Golden ID writeback from Amperity to EDP
- Rehome RT CDP's real-time logic (registered not shopped, holdout groups and strata)
- Replace the manual RT CDP → Responsys process with automated Amperity destinations
- Decommission Adobe RT CDP, and Adobe Journey Optimizer (AJO) with it (same contract)

## Out of Scope

- CEP replacement (Workstream 2)
- Event collection tool replacement (Workstream 3)
- The Customer Insights spoke → E-Commerce Management Center (HCL Commerce) path, which stays as-is

---

## Adobe RT CDP: Detailed Current State

### Inbound sources

| # | Source | Type | Content | Unknowns |
|---|---|---|---|---|
| 1 | Adobe SDK (web and mobile) | Real-time stream | Max 10 configured events; used for abandoned cart and abandoned browse journeys | Specific events and schemas |
| 2 | Coles ID | Event-based | Sign-up, registration, profile updates | Payload, delivery mechanism |
| 3 | CDH spoke (Snowflake) | Batch file import | Customer attributes | Attributes, generation process, schedule |
| 4 | Peak AI | Batch file import | Customer attributes | Attributes, generation process, schedule |
| 5 | Customer Insights spoke (Snowflake) | Manual batch file import | Trade offer audiences built by the Customer Insights team | Data ingestions, data products, definitions, schedule |

The trade offer audiences (source 5) are also manually imported into the E-Commerce Management Center (HCL Commerce), which applies the offer at purchase time. That path is out of scope.

### Logic running inside RT CDP

- **Registered not shopped:** real-time audience (see below)
- **Holdout groups and strata numbering:** calculated in RT CDP (see below)
- **Abandoned cart and browse:** AJO journeys driven by the SDK event stream. The business has agreed to switch them off until Braze is available, so they are not migrated for the decommission
- **AJO:** decommissioned alongside RT CDP (same contract). The three known AJO journeys are Abandon Cart, Abandon Browse and Strata number calculation. Only the strata number process must be migrated

### Outbound destinations

**1. Adobe Target**
- Automated
- Personalisation and experimentation on the websites and apps

**2. Responsys**
- Semi-automated: the export is automated, but the cleaning and re-upload are manual
- Process:
  1. RT CDP exports the audience as a CSV to a staging folder on the Responsys FTP (automated)
  2. The file is manually retrieved from the staging folder
  3. The file is manually cleaned and updated (filters and other transformations)
  4. The updated file is manually uploaded to a second Responsys FTP folder
  5. The file is imported from that folder into a Responsys Profile Extension Table (PET)
- **Key risk:** The cleaning rules in step 3 are undocumented business logic. They must be captured and rebuilt, or they'll be lost when the process is replaced
- **Future:** Replaced by automated Amperity destinations to Responsys, then Braze
- **Unknown:** Frequency, owner, CSV contents, cleaning rules, and whether the PET import is scheduled or manually triggered

---

## Amperity: Current and Future State

### Current
- **Inbound:** CDH spoke → one-way Snowflake-to-Snowflake bridge → Amperity's Snowflake instance. Includes customer profiles and all supermarket transactions (online and offline). No other known sources
- **Outbound:** Facebook (automated) and Topsort (paid media intermediary, automated)
- Amperity is currently the main tool for selecting audiences for retail and paid media

### Future
- **Inbound:** New bidirectional bridge from EDP / Unified Customer Data Store
- **Outbound:**
  - Facebook: unchanged
  - Topsort: unchanged
  - Adobe Target (new): via Adobe Customer Attributes
  - Responsys (new): automated, replacing the manual CSV process
  - Braze (later): once Braze replaces Responsys
  - EDP writeback (new): golden ID, calculated attributes, audience membership

### Transition: parallel bridges

```
INTERIM
CDH Spoke  ──(one-way)───────→ Amperity Snowflake → Amperity CDP
EDP Hub    ←─(bidirectional)─→ Amperity Snowflake   (golden ID returns to EDP)

FINAL
EDP Hub / Unified Customer Data Store ←─(bidirectional)─→ Amperity Snowflake → Amperity CDP
```

- The CDH bridge stays as-is while the EDP bridge is built and validated
- After validation, the CDH bridge and CDH spoke are decommissioned (Workstream 5)

---

## Hybrid Architecture Approach

- **Snowflake EDP = system of record.** All customer data is centralised in the Unified Customer Data Store. Analytics and reporting read from the warehouse
- **Amperity = system of action.** Used for audience creation and activation, using enriched data from EDP

**Attribute calculation:**
1. **Simple attributes in Amperity:** order count, last purchase date, total spend, category affinity
2. **Complex attributes in Snowflake:** propensity, churn, LTV, cohort analysis, anything needing statistical modelling or ML

**Bridge flows:**
- **EDP → Amperity:** profiles, transaction history, pre-calculated attributes
- **Amperity → EDP:** Amperity-calculated attributes, golden ID, campaign and audience membership flags

**Design tasks for the CDP lead with data engineering and analytics:**
1. Define attribute ownership (Amperity vs Snowflake)
2. Document data lineage for each attribute
3. Set refresh cadence for each system
4. Confirm with Amperity that bidirectional writeback is supported and performant

---

## Trade Offer Audiences

### Current challenge

The Customer Insights team builds trade offer audiences in its own Snowflake spoke. The spoke's data ingestions, data products and schemas are largely unknown, so moving or rebuilding that logic before March 2027 is risky.

**Two activation paths, both manual today:**
1. **Marketing:** spoke → manual import → RT CDP → Responsys (email) and Adobe Target
2. **E-commerce:** spoke → manual import → E-Commerce Management Center (HCL Commerce) → offer applied at purchase. **Out of scope, unchanged**

### Interim state (recommended for March 17, 2027)

Only the delivery path changes. Eligibility is still decided in the spoke.

- Eligible lists are still created in the Customer Insights spoke (no change to logic or ownership)
- The manual upload to HCL Commerce continues unchanged
- The manual import into RT CDP is replaced by an automated feed: spoke → EDP Hub → Amperity over the bidirectional bridge
- Amperity treats the eligible list as an input (e.g. an eligibility flag per customer) and activates it as-is, without recalculating eligibility
- Amperity sends the lists to Responsys (PETs) and Adobe Target (via Adobe Customer Attributes)

```
Customer Insights spoke (eligibility logic stays here)
   ├─(manual, unchanged)──→ E-Commerce Management Center (HCL Commerce)
   └─(automated)──→ EDP Hub ─(bidirectional bridge)─→ Amperity
                                                       ├─→ Responsys (PET)
                                                       └─→ Adobe Customer Attributes → Adobe Target
```

**Why this is lower risk:**
- Eligibility is defined in one place for both paths, so they can't drift apart
- Relies on the EDP bridge, which is already being built, rather than a logic rebuild
- Removes both manual handoffs on the marketing path

**Contingency:** If routing the spoke through the EDP Hub proves too complex in the design window, a direct spoke → Amperity bridge can be used instead. This is temporary, not the target architecture. The go/no-go decision is made in design, based on:
- what feeds the spoke
- its data products and logic
- the risk of moving it
- a timeline estimate

**Open issues:**
- **Manual Responsys cleaning rules:** must move upstream into the spoke's list creation (preferred) or into Amperity as simple filters. Must be documented either way
- **Spoke → EDP feed:** needs a schema (customer ID, offer ID, eligibility dates, campaign attributes) and a schedule that meets campaign lead times
- **Identity:** the spoke's customer ID must join cleanly to Amperity's golden ID
- **Adobe Target ID alignment:** the ID Amperity sends via Customer Attributes must match the customer ID that Target's legacy at.js sets for logged-in customers
- **Responsys PET mechanism:** file drop plus scheduled Connect import, or API. Needs vendor confirmation

### Target state (post-decommission)

Amperity holds all data and attributes needed to build trade offer audiences and eligible lists itself, and activates them through automated destinations.

```
Customer Insights data ─→ EDP Hub ─→ Amperity (eligibility logic built here)
Amperity ─→ Responsys (PET), later Braze
         ─→ Adobe Customer Attributes ─→ Adobe Target
```

**What has to be true:**
1. Every eligibility input (spoke logic and manual cleaning) is available in Amperity
2. The rules are documented and rebuilt as Amperity segment logic
3. Responsys PET delivery is confirmed
4. Adobe Target customer IDs line up
5. The Responsys destination is swapped for Braze later, with no change to audience logic

**Key risk: eligibility defined in two places.** The e-commerce path keeps using the spoke. If marketing eligibility is rebuilt in Amperity, the two can drift apart, and a customer could be emailed an offer that checkout then won't honour. Options:
- Keep the spoke as the single source of eligibility and pass its output to Amperity as an attribute
- Rebuild in Amperity and reconcile regularly against the e-commerce list
- Align with Eagle Eye design (Workstream 4), which may own offer eligibility long term

---

## Registered Not Shopped (Real-Time Audience)

### Current state

- A **real-time audience in Adobe RT CDP**
- Contains customers who have **registered** (have a Coles ID) but **have not yet shopped**
- Used to show these customers an offer to encourage their first shop
- **Why it has to be real-time:**
  - So a customer **can't accept the offer more than once**
  - So the offer **isn't shown again** once it's been seen or used
- Likely signals: Coles ID registration events (already flowing into RT CDP) and a first-purchase signal (source unconfirmed)

### Why this matters for the decommission

This is real-time logic, and RT CDP is the only platform doing it today. The current future-state design moves audiences to Amperity and activates them through mostly batch destinations (Adobe Customer Attributes, Responsys). A batch refresh would leave a window where a customer who has just shopped or redeemed is still in the audience. That is exactly what the current design prevents.

### Key decision: where does this audience live after RT CDP?

| Option | Notes |
|---|---|
| Amperity real-time capability | Confirm with Amperity what real-time segmentation and activation it supports, and the latency |
| Braze | Can segment and trigger off real-time events (registration, purchase). Fits if the offer is delivered by email, push, in-app or content cards. Braze isn't live until Workstream 2 delivers |
| Adobe Target | Target stays (legacy at.js). Could hold the logic if fed real-time registration and purchase signals |
| Eagle Eye / HCL Commerce | "Can't accept more than once" is better enforced at redemption (single-use offer) than by audience freshness. Doesn't solve "don't show again" on its own |

**Likely shape:** Enforce single use at redemption, and use a real-time audience only to suppress display. That splits one hard real-time requirement into two easier ones. To be confirmed in design.

**Timing risk:** If the chosen home depends on Braze or Eagle Eye, and either isn't live by March 17, 2027, an interim home is needed.

### Discovery questions

- Where is the offer displayed today (web, app, email, Target)? Which channel shows it?
- What are the exact audience rules (registration window, which purchase channels count as "shopped")?
- Where does the "has shopped" signal come from today, and how fast does it reach RT CDP?
- How is "offer accepted" or "offer seen" captured, and how does it remove the customer from the audience?
- Is single use also enforced at redemption (HCL Commerce or the offer execution system), or only by the audience?
- What is the acceptable latency between a purchase or redemption and the customer leaving the audience?
- What volumes are involved (registrations per day)?

---

## Holdout Groups and Strata Numbering

### Current state

- **Holdout groups** (control groups excluded from campaigns, for measuring incrementality) and **strata numbers** (customer stratification for testing and campaign design) are **calculated by an Adobe Journey Optimizer (AJO) journey**: when a new profile arrives in RT CDP, it drops into the journey, which creates and assigns the strata number (see Task 10)
- These assignments are used across campaigns and measurement, so they must keep working through and after the decommission
- **AJO is decommissioned with RT CDP, so the strata number migration is mandatory** for the decommission. It is the only AJO journey that must be migrated (Abandon Cart and Abandon Browse are paused until Braze)
- Exact method (hash, random, rules), refresh logic and consumers are unknown

### Key decisions (resolve early in design)

**Decision 1: Do we need continuity with RT CDP's assignments?**

- Should existing customers keep their current holdout group and strata number, or can assignments be reset?
- **This is an architecture decision.** The answer changes the design:
  - **Keep continuity:** Needs a data migration of current assignments, a mapping into the new system, and probably a parallel run where both systems assign in sync and are reconciled
  - **Reset:** Simpler, with no migration. But it breaks comparability with in-flight tests and historical measurement, so it needs a business cut-over date
- **The migration mechanics are not part of the architecture.** If continuity is required, how the data moves (extract, load, validate, cutover) goes in a separate migration playbook during execution. The architecture only needs to allow for it

**Decision 2: Where are assignments calculated in future: Amperity or Snowflake?**

**Current lean: Snowflake**, pending discovery.
- Holdout and strata assignments are deterministic and stable. Once a customer is in stratum 3, they stay there. They behave like foundational customer attributes, not reactive audiences
- That fits the hybrid principle: calculate once in the system of record (Snowflake), push to Amperity for use in activation, and keep a single version for measurement and reporting
- Amperity's strength is real-time audience evaluation and activation, which these assignments don't obviously need

**What would change the lean:** If new customers (anonymous or just registered) must be assigned immediately, before their first campaign exposure, a nightly Snowflake batch leaves a gap. During that gap, new customers have no holdout group and could be messaged when they should be held out. Options then include:
- assigning in Amperity
- a deterministic hash on the customer ID, so any system can calculate the same group instantly
- excluding unassigned customers from campaigns until the next batch

**Also to confirm:** RT CDP can hold anonymous profiles. Snowflake and Amperity mainly hold known customers. If anonymous visitors are assigned today, that capability needs a new home.

### Discovery questions

- Do new customers (anonymous or just registered) need a holdout group and strata number immediately, or is a daily batch acceptable? (To ask business owners. Decides Amperity vs Snowflake)
- Do existing assignments need to be preserved after RT CDP is decommissioned, or can they be reset? If reset, when?
- How are holdout groups and strata numbers calculated today (hash, random, rules)? Are they ever reassigned?
- Which campaigns, channels and measurement reports use them?
- Are anonymous profiles assigned today?
- Are there in-flight tests that would be affected by a change in assignment?
- Are there any AJO journeys beyond the three known (Abandon Cart, Abandon Browse, Strata number calculation)?
- Have Abandon Cart and Abandon Browse been switched off, by when, and who signed off the pause until Braze?

---

## Other Discovery Questions

**Attributes:**
- What attributes are calculated in RT CDP today?
- Which are simple (counts, dates) and which are complex (propensity, churn)?
- Are there warehouse attributes (propensity, cohorts) that don't currently flow into RT CDP?
- What is the refresh frequency of each attribute type?

**Bridge:**
- Does Amperity support a bidirectional Snowflake bridge? What are the writeback volume and frequency limits?

**Customer Insights spoke:**
- What data sources feed it?
- What data products and SQL/logic build the trade offer audiences?
- What are the frequency and volume of exports?
- What other downstream systems depend on it?
- Who owns it, and can they commit to documenting it during the project?
