# IP-09: Adobe RT CDP to Adobe Target

| | |
|---|---|
| **ID** | IP-09 (current-state register, Current_State_Solution_Overview.md) |
| **From** | Adobe RT CDP |
| **To** | Adobe Target |
| **Data** | Audiences (native) |
| **Mode** | Automated |
| **Mechanism** | Native destination |
| **Lifecycle** | Current state only (retired or replaced) |
| **Change** | Replace |
| **Workstreams** | WS1, WS3 |
| **Owner of sending side** | Adobe platform team (RT CDP, Target) |
| **Owner of receiving side** | Adobe platform team (RT CDP, Target) |

## What it is

Adobe RT CDP sends audiences to Adobe Target through a native destination, used for on-site personalisation and experimentation.

## What happens to it

Replace: Amperity to Adobe Customer Attributes to Target (F-19).

## Known unknowns

- Which audiences; customer ID used by at.js

## Notes and risks

- Replaced by Amperity sending customer attributes and audience flags to Adobe Customer Attributes, which Target reads as profile attributes (F-19). Customer Attributes can take up to 24 hours to refresh.
- The customer ID Amperity sends must match the ID that Target's legacy at.js sets for logged-in customers. Registered not shopped needs fresher data than Customer Attributes allows, so it takes a separate real-time route (F-28, F-29).

## Related tasks

- [WS1 Task 4: Amperity to Adobe Target Integration](../01_WS1_CDP_Consolidation/04 Amperity Adobe Target Integration.md)
- [WS1 Task 7: Registered Not Shopped audiences](../01_WS1_CDP_Consolidation/07 RNS Audiences.md)
- [WS1 Task 3: Trade Offer Process Migration](../01_WS1_CDP_Consolidation/03 Trade Offer Process.md)
- [WS1 Task 6: PeakAI Process Migration](../01_WS1_CDP_Consolidation/06 PeakAI Process.md)

## Related discovery questions

From Discovery_Questions_Jira.csv:

- **Registered not shopped: future home:** Decide where the real-time registered not shopped audience lives after RT CDP: Amperity real-time, Braze, Adobe Target, or redemption-side enforcement. Confirm Amperity real-time capability with the vendor.

## Sources

- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/04 Amperity Adobe Target Integration.md`
- `01_WS1_CDP_Consolidation/07 RNS Audiences.md`
- `Current_State_Solution_Overview.md`
