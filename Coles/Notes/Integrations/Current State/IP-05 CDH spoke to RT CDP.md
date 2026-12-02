# IP-05: CDH spoke to Adobe RT CDP

| | |
|---|---|
| **ID** | IP-05 (current-state register, Current_State_Solution_Overview.md) |
| **From** | CDH spoke |
| **To** | Adobe RT CDP |
| **Data** | Customer attributes (batch) |
| **Mode** | Automated |
| **Mechanism** | Batch file |
| **Lifecycle** | Current state only (retired or replaced) |
| **Change** | Retire |
| **Workstreams** | WS1, WS3, WS5 |
| **Owner of sending side** | Data team (Snowflake) |
| **Owner of receiving side** | Adobe platform team (RT CDP, Target) |

## What it is

The CDH spoke sends customer attributes to Adobe RT CDP as a batch file.

## What happens to it

Retire.

## Known unknowns

- Attributes
- schedule

## Notes and risks

- Retired with RT CDP. Which attributes are sent, how the file is generated and its schedule are unknown.
- CDH also feeds Amperity (IP-14), so retiring CDH affects both consumers. RT CDP goes with the decommission; Amperity is covered by the parallel EDP bridge.

## Related tasks

- [WS1 Task 2: EDP to Amperity Data Share](../01_WS1_CDP_Consolidation/02 EDP Amperity Share.md)

## Related discovery questions

From Discovery_Questions_Jira.csv:

- **CDH import: attributes:** What customer attributes are included in the CDH file import into Adobe RT CDP?

## Sources

- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/02 EDP Amperity Share.md`
- `05_WS5_Data_Uplift.md`
- `Current_State_Solution_Overview.md`
