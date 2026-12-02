# IP-13: EDP hub + Unified Customer Data Store to CDH spoke

| | |
|---|---|
| **ID** | IP-13 (current-state register, Current_State_Solution_Overview.md) |
| **From** | EDP hub + Unified Customer Data Store |
| **To** | CDH spoke |
| **Data** | Profiles, transactions |
| **Mode** | Automated |
| **Mechanism** | Snowflake internal |
| **Lifecycle** | Current state only (retired or replaced) |
| **Change** | Retire |
| **Workstreams** | WS1, WS3, WS5 |
| **Owner of sending side** | Data team (Snowflake) |
| **Owner of receiving side** | Data team (Snowflake) |

## What it is

The EDP hub feeds the CDH spoke with profiles and transactions inside Snowflake.

## What happens to it

Retire.

## Notes and risks

- Retired when the CDH spoke is decommissioned (WS5), after the EDP bridge is validated.

## Related tasks

- [WS1 Task 2: EDP to Amperity Data Share](../01_WS1_CDP_Consolidation/02 EDP Amperity Share.md)

## Sources

- `01_WS1_CDP_Consolidation/01 Amperity Writeback.md`
- `01_WS1_CDP_Consolidation/02 EDP Amperity Share.md`
- `05_WS5_Data_Uplift.md`
- `Current_State_Solution_Overview.md`
