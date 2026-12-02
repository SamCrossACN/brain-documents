# Task 20: Phase 1, Meta CAPI

## Purpose

Phase 1 (MVP) replaces the Meta Conversions API feed that the Adobe Web SDK sends today. It stops on **March 17, 2027**.

The full design is in **WS1 Task 8** ([08 Meta CAPI Migration.md](../01_WS1_CDP_Consolidation/08 Meta CAPI Migration.md)), and the requirements are in Meta CAPI BRD.md. This file doesn't repeat them. It lists what WS3 provides to Phase 1, so the dependencies are visible in this workstream.

**Acceptance criterion:** no drop in Meta ad performance compared with today.

## Scope

**Channels:** supermarket website (AEM), iOS app, Android app. Liquorland is excluded.

**WS3 provides:**
* The event collection tool (Tasks 2 and 6)
* The supermarket data layer with the Phase 1 gaps closed, including the order number on the confirmation page (Task 4)
* The tool on the supermarket website, iOS and Android (Tasks 8, 10 and 11)
* The APIM and Kafka route (Tasks 12 and 13), or native forwarding if Task 19 decides so
* Optionally, digital receipt purchase events (Task 18), if WS1 Task 8 chooses Option C

**Phase 1 adds to the canonical schema (Task 3):**
* View content, add to cart, initiate checkout and purchase (to confirm against the Task 1 inventory)
* Explicit instrumentation of purchase and add to cart
* A shared event_id with the Meta pixel (the order number for purchases)
* Meta matching data: fbp/fbc cookies, client IP, user agent, hashed identifiers

**Covered in WS1 Task 8, not here:**
* The purchase event source decision (client-side, Amperity or digital receipts)
* The Kafka to Meta CAPI route
* The Meta SDK decision for the apps
* Baseline capture, parallel run and cutover criteria

## Key Considerations

* **Scope may shrink:** if WS1 Task 8 chooses Amperity for the purchase event (Option B), the event collection tool doesn't need to send purchases to Meta. It may still need to send funnel events
* **Pixel stays:** the Meta pixel stays on the website. Pixel and CAPI events must share the event_id so Meta deduplicates them
* **Critical path:** tool selection, the supermarket data layer and the app releases all have to land in time for a parallel run before March 17, 2027

## Dependencies

* WS1 Task 8: Meta CAPI migration
* Tasks 2, 3, 4, 6, 8, 10, 11, 12, 13 and 19

## Open Questions

* Should WS1 Task 8 move into this workstream, since Meta CAPI is WS3 Phase 1?
* Which purchase event source has WS1 Task 8 chosen?
