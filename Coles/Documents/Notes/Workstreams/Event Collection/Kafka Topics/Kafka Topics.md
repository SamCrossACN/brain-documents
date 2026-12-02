# Task 13: Kafka Provisioning and Topic Strategy

## Purpose

This task provisions Kafka for event collection and agrees the topic strategy. Kafka is the hub: external events arrive through APIM (Task 12), internal events arrive from their own producers (Tasks 17 and 18), and all events fan out to Snowflake, Braze and other destinations.

The Integrations team provisions Kafka and manages access.

## Scope

**In scope:**
* Topic provisioning in development, test and production
* The topic strategy (see below)
* Partitioning and retention
* Schema validation on both paths (external and internal), using the canonical schema (Task 3)
* A dead letter topic for events that fail validation
* Access control for producers and consumers
* Monitoring and alerting

**Out of scope:**
* The APIM endpoint (Task 12)
* Internal producers (Tasks 17 and 18)
* Downstream consumers (Tasks 14 and 15)

## Architecture

```
External sources ──→ Event collection tool ──→ APIM ──┐
                                                       ├─→ Kafka ──→ Snowflake (EDP)
Internal sources ──────────────────────────────────────┘          ──→ Braze
                                                                   ──→ Other destinations
```

## Topic Strategy

| Option | How it works | Strengths | Weaknesses |
|---|---|---|---|
| Shared | One topic for all events | Simple. One subscription for consumers | Harder to apply different validation and access rules per source |
| Split by source type | Separate topics for external and internal events | Fits the separate validation rules for internal events. Access can be controlled per source | Consumers that need all events subscribe to more than one topic |

The choice is made with Integrations. Either way, every event carries the common metadata envelope, so downstream systems treat all events the same way.

## Key Considerations

* **Partition key:** partitioning by user ID keeps each customer's events in order, which matters for journeys like abandoned cart
* **Retention:** long enough to replay events to a destination after an outage
* **Invalid events:** sent to the dead letter topic, not dropped, so they can be fixed and replayed
* **PII:** some events carry PII (for example Coles ID profile updates). Restrict consumer access to what each destination needs

## Acceptance Criteria

* Topics are live in all three environments
* The topic strategy is documented and agreed
* Schema validation runs on both paths, and invalid events go to the dead letter topic
* Producer and consumer access is in place for APIM, the internal producers and the downstream consumers
* Monitoring and alerts are in place with a named owner

## Dependencies

* Integrations team: Kafka provisioning and access
* Task 3: Canonical event schema

## Open Questions

* Shared topic or split by source type?
* Which Kafka platform and schema registry does Coles use?
* What retention is allowed for events that carry PII?
* Who monitors Kafka, and who responds to alerts?
