# IP-10: Adobe RT CDP to FTP staging folder

| | |
|---|---|
| **ID** | IP-10 (current-state register, Current_State_Solution_Overview.md) |
| **From** | Adobe RT CDP |
| **To** | FTP staging folder |
| **Data** | Audience CSV |
| **Mode** | Automated |
| **Mechanism** | CSV export |
| **Lifecycle** | Current state only (retired or replaced) |
| **Change** | Replace |
| **Workstreams** | WS1, WS2, WS3 |
| **Owner of sending side** | Adobe platform team (RT CDP, Target) |
| **Owner of receiving side** | Responsys team |

## What it is

Adobe RT CDP exports audience CSV files automatically to a staging folder on the Responsys FTP.

## What happens to it

Replace: Amperity to Responsys, later Braze (F-16).

## Known unknowns

- Frequency
- contents

## Notes and risks

- Replaced by automated Amperity destinations to Responsys, later Braze (F-16, F-18). Frequency and contents of the CSV are unknown.

## Related tasks

- [WS1 Task 5: Amperity to Responsys Integration](../01_WS1_CDP_Consolidation/05 Amperity Responsys Integration.md)
- [WS1 Task 3: Trade Offer Process Migration](../01_WS1_CDP_Consolidation/03 Trade Offer Process.md)

## Related discovery questions

From Discovery_Questions_Jira.csv:

- **Responsys CSV export: frequency and owner:** How often is the CSV exported from Adobe RT CDP to Responsys, and who performs it?
- **Responsys: CSV cleaning rules:** What filters, updates and transformations are applied manually to the RT CDP audience CSV before it is re-uploaded to the Responsys FTP? Are they documented? These must be rebuilt in Amperity or Braze.
- **Responsys: FTP folder handoff:** Which RT CDP destination drops files into the Responsys FTP staging folder, on what schedule, and who retrieves and re-uploads the files?

## Sources

- `01_WS1_CDP_Consolidation.md`
- `02_WS2_CEP_Uplift.md`
- `Current_State_Solution_Overview.md`
