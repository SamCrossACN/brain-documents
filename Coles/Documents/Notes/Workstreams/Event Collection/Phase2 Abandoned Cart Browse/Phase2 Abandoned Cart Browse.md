# Task 21: Phase 2, Abandoned Cart and Abandoned Browse

## Purpose

Phase 2 moves the abandoned cart and abandoned browse journeys onto the new event collection. Today these journeys are driven by Adobe SDK events in Adobe RT CDP. Phase 2 also adds Liquorland.

This use case task owns the events, the abandonment logic and the cutover. The pipes it uses are built in the capability tasks (Tasks 6 to 15).

## Scope

**In scope:**
* The events the journeys need, added to the canonical schema (Task 3). For example product view, add to cart, remove from cart, checkout start and purchase, to confirm against the Task 1 inventory
* Instrumenting those events on all four channels: supermarket website, Liquorland website, iOS and Android
* Where the abandonment logic runs (see Key Decision)
* Sending the events to Braze (Task 15)
* Parallel run and cutover from the current journeys

**Out of scope:**
* Journey content, creative and campaign setup in Braze (WS2)
* Building the channels' SDKs and data layers (Tasks 4 to 11)

## Architecture

### Current Architecture

* Adobe SDK on web and app
* Adobe RT CDP
* Journey delivery: TBC (see Open Questions)

### Target Architecture

#### Platforms

* Supermarket website, Liquorland website, iOS app, Android app
* Event collection tool
* APIM and Kafka
* Braze
* Snowflake (EDP)

#### Process

* The channels send cart and browse events to the event collection tool
* Events go through APIM to Kafka
* Kafka sends the events to Braze (Task 15) and to EDP (Task 14)
* Braze triggers the abandoned cart or browse journey when no purchase follows within the agreed window

## Key Decision: Where the Abandonment Logic Runs

| Option | How it works | To consider |
|---|---|---|
| Braze | Braze starts a journey on add to cart or product view and exits it when a purchase arrives | Simplest. Depends on Braze receiving purchases reliably |
| Stream processing | A service on Kafka detects abandonment and sends a single abandonment event to Braze | More control. More to build and run |

## Key Considerations

* **Timing gap:** the current journeys depend on RT CDP, which goes on **March 17, 2027**. If Phase 2 lands after that, the journeys stop until it does. Options: bring the supermarket and app part of Phase 2 forward and add Liquorland after; agree a pause with the business; or find an interim
* **Braze timing:** Phase 2 depends on Braze being live (WS2)
* **Anonymous users:** journeys can only reach identified customers. Abandoned browse for customers who aren't signed in may not be possible
* **Consent:** journeys must respect marketing consent per profile

## Acceptance Criteria

* The events are defined in the schema and live on all four channels
* Braze receives them and triggers the journeys in testing
* A parallel run shows journey volumes and conversion in line with the current journeys
* The current journeys are switched off after the parallel run

## Dependencies

* Tasks 1, 3, 5, 8 to 11, 13, 14 and 15
* WS2: Braze go-live and journey build
* The Liquorland data layer (Task 5)

## Open Questions

* Where do the abandoned cart and browse journeys run today (RT CDP, Responsys or elsewhere)?
* What is the planned Phase 2 date, and is it before March 17, 2027?
* Where should the abandonment logic run?
* What abandonment windows are used today?
