# Integration register

One file per integration found across the project documents. 44 in total: 20 current-state paths and 24 target-state flows.

## How the IDs work

- **IP-nn** are the current-state integration paths from `Current_State_Solution_Overview.md` (IP-01 to IP-19). IP-01a and IP-03a split a path in two so the diagram can show where it starts; they are not in the source document.
- **F-nn** are target-state flows drawn from the workstream and task files. They did not have IDs before; the numbers have gaps (for example there is no F-09) because some numbers were skipped when the register was drafted. They are stable references from here on.
- Flows marked *(inferred)* are not stated explicitly in the documents and need confirming.
- Solid = automated, manual = a person is in the loop.

Each file records: what it is, the data, mode, mechanism, lifecycle, change, owners of both ends, known unknowns, risks, related tasks and the discovery questions that touch it.

These files hold the same flows as the Solution Hub's Integrations page (`Output/Solution_Hub/_build/data/edges.json`). If you edit a file here, update `edges.json` too so the hub stays in step.

## Current-state paths

| ID | From | To | Data | Mode | Lifecycle |
|---|---|---|---|---|---|
| [IP-01a](IP-01a Customer touchpoints to Adobe SDK.md) | Customer touchpoints | Adobe Web / Mobile SDK | Web + app events (SDK) | Auto | Current state only (retired or replaced) |
| [IP-01](IP-01 Adobe SDK to RT CDP.md) | Adobe Web / Mobile SDK | Adobe RT CDP | Max 10 events (real-time) | Auto | Current state only (retired or replaced) |
| [IP-02](IP-02 Adobe SDK to Meta.md) | Adobe Web / Mobile SDK | Meta (paid social) | Conversion events (CAPI) | Auto | Current state only (retired or replaced) |
| [IP-03a](IP-03a Supermarket website to Meta pixel.md) | Supermarket website | Meta pixel | Browser events *(inferred)* | Auto | Current and target state |
| [IP-03](IP-03 Meta pixel to Meta.md) | Meta pixel | Meta (paid social) | Conversion + browsing events | Auto | Current and target state |
| [IP-04](IP-04 Coles ID to RT CDP.md) | Coles ID | Adobe RT CDP | Sign-up, registration, profile | Auto | Current state only (retired or replaced) |
| [IP-05](IP-05 CDH spoke to RT CDP.md) | CDH spoke | Adobe RT CDP | Customer attributes (batch) | Auto | Current state only (retired or replaced) |
| [IP-06](IP-06 Peak AI to RT CDP.md) | Peak AI | Adobe RT CDP | Customer attributes (batch) | Auto | Current state only (retired or replaced) |
| [IP-07](IP-07 Customer Insights spoke to RT CDP.md) | Customer Insights spoke | Adobe RT CDP | Trade offer eligible lists | Manual | Current state only (retired or replaced) |
| [IP-08](IP-08 Customer Insights spoke to HCL Commerce.md) | Customer Insights spoke | E-Commerce Management Center | Trade offer eligible lists | Manual | Current and target state |
| [IP-09](IP-09 RT CDP to Adobe Target.md) | Adobe RT CDP | Adobe Target | Audiences (native) | Auto | Current state only (retired or replaced) |
| [IP-10](IP-10 RT CDP to Responsys FTP staging.md) | Adobe RT CDP | FTP staging folder | Audience CSV | Auto | Current state only (retired or replaced) |
| [IP-11](IP-11 Responsys FTP staging to Responsys FTP import.md) | FTP staging folder | FTP import folders | Manual clean + re-upload | Manual | Current state only (retired or replaced) |
| [IP-12](IP-12 Responsys FTP import to Responsys PET.md) | FTP import folders | Profile Extension Tables | Audience records | Auto | Current and target state |
| [IP-13](IP-13 EDP to CDH spoke.md) | EDP hub + Unified Customer Data Store | CDH spoke | Profiles, transactions | Auto | Current state only (retired or replaced) |
| [IP-14](IP-14 CDH spoke to Amperity.md) | CDH spoke | Amperity CDP | Profiles + all supermarket txns | Auto | Current and target state |
| [IP-15](IP-15 Flybuys to Amperity.md) | Flybuys | Amperity CDP | Points, redemptions (route TBC) | Auto | Current state only (retired or replaced) |
| [IP-16](IP-16 Amperity to Meta.md) | Amperity CDP | Meta (paid social) | Audiences | Auto | Current and target state |
| [IP-17](IP-17 Amperity to Topsort.md) | Amperity CDP | Topsort | Audiences | Auto | Current and target state |
| [IP-18](IP-18 Manual offers to Offer execution system.md) | Manual offer creation | Offer execution system | Simple offers (manual import) | Manual | Current state only (retired or replaced) |

## Target-state flows

| ID | From | To | Data | Mode | Lifecycle |
|---|---|---|---|---|---|
| [F-01](F-01 Customer touchpoints to Event collection tool.md) | Customer touchpoints | Event collection tool | Behavioural events (SDK) | Auto | Target state (new) |
| [F-02](F-02 Event collection tool to APIM.md) | Event collection tool | APIM event endpoint | Events (HTTPS) | Auto | Target state (new) |
| [F-03](F-03 APIM to Kafka.md) | APIM event endpoint | Kafka | Validated events | Auto | Target state (new) |
| [F-04](F-04 Coles ID to Kafka.md) | Coles ID | Kafka | Profile events (producer) | Auto | Target state (new) |
| [F-05](F-05 Digital receipts to Kafka.md) | Digital receipts | Kafka | Purchase events (producer) | Auto | Target state (new) |
| [F-06](F-06 Kafka to EDP.md) | Kafka | EDP hub + Unified Customer Data Store | All events (landing) | Auto | Target state (new) |
| [F-07](F-07 Kafka to Braze.md) | Kafka | Braze | Events (real-time) | Auto | Target state (new) |
| [F-08](F-08 Event collection tool to Meta.md) | Event collection tool | Meta (paid social) | CAPI events (server-side) *(inferred)* | Auto | Target state (new) |
| [F-10](F-10 EDP to Amperity.md) | EDP hub + Unified Customer Data Store | Amperity CDP | Profiles, txns, attributes (Share Out) | Auto | Target state (new) |
| [F-11](F-11 Amperity to EDP.md) | Amperity CDP | EDP hub + Unified Customer Data Store | Golden ID, attributes, audience flags (Share In) | Auto | Target state (new) |
| [F-13](F-13 Customer Insights spoke to EDP.md) | Customer Insights spoke | EDP hub + Unified Customer Data Store | Eligible lists (interim, automated) | Auto | Target state (new) |
| [F-15](F-15 Peak AI to EDP.md) | Peak AI | EDP hub + Unified Customer Data Store | Model output ⇄ features | Auto | Target state (new) |
| [F-16](F-16 Amperity to Responsys FTP import.md) | Amperity CDP | FTP import folders | Audiences (SFTP, interim) | Auto | Target state (new) |
| [F-18](F-18 Amperity to Braze.md) | Amperity CDP | Braze | Profiles + audiences (after go-live) | Auto | Target state (new) |
| [F-19](F-19 Amperity to Adobe Target.md) | Amperity CDP | Adobe Target | Audiences (Customer Attributes, batch) | Auto | Target state (new) |
| [F-22](F-22 Amperity to Eagle Eye.md) | Amperity CDP | Eagle Eye | Eligibility audiences + attributes | Auto | Target state (new) |
| [F-23](F-23 Eagle Eye to Braze.md) | Eagle Eye | Braze | Offers for delivery | Auto | Target state (new) |
| [F-24](F-24 Eagle Eye to HCL Commerce.md) | Eagle Eye | E-Commerce Management Center | Offers at purchase (split TBD) | Auto | Target state (new) |
| [F-25](F-25 Braze to EDP.md) | Braze | EDP hub + Unified Customer Data Store | Messaging data (analytics) | Auto | Target state (new) |
| [F-26](F-26 Eagle Eye to EDP.md) | Eagle Eye | EDP hub + Unified Customer Data Store | Offer exposure + redemption *(inferred)* | Auto | Target state (new) |
| [F-27](F-27 Flybuys to EDP.md) | Flybuys | EDP hub + Unified Customer Data Store | Points, redemptions (route TBC) *(inferred)* | Auto | Target state (new) |
| [F-28](F-28 Amperity to Audience API.md) | Amperity CDP | Audience API | Real-time audience read | Auto | Target state (new) |
| [F-29](F-29 Audience API to Adobe Target.md) | Audience API | Adobe Target | RNS audience codes (via site) *(inferred)* | Auto | Target state (new) |
| [F-30](F-30 Coles ID to Amperity.md) | Coles ID | Amperity CDP | Registration event (RNS) | Auto | Target state (new) |
