# Task 8: Supermarket Website Implementation (AEM and Adobe Launch)

## Purpose

This task implements the event collection tool on the supermarket website, through Adobe Launch and in AEM. It's a Phase 1 channel, so it's on the critical path for Meta CAPI.

This task delivers the capability: the tool is live on the site and can send canonical events. The events each use case needs are added by the use case tasks (Tasks 20 to 22).

## Scope

**In scope:**
* Configuring Adobe Launch to load the tool and send events from the data layer (Task 4)
* The Java wrapper (Task 7) in AEM, for any server-side events
* Identity: Coles ID when signed in, anonymous ID otherwise
* Consent handling
* Passing through Meta matching data (fbp/fbc cookies, client IP, user agent)
* Development, test and production deployment
* Testing

**Out of scope:**
* Event definitions (use case tasks)
* Adobe Analytics and Adobe Target legacy snippets (not changing)
* Removing the Adobe Web SDK (Task 23)

## Architecture

### Target Architecture

#### Platforms

* Supermarket website (AEM)
  * Data layer (Task 4)
  * Java wrapper (Task 7), for server-side events
* Adobe Launch
  * Event collection tool
  * Adobe Web SDK (until Task 23)
  * Legacy Adobe Analytics and Adobe Target snippets (unchanged)
* Event collection tool

#### Process

* AEM pages populate the data layer
* Adobe Launch rules read the data layer and send events to the event collection tool
* Server-side events, if any, are sent from AEM through the Java wrapper
* The Adobe Web SDK keeps running alongside until the Meta CAPI parallel run passes and Task 23 removes it

## Key Considerations

* **Parallel running:** the new tool and the Adobe Web SDK both run until cutover. Check page performance with both loaded
* **No impact on Analytics and Target:** test that the legacy snippets still work
* **Code freeze:** check the holiday code freeze dates against the Phase 1 timeline

## Acceptance Criteria

* The tool is live on the supermarket website in production
* Test events reach the tool and pass schema validation
* Identity is set correctly for signed-in and anonymous users
* Consent is applied
* Meta matching data is captured
* Adobe Analytics and Target are confirmed unaffected
* Page performance is within the agreed limit

## Dependencies

* Task 4: Supermarket data layer
* Task 6: Tool setup
* Task 7: Wrapper libraries
* The AEM development team and the Adobe Launch owner
* Privacy: consent rules

## Open Questions

* Which events are captured client-side and which server-side? (see Task 7)
* What are the holiday code freeze dates?
* What is the acceptable impact on page performance?
