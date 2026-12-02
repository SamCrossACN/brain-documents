# IP-02: Adobe Web / Mobile SDK to Meta (paid social)

| | |
|---|---|
| **ID** | IP-02 (current-state register, Current_State_Solution_Overview.md) |
| **From** | Adobe Web / Mobile SDK |
| **To** | Meta (paid social) |
| **Data** | Conversion events (CAPI) |
| **Mode** | Automated |
| **Mechanism** | SDK event forwarding (server-side) |
| **Lifecycle** | Current state only (retired or replaced) |
| **Change** | Replace |
| **Workstreams** | WS1, WS3 |
| **Owner of sending side** | Adobe platform team (RT CDP, Target) |
| **Owner of receiving side** | Paid Social team |

## What it is

The Adobe Web SDK forwards conversion events to the Meta Conversions API server-side through event forwarding. This is part of the RT CDP licence and stops on 17 March 2027.

## What happens to it

Replace before 17 Mar 2027 (see Meta CAPI BRD).

## Known unknowns

- Events sent
- event_id
- EMQ score

## Notes and risks

- Primary requirement is non-degradation: Meta ad measurement, optimisation and audience performance must stay the same or improve.
- The replacement must be deduplicated against the pixel (shared event_id; the order number for purchases) and validated in a parallel run before the switch-off.
- Open decision: where the server-side purchase event comes from (event collection tool, Amperity, or digital receipts via Kafka). Full requirements are in Meta CAPI BRD.md.

## Related tasks

- [WS1 Task 8: Meta CAPI Migration](../01_WS1_CDP_Consolidation/08 Meta CAPI Migration.md)
- [WS3 Task 20: Phase 1, Meta CAPI](../03_WS3_Event_Collection/20 Phase1 Meta CAPI.md)
- [WS3 Task 19: Kafka-First Readiness and Contingency Decision](../03_WS3_Event_Collection/19 Kafka Readiness Contingency.md)
- [WS3 Task 1: Adobe SDK Current-State Audit](../03_WS3_Event_Collection/01 Adobe SDK Audit.md)

## Sources

- `01_WS1_CDP_Consolidation/08 Meta CAPI Migration.md`
- `03_WS3_Event_Collection/01 Adobe SDK Audit.md`
- `03_WS3_Event_Collection/20 Phase1 Meta CAPI.md`
- `03_WS3_Event_Collection/23 Adobe SDK Decommission.md`
- `Current_State_Solution_Overview.md`
- `Meta CAPI BRD.md`
