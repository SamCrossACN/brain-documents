# Task 22: Phase 3, Loyalty Journey Events

## Purpose

Phase 3 adds loyalty journey events across all four channels: supermarket website, Liquorland website, iOS and Android.

The use case isn't defined yet. This task starts by defining it with the business, then adds the events and instruments them.

## Scope

**In scope:**
* Defining the loyalty journeys and the events they need, with the loyalty and CRM teams
* Adding the events to the canonical schema (Task 3)
* Instrumenting them on all four channels
* Using internal events where they fit (Coles ID from Task 17, digital receipts from Task 18)
* Routing them to the destinations the journeys need (for example Braze, through Task 15)

**Out of scope:**
* Journey content and campaigns (WS2)
* Offer logic (WS4)

## Key Considerations

* **Internal events first:** many loyalty events (sign-up, purchases) may already come from internal sources. Reusing them avoids extra event collection licence cost
* **Offer events:** WS4 (Eagle Eye) covers offer redemption tracking. Confirm the boundary between loyalty events and offer events
* **Identity:** loyalty events may be keyed on Flybuys ID or Coles ID. Carry the right user_id_type. Profiles aren't merged

## Acceptance Criteria

* The loyalty journeys and their events are defined and signed off by the business
* The events are in the schema and live on all four channels
* The destinations receive them and the journeys trigger in testing

## Dependencies

* Tasks 3, 8 to 11, 13, 15, 17 and 18
* WS2: Braze journeys
* WS4: offer events
* Loyalty and CRM teams

## Open Questions

* Which loyalty journeys are in scope?
* Who owns the use case on the business side?
* Which events come from the channels and which from internal systems?
* What is the planned timing for Phase 3?
