# F-03: APIM event endpoint to Kafka

| | |
|---|---|
| **ID** | F-03 (added while building the Solution Hub; no ID in the source documents) |
| **From** | APIM event endpoint |
| **To** | Kafka |
| **Data** | Validated events |
| **Mode** | Automated |
| **Mechanism** | APIM publishes to Kafka |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS3 |
| **Owner of sending side** | Integrations / API Management team |
| **Owner of receiving side** | Integrations / API Management team |

## What it is

APIM publishes validated external events to Kafka. Schema validation runs on this path against the canonical schema.

## What happens to it

New (WS3 Tasks 12, 13).

## Notes and risks

- Invalid events go to a dead letter topic rather than being dropped.

## Related tasks

- [WS3 Task 12: APIM Endpoint](../03_WS3_Event_Collection/12 APIM Endpoint.md)
- [WS3 Task 13: Kafka Provisioning and Topic Strategy](../03_WS3_Event_Collection/13 Kafka Topics.md)

## Sources

- `03_WS3_Event_Collection/12 APIM Endpoint.md`
- `03_WS3_Event_Collection/13 Kafka Topics.md`
- `03_WS3_Event_Collection/14 Kafka Snowflake Integration.md`
- `03_WS3_Event_Collection/15 Kafka Braze Integration.md`
