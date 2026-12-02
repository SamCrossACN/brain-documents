# F-18: Amperity CDP to Braze

| | |
|---|---|
| **ID** | F-18 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Amperity CDP |
| **To** | Braze |
| **Data** | Profiles + audiences (after go-live) |
| **Mode** | Automated |
| **Mechanism** | Amperity destination |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS1, WS2, WS3, WS4, WS5 |
| **Owner of sending side** | Amperity platform team |
| **Owner of receiving side** | Braze platform team |

## What it is

After Braze go-live, Amperity sends customer profiles and audiences to Braze, replacing the Responsys destination.

## What happens to it

Later (WS2).

## Notes and risks

- Part of WS2 (CEP Uplift). WS2 has no task files yet.

## Sources

- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/01 Amperity Writeback.md`
- `02_WS2_CEP_Uplift.md`
- `03_WS3_Event_Collection/15 Kafka Braze Integration.md`
- `Issues/01 ISS1 Stitching Concerns.md`
