# Task 17: Coles ID to Kafka Producer

## Purpose

This task builds a Kafka producer in the Coles ID platform, so its customer events go straight to Kafka, bypassing the event collection tool.

It's the integration capability. Which downstream use cases consume the events belongs to the use case tasks.

## Scope

**In scope:**
* Producer integration from Coles ID to the internal Kafka topic (Task 13)
* Events: sign-up, authentication and profile updates (to confirm in Task 16)
* The canonical envelope and schema for each event (Task 3)
* Schema validation before publishing
* Error handling and retries
* Monitoring and alerting

**Out of scope:**
* Changes to Coles ID itself beyond the producer
* Downstream consumers (Tasks 14 and 15)

## Architecture

```
Coles ID ──→ Kafka producer ──→ Kafka internal topic ──→ downstream
```

## Key Considerations

* **PII:** profile update events may contain personal data. Send only the fields downstream systems need, and mark PII fields in the schema
* **Identity:** events are keyed on Coles ID, with user_id_type set to Coles ID
* **Volume:** authentication events may be high volume. Confirm downstream systems need every one
* **Ordering:** a sign-up must arrive before any profile update for the same customer. Partition by Coles ID

## Acceptance Criteria

* The producer publishes each agreed event to Kafka in all environments
* Events pass schema validation and carry the full envelope
* Failures are retried, and persistent failures raise an alert
* The agreed SLA is met in testing
* Monitoring is in place with a named owner

## Dependencies

* Task 13: Kafka topics and producer access
* Task 16: Internal sources discovery (scope, volumes and SLA)
* Task 3: Canonical event schema
* The Coles ID platform team
* Privacy: approval of the PII fields sent

## Open Questions

* Does Coles ID already have Kafka producer capability?
* Which authentication events are needed: every sign-in, or only some?
* Which profile fields can be included in profile update events?
