# Task 18: Digital Receipts to Kafka Producer

## Purpose

This task builds a Kafka producer in the digital receipts system, so online and offline purchase events go straight to Kafka, bypassing the event collection tool.

Digital receipts give a guaranteed, server-side record of each purchase. They're also an option for the Meta CAPI purchase event (WS1 Task 8, Option C).

It's the integration capability. Which downstream use cases consume the events belongs to the use case tasks.

## Scope

**In scope:**
* Producer integration from digital receipts to the internal Kafka topic (Task 13)
* Events: online and offline purchases (to confirm in Task 16)
* The canonical envelope and schema (Task 3), including the order number as event_id for online purchases
* Schema validation before publishing
* Error handling and retries
* Monitoring and alerting

**Out of scope:**
* Changes to the receipts system beyond the producer
* Downstream consumers (Tasks 14 and 15)
* Sending purchases to Meta (WS1 Task 8)

## Architecture

```
Digital receipts ──→ Kafka producer ──→ Kafka internal topic ──→ downstream
```

## Key Considerations

* **Latency:** the actual latency of receipt generation is unknown (real time, batch or up to 24 hours). This decides which use cases can use these events
* **Identity:** online purchases may be keyed on Coles ID, and offline purchases on Flybuys ID. Carry the right user_id_type on each. Profiles aren't merged
* **Order number:** for online purchases, the order number must match the value on the order confirmation page, so it can serve as the shared event_id for Meta deduplication
* **Volume:** receipts include every in-store transaction. Size Kafka and downstream systems for it

## Acceptance Criteria

* The producer publishes online and offline purchase events to Kafka in all environments
* Events pass schema validation and carry the full envelope
* The order number matches the website value for online purchases
* Failures are retried, and persistent failures raise an alert
* The measured latency is documented
* Monitoring is in place with a named owner

## Dependencies

* Task 13: Kafka topics and producer access
* Task 16: Internal sources discovery (scope, volumes and SLA)
* Task 3: Canonical event schema
* The digital receipts team

## Open Questions

* What is the actual latency of receipt generation?
* Which customer ID is on online receipts and which on offline receipts?
* Does the receipts system already have Kafka producer capability?
* Are receipts generated for customers who aren't identified (no Flybuys or Coles ID)? Are those events needed?
