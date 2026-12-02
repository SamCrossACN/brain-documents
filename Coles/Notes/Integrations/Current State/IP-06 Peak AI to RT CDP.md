# IP-06: Peak AI to Adobe RT CDP

| | |
|---|---|
| **ID** | IP-06 (current-state register, Current_State_Solution_Overview.md) |
| **From** | Peak AI |
| **To** | Adobe RT CDP |
| **Data** | Customer attributes (batch) |
| **Mode** | Automated |
| **Mechanism** | Batch file (see note) |
| **Lifecycle** | Current state only (retired or replaced) |
| **Change** | Rehome |
| **Workstreams** | WS1, WS3, WS5 |
| **Owner of sending side** | Owner TBC |
| **Owner of receiving side** | Adobe platform team (RT CDP, Target) |

## What it is

Peak AI recommender output reaches Adobe RT CDP as customer attributes. The current-state document shows this as a direct batch file. WS1 Task 6 describes a longer route: Peak AI connects to the CDH spoke and shares model output back to CDH; an audience list (customers with recommended products) is created in CDH and shared with the CLC team through PSG in EDP; the CLC team export it as a CSV and import it into RT CDP, which shares the audience with Adobe Target.

## What happens to it

Rehome to EDP or Amperity (TBC).

## Known unknowns

- Attributes
- schedule
- consumers

## Notes and risks

- Discrepancy to resolve: the current-state document and Task 6 describe different routes, and Task 6 implies a manual CSV step. See Questions_and_Information_Gaps.md (C1).
- Target: Peak AI connects to EDP (F-15); EDP shares recommender output with Amperity; audiences are created in Amperity and sent to Adobe Target. Interim: audience created in CDH and shared to Amperity via the EDP share out.

## Related tasks

- [WS1 Task 6: PeakAI Process Migration](../01_WS1_CDP_Consolidation/06 PeakAI Process.md)

## Related discovery questions

From Discovery_Questions_Jira.csv:

- **Peak AI import: attributes:** What customer attributes does Peak AI provide to Adobe RT CDP?
- **Current state: Peak AI consumers:** What does the Peak AI attribute feed contain, and what uses it besides RT CDP?

## Sources

- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/06 PeakAI Process.md`
- `Current_State_Solution_Overview.md`
