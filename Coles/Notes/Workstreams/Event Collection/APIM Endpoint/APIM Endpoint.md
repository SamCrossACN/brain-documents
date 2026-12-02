# Task 12: APIM Endpoint

## Purpose

This task creates the APIM endpoint that receives events from the event collection tool and publishes them to Kafka. The endpoint doesn't exist yet. It's built with the Integrations team, who own APIM.

WS3 provides the requirements. Integrations designs, builds and runs it.

## Scope

**In scope:**
* API design: path, payload (the canonical envelope from Task 3), single or batched events
* Authentication between the tool and APIM
* Throughput and rate limits, sized for peak trading
* Validation at the endpoint: full schema validation, basic checks only, or pass-through to Kafka validation (Task 13)
* Publishing to the right Kafka topic (topic strategy in Task 13)
* Error responses and retry behaviour
* Development, test and production environments
* Monitoring and alerting

**Out of scope:**
* Kafka provisioning and topics (Task 13)
* Internal sources, which write to Kafka directly (Tasks 16 to 18)
* Downstream destinations (Tasks 14 and 15)

## Architecture

```
Event collection tool ──(HTTPS, authenticated)──→ APIM endpoint ──→ Kafka topic(s)
```

## Key Considerations

* **How the tool sends:** confirm the tool can deliver to an HTTP endpoint (webhook or forwarding destination), and what format, batching and retries it uses. This decides the API design
* **Peak volume:** size for peak trading periods (for example Christmas), not the average
* **Latency:** real-time journeys (abandoned cart and browse) need low end-to-end latency
* **Is APIM needed?** some tools can write to Kafka directly. If Architecture prefers that, record the decision. The architecture in the WS3 overview routes through APIM
* **Code freeze:** check the holiday code freeze dates against the Phase 1 timeline

## Acceptance Criteria

* The endpoint is live in all three environments
* The tool's test events are accepted and land in the right Kafka topic
* Authentication is enforced
* A load test at peak volume passes
* Errors and retries behave as agreed
* Monitoring and alerts are in place with a named owner

## Dependencies

* Integrations team: APIM design, build and operation
* Task 2: Tool selection (how the tool sends)
* Task 3: Canonical event schema (payload)
* Task 13: Kafka topics

## Open Questions

* Who in Integrations owns the endpoint, and what's their lead time?
* How does the chosen tool deliver events to an HTTP endpoint?
* What are the expected peak volumes?
* Where is schema validation done: APIM, Kafka or both?
* What are the holiday code freeze dates?
