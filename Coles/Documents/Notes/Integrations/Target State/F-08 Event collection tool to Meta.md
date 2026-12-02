# F-08: Event collection tool to Meta (paid social)

> **Inferred.** This flow is not stated explicitly in the source documents. It was derived from related text and should be confirmed.

| | |
|---|---|
| **ID** | F-08 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Event collection tool |
| **To** | Meta (paid social) |
| **Data** | CAPI events (server-side) |
| **Mode** | Automated |
| **Mechanism** | Native CAPI destination or via Kafka |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS1, WS3 |
| **Owner of sending side** | Event Collection team (lead) |
| **Owner of receiving side** | Paid Social team |

## What it is

Server-side conversion events go from the event collection tool to the Meta Conversions API, replacing the Web SDK forwarding. The flow is inferred: whether it runs from the tool directly or via Kafka, and which events it carries, is not settled.

## What happens to it

New (WS3 Task 20). Source of purchase event still to be decided: Option A tool, B Amperity, C digital receipts.

## Notes and risks

- WS1 Task 8 proposes sending the server-side purchase event from Amperity instead (Option B). If adopted, this flow carries funnel events only.
- Contingency: if Kafka-first isn't ready for Phase 1, the tool's native Meta destination is used (WS3 Task 19).

## Related tasks

- [WS3 Task 20: Phase 1, Meta CAPI](../03_WS3_Event_Collection/20 Phase1 Meta CAPI.md)
- [WS1 Task 8: Meta CAPI Migration](../01_WS1_CDP_Consolidation/08 Meta CAPI Migration.md)
- [WS3 Task 19: Kafka-First Readiness and Contingency Decision](../03_WS3_Event_Collection/19 Kafka Readiness Contingency.md)

## Sources

- `01_WS1_CDP_Consolidation/08 Meta CAPI Migration.md`
- `03_WS3_Event_Collection.md`
- `03_WS3_Event_Collection/02 Event Collection Tool Selection.md`
- `03_WS3_Event_Collection/06 Event Collection Tool Setup.md`
- `03_WS3_Event_Collection/07 Wrapper Libraries.md`
- `03_WS3_Event_Collection/20 Phase1 Meta CAPI.md`
- `Meta CAPI BRD.md`
