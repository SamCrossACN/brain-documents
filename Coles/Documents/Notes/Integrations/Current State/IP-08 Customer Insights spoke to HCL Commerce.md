# IP-08: Customer Insights spoke to E-Commerce Management Center

| | |
|---|---|
| **ID** | IP-08 (current-state register, Current_State_Solution_Overview.md) |
| **From** | Customer Insights spoke |
| **To** | E-Commerce Management Center |
| **Data** | Trade offer eligible lists |
| **Mode** | Manual (person in the loop) |
| **Mechanism** | Batch file |
| **Lifecycle** | Current and target state |
| **Change** | Keep (out of scope) |
| **Workstreams** | WS1, WS4, WS5 |
| **Owner of sending side** | Customer Insights team |
| **Owner of receiving side** | Owner TBC |

## What it is

The same trade offer eligible lists are also imported manually into the E-Commerce Management Center (HCL Commerce), which applies the offer at purchase.

## What happens to it

Keep (out of scope).

## Notes and risks

- Out of scope and unchanged. It matters because eligibility is decided in one place (the spoke) for both marketing and e-commerce; rebuilding eligibility in Amperity would create a second definition that could drift.

## Related tasks

- [WS1 Task 3: Trade Offer Process Migration](../01_WS1_CDP_Consolidation/03 Trade Offer Process.md)

## Sources

- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/03 Trade Offer Process.md`
- `04_WS4_Offer_Management.md`
- `05_WS5_Data_Uplift.md`
- `Current_State_Solution_Overview.md`
