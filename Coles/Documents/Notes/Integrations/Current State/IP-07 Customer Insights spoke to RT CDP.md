# IP-07: Customer Insights spoke to Adobe RT CDP

| | |
|---|---|
| **ID** | IP-07 (current-state register, Current_State_Solution_Overview.md) |
| **From** | Customer Insights spoke |
| **To** | Adobe RT CDP |
| **Data** | Trade offer eligible lists |
| **Mode** | Manual (person in the loop) |
| **Mechanism** | Batch file |
| **Lifecycle** | Current state only (retired or replaced) |
| **Change** | Replace |
| **Workstreams** | WS1, WS3, WS5 |
| **Owner of sending side** | Customer Insights team |
| **Owner of receiving side** | Adobe platform team (RT CDP, Target) |

## What it is

Trade offer eligible lists built by the Customer Insights team in its Snowflake spoke are manually imported into Adobe RT CDP, from where they reach Responsys (email) and Adobe Target.

## What happens to it

Replace: spoke to EDP to Amperity, automated (F-13).

## Known unknowns

- Schema
- schedule

## Notes and risks

- Interim replacement (recommended for 17 March 2027): an automated spoke to EDP feed (F-13), then EDP to Amperity over the bidirectional bridge, then Amperity to Responsys and Adobe Target. Eligibility logic stays in the spoke.
- Contingency: a direct spoke to Amperity bridge, if routing through EDP is too complex in the design window.

## Related tasks

- [WS1 Task 3: Trade Offer Process Migration](../01_WS1_CDP_Consolidation/03 Trade Offer Process.md)
- [WS1 Task 5: Amperity to Responsys Integration](../01_WS1_CDP_Consolidation/05 Amperity Responsys Integration.md)
- [WS1 Task 4: Amperity to Adobe Target Integration](../01_WS1_CDP_Consolidation/04 Amperity Adobe Target Integration.md)

## Sources

- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/03 Trade Offer Process.md`
- `05_WS5_Data_Uplift.md`
- `Current_State_Solution_Overview.md`
