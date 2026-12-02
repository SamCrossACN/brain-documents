# F-04: Coles ID to Kafka

| | |
|---|---|
| **ID** | F-04 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Coles ID |
| **To** | Kafka |
| **Data** | Profile events (producer) |
| **Mode** | Automated |
| **Mechanism** | Kafka producer in Coles ID |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS1, WS3 |
| **Owner of sending side** | Coles ID platform team |
| **Owner of receiving side** | Integrations / API Management team |

## What it is

A Kafka producer in the Coles ID platform publishes sign-up, authentication and profile-update events straight to Kafka, bypassing the event collection tool to keep licence costs down.

## What happens to it

New (WS3 Task 17).

## Notes and risks

- Some events carry PII, so consumer access must be restricted to what each destination needs.
- Needs early commitment from the Coles ID team on timeline and SLA.

## Related tasks

- [WS3 Task 17: Coles ID to Kafka Producer](../03_WS3_Event_Collection/17 Coles ID Kafka Producer.md)
- [WS3 Task 16: Internal Event Sources Discovery](../03_WS3_Event_Collection/16 Internal Sources Discovery.md)
- [WS3 Task 13: Kafka Provisioning and Topic Strategy](../03_WS3_Event_Collection/13 Kafka Topics.md)

## Sources

- `01_WS1_CDP_Consolidation/07 RNS Audiences.md`
- `03_WS3_Event_Collection/13 Kafka Topics.md`
- `03_WS3_Event_Collection/14 Kafka Snowflake Integration.md`
- `03_WS3_Event_Collection/15 Kafka Braze Integration.md`
- `03_WS3_Event_Collection/17 Coles ID Kafka Producer.md`
- `Current_State_Solution_Overview.md`
