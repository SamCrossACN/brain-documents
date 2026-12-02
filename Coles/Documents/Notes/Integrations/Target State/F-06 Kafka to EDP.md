# F-06: Kafka to EDP hub + Unified Customer Data Store

| | |
|---|---|
| **ID** | F-06 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Kafka |
| **To** | EDP hub + Unified Customer Data Store |
| **Data** | All events (landing) |
| **Mode** | Automated |
| **Mechanism** | Kafka to Snowflake integration |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS1, WS3, WS5 |
| **Owner of sending side** | Integrations / API Management team |
| **Owner of receiving side** | Data team (Snowflake) |

## What it is

Every event on Kafka lands in Snowflake (EDP) through the Kafka to Snowflake integration. This task is the integration capability only; data models and analytics on top belong to the Data team (WS5).

## What happens to it

New (WS3 Task 14).

## Notes and risks

- Landing design and ownership sit with the Data team.

## Related tasks

- [WS3 Task 14: Kafka to Snowflake (EDP) Integration](../03_WS3_Event_Collection/14 Kafka Snowflake Integration.md)
- [WS3 Task 13: Kafka Provisioning and Topic Strategy](../03_WS3_Event_Collection/13 Kafka Topics.md)

## Sources

- `01_WS1_CDP_Consolidation/01 Amperity Writeback.md`
- `01_WS1_CDP_Consolidation/02 EDP Amperity Share.md`
- `03_WS3_Event_Collection/13 Kafka Topics.md`
- `03_WS3_Event_Collection/14 Kafka Snowflake Integration.md`
- `03_WS3_Event_Collection/15 Kafka Braze Integration.md`
- `05_WS5_Data_Uplift.md`
