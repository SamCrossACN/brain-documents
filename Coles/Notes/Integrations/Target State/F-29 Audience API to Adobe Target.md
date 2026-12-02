# F-29: Audience API to Adobe Target

> **Inferred.** This flow is not stated explicitly in the source documents. It was derived from related text and should be confirmed.

| | |
|---|---|
| **ID** | F-29 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Audience API |
| **To** | Adobe Target |
| **Data** | RNS audience codes (via site) |
| **Mode** | Automated |
| **Mechanism** | Website data layer, Launch bridge, mbox parameters |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS1 |
| **Owner of sending side** | Owner TBC |
| **Owner of receiving side** | Adobe platform team (RT CDP, Target) |

## What it is

Audience codes returned by the Audience API are written to the supermarket website's data layer; an Adobe Launch script passes them to Adobe Target as mbox parameters, and Target audiences decide which experience to show. The diagram draws this as a single flow; the route through the website is inferred in the diagram.

## What happens to it

New, proposed (WS1 Task 7).

## Notes and risks

- Proposed, not agreed. Single use is enforced at redemption (WS4); this flow only suppresses display.

## Related tasks

- [WS1 Task 7: Registered Not Shopped audiences](../01_WS1_CDP_Consolidation/07 RNS Audiences.md)

## Sources

- `01_WS1_CDP_Consolidation/04 Amperity Adobe Target Integration.md`
- `01_WS1_CDP_Consolidation/07 RNS Audiences.md`
