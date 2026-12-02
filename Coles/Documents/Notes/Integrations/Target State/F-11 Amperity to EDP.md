# F-11: Amperity CDP to EDP hub + Unified Customer Data Store

| | |
|---|---|
| **ID** | F-11 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Amperity CDP |
| **To** | EDP hub + Unified Customer Data Store |
| **Data** | Golden ID, attributes, audience flags (Share In) |
| **Mode** | Automated |
| **Mechanism** | Bidirectional Snowflake bridge: EDP Share In |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS1, WS2, WS3, WS4, WS5 |
| **Owner of sending side** | Amperity platform team |
| **Owner of receiving side** | Data team (Snowflake) |

## What it is

Amperity writes golden ID, calculated attributes and audience membership back to EDP (EDP Share In), the return half of the bidirectional bridge.

## What happens to it

New (WS1 Task 1).

## Notes and risks

- Written-back data must not flow back to Amperity through the EDP share as if it were source data (circular dependency).
- Per-profile rule: writing back a merged Customer 360 must not lead to golden-ID dedupe downstream. Activation stays per profile.
- Which Amperity-calculated attributes come back is decided by the attribute ownership framework (WS1/WS5).

## Related tasks

- [WS1 Task 1: Amperity Writeback](../01_WS1_CDP_Consolidation/01 Amperity Writeback.md)

## Related discovery questions

From Discovery_Questions_Jira.csv:

- **Bridge: bidirectional capability:** Confirm with Amperity/Snowflake how the bidirectional EDP bridge and golden ID writeback will be configured.

## Sources

- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/01 Amperity Writeback.md`
- `01_WS1_CDP_Consolidation/02 EDP Amperity Share.md`
- `05_WS5_Data_Uplift.md`
- `Issues/01 ISS1 Stitching Concerns.md`
