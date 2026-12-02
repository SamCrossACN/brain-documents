# IP-16: Amperity CDP to Meta (paid social)

| | |
|---|---|
| **ID** | IP-16 (current-state register, Current_State_Solution_Overview.md) |
| **From** | Amperity CDP |
| **To** | Meta (paid social) |
| **Data** | Audiences |
| **Mode** | Automated |
| **Mechanism** | Native destination |
| **Lifecycle** | Current and target state |
| **Change** | Keep |
| **Workstreams** | WS1, WS2, WS3, WS4, WS5 |
| **Owner of sending side** | Amperity platform team |
| **Owner of receiving side** | Paid Social team |

## What it is

Amperity sends audiences to Meta (Facebook) through a native destination. Amperity is currently the main tool for selecting audiences for retail and paid media.

## What happens to it

Keep.

## Notes and risks

- Unchanged. If Meta CAPI purchase events are sent from Amperity (Option B in WS1 Task 8), this destination would also carry transaction data.

## Related tasks

- [WS1 Task 8: Meta CAPI Migration](../01_WS1_CDP_Consolidation/08 Meta CAPI Migration.md)

## Sources

- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/01 Amperity Writeback.md`
- `01_WS1_CDP_Consolidation/08 Meta CAPI Migration.md`
- `03_WS3_Event_Collection/20 Phase1 Meta CAPI.md`
- `Current_State_Solution_Overview.md`
- `Issues/01 ISS1 Stitching Concerns.md`
- `Meta CAPI BRD.md`
