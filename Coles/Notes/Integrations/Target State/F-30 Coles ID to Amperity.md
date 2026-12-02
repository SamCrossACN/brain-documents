# F-30: Coles ID to Amperity CDP

| | |
|---|---|
| **ID** | F-30 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Coles ID |
| **To** | Amperity CDP |
| **Data** | Registration event (RNS) |
| **Mode** | Automated |
| **Mechanism** | Amperity real-time API (server-side) |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS1, WS2, WS3, WS4, WS5 |
| **Owner of sending side** | Coles ID platform team |
| **Owner of receiving side** | Amperity platform team |

## What it is

A server-side registration event from Coles ID goes to Amperity's Real-time API, so a new registrant enters the registered not shopped audience before the next database run.

## What happens to it

New, proposed (WS1 Task 7).

## Notes and risks

- Proposed. Client-side on the registration page is the interim fallback.

## Related tasks

- [WS1 Task 7: Registered Not Shopped audiences](../01_WS1_CDP_Consolidation/07 RNS Audiences.md)

## Sources

- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/01 Amperity Writeback.md`
- `01_WS1_CDP_Consolidation/07 RNS Audiences.md`
- `03_WS3_Event_Collection/17 Coles ID Kafka Producer.md`
- `Current_State_Solution_Overview.md`
- `Issues/01 ISS1 Stitching Concerns.md`
