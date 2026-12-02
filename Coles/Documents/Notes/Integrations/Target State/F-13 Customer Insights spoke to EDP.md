# F-13: Customer Insights spoke to EDP hub + Unified Customer Data Store

| | |
|---|---|
| **ID** | F-13 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Customer Insights spoke |
| **To** | EDP hub + Unified Customer Data Store |
| **Data** | Eligible lists (interim, automated) |
| **Mode** | Automated |
| **Mechanism** | Automated spoke to EDP hub feed |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS1, WS3, WS5 |
| **Owner of sending side** | Customer Insights team |
| **Owner of receiving side** | Data team (Snowflake) |

## What it is

An automated feed carries the trade offer eligible lists from the Customer Insights spoke to the EDP hub (schema: customer ID, offer ID, eligibility dates, campaign attributes), then to Amperity over the bridge. It replaces the manual import into RT CDP.

## What happens to it

New (WS1 Task 3, WS5). Contingency: direct spoke to Amperity bridge.

## Notes and risks

- Needs a schema and schedule that meets campaign lead times, and the spoke's customer ID must join cleanly to Amperity's golden ID.
- Contingency: direct spoke to Amperity bridge (temporary). The go/no-go is decided in design.

## Related tasks

- [WS1 Task 3: Trade Offer Process Migration](../01_WS1_CDP_Consolidation/03 Trade Offer Process.md)

## Sources

- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/01 Amperity Writeback.md`
- `01_WS1_CDP_Consolidation/02 EDP Amperity Share.md`
- `01_WS1_CDP_Consolidation/03 Trade Offer Process.md`
- `05_WS5_Data_Uplift.md`
