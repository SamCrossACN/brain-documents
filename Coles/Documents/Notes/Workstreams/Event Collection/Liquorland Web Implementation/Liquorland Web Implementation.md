# Task 9: Liquorland Website Implementation (Sitecore and GTM)

## Purpose

This task implements the event collection tool on the Liquorland website, through Google Tag Manager and in Sitecore. Liquorland isn't in Phase 1. It joins in Phase 2 (abandoned cart and abandoned browse).

This task delivers the capability: the tool is live on the site and can send canonical events. The events each use case needs are added by the use case tasks (Tasks 21 and 22).

## Scope

**In scope:**
* Configuring GTM to load the tool and send events from the new data layer (Task 5)
* The Java wrapper (Task 7) in Sitecore, for any server-side events
* Identity: Coles ID when signed in (to confirm for Liquorland), anonymous ID otherwise
* Consent handling
* Development, test and production deployment
* Testing

**Out of scope:**
* Building the data layer (Task 5)
* Event definitions (use case tasks)
* Liquorland analytics and personalisation (not changing)

## Architecture

### Target Architecture

#### Platforms

* Liquorland website (Sitecore)
  * Data layer (Task 5)
  * Java wrapper (Task 7), for server-side events
* Google Tag Manager
  * Event collection tool
* Event collection tool

#### Process

* Sitecore pages populate the data layer
* GTM triggers read the data layer and send events to the event collection tool
* Server-side events, if any, are sent from Sitecore through the Java wrapper

## Key Considerations

* **Data layer first:** this task can't start until the Liquorland data layer is built (Task 5)
* **Consistency with the supermarket:** the events must be the same as on the supermarket website, so downstream systems treat them the same way
* **Existing tags:** check that the existing GTM tags for analytics and personalisation still work

## Acceptance Criteria

* The tool is live on the Liquorland website in production
* Test events reach the tool and pass schema validation
* Identity is set correctly for signed-in and anonymous users
* Consent is applied
* Existing GTM tags are confirmed unaffected

## Dependencies

* Task 5: Liquorland data layer
* Task 6: Tool setup
* Task 7: Wrapper libraries
* The Sitecore development team and the GTM owner
* Privacy: consent rules

## Open Questions

* Do Liquorland customers sign in with Coles ID?
* Which events are captured client-side and which server-side?
* Does the Liquorland website have an Adobe SDK today? (see Task 1)
