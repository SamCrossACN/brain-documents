# Task 7: Wrapper Libraries

## Purpose

This task builds a thin wrapper library per platform around the event collection tool's SDK. All channels then send events the same way and follow the canonical event schema (Task 3).

| Library | Used by |
|---|---|
| Java | Supermarket website (AEM) and Liquorland website (Sitecore) |
| Swift | iOS app |
| Kotlin | Android app |

The wrappers provide the capability to send canonical events. Which events are sent belongs to the use case tasks (Tasks 20 to 22).

## Scope

**In scope:**
* Typed event builders that follow the canonical schema, generated from it where possible
* Filling in the common metadata envelope (event_id, timestamp, source, user_id, anonymous_id, schema_version)
* Validating events against the schema before sending
* A consent check before sending
* Configuration per environment (credentials and endpoints)
* Versioning tied to the schema version
* Packaging and distribution (for example Maven for Java, Swift Package Manager for iOS, Gradle for Android)
* Unit tests and developer documentation

**Out of scope:**
* Calling the wrappers in each channel (Tasks 8 to 11)
* Event definitions (use case tasks)

## Key Considerations

* **Generate, don't hand-write:** generating the event builders from the schema repo stops the platforms drifting apart
* **Web client-side tracking:** the Java wrapper is for server-side tracking in AEM and Sitecore. Browser events captured through Adobe Launch and GTM will use the tool's JavaScript SDK. Confirm whether a JavaScript wrapper is also needed (see Open Questions)
* **Meta matching data:** Meta needs fbp/fbc cookies, client IP and user agent. These are only available in the browser or in the incoming web request, so the web wrappers must pass them through (see WS1 Task 8)
* **Upgrades:** a schema change means a new wrapper version. Mobile apps only pick it up in the next app release

## Acceptance Criteria

* All three libraries are published to the internal package repositories
* Each validates events against the current schema and fills in the envelope
* Unit tests pass for every event in the schema
* A test event from each library reaches the tool's development environment
* Developer documentation is published

## Dependencies

* Task 2: Tool selection (the SDKs being wrapped)
* Task 3: Canonical event schema
* Task 6: Tool setup (development credentials)
* Web, iOS and Android development teams

## Open Questions

* Are web events tracked server-side (Java in AEM and Sitecore), client-side (JavaScript through Adobe Launch and GTM), or both?
* If client-side, is a JavaScript wrapper needed too?
* Who builds and maintains the wrappers: a central team or each platform team?
