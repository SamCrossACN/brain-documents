# F-25: Braze to EDP hub + Unified Customer Data Store

| | |
|---|---|
| **ID** | F-25 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Braze |
| **To** | EDP hub + Unified Customer Data Store |
| **Data** | Messaging data (analytics) |
| **Mode** | Automated |
| **Mechanism** | Braze data export |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS1, WS2, WS3, WS4, WS5 |
| **Owner of sending side** | Braze platform team |
| **Owner of receiving side** | Data team (Snowflake) |

## What it is

Braze exports messaging data to Snowflake for unified analytics.

## What happens to it

New (WS2).

## Notes and risks

- Part of WS2; the Data team and Braze platform team share this.

## Sources

- `01_WS1_CDP_Consolidation/01 Amperity Writeback.md`
- `01_WS1_CDP_Consolidation/02 EDP Amperity Share.md`
- `02_WS2_CEP_Uplift.md`
- `03_WS3_Event_Collection/15 Kafka Braze Integration.md`
- `05_WS5_Data_Uplift.md`
