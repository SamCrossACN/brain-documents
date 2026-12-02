# F-19: Amperity CDP to Adobe Target

| | |
|---|---|
| **ID** | F-19 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Amperity CDP |
| **To** | Adobe Target |
| **Data** | Audiences (Customer Attributes, batch) |
| **Mode** | Automated |
| **Mechanism** | Adobe Customer Attributes file |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS1, WS2, WS4, WS5 |
| **Owner of sending side** | Amperity platform team |
| **Owner of receiving side** | Adobe platform team (RT CDP, Target) |

## What it is

Amperity sends customer-level attributes and audience flags to Adobe Customer Attributes as a batch file; Adobe Target reads them as profile attributes to build audiences. It replaces the native RT CDP to Target destination.

## What happens to it

New (WS1 Task 4).

## Notes and risks

- Refreshes in up to 24 hours. Shared by the trade offer and PeakAI use cases.
- The customer ID must align with the one at.js sets for logged-in customers.

## Related tasks

- [WS1 Task 4: Amperity to Adobe Target Integration](../01_WS1_CDP_Consolidation/04 Amperity Adobe Target Integration.md)
- [WS1 Task 3: Trade Offer Process Migration](../01_WS1_CDP_Consolidation/03 Trade Offer Process.md)
- [WS1 Task 6: PeakAI Process Migration](../01_WS1_CDP_Consolidation/06 PeakAI Process.md)

## Related discovery questions

From Discovery_Questions_Jira.csv:

- **Amperity to Adobe Target: customer ID:** Which customer ID does Target's at.js implementation set for logged-in customers, and can Amperity send audiences via Adobe Customer Attributes keyed on that ID?
- **Registered not shopped: future home:** Decide where the real-time registered not shopped audience lives after RT CDP: Amperity real-time, Braze, Adobe Target, or redemption-side enforcement. Confirm Amperity real-time capability with the vendor.

## Sources

- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/01 Amperity Writeback.md`
- `01_WS1_CDP_Consolidation/04 Amperity Adobe Target Integration.md`
- `01_WS1_CDP_Consolidation/07 RNS Audiences.md`
- `Issues/01 ISS1 Stitching Concerns.md`
