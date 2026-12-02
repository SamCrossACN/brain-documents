# IP-11: FTP staging folder to FTP import folders

| | |
|---|---|
| **ID** | IP-11 (current-state register, Current_State_Solution_Overview.md) |
| **From** | FTP staging folder |
| **To** | FTP import folders |
| **Data** | Manual clean + re-upload |
| **Mode** | Manual (person in the loop) |
| **Mechanism** | Download, clean, re-upload |
| **Lifecycle** | Current state only (retired or replaced) |
| **Change** | Retire |
| **Workstreams** | WS1, WS2 |
| **Owner of sending side** | Responsys team |
| **Owner of receiving side** | Responsys team |

## What it is

Someone manually downloads each file from the staging folder, cleans and updates it (filters and other transformations), and uploads it to a second FTP folder.

## What happens to it

Retire; rules move upstream.

## Known unknowns

- Cleaning rules
- owner

## Notes and risks

- Key risk: the cleaning rules are undocumented business logic and are lost when the process is retired unless captured. They must move upstream into the Customer Insights spoke's list creation (preferred) or into Amperity as filters.
- Owner of the manual step, and the rules themselves, are not documented.

## Related tasks

- [WS1 Task 3: Trade Offer Process Migration](../01_WS1_CDP_Consolidation/03 Trade Offer Process.md)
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

- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/05 Amperity Responsys Integration.md`
- `02_WS2_CEP_Uplift.md`
- `Current_State_Solution_Overview.md`
