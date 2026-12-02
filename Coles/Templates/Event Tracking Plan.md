# Event Tracking Plan

# 1. Event Overview

<table>
<colgroup><col style="width:186px"><col></colgroup>
<tbody>
<tr><th data-colwidth="186"><strong>Event ID</strong></th><td>Event name in code</td></tr>
<tr><th data-colwidth="186"><strong>Description</strong></th><td>What action or business occurrence this event represents</td></tr>
<tr><th data-colwidth="186"><strong>Domain</strong></th><td>Business or product domain</td></tr>
<tr><th data-colwidth="186"><strong>Source Application</strong></th><td><ul><li><input type="checkbox"> Web</li><li><input type="checkbox"> iOS</li><li><input type="checkbox"> Android</li><li><input type="checkbox"> Server</li></ul></td></tr>
<tr><th data-colwidth="186"><strong>Jira Ticket</strong></th><td>Link to Jira ticket</td></tr>
<tr><th data-colwidth="186"><strong>Owner</strong></th><td>@Owner name</td></tr>
<tr><th data-colwidth="186"><strong>Release</strong></th><td>Release number</td></tr>
<tr><th data-colwidth="186"><strong>Status</strong></th><td><ul><li><input type="checkbox"> <span data-status="grey">DRAFT</span></li><li><input type="checkbox"> <span data-status="yellow">IN REVIEW</span></li><li><input type="checkbox"> <span data-status="blue">IN PROGRESS</span></li><li><input type="checkbox"> <span data-status="purple">TESTING</span></li><li><input type="checkbox"> <span data-status="green">COMPLETE</span>     </li></ul></td></tr>
</tbody>
</table>

---

# 2. Measurement and Use Cases

## Business Questions

List and describe the questions this event should help answer

- Business question
- Business question

## Teams and Use Case

| **Team** | **Use Case** | **Output or Metric** |
| --- | --- | --- |
| Team name | What they need the event for | e.g. Dashboard, KPI, model, trigger, audience, etc. |
| Team name | What they need the event for | e.g. Dashboard, KPI, model, trigger, audience, etc. |

---

# 3. Trigger Definition

## Trigger When

Precise description of the user or system action that causes this event to fire.

## Trigger Locations

- Screen, page, component, workflow, or service
- Additional location

## Trigger Conditions

The event must fire when:

- Condition that must be true
- Condition that must be true

## Exclusions

The event must not fire when:

- Duplicate, invalid, cancelled, or excluded scenario
- Excluded scenario

## Frequency

e.g. once per click, once per successful transaction, or once per page load.

---

# 4. Event Data Structure

<table>
<colgroup><col style="width:149px"><col></colgroup>
<tbody>
<tr><td data-colwidth="149"><strong>Event type</strong></td><td><span data-status="grey">STANDARD</span> or <span data-status="purple">CUSTOM</span></td></tr>
<tr><td data-colwidth="149"><strong>Schema</strong></td><td>Link to schema design</td></tr>
</tbody>
</table>

## Event Properties

| **Property** | **Type** | **Required** | **Example** | **Description** |
| --- | --- | --- | --- | --- |
| Property name | Data type | ✅ / ❌ | Example value | What this property means |
| Property name | Data type | ✅ / ❌ | Example value | What this property means |

---

# 5. Entities

Repeat the following block for further entities in the event

## \[Entity Name\]

<table>
<colgroup><col style="width:221px"><col></colgroup>
<thead>
<tr><th data-colwidth="221"><strong>Entity</strong></th><th>Entity name</th></tr>
</thead>
<tbody>
<tr><td data-colwidth="221"><strong>Description</strong></td><td>What this entity represents</td></tr>
<tr><td data-colwidth="221"><strong>Schema</strong></td><td>Link to schema document</td></tr>
<tr><td data-colwidth="221"><strong>Cardinality</strong></td><td>e.g. exactly 1, 0 to 1, 1 or more, 0 or more</td></tr>
<tr><td data-colwidth="221"><strong>Required</strong></td><td>✅ / ❌</td></tr>
<tr><td data-colwidth="221"><strong>Purpose</strong></td><td>Why this entity is attached to the event</td></tr>
<tr><td data-colwidth="221"><strong>Source / Population logic</strong></td><td>Where the entity data comes from</td></tr>
</tbody>
</table>

### Entity Properties

| **Property** | **Type** | **Required** | **Example** | **Description** |
| --- | --- | --- | --- | --- |
| Property name | Data type | ✅ / ❌ | Example value | What this property means |
| Property name | Data type | ✅ / ❌ | Example value | What this property means |

---

# 6. Example Payload

```json
{
  "event": {
    "property_name": "example_value"
  },
  "entities": [
    {
      "entity_property": "example_value"
    }
  ]
}
```

---

# 7. Implementation Notes

## Tracking Implementation

- SDK, tracker, or plugin to use
- Where in the codebase or application flow tracking should be implemented
- When event properties should be populated
- When entities should be attached

## Identity and Session Considerations

- When entities should be attached
- Session requirements
- Anonymous versus authenticated behaviour

## Privacy and Consent

- Consent requirements
- PII or sensitive-data restrictions
- Data that must not be collected

## Other Considerations

- Deduplication requirements
- Retry behaviour
- Timing considerations
- Known technical constraints

---

# 8. Validation and Acceptance Criteria

The implementation is complete when:

- [ ] Event fires on every defined trigger.
- [ ] Event does not fire in excluded scenarios.
- [ ] Required event properties are populated.
- [ ] Property values conform to the defined rules and allowed values.
- [ ] Required entities are attached with the expected cardinality.
- [ ] Required entity properties are populated.
- [ ] Event and entity schemas validate successfully.
- [ ] Event appears in the expected environment and data pipeline.
- [ ] No unexpected duplicate events are observed.
- [ ] Privacy and consent requirements are satisfied.
- [ ] Downstream consumers have validated the event semantics.

---

# 9. QA Test Cases

<table>
<colgroup><col style="width:56px"><col><col><col><col><col></colgroup>
<thead>
<tr><th data-colwidth="56"><strong>#</strong></th><th><strong>Scenario</strong></th><th><strong>Steps</strong></th><th><strong>Expected Behaviour</strong></th><th><strong>Expected Values / Entities</strong></th><th><strong>Result</strong></th></tr>
</thead>
<tbody>
<tr><td data-colwidth="56"><strong>1</strong></td><td>Scenario name</td><td><ol><li></li></ol></td><td>Expected behaviour</td><td>Expected values</td><td><ul><li><input type="checkbox"> Passed</li></ul></td></tr>
<tr><td data-colwidth="56"><strong>2</strong></td><td>Scenario name</td><td><ol><li></li></ol></td><td>Expected behaviour</td><td>Expected values</td><td><ul><li><input type="checkbox"> Passed</li></ul></td></tr>
</tbody>
</table>

---

# 10. Dependencies and Risks

<table>
<colgroup><col style="width:56px"><col><col><col><col><col></colgroup>
<thead>
<tr><th data-colwidth="56">#</th><th><strong>Type</strong></th><th><strong>Ticket</strong></th><th><strong>Description</strong></th><th><strong>Owner</strong></th><th><strong>Mitigation / Action</strong></th></tr>
</thead>
<tbody>
<tr><td data-colwidth="56"><strong>1</strong></td><td>DEPENDENCY or RISK</td><td>Link to Jira ticket</td><td>Description</td><td>@Owner name</td><td>Action</td></tr>
<tr><td data-colwidth="56"><strong>2</strong></td><td>DEPENDENCY or RISK</td><td>Link to Jira ticket</td><td>Description</td><td>@Owner name</td><td>Action</td></tr>
</tbody>
</table>

