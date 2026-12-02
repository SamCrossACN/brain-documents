# Task 23: Adobe SDK Decommission

## Purpose

This task removes the Adobe Web SDK and Adobe Mobile SDK before **March 17, 2027**, when the Adobe RT CDP licence ends.

It only starts once every event in the Task 1 inventory has been replaced or retired.

## Scope

**In scope:**
* Removing the Adobe Web SDK extension and its rules from Adobe Launch (supermarket, and Liquorland if present)
* Removing the Edge Network datastreams and event forwarding setup
* Removing the Adobe Mobile SDK from the iOS and Android apps, in an app release
* Confirming no remaining consumers
* Confirming nothing else broke

**Out of scope:**
* Adobe Analytics and Adobe Target on the supermarket website. They run on legacy JavaScript snippets and **must stay**
* Adobe Launch itself. It stays as the supermarket tag manager
* Decommissioning RT CDP (WS1)

## Preconditions

* Every event in the Task 1 inventory is replaced or retired
* The Meta CAPI parallel run has passed and the new feed is live (Task 20, WS1 Task 8)
* The abandoned cart and browse journeys have moved, or a pause has been agreed (Task 21)
* The apps don't use the Adobe Mobile SDK for anything else, or that use has been replaced

## Key Considerations

* **Don't remove Analytics and Target:** they live in the same Adobe Launch property. Check each rule before removing it
* **Old app versions:** customers on old app versions still carry the Adobe Mobile SDK. Confirm the apps behave normally once the Adobe endpoints stop responding, and decide whether to force an update
* **Rollback:** keep a copy of the removed Launch configuration until after March 17, 2027

## Acceptance Criteria

* The Adobe Web SDK no longer loads on any website
* The Adobe Mobile SDK is removed from the current production app releases
* Adobe Analytics and Target are confirmed working on the supermarket website
* No events are sent to the Adobe Edge Network from current releases
* The RT CDP owner confirms nothing depends on the SDKs

## Dependencies

* Task 1: Adobe SDK audit
* Tasks 20 and 21: Phase 1 and Phase 2 cutovers
* iOS and Android release schedules
* The Adobe Launch owner
* WS1: RT CDP decommission plan

## Open Questions

* Do the apps use the Adobe Mobile SDK for Analytics or Target?
* How do old app versions behave once the Adobe endpoints stop responding?
* Should an app update be forced before March 17, 2027?
* Is the Adobe Web SDK on the Liquorland website?
