# Task 15: Kafka to Braze Integration

## Purpose

This task sends events from Kafka to Braze, so Braze can trigger real-time journeys. Braze is the new customer engagement platform (WS2).

It's the integration capability only. Which events are sent and the journeys they trigger belong to the use case tasks (Tasks 21 and 22) and WS2.

## Scope

**In scope:**
* The integration method from Kafka to Braze (see below)
* Mapping canonical events to Braze custom events and purchases
* Mapping user identifiers to Braze users
* Braze API rate limits, retries and error handling
* Monitoring and alerting

**Out of scope:**
* Which events are sent (use case tasks)
* Braze journeys, content and campaigns (WS2)
* Audiences and profiles from Amperity to Braze (WS1 and WS2)

## Architecture

```
Kafka topic(s) ──→ Kafka to Braze integration ──→ Braze (custom events, purchases)
```

### Integration options (to confirm with WS2 and Integrations)

* A Kafka Connect HTTP sink calling Braze's user track API
* A custom consumer service calling the same API
* A Braze-supported connector, if one fits Coles' Kafka platform

## Key Considerations

* **Identity:** Braze users must be matched on the same profile ID the events carry (Coles ID or Flybuys ID). There's no golden ID. Agree the Braze external_id with WS2
* **Anonymous users:** events from customers who aren't signed in can't be matched to a Braze user. This limits abandoned browse to signed-in customers unless Braze holds anonymous users
* **Rate limits:** Braze limits API requests. Batch events and size for peak trading
* **Braze timing:** this depends on the Braze go-live date (WS2)

## Acceptance Criteria

* Test events from Kafka appear on the right Braze user in all environments
* Events from unmatched users are handled as agreed (dropped, queued or created)
* Rate limits are respected at peak test volume
* Failures are retried, and persistent failures raise an alert
* Monitoring is in place with a named owner

## Dependencies

* Task 13: Kafka topics and access
* WS2: Braze instance, external_id decision and go-live date
* Integrations team

## Open Questions

* Which integration method do WS2 and Integrations prefer?
* What is the Braze external_id: Coles ID, Flybuys ID or both?
* Should anonymous events create Braze users?
* What is the Braze go-live date?
