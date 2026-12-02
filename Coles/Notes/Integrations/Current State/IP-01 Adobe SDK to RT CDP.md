# IP-01: Adobe Web / Mobile SDK to Adobe RT CDP

| | |
|---|---|
| **ID** | IP-01 (current-state register, Current_State_Solution_Overview.md) |
| **From** | Adobe Web / Mobile SDK |
| **To** | Adobe RT CDP |
| **Data** | Max 10 events (real-time) |
| **Mode** | Automated |
| **Mechanism** | Adobe Web / Mobile SDK, streaming |
| **Lifecycle** | Current state only (retired or replaced) |
| **Change** | Replace |
| **Workstreams** | WS1, WS3 |
| **Owner of sending side** | Adobe platform team (RT CDP, Target) |
| **Owner of receiving side** | Adobe platform team (RT CDP, Target) |

## What it is

The SDK streams up to 10 configured events to Adobe RT CDP in real time. They are used mainly for the abandoned cart and abandoned browse journeys. RT CDP is also where several other real-time logic items run (registered not shopped, holdout and strata assignment).

## What happens to it

Replace with event collection tool, APIM and Kafka.

## Known unknowns

- Event list
- schemas

## Notes and risks

- Replaced by the event collection tool, APIM and Kafka (F-01, F-02, F-03). Abandoned cart and browse move in WS3 Phase 2 (Task 21).
- Other teams may use SDK data inside RT CDP. Check with RT CDP users before retiring any event.

## Related tasks

- [WS3 Task 1: Adobe SDK Current-State Audit](../03_WS3_Event_Collection/01 Adobe SDK Audit.md)
- [WS3 Task 21: Phase 2, Abandoned Cart and Abandoned Browse](../03_WS3_Event_Collection/21 Phase2 Abandoned Cart Browse.md)
- [WS3 Task 23: Adobe SDK Decommission](../03_WS3_Event_Collection/23 Adobe SDK Decommission.md)

## Sources

- `01_WS1_CDP_Consolidation.md`
- `03_WS3_Event_Collection/01 Adobe SDK Audit.md`
- `03_WS3_Event_Collection/23 Adobe SDK Decommission.md`
- `Current_State_Solution_Overview.md`
- `Meta CAPI BRD.md`
