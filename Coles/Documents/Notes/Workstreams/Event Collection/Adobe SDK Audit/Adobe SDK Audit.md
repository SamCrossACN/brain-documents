# Task 1: Adobe SDK Current-State Audit

## Purpose

This task documents what the Adobe SDK does today, so it can be replaced like for like. The Adobe Web SDK and Mobile SDK are part of the Adobe RT CDP licence and stop on **March 17, 2027**.

The audit is the baseline for:
* Task 2: Event collection tool selection (event volumes)
* Task 3: Canonical event schema (events to carry over)
* Task 20: Phase 1, Meta CAPI (events forwarded to Meta today)
* Task 21: Phase 2, abandoned cart and abandoned browse (events that drive the journeys today)
* Task 23: Adobe SDK decommission (everything that must be replaced before switch-off)

## Scope

**In scope:**
* Adobe Web SDK on the supermarket website (and on Liquorland, if present)
* Adobe Mobile SDK in the iOS and Android apps
* The configured events (10 at most): names, triggers, schemas and identifiers
* Where each event goes: Adobe RT CDP, Meta CAPI through Edge Network event forwarding, and any other destination
* What uses each event: abandoned cart, abandoned browse, Meta CAPI and anything else
* How the SDK is deployed: Adobe Launch properties and rules, datastreams, app versions
* How consent is applied today

**Out of scope:**
* Adobe Analytics and Adobe Target on the supermarket website. They run on legacy JavaScript snippets and aren't changing. They're recorded here only so they aren't removed by mistake in Task 23

## Output

An event inventory with one row per event per channel:

| Event | Channel | Trigger | Fields | Identifiers | Destinations | Used by | Replaced by |
|---|---|---|---|---|---|---|---|
| | | | | | | | Task 20, 21, 22, or retire |

Plus a short summary of:
* Monthly event volumes per channel (input to Task 2 pricing)
* Adobe Launch rules and datastreams that reference the Web SDK
* Which app versions contain the Mobile SDK

## Key Considerations

* **Like for like:** every event in the inventory must map to a replacement task or be explicitly retired. Anything unmapped is lost on March 17, 2027
* **Meta CAPI:** the events, parameters and identifiers forwarded to Meta today set the baseline for WS1 Task 8. That includes whether an event_id is sent and whether deduplication with the pixel works
* **Hidden consumers:** other teams may use the SDK data in RT CDP (for example segments or exports). Check with RT CDP users before marking any event as retired
* **Mobile analytics:** confirm whether the apps use the Adobe Mobile SDK for anything else (for example Adobe Analytics). If they do, removing it in Task 23 would break that

## Acceptance Criteria

* The inventory covers every configured event on every channel
* Each event has its schema, identifiers, destinations and consumers documented
* Each event is mapped to a replacement task or marked as retired, with an owner's agreement
* Event volumes per channel are recorded
* The RT CDP owner and the Event Collection lead have signed off the inventory

## Dependencies

* Access to Adobe Launch, the Adobe Experience Platform datastreams and event forwarding properties
* Access to the iOS and Android app codebases
* RT CDP users, to confirm consumers

## Open Questions

* Which events are configured, and what are their schemas?
* Which events are forwarded to Meta CAPI, and with which parameters and identifiers?
* Is the Adobe Web SDK on the Liquorland website today?
* Do the apps use the Adobe Mobile SDK for anything other than RT CDP (for example Analytics or Target)?
* Where do the abandoned cart and abandoned browse journeys run today, and how do they consume the events?
* What are the monthly event volumes per channel?
