# Task 5: Liquorland (Sitecore) Data Layer Design and Build

## Purpose

This task designs and builds a data layer for the Liquorland website. There isn't one today. It's needed before the event collection tool can be implemented on Liquorland (Task 9).

Liquorland is excluded from Phase 1 (Meta CAPI) and joins in Phase 2 (abandoned cart and abandoned browse). This task should be finished before Phase 2 SDK work starts.

This task covers the structure and how it's generated. The events and attributes each use case needs come from the use case tasks (Tasks 21 and 22).

## Scope

**In scope:**
* Choosing how the data layer is generated: backend, frontend or hybrid
* The design, aligned to the canonical event schema (Task 3) and the supermarket data layer (Task 4)
* The build in Sitecore
* Confirming GTM can read it
* Testing and documentation

**Out of scope:**
* GTM and SDK configuration for the new tool (Task 9)
* Liquorland analytics and personalisation. These aren't changing

## Architecture

### Current Architecture

* Liquorland website (Sitecore)
* Google Tag Manager
* No data layer

### Target Architecture

* Liquorland website (Sitecore)
  * Data layer, aligned to the canonical event schema
* Google Tag Manager
  * Reads the data layer and sends events to the event collection tool (Task 9)

## Generation Options

| Option | How it works | Strengths | Weaknesses |
|---|---|---|---|
| Backend | Sitecore renders the data layer with the page | Reliable page, product and user context. Not affected by front-end timing | Doesn't capture interactions (for example add to cart) on its own |
| Frontend | JavaScript pushes events into the data layer as they happen | Captures interactions | Depends on front-end code quality. More exposed to timing issues |
| Hybrid | Backend for page context, frontend for interactions | Covers both | Two places to maintain |

The choice is made with the Sitecore team and should match the supermarket approach where possible (see Task 4).

## Key Considerations

* **Cross-site alignment:** both data layers use the same event and attribute names as the canonical schema. The container format can differ (GTM uses its own dataLayer array), but the content must match
* **GTM compatibility:** the design must follow GTM's dataLayer conventions so GTM triggers can fire from it
* **Timing:** Liquorland has no data layer today, so this is new build work for the Sitecore team. It must be planned early enough for Phase 2

## Acceptance Criteria

* The generation approach is chosen and recorded
* The design is documented and mapped to the canonical schema
* The data layer is built in Sitecore and deployed to production
* GTM can read it and fire triggers from it, confirmed in a test environment
* The design is reviewed against the supermarket reference model

## Dependencies

* Task 3: Canonical event schema
* Task 4: Supermarket data layer (reference model)
* The Sitecore development team and the GTM owner

## Open Questions

* What is the architecture and timeline for the Liquorland data layer?
* Who builds and owns it?
* Backend, frontend or hybrid?
* Who owns data layer governance across both sites? (see Task 3)
