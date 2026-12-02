# IP-01a: Customer touchpoints to Adobe Web / Mobile SDK

| | |
|---|---|
| **ID** | IP-01a (added while building the Solution Hub; no ID in the source documents) |
| **From** | Customer touchpoints |
| **To** | Adobe Web / Mobile SDK |
| **Data** | Web + app events (SDK) |
| **Mode** | Automated |
| **Mechanism** | Not documented |
| **Lifecycle** | Current state only (retired or replaced) |
| **Change** | Replace |
| **Workstreams** | WS1, WS3 |
| **Owner of sending side** | Platform group (see members) |
| **Owner of receiving side** | Adobe platform team (RT CDP, Target) |

## What it is

Customer-facing web and app events are captured by the Adobe Web SDK (supermarket website, through Adobe Launch) and the Adobe Mobile SDK (iOS and Android apps). A maximum of 10 events are configured. Whether the Web SDK is also on the Liquorland website is not confirmed.

## What happens to it

Replaced by the event collection tool (F-01).

## Known unknowns

- Event list
- schemas

## Notes and risks

- The audit of what is actually configured is WS3 Task 1; it is the baseline for every replacement task.
- Adobe Analytics and Adobe Target on the supermarket site run on legacy at.js snippets, not the Web SDK, and are out of scope. They must not be removed by mistake when the SDK is decommissioned.

## Related tasks

- [WS3 Task 1: Adobe SDK Current-State Audit](../03_WS3_Event_Collection/01 Adobe SDK Audit.md)
- [WS3 Task 23: Adobe SDK Decommission](../03_WS3_Event_Collection/23 Adobe SDK Decommission.md)

## Sources

- `03_WS3_Event_Collection/01 Adobe SDK Audit.md`
- `03_WS3_Event_Collection/23 Adobe SDK Decommission.md`
- `Current_State_Solution_Overview.md`
- `Meta CAPI BRD.md`
