# Task 2: Event Collection Tool Selection

## Purpose

This task selects and procures the event collection tool that replaces the Adobe SDK: **Snowplow or Rudderstack**. The decision is still pending.

The tool collects events from the four external sources (supermarket website, Liquorland website, iOS app, Android app) and sends them to APIM, which publishes them to Kafka. Internal events (Coles ID, digital receipts) don't go through the tool.

This decision is on the critical path. Tasks 6 to 11 and Phase 1 (Meta CAPI) can't start until it's made.

## Scope

**In scope:**
* Evaluation criteria and weighting
* Event volume and cost modelling
* Vendor demos and a proof of concept if needed
* The decision and its sign-off
* Procurement, security review and privacy review

**Out of scope:**
* Setting up the tool (Task 6)
* Implementing it in each channel (Tasks 8 to 11)

## Evaluation Criteria

| Criterion | Why it matters |
|---|---|
| SDK coverage | Must support web (through Adobe Launch and GTM), Java server-side (AEM and Sitecore), Swift (iOS) and Kotlin (Android) |
| Hand-off to APIM | Must be able to send events to the new APIM endpoint (Task 12). Confirm how: HTTP webhook, forwarding or another method |
| Native destinations | Needed for the fallback if Kafka-first isn't ready (Task 19). Check Meta CAPI in particular, then Snowflake and Braze |
| Schema validation | Must validate events against the canonical event schema (Task 3) |
| Cost model | Tools charge per event or per user. Model the cost against the volumes from Task 1, with growth for Phases 2 and 3 |
| Hosting and data residency | SaaS or hosted in Coles' cloud. Where the data is processed and stored |
| Identity and consent | Handling of anonymous and known users (Coles ID), and consent signals |
| Meta matching data | Can capture and pass through fbp/fbc cookies, client IP and user agent (see WS1 Task 8) |
| Time to implement | Must leave time for a Meta CAPI parallel run before March 17, 2027 |
| Support and skills | Vendor support in Australia, partner availability, internal skills |

## Process

1. Agree the criteria and weighting with Architecture, Integrations and the Data team
2. Collect event volumes (Task 1) and internal volume assumptions (Task 16)
3. Vendor demos against the criteria, plus a short proof of concept if the result is close
4. Commercial comparison
5. Decision recorded and signed off
6. Procurement, security review and privacy review

## Key Considerations

* **Deadline:** the Meta CAPI feed must be replaced and validated in a parallel run before March 17, 2027. A late decision shortens the parallel run
* **Cost:** internal events are kept out of the tool to control licence cost. The cost model should only include external events
* **Lock-in:** the canonical schema and the wrapper libraries (Task 7) reduce dependency on the tool's own SDK. Favour the tool that fits that model

## Acceptance Criteria

* The decision is recorded with the evaluation scores and rationale
* The Event Collection lead, Architecture and Integrations have signed it off
* The contract is signed
* Security and privacy reviews are passed

## Dependencies

* Task 1: Adobe SDK audit (event volumes)
* Task 16: Internal sources discovery (to confirm which events stay outside the tool)
* Architecture, Integrations, Procurement, Security and Privacy

## Open Questions

* Who owns the decision, and by what date must it be made?
* What are the expected event volumes for each phase?
* Does either tool support sending to an APIM endpoint as a standard destination?
* Must the tool be hosted in Australia?
