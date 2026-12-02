# IP-15: Flybuys to Amperity CDP

| | |
|---|---|
| **ID** | IP-15 (current-state register, Current_State_Solution_Overview.md) |
| **From** | Flybuys |
| **To** | Amperity CDP |
| **Data** | Points, redemptions (route TBC) |
| **Mode** | Automated |
| **Mechanism** | TBC |
| **Lifecycle** | Current state only (retired or replaced) |
| **Change** | Via EDP (TBC) |
| **Workstreams** | WS1, WS2, WS4, WS5 |
| **Owner of sending side** | Flybuys (external partner) |
| **Owner of receiving side** | Amperity platform team |

## What it is

Flybuys points balance, redemption history and earning activity flow into Amperity. The route is not confirmed.

## What happens to it

Via EDP (F-27), TBC.

## Known unknowns

- Route

## Notes and risks

- Amperity stitches Flybuys ID with Coles ID. Flybuys and Coles ID profiles stay separate for activation: every profile is contacted on its own, with no golden-ID dedupe.
- Target: via EDP (F-27), to be confirmed.

## Related discovery questions

From Discovery_Questions_Jira.csv:

- **Current state: Flybuys route to Amperity:** Confirm the integration route by which Flybuys data reaches Amperity today.

## Sources

- `00_Project_Overview.md`
- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/01 Amperity Writeback.md`
- `Current_State_Solution_Overview.md`
- `Issues/01 ISS1 Stitching Concerns.md`
