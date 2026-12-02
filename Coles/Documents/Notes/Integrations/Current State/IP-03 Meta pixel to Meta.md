# IP-03: Meta pixel to Meta (paid social)

| | |
|---|---|
| **ID** | IP-03 (current-state register, Current_State_Solution_Overview.md) |
| **From** | Meta pixel |
| **To** | Meta (paid social) |
| **Data** | Conversion + browsing events |
| **Mode** | Automated |
| **Mechanism** | Meta pixel (browser) |
| **Lifecycle** | Current and target state |
| **Change** | Keep |
| **Workstreams** | WS1, WS3 |
| **Owner of sending side** | Paid Social team |
| **Owner of receiving side** | Paid Social team |

## What it is

The Meta pixel sends browser-side conversion and browsing events from the supermarket website to Meta.

## What happens to it

Keep.

## Known unknowns

- Confirm pixel events and dedup setup

## Notes and risks

- The pixel stays on the website.
- Pixel and server-side events need to share an event_id so Meta can deduplicate them. Pixel events and deduplication setup still need confirming.

## Related tasks

- [WS1 Task 8: Meta CAPI Migration](../01_WS1_CDP_Consolidation/08 Meta CAPI Migration.md)
- [WS3 Task 20: Phase 1, Meta CAPI](../03_WS3_Event_Collection/20 Phase1 Meta CAPI.md)

## Sources

- `01_WS1_CDP_Consolidation/08 Meta CAPI Migration.md`
- `03_WS3_Event_Collection.md`
- `03_WS3_Event_Collection/20 Phase1 Meta CAPI.md`
- `Current_State_Solution_Overview.md`
- `Meta CAPI BRD.md`
