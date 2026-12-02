# F-05: Digital receipts to Kafka

| | |
|---|---|
| **ID** | F-05 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Digital receipts |
| **To** | Kafka |
| **Data** | Purchase events (producer) |
| **Mode** | Automated |
| **Mechanism** | Kafka producer in digital receipts |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS3 |
| **Owner of sending side** | Digital receipts team |
| **Owner of receiving side** | Integrations / API Management team |

## What it is

A Kafka producer in the digital receipts system publishes online and offline purchase events straight to Kafka. Digital receipts give a guaranteed, server-side record of each purchase.

## What happens to it

New (WS3 Task 18).

## Notes and risks

- Actual latency of receipt generation (real time, batch, up to 24 hours) is unknown.
- Also an option (Option C) for the server-side Meta CAPI purchase event.

## Related tasks

- [WS3 Task 18: Digital Receipts to Kafka Producer](../03_WS3_Event_Collection/18 Digital Receipts Kafka Producer.md)
- [WS3 Task 16: Internal Event Sources Discovery](../03_WS3_Event_Collection/16 Internal Sources Discovery.md)
- [WS3 Task 13: Kafka Provisioning and Topic Strategy](../03_WS3_Event_Collection/13 Kafka Topics.md)

## Sources

- `01_WS1_CDP_Consolidation/08 Meta CAPI Migration.md`
- `03_WS3_Event_Collection/13 Kafka Topics.md`
- `03_WS3_Event_Collection/14 Kafka Snowflake Integration.md`
- `03_WS3_Event_Collection/15 Kafka Braze Integration.md`
- `03_WS3_Event_Collection/18 Digital Receipts Kafka Producer.md`
