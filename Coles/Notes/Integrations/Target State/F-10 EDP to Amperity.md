# F-10: EDP hub + Unified Customer Data Store to Amperity CDP

| | |
|---|---|
| **ID** | F-10 (added while building the Solution Hub; no ID in the source documents) |
| **From** | EDP hub + Unified Customer Data Store |
| **To** | Amperity CDP |
| **Data** | Profiles, txns, attributes (Share Out) |
| **Mode** | Automated |
| **Mechanism** | Bidirectional Snowflake bridge: EDP Share Out |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS1, WS2, WS3, WS4, WS5 |
| **Owner of sending side** | Data team (Snowflake) |
| **Owner of receiving side** | Amperity platform team |

## What it is

The new secure data share from the Enterprise Data Platform (EDP Share Out) to Amperity replaces the share from the CDH spoke. It carries profiles, transactions, pre-calculated (complex) attributes and, in the interim, trade offer eligible lists.

## What happens to it

New (WS1 Task 2, WS5).

## Notes and risks

- Rule from now on: any new data requirement for Amperity flows through the EDP share; nothing new is added to the CDH share.
- Depends on the Unified Customer Data Store design in EDP (WS5).

## Related tasks

- [WS1 Task 2: EDP to Amperity Data Share](../01_WS1_CDP_Consolidation/02 EDP Amperity Share.md)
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
