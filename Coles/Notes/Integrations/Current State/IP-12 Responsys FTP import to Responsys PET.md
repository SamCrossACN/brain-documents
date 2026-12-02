# IP-12: FTP import folders to Profile Extension Tables

| | |
|---|---|
| **ID** | IP-12 (current-state register, Current_State_Solution_Overview.md) |
| **From** | FTP import folders |
| **To** | Profile Extension Tables |
| **Data** | Audience records |
| **Mode** | Automated |
| **Mechanism** | Responsys import |
| **Lifecycle** | Current and target state |
| **Change** | Keep (interim) |
| **Workstreams** | WS1, WS2 |
| **Owner of sending side** | Responsys team |
| **Owner of receiving side** | Responsys team |

## What it is

Files in the Responsys import folder are loaded into a Profile Extension Table (PET). It is unknown whether this is a scheduled Connect job or manually triggered, which PETs are populated, and which campaigns use them.

## What happens to it

Replaced with Amperity destination feeding the same import folders.

## Known unknowns

- Trigger
- PETs
- campaigns

## Notes and risks

- The mechanism stays in the interim: Amperity delivers to Flybuys and Coles ID import folders over SFTP, and the Responsys team reads both folders. Flybuys and Coles ID profiles are not merged.
- WS1 Task 5 ends at the FTP folder; the Responsys side belongs to the Responsys team.

## Related tasks

- [WS1 Task 5: Amperity to Responsys Integration](../01_WS1_CDP_Consolidation/05 Amperity Responsys Integration.md)

## Related discovery questions

From Discovery_Questions_Jira.csv:

- **Responsys CSV export: frequency and owner:** How often is the CSV exported from Adobe RT CDP to Responsys, and who performs it?
- **Responsys CSV export: contents:** What attributes are included in the CSV export to Responsys? Any transformations applied?
- **Responsys: CSV cleaning rules:** What filters, updates and transformations are applied manually to the RT CDP audience CSV before it is re-uploaded to the Responsys FTP? Are they documented? These must be rebuilt in Amperity or Braze.
- **Responsys: PET import trigger:** Is the import from the second Responsys FTP folder into the Profile Extension Table a scheduled Connect job or manually triggered? Which PETs are populated, and what campaigns use them?
- **Responsys: FTP folder handoff:** Which RT CDP destination drops files into the Responsys FTP staging folder, on what schedule, and who retrieves and re-uploads the files?
- **Trade offers: eligibility inputs:** List every attribute and data source used to define trade offer eligibility today (spoke logic plus manual Responsys CSV cleaning). Are all of them available, or planned, in EDP?

## Sources

- `01_WS1_CDP_Consolidation/05 Amperity Responsys Integration.md`
- `02_WS2_CEP_Uplift.md`
- `Current_State_Solution_Overview.md`
