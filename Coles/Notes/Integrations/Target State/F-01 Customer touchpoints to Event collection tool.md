# F-01: Customer touchpoints to Event collection tool

| | |
|---|---|
| **ID** | F-01 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Customer touchpoints |
| **To** | Event collection tool |
| **Data** | Behavioural events (SDK) |
| **Mode** | Automated |
| **Mechanism** | Event collection SDK via wrapper libraries |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS3 |
| **Owner of sending side** | Platform group (see members) |
| **Owner of receiving side** | Event Collection team (lead) |

## What it is

Events from the supermarket website, Liquorland website, iOS app and Android app are collected by the new event collection tool (Snowplow or Rudderstack, decision pending) through thin wrapper libraries per platform (Java for AEM and Sitecore, Swift for iOS, Kotlin for Android). All events follow the canonical event schema.

## What happens to it

New (WS3 Tasks 6 to 11).

## Notes and risks

- The data layer must exist before SDK implementation. The supermarket data layer is documented in Task 4; the Liquorland data layer does not exist and is built in Task 5.
- Phased: Phase 1 supermarket, iOS and Android (Liquorland excluded); Phase 2 adds Liquorland; Phase 3 covers all four channels.

## Related tasks

- [WS3 Task 2: Event Collection Tool Selection](../03_WS3_Event_Collection/02 Event Collection Tool Selection.md)
- [WS3 Task 3: Canonical Event Schema and Governance](../03_WS3_Event_Collection/03 Canonical Event Schema.md)
- [WS3 Task 6: Event Collection Tool Setup](../03_WS3_Event_Collection/06 Event Collection Tool Setup.md)
- [WS3 Task 7: Wrapper Libraries](../03_WS3_Event_Collection/07 Wrapper Libraries.md)
- [WS3 Task 8: Supermarket Website Implementation (AEM and Adobe Launch)](../03_WS3_Event_Collection/08 Supermarket Web Implementation.md)
- [WS3 Task 9: Liquorland Website Implementation (Sitecore and GTM)](../03_WS3_Event_Collection/09 Liquorland Web Implementation.md)
- [WS3 Task 10: iOS App Implementation](../03_WS3_Event_Collection/10 iOS App Implementation.md)
- [WS3 Task 11: Android App Implementation](../03_WS3_Event_Collection/11 Android App Implementation.md)

## Sources

- `03_WS3_Event_Collection.md`
- `03_WS3_Event_Collection/02 Event Collection Tool Selection.md`
- `03_WS3_Event_Collection/06 Event Collection Tool Setup.md`
- `03_WS3_Event_Collection/07 Wrapper Libraries.md`
