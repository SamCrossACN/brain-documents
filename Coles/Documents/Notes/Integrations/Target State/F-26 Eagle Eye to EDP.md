# F-26: Eagle Eye to EDP hub + Unified Customer Data Store

> **Inferred.** This flow is not stated explicitly in the source documents. It was derived from related text and should be confirmed.

| | |
|---|---|
| **ID** | F-26 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Eagle Eye |
| **To** | EDP hub + Unified Customer Data Store |
| **Data** | Offer exposure + redemption |
| **Mode** | Automated |
| **Mechanism** | To be defined |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS1, WS3, WS4, WS5 |
| **Owner of sending side** | Eagle Eye platform team |
| **Owner of receiving side** | Data team (Snowflake) |

## What it is

Offer exposure, uptake and redemption events from Eagle Eye land in Snowflake for offer performance analytics. Inferred from the scope matrix rows on offer redemption tracking and offer analytics; the mechanism is not defined.

## What happens to it

Inferred from the scope matrix (offer redemption tracking, offer analytics).

## Notes and risks

- Inferred flow.

## Related tasks

- [WS3 Task 22: Phase 3, Loyalty Journey Events](../03_WS3_Event_Collection/22 Phase3 Loyalty Journey Events.md)

## Sources

- `01_WS1_CDP_Consolidation/01 Amperity Writeback.md`
- `01_WS1_CDP_Consolidation/02 EDP Amperity Share.md`
- `04_WS4_Offer_Management.md`
- `05_WS5_Data_Uplift.md`
