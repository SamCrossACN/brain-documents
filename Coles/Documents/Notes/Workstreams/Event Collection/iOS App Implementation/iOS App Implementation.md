# Task 10: iOS App Implementation

## Purpose

This task implements the event collection tool in the iOS app, through the Swift wrapper (Task 7). It's a Phase 1 channel, so it's on the critical path for Meta CAPI.

This task delivers the capability: the SDK is in the app and can send canonical events. The events each use case needs are added by the use case tasks (Tasks 20 to 22).

## Scope

**In scope:**
* Adding the Swift wrapper and the tool's SDK to the app
* An app event capture layer (the mobile equivalent of a web data layer), so screens and actions produce canonical events consistently
* Identity: Coles ID when signed in, anonymous ID otherwise
* Consent handling, including Apple's App Tracking Transparency where it applies
* Configuration per environment
* Testing and App Store release

**Out of scope:**
* Event definitions (use case tasks)
* The Meta SDK decision (WS1 Task 8)
* Removing the Adobe Mobile SDK (Task 23)

## Key Considerations

* **Release cycle:** the SDK only goes live when the app is released and customers update. Plan the release early enough to leave time for the Meta CAPI parallel run before March 17, 2027
* **Old app versions:** customers who don't update keep the old app, without the new SDK. Track adoption of the new version
* **App Tracking Transparency:** affects which identifiers can be collected and shared with Meta. Confirm the rules with Privacy
* **Parallel running:** the new SDK and the Adobe Mobile SDK both run until Task 23

## Acceptance Criteria

* The new SDK is in a production release of the iOS app
* Test events reach the tool and pass schema validation
* Identity is set correctly for signed-in and anonymous users
* Consent is applied
* Adoption of the release is tracked

## Dependencies

* Task 6: Tool setup
* Task 7: Wrapper libraries (Swift)
* The iOS development team and the app release schedule
* Privacy: consent and App Tracking Transparency rules

## Open Questions

* What is the app release schedule up to March 17, 2027?
* Is the Meta SDK in the iOS app today? (see WS1 Task 8)
* Does the app use the Adobe Mobile SDK for anything other than RT CDP? (see Task 1)
* How quickly do customers usually adopt a new app version?
