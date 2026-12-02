# F-07: Kafka to Braze

| | |
|---|---|
| **ID** | F-07 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Kafka |
| **To** | Braze |
| **Data** | Events (real-time) |
| **Mode** | Automated |
| **Mechanism** | Kafka to Braze integration |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS2, WS3, WS4 |
| **Owner of sending side** | Integrations / API Management team |
| **Owner of receiving side** | Braze platform team |

## What it is

Events flow from Kafka to Braze so it can trigger real-time journeys. This is the integration capability only; which events are sent and the journeys they trigger belong to the use case tasks and WS2.

## What happens to it

New (WS3 Task 15).

## Notes and risks

- Depends on the Braze go-live date and the external_id decision (WS2).

## Related tasks

- [WS3 Task 15: Kafka to Braze Integration](../03_WS3_Event_Collection/15 Kafka Braze Integration.md)
- [WS3 Task 13: Kafka Provisioning and Topic Strategy](../03_WS3_Event_Collection/13 Kafka Topics.md)
- [WS3 Task 21: Phase 2, Abandoned Cart and Abandoned Browse](../03_WS3_Event_Collection/21 Phase2 Abandoned Cart Browse.md)

## Sources

- `02_WS2_CEP_Uplift.md`
- `03_WS3_Event_Collection/13 Kafka Topics.md`
- `03_WS3_Event_Collection/14 Kafka Snowflake Integration.md`
- `03_WS3_Event_Collection/15 Kafka Braze Integration.md`
