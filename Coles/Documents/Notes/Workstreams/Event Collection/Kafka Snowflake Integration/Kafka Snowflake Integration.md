# Task 14: Kafka to Snowflake (EDP) Integration

## Purpose

This task lands every event from Kafka in Snowflake, in the Enterprise Data Platform (EDP). It's the integration capability only. The data models and analytics built on top of the events belong to the Data team (WS5).

## Scope

**In scope:**
* The connector from Kafka to Snowflake (for example the Snowflake Kafka connector, to confirm with the Data team)
* Raw landing tables in EDP for internal and external events
* Handling schema changes as the canonical schema evolves
* Latency target
* Monitoring, alerting and replay after failures

**Out of scope:**
* Data models, attributes and reporting built on the events (WS5)
* Any share of event data to Amperity (WS1 Task 2)

## Architecture

```
Kafka topic(s) ──→ Kafka to Snowflake connector ──→ EDP raw event tables
```

## Key Considerations

* **Schema changes:** new optional fields should land without breaking the connector. Breaking changes follow the Task 3 process and need the Data team's agreement
* **Raw first:** land the events as received, with the envelope, so they can be reprocessed later
* **PII:** apply EDP's classification and masking rules to event fields marked as PII in the schema
* **Cost:** event volumes drive Snowflake ingestion cost. Use the volumes from Tasks 1 and 16

## Acceptance Criteria

* Events from every source land in EDP in all environments
* Row counts match the Kafka topic counts within an agreed tolerance
* A non-breaking schema change lands without manual work
* The latency target is met
* Monitoring, alerting and replay are in place

## Dependencies

* Task 13: Kafka topics and access
* Data team (WS5): landing design and ownership
* Snowflake admin: connector setup and permissions

## Open Questions

* Which connector does the Data team prefer?
* What latency does EDP need for event data?
* Where in EDP do the raw event tables live, and who owns them?
