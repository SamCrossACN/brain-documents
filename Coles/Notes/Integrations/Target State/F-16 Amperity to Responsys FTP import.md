# F-16: Amperity CDP to FTP import folders

| | |
|---|---|
| **ID** | F-16 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Amperity CDP |
| **To** | FTP import folders |
| **Data** | Audiences (SFTP, interim) |
| **Mode** | Automated |
| **Mechanism** | Two Amperity SFTP destinations (Flybuys, Coles ID) |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS1, WS2, WS4, WS5 |
| **Owner of sending side** | Amperity platform team |
| **Owner of receiving side** | Responsys team |

## What it is

Amperity delivers audiences to Responsys over two SFTP destinations (one for Flybuys profiles keyed on Flybuys ID, one for Coles ID profiles keyed on Coles ID), into the Responsys import folders. This lets RT CDP be switched off on time even if Braze is not live.

## What happens to it

New (WS1 Task 5). Switches to Braze after go-live.

## Notes and risks

- This task builds the pipe only. The audiences, the data in each file and any filtering or cleaning belong to the use case tasks.
- Once Braze is live the destination switches to Braze (F-18) with no change to audience logic.

## Related tasks

- [WS1 Task 5: Amperity to Responsys Integration](../01_WS1_CDP_Consolidation/05 Amperity Responsys Integration.md)
- [WS1 Task 3: Trade Offer Process Migration](../01_WS1_CDP_Consolidation/03 Trade Offer Process.md)

## Related discovery questions

From Discovery_Questions_Jira.csv:

- **Responsys: CSV cleaning rules:** What filters, updates and transformations are applied manually to the RT CDP audience CSV before it is re-uploaded to the Responsys FTP? Are they documented? These must be rebuilt in Amperity or Braze.
- **Amperity to Responsys destination:** Confirm Amperity can deliver audiences into Responsys PETs, and by what mechanism (SFTP plus Connect import, or API).
- **Interim: relocate Responsys cleaning rules:** Can the manual cleaning rules applied before the Responsys upload be moved upstream into the spoke's eligible list creation? If not, which must be applied in Amperity?

## Sources

- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/01 Amperity Writeback.md`
- `01_WS1_CDP_Consolidation/05 Amperity Responsys Integration.md`
- `Issues/01 ISS1 Stitching Concerns.md`
