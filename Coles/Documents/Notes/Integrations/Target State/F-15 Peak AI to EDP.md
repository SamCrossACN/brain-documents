# F-15: Peak AI to EDP hub + Unified Customer Data Store

| | |
|---|---|
| **ID** | F-15 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Peak AI |
| **To** | EDP hub + Unified Customer Data Store |
| **Data** | Model output ⇄ features |
| **Mode** | Automated (two-way) |
| **Mechanism** | Peak AI connected to EDP |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS1, WS3, WS5 |
| **Owner of sending side** | Owner TBC |
| **Owner of receiving side** | Data team (Snowflake) |

## What it is

Peak AI connects to EDP instead of CDH and shares its model output back to EDP. EDP then shares the recommender output with Amperity.

## What happens to it

New (WS1 Task 6).

## Notes and risks

- Interim: Peak AI stays connected to CDH, and the audience is shared to Amperity via the EDP share out.

## Related tasks

- [WS1 Task 6: PeakAI Process Migration](../01_WS1_CDP_Consolidation/06 PeakAI Process.md)

## Sources

- `01_WS1_CDP_Consolidation/01 Amperity Writeback.md`
- `01_WS1_CDP_Consolidation/02 EDP Amperity Share.md`
- `01_WS1_CDP_Consolidation/06 PeakAI Process.md`
- `05_WS5_Data_Uplift.md`
- `Current_State_Solution_Overview.md`
