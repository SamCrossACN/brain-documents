# F-23: Eagle Eye to Braze

| | |
|---|---|
| **ID** | F-23 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Eagle Eye |
| **To** | Braze |
| **Data** | Offers for delivery |
| **Mode** | Automated |
| **Mechanism** | Eagle Eye integration |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS2, WS3, WS4 |
| **Owner of sending side** | Eagle Eye platform team |
| **Owner of receiving side** | Braze platform team |

## What it is

Eagle Eye sends offers to Braze for delivery by email, push and in-app.

## What happens to it

New (WS4).

## Notes and risks

- Part of WS4 and WS2. Offer events also feed the Phase 3 loyalty journey events (WS3 Task 22).

## Related tasks

- [WS3 Task 22: Phase 3, Loyalty Journey Events](../03_WS3_Event_Collection/22 Phase3 Loyalty Journey Events.md)

## Sources

- `02_WS2_CEP_Uplift.md`
- `03_WS3_Event_Collection/15 Kafka Braze Integration.md`
- `04_WS4_Offer_Management.md`
