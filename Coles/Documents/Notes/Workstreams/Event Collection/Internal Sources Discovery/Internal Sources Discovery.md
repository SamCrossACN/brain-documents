# Task 16: Internal Event Sources Discovery

## Purpose

This task confirms which internal Coles systems send events straight to Kafka, bypassing the event collection tool, and what each needs. The Event Collection lead makes the final decision.

Internal events bypass the tool because of:
* **Cost:** the tool charges per event or per user, so high-volume internal events would inflate licence costs
* **Simplicity:** internal systems already sit inside Coles' infrastructure
* **Control:** system-generated events can have their own validation rules

Known candidates are Coles ID and digital receipts. Others may be identified here.

## Scope

**In scope:**
* Listing candidate internal systems
* For each: events, volume, latency need, existing Kafka producer capability, owner, timeline and SLA
* The schema and metadata each event carries, against the canonical envelope (Task 3)
* The decision on which systems are in scope
* Commitment from each system owner on timeline and SLA

**Out of scope:**
* Building the producers (Tasks 17 and 18, plus a new task for any other system confirmed)

## Discovery Template

| System | Events | Volume | Latency need | Kafka producer today? | Owner | Timeline and SLA |
|---|---|---|---|---|---|---|
| Coles ID | Sign-up, authentication, profile updates | TBC | TBC | TBC | TBC | TBC |
| Digital receipts | Online and offline purchases | TBC | TBC (receipt generation latency unknown) | TBC | TBC | TBC |
| Other internal customer events | TBC | | | | | |

## Key Considerations

* **Early commitment:** the system owners have their own roadmaps. Get timelines and SLAs agreed early
* **Digital receipts latency:** if receipts are generated in batch or up to 24 hours late, they can't serve real-time journeys, and they affect the Meta CAPI purchase option (WS1 Task 8, Option C)

## Acceptance Criteria

* The discovery template is complete for each candidate system
* The Event Collection lead has decided which systems are in scope
* Each in-scope system owner has committed to a timeline and SLA
* A producer task exists for each in-scope system

## Dependencies

* Internal system owners (Coles ID, digital receipts, others)
* Integrations team: Kafka producer standards
* Task 3: Canonical event schema

## Open Questions

* Which internal systems should feed Kafka directly?
* What event volume comes from each?
* Do they already have Kafka producer capability?
* What latency and throughput does each need?
* What schema and metadata should internal events carry?
* What is the actual latency of digital receipt generation (real time, batch, 24 hours)?
