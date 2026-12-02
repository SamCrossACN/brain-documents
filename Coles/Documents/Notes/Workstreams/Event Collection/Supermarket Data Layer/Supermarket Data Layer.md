# Task 4: Supermarket (AEM) Data Layer Audit

## Purpose

This task documents the existing data layer on the supermarket website and confirms it can feed the new event collection tool through Adobe Launch. It then becomes the reference for the other channels.

The data layer must be ready before SDK work starts (Task 8). It can't be done in parallel.

This task covers the structure and how it's generated. The events and attributes each use case needs are defined in the use case tasks (Tasks 20 to 22). The gaps against Phase 1 are closed here, because Phase 1 is first.

## Scope

**In scope:**
* How the data layer is generated: backend, frontend or both
* The attributes and events it captures today
* How Adobe Launch reads it and fires events
* A mapping to the canonical event schema (Task 3)
* A gap list against the canonical schema and Phase 1 needs, with fixes for the gaps
* Documentation for use as the reference model

**Out of scope:**
* Adobe Launch and SDK configuration for the new tool (Task 8)
* Adobe Analytics and Adobe Target. They run on legacy snippets and aren't changing

## Architecture

### Current Architecture

#### Platforms

* Supermarket website (AEM)
  * Data layer (backend or frontend generation TBC)
* Adobe Launch (tag manager)
  * Adobe Web SDK extension
  * Legacy Adobe Analytics and Adobe Target snippets
* Adobe Edge Network and RT CDP
* Meta pixel

#### Process

* AEM pages populate the data layer
* Adobe Launch rules read the data layer and fire events to the Adobe Web SDK
* The Web SDK sends the events to the Adobe Edge Network, which passes them to RT CDP and forwards them to Meta CAPI

### Target Architecture

#### Platforms

* Supermarket website (AEM)
  * Data layer, aligned to the canonical event schema
* Adobe Launch
  * Event collection tool (Task 8)
  * Legacy Adobe Analytics and Adobe Target snippets (unchanged)
* Meta pixel (unchanged)

#### Process

* AEM pages populate the data layer using canonical event and attribute names
* Adobe Launch rules read the data layer and send events to the event collection tool

## Key Considerations

* **Don't break Analytics and Target:** the legacy snippets may read the same data layer. Any change must be checked against them
* **Order number:** for Meta deduplication, the order number must be available on the order confirmation page, so it can be used as the shared event_id
* **Purchase and add to cart:** these need explicit instrumentation, whichever tool sends them
* **Reference model:** the documentation should be clear enough for the Liquorland team (Task 5) and the mobile teams to follow

## Acceptance Criteria

* The data layer is documented: how it's generated, its structure, events and attributes
* Each element is mapped to the canonical schema, or listed as a gap
* Adobe Launch event firing from the data layer is confirmed in a test environment
* The Phase 1 gaps are closed (including the order number on the confirmation page)
* Adobe Analytics and Target are confirmed unaffected
* The documentation is accepted as the reference model by the Event Collection lead

## Dependencies

* Task 3: Canonical event schema
* WS1 Task 8: the events Meta CAPI needs
* The AEM development team and the Adobe Launch owner

## Open Questions

* Is the supermarket data layer generated on the backend or the frontend?
* What attributes and events does it capture?
* Do the legacy Adobe Analytics and Target snippets read from it?
* Is the order number available client-side on the order confirmation page?
* Who owns the data layer today?
