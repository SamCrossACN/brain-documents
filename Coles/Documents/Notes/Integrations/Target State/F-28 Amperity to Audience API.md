# F-28: Amperity CDP to Audience API

| | |
|---|---|
| **ID** | F-28 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Amperity CDP |
| **To** | Audience API |
| **Data** | Real-time audience read |
| **Mode** | Automated |
| **Mechanism** | Amperity real-time API |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS1, WS2, WS4, WS5 |
| **Owner of sending side** | Amperity platform team |
| **Owner of receiving side** | Owner TBC |

## What it is

Amperity's Real-time API serves a logged-in customer's real-time audiences to a new Coles-hosted Audience API (a server-side proxy). The API returns audience codes only, with no PII. This is part of the proposed design for the registered not shopped audience.

## What happens to it

New, proposed (WS1 Task 7).

## Notes and risks

- Proposed, not agreed. Needs Amperity Real-time Profiles to be in the contract; the Audience API host (AEM backend, APIM or serverless) and owner are undecided.

## Related tasks

- [WS1 Task 7: Registered Not Shopped audiences](../01_WS1_CDP_Consolidation/07 RNS Audiences.md)

## Sources

- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/01 Amperity Writeback.md`
- `01_WS1_CDP_Consolidation/07 RNS Audiences.md`
- `Issues/01 ISS1 Stitching Concerns.md`
