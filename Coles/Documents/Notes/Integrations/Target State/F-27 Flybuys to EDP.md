# F-27: Flybuys to EDP hub + Unified Customer Data Store

> **Inferred.** This flow is not stated explicitly in the source documents. It was derived from related text and should be confirmed.

| | |
|---|---|
| **ID** | F-27 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Flybuys |
| **To** | EDP hub + Unified Customer Data Store |
| **Data** | Points, redemptions (route TBC) |
| **Mode** | Automated |
| **Mechanism** | TBC |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS1, WS3, WS5 |
| **Owner of sending side** | Flybuys (external partner) |
| **Owner of receiving side** | Data team (Snowflake) |

## What it is

Flybuys data (points, redemptions, earning activity) reaches Amperity via EDP. The documents say 'via EDP (TBC)', so the route is inferred.

## What happens to it

Via EDP, TBC.

## Notes and risks

- Flybuys and Coles ID profiles stay separate; no golden-ID dedupe at activation.

## Sources

- `00_Project_Overview.md`
- `01_WS1_CDP_Consolidation/01 Amperity Writeback.md`
- `01_WS1_CDP_Consolidation/02 EDP Amperity Share.md`
- `05_WS5_Data_Uplift.md`
- `Current_State_Solution_Overview.md`
