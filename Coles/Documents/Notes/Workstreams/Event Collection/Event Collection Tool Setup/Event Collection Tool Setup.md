# Task 6: Event Collection Tool Setup

## Purpose

This task sets up the selected event collection tool (Snowplow or Rudderstack, see Task 2), so the channels can connect to it and send events.

This task is about the platform, not the events. Which events are collected belongs to the use case tasks (Tasks 20 to 22).

## Scope

**In scope:**
* Environments: development, test and production
* One source per channel: supermarket website, Liquorland website, iOS app, Android app
* SDK credentials (write keys or equivalent) per channel per environment, and how they're stored and rotated
* Loading the canonical event schema (Task 3) into the tool, if the tool validates events
* User access and roles
* Data residency and retention settings
* The connection to the APIM endpoint (endpoint built in Task 12)
* Monitoring of the tool: event throughput, validation failures and delivery failures

**Out of scope:**
* Implementing the SDK in each channel (Tasks 8 to 11)
* The APIM endpoint and Kafka (Tasks 12 and 13)
* Native destinations, unless the fallback is used (Task 19)

## Architecture

```
Supermarket web ─┐
Liquorland web ──┤
iOS app ─────────┼─→ Event collection tool ──→ APIM ──→ Kafka
Android app ─────┘   (sources, validation,
                      forwarding)
```

## Key Considerations

* **Credentials:** web credentials are visible in the browser. Use the tool's recommended setup for public clients, and keep server-side credentials (AEM and Sitecore) in a secrets store
* **Environment separation:** test events must never reach production destinations
* **Validation failures:** decide whether invalid events are dropped, quarantined or forwarded with a flag. Quarantine is safer, because nothing is lost silently
* **Fallback ready:** if Task 19 chooses native forwarding, destinations are added here

## Acceptance Criteria

* All three environments are live
* Each channel has its own source and credentials in each environment
* The canonical schema is loaded and validating, where the tool supports it
* A test event from each source is received and validated
* The APIM connection is configured and a test event reaches APIM (once Task 12 is ready)
* Monitoring and alerts are in place with a named owner

## Dependencies

* Task 2: Tool selection and contract
* Task 3: Canonical event schema
* Task 12: APIM endpoint
* Security: credential storage and access approval

## Open Questions

* Who administers the tool day to day?
* What retention period is allowed for raw events in the tool?
* How should invalid events be handled?
