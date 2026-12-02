# Task 3: Canonical Event Schema and Governance

## Purpose

This task sets up the canonical event schema: the single source of truth for every event, on every channel and on both paths (external through the event collection tool, internal straight to Kafka).

The web data layers (Tasks 4 and 5), the wrapper libraries (Task 7) and Kafka schema validation (Task 13) all follow it. It blocks all SDK implementation work.

This task builds the framework: the repo, the common metadata, the naming rules and the change process. The event definitions themselves (for example purchase or add to cart) are added by the use case tasks through the change process:
* Task 20: Phase 1, Meta CAPI
* Task 21: Phase 2, abandoned cart and abandoned browse
* Task 22: Phase 3, loyalty journey events

## Scope

**In scope:**
* A version-controlled schema repo
* The format: JSON Schema or YAML
* Event and attribute naming conventions
* The common metadata envelope, shared by internal and external events
* Versioning rules
* The breaking change process
* Ownership of data layer governance across both websites
* Automated validation of schema changes in the repo

**Out of scope:**
* Individual event definitions (owned by the use case tasks)
* Implementing the schema in each channel (Tasks 7 to 11)

## Common Metadata Envelope (proposal)

Every event, internal or external, carries the same metadata so downstream systems treat all events the same way.

| Field | Description | To confirm |
|---|---|---|
| event_id | Unique ID for the event. For purchases, the order number (needed for Meta deduplication) | Format |
| event_type | The event name, from the canonical list | Naming convention |
| schema_version | The version of the event's schema | Versioning rules |
| timestamp | When the event happened, UTC, ISO 8601 | Also capture the received time? |
| source | The channel or system: supermarket web, Liquorland web, iOS, Android, Coles ID, digital receipts | List of values |
| user_id | The profile ID when known | Which IDs are allowed |
| user_id_type | Coles ID or Flybuys ID | Whether needed |
| anonymous_id | Device or cookie ID for users who aren't signed in | External sources only |

**Identity:** events are keyed on the profile ID (Coles ID or Flybuys ID), with the ID type carried alongside. There's no golden ID. Flybuys and Coles ID profiles stay separate.

## Governance

1. A team proposes a new event or a change, through a pull request on the schema repo
2. Automated checks confirm the schema is valid and flag breaking changes
3. Non-breaking changes (new optional fields, new events) are approved by the schema owner
4. Breaking changes (removing or renaming fields, changing types) need agreement from all dev teams: web (AEM and Sitecore), iOS, Android, Integrations and the Data team
5. The schema version is increased and released. The wrapper libraries (Task 7) are rebuilt against it

## Key Considerations

* **One schema, three consumers:** the event collection tool, the wrappers and Kafka may each have their own schema format or registry. Decide which is the master and how the others are generated from it, so they don't drift
* **Data layer alignment:** both website data layers must use the same event and attribute names as the schema, even if their container format differs (Adobe Launch vs GTM)
* **Privacy:** the schema should mark PII fields, so they can be hashed, masked or filtered consistently

## Acceptance Criteria

* The schema repo exists with access for all dev teams
* The format and naming conventions are documented
* The common metadata envelope is agreed
* The versioning rules and breaking change process are documented and agreed by all dev teams
* Automated validation runs on every change
* A named owner is confirmed for the schema and for data layer governance across both sites

## Dependencies

* Task 1: Adobe SDK audit (events to carry over)
* Task 2: Tool selection (the tool's own schema format)
* Integrations: the Kafka schema registry format
* Web, mobile, Integrations and Data team leads, to agree the governance

## Open Questions

* Who owns the canonical schema, and who owns data layer governance across both sites?
* JSON Schema or YAML?
* Which is the master: the repo, the tool's schema registry or the Kafka schema registry?
* What schema format does Kafka use (for example JSON Schema or Avro)?
* Which profile IDs can appear in user_id, and is user_id_type needed?
