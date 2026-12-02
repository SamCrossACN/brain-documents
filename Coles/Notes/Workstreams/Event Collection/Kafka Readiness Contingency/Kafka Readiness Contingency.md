# Task 19: Kafka-First Readiness and Contingency Decision

## Purpose

This task decides, by an agreed date, whether the Kafka-first route (event collection tool → APIM → Kafka → destinations) is ready in time for Phase 1. If it isn't, events are sent using the tool's native destinations instead.

The decision protects the March 17, 2027 deadline. The Meta CAPI feed must be replaced and validated in a parallel run before then (WS1 Task 8).

## Scope

**In scope:**
* Setting the decision date
* The readiness criteria
* The go or no-go decision and its sign-off
* If no-go: the contingency design, and the plan to move back to Kafka-first later

**Out of scope:**
* Building the Kafka-first route (Tasks 12 to 15)
* Building the native destinations (Task 6 and WS1 Task 8)

## Readiness Criteria

Kafka-first is used for Phase 1 only if, by the decision date:
* The APIM endpoint is live in production and load tested (Task 12)
* Kafka topics, validation and access are live in production (Task 13)
* The Kafka to Meta CAPI route is built and tested (WS1 Task 8)
* Monitoring and alerting are in place end to end
* There's enough time left for the full Meta CAPI parallel run before March 17, 2027, allowing for the holiday code freeze

## Contingency: Native Event Forwarding

#### Process

* The event collection tool sends events straight to Meta CAPI (and other destinations if needed) using its native destinations, bypassing APIM and Kafka
* The canonical schema doesn't change, so the switch back is a routing change only
* Once Kafka-first is ready, the native destinations are replaced with the Kafka route, one at a time, with a check after each

## Key Considerations

* **Sign-off:** the contingency needs agreement from the Event Collection lead, Integrations and Architecture
* **Decide early:** the decision date must leave time to set up the native destinations and still complete the parallel run
* **Avoid permanent contingency:** set a target date for moving back to Kafka-first

## Acceptance Criteria

* The decision date is agreed
* The readiness criteria are assessed on that date
* The decision is recorded and signed off by the Event Collection lead, Integrations and Architecture
* If no-go: the native destination plan and the switch-back plan are documented with dates

## Dependencies

* Tasks 12 and 13: APIM and Kafka readiness
* Task 2: The tool's native destination support
* WS1 Task 8: Meta CAPI parallel run timeline
* Holiday code freeze dates

## Open Questions

* What is the decision date?
* Does the chosen tool have a native Meta CAPI destination that meets WS1 Task 8's requirements?
* What are the holiday code freeze dates?
