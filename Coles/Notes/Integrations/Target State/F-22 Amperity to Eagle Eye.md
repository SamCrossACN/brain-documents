# F-22: Amperity CDP to Eagle Eye

| | |
|---|---|
| **ID** | F-22 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Amperity CDP |
| **To** | Eagle Eye |
| **Data** | Eligibility audiences + attributes |
| **Mode** | Automated |
| **Mechanism** | Amperity integration |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS1, WS2, WS4, WS5 |
| **Owner of sending side** | Amperity platform team |
| **Owner of receiving side** | Eagle Eye platform team |

## What it is

Amperity supplies customer identity, eligibility audiences and attributes to Eagle Eye for offer eligibility.

## What happens to it

New (WS4).

## Notes and risks

- Part of WS4 (Offer Management). Which system owns offer eligibility long term (the spoke, Amperity or Eagle Eye) is undecided and must be aligned with WS1.

## Sources

- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/01 Amperity Writeback.md`
- `04_WS4_Offer_Management.md`
- `Issues/01 ISS1 Stitching Concerns.md`
