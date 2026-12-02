# IP-14: CDH spoke to Amperity CDP

| | |
|---|---|
| **ID** | IP-14 (current-state register, Current_State_Solution_Overview.md) |
| **From** | CDH spoke |
| **To** | Amperity CDP |
| **Data** | Profiles + all supermarket txns |
| **Mode** | Automated |
| **Mechanism** | One-way Snowflake-to-Snowflake bridge |
| **Lifecycle** | Current and target state |
| **Change** | Parallel run, then retire |
| **Workstreams** | WS1, WS2, WS4, WS5 |
| **Owner of sending side** | Data team (Snowflake) |
| **Owner of receiving side** | Amperity platform team |

## What it is

CDH views are shared over a secure, one-way Snowflake-to-Snowflake bridge into Amperity's Snowflake instance. It carries customer profiles and all supermarket transactions (online and offline). Amperity reads from that instance.

## What happens to it

Run in parallel with the EDP bridge, then retire.

## Notes and risks

- Interim: runs in parallel with the new bidirectional EDP bridge (F-10, F-11). Rule from now on: nothing new is added to the CDH share.
- Final: the CDH bridge and the CDH spoke are decommissioned once the EDP bridge is validated.

## Related tasks

- [WS1 Task 2: EDP to Amperity Data Share](../01_WS1_CDP_Consolidation/02 EDP Amperity Share.md)
- [WS1 Task 1: Amperity Writeback](../01_WS1_CDP_Consolidation/01 Amperity Writeback.md)

## Sources

- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/01 Amperity Writeback.md`
- `01_WS1_CDP_Consolidation/02 EDP Amperity Share.md`
- `05_WS5_Data_Uplift.md`
- `Current_State_Solution_Overview.md`
- `Issues/01 ISS1 Stitching Concerns.md`
