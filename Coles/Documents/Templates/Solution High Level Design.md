# HLD Template

| **Initiative Context** |   |
| --- | --- |
| Project/Program | Please specify the Project/Program this relates to |
| Supplier | Capture supplier impact as tracked in the option analysis below. This will help to define what governance is required on this submission. |
| **Business & Technology Impact** |   |
| Domain(s)\* | Capture the name of the domain(s) this submission impacts, if there is more than one domain impacted list multiple down. |
| Service Capability Impact | Capture impacted business capabilities as defined by the Group Service Framework [https://colesgroup.sharepoint.com/:b:/r/sites/PublishedTechnologyStrategyDocuments/Shared%20Documents/Published%20documents%20repository/Group%20Service%20Framework%20(GSF)%20%26%20GSF-Application%20mapping%20v1.1.pdf?d=w5b7a9b9663a146c191ad1b7205274900&csf=1&web=1&e=PtYj7D](https://colesgroup.sharepoint.com/:b:/r/sites/PublishedTechnologyStrategyDocuments/Shared%20Documents/Published%20documents%20repository/Group%20Service%20Framework%20(GSF)%20%26%20GSF-Application%20mapping%20v1.1.pdf?d=w5b7a9b9663a146c191ad1b7205274900&csf=1&web=1&e=PtYj7D) |
| IT Platform & Coles App ID | Capture the IT Platform / Domain(s) / External ID (found under \*Name and Description \*section) as defined in LeanIX |
| **Strategic & Architecture Alignment** |   |
| Alignment to 10 Commandments & Architecture Guardrails\* | **ALIGNED** / **PARTIALLY ALIGNED** / **NOT ALIGNED** Please ensure architecture principles alignment to [Enterprise Principles](https://colesgroup.atlassian.net/wiki/spaces/DARCH/pages/6086493659/Enterprise+Principles) / [Standards Repository (WIP)](https://mydevhub.azr.cmltd.net.au/) |
| Target Blueprint Alignment\* | **ALIGNED** / **PARTIALLY ALIGNED** / **NOT ALIGNED** / **NEW TECH** Where applicable provide link to blueprint related to service |
| **Risk, Security & Regulatory Impact** |   |
| Confidentiality | **INTERNAL USE** **SECRET** **RESTRICTED** Define information confidentiality in alignment with our [Confidentiality Policy](https://colesgroup.sharepoint.com/sites/mycoles/work/mypolicies/Documents/ConfidentialityPolicy.pdf?CID=689b1003-a936-4042-9d72-aadb02d0d91f). Information marked as Secret, will be published to the repository, but view and search access will be limited to forum members, and additional people as approved by the sponsor. |
| Risk | Capture the residual operational risk that the recommended solution will introduce into the production environment if it is deployed. This will be used to define if Risk Team need to be brought across this submission. |
| Recovery Order | **YES** / **NO** Is it critical for this proposed solution to be recovered after an outage? If yes, indicate the likely Recovery Order Milestone (1-11) the solution fits into. [https://colesgroup.atlassian.net/wiki/spaces/DARCH/embed/6097567800](https://colesgroup.atlassian.net/wiki/spaces/DARCH/embed/6097567800) - Contact: Rachel Bailes. |
| SOCI | **YES** / **NO** Is the proposed solution a SOCI asset?“Yes” if the solution is in Milestones 1-4, its primary function enables ordering or transfer of goods, customer payment and receipt, or is a business-critical data storage asset.[https://colesgroup.atlassian.net/wiki/spaces/DARCH/embed/6095309012?atlOrigin=eyJpIjoiNThmMDJkZThhM2VmNDdiZWFhNzdmMzY4MjA2ODc0ZTgiLCJwIjoiYyJ9](https://colesgroup.atlassian.net/wiki/spaces/DARCH/embed/6095309012?atlOrigin=eyJpIjoiNThmMDJkZThhM2VmNDdiZWFhNzdmMzY4MjA2ODc0ZTgiLCJwIjoiYyJ9) - Contact: Nicky Halton. |
| CKT / Essential 8 | **YES** / **NO** Does the proposed solution meet the definition of CKT? Definition: [https://colesgroup.atlassian.net/wiki/spaces/DARCH/pages/4462078927?xpis=eyJicmlkZ2UiOiJzbWFydExpbmtzIiwiaWQiOiIxNzkwMjA0MjA2OTY3Iiwic291cmNlIjoiY29uZmx1ZW5jZSJ9](https://colesgroup.atlassian.net/wiki/spaces/DARCH/pages/4462078927?xpis=eyJicmlkZ2UiOiJzbWFydExpbmtzIiwiaWQiOiIxNzkwMjA0MjA2OTY3Iiwic291cmNlIjoiY29uZmx1ZW5jZSJ9) (Contact: Sabrina Raj) |
| Customer Data | **YES** / **NO** Does the solution materially include the capture, processing, storage or use of customer data?If “Yes”, please note the design in [FY26 Customer Data Applications](https://colesgroup.atlassian.net/wiki/spaces/DARCH/pages/5920721605/FY26+Customer+Data+Applications) |
| Cyber Assessment | **YES** / **NO** Has the solution been verified against Cyber Assessment? Please refer to [Cyber Impact Assessment (CIA) Process](https://colesgroup.atlassian.net/wiki/spaces/EBP/pages/6080957164/Cyber+Impact+Assessment+CIA+Process) |
| **Governance & Traceability** |   |
| Document Type | **PATTERN** / **KDD** / **HLD** / **SLD** / **PRESENTATION** / **HLD/ONE PAGER** |
| Tech Debt | **YES** / **NO** Does this create tech debt? If yes, register in tech debt registry (link) and provide ID |

Not all of the sections in this template are likely needed for every project.  Consider what the audience will need to see and consider what constraints should be placed on the implementation

# Initiative Background

## Assumptions

## Scope

### In Scope

### Out of Scope

| **Scope Exclusion** | **Rationale** | **Decision Owner (where applicable)** |
| --- | --- | --- |
|   |   |   |
|   |   |   |

### Key Stakeholders

|   | **Who** | **Team** | **Role** |
| --- | --- | --- | --- |
| **Business / Product** | \<tbc> |   | Business Sponsor |
|   |   |   |   |
| **Project Team** | \<tbc> |   | Project / Delivery Lead |
|   | \<tbc> |   | Business Analyst |
| **Technology & Engineering** | \<tbc> | Tech Architecture | Solution Architect |
|   | \<tbc> | Tech Architecture | Infrastructure Architect |
| **Risk & Compliance** | \<tbc> | Security Delivery | Security Specialist |
|   |   | Privacy | Privacy Manager |

## Key Requirements

### Summary Business Requirements

### Non Functional Requirements

#### Availability

#### RTO/RPO

#### Throughput

#### Response time

#### Privacy

If the solution makes changes to or adds new systems that store or process PI data, complete the checklist in Appendix A.

If needed, engage the Coles Privacy team and work with the Delivery / Project lead to complete the PIA: [https://colesgroup.atlassian.net/wiki/spaces/colespt](https://colesgroup.atlassian.net/wiki/spaces/colespt)

Any controls needed as a result of the PIA are to be included here.

It is the responsibility of the Solution Architect to update the PI Register in Service Now.  Instructions to do this can be found here: LINK TBA!

#### Data Retention and Storage

Business requirements may specify specific archival data needs for a system. These need to be taken into consideration in conjunction with the [Document Retention and Storage Policy](https://colesgroup.sharepoint.com/sites/mycoles/work/mypolicies/Documents/DocumentRetentionAndStoragePolicy.pdf).

Complete the checklist in Appendix B to ensure all policy requirements are covered.

#### Data Migration

#### Accessibility

## Risks

| **No.** | **Risk Description** | **Likelihood** | **Impact** | **Mitigation** |
| --- | --- | --- | --- | --- |
| RISK01 |   |   |   |   |
| RISK02 |   |   |   |   |

## Dependencies

| **ID** | **Project** | **Dependency / Impact** | **Timeframe** | **Contact** | **References** | **Remarks** |
| --- | --- | --- | --- | --- | --- | --- |
| XX-DEP01 |   |   |   |   |   |   |

## Key Decisions

| **ID** | **Name** | **Description** | **Options** | **Recommendation and Rationale** |
| --- | --- | --- | --- | --- |
| KDD1 |   |   |   | #Recommended option - 1.Pros - ConsNote: |

## References

| **#** | **Reference** | **Location** | **Remarks** |
| --- | --- | --- | --- |
| REF-1 | Project Site |   |   |
| REF-2 | Business Requirements |   |   |
| REF-3 | Infrastructure Design |   |   |
| REF-4 | Operations Requirements |   |   |

## Outstanding Items

# Solution

## Solution Principles

Principles provide the direction/guardrails for the project that help to govern the scope, solution and implementation. Fundamentally, they provide a foundation for decision making.

- All Key Decisions must be measured against these Principles
- Any deviation from these principles must seek exemption from the project steering committee to ensure stakeholders are clear of the ramifications (short term vs. long term) of the deviation

These principles are to be considered in conjunction with other principles including: 

- [Enterprise Architecture Principles](https://colesgroup.atlassian.net/wiki/spaces/DARCH/pages/239734425/Application+Architecture+Principles+OUT+OF+DATE) 
- [Data Principles](https://colesgroup.atlassian.net/wiki/spaces/DEDG/pages/1032245/Enterprise+Data+Principles)
- [6. Cloud Architecture Principles](https://colesgroup.atlassian.net/wiki/spaces/DCCE/pages/123732554/Cloud+Architecture+Principles)
- Security
- Integration

| **ID** | **Theme** | **Principle** | **Description** | **Rationale** | **Implications** |
| --- | --- | --- | --- | --- | --- |
| **XX_SP_01** |   |   |   |   |   |

## Solution Overview

\<Solution Overview diagram outlining the various impacted systems and integration points>

## Impacted Components

\<A high-level summary of the impacted components and key impacts>

| **Comp ID** | **Component** | **Description** | **Technology** | **Team** | **Impact Type** | **TIME Status** | **Impact Remarks/Links** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **C1** |   |   |   |   | new/exiting/remove |   |   |

## New/Modified Services and Interfaces

\<A high-level summary of the new services to be created or expected impacts with links to detailed information>

| **ID** | **Integration Name** | **Data Entity (L1/L2) Changes** | **Impact / Status** | **Source System/ Component** | **Destination System/ Component** | **End to End Flow** | **Integration Type** | **Delivery Phase** | **Team** | **Impact Remarks/links** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **I1** |   |   |   |   |   |   |   |   |   |   |

## Data Assessment

The table below lists a high level data classification assessment, focusing at the entity level, along with the component(s) where this data is processed and/or persisted. The data has been classified as per the [Information Classification Guide](https://colesgroup.atlassian.net/wiki/spaces/DEDG/pages/237079977/Information+Classification+Guide).

*INSTRUCTIONAL TEXT - please delete this panel in the final copy of your Solution*

Populate the table with the key Data Entities involved in your solution, specifically those where 3rd party / external systems are processing and/or persisting Coles Group data.

- **Entity**- Business Domain Entity should align to the Data Objects within[https://coles.leanix.net/Coles/inventory](https://coles.leanix.net/Coles/inventory)
- **Key Fields** - the key fields / attributes that will be used / processed / persisted. List of fields doesn’t need to be exhaustive, focus on fields that are most relevant to the data classification (e.g. sensitive fields)
- **Classification** (e.g. PUBLIC, RESTRICTED, SECRET, PUBLIC - PI, RESTRICTED - PI, SECRET - PI) - as per the [Information Classification Guide](https://colesgroup.atlassian.net/wiki/spaces/DEDG/pages/237079977/Information+Classification+Guide) (including PI Classification)
- **Data Provider System/s** - The system/s that will be providing the data to the consumer system/s
- **Consuming System/s** - The system/s that will be processing and/or persisting the data
- **Business process / capability** - The related business capability
- **Usage remarks** - Explanation on how & why the data is being used
- **Approval Status** - Where required (e.g. for RESTRICTED or SECRET), obtain Data Owner approval (see Data Ownership Matrix link above). Note that different approvals may need to be sought based on different business divisions (e.g. Supermarkets vs. Liquor), Online vs. In-Store, etc.
  - NOTE: The process for obtaining approval is being reviewed. Currently approval is being sought via emailing to the Data Owner including: Context of the initiative, Data being shared and usage rationale

| **Entity** | **Key Fields** | **Classification** | **Data Provider System/s** | **Consuming System/s** | **Business process / capability** | **Usage Rationale** | \*\*Approval Status \*\*\*(if required)\* |
| --- | --- | --- | --- | --- | --- | --- | --- |
| \<Data Entity> |   |   |   |   |   |   | STATUS |

## Key Sequence Diagrams

\<Key sequence diagrams need to help describe how the system operates>

# Appendices

## Appendix A - Privacy Checklist

Complete the below checklist and maintain it in the document for future reference.

- [ ] Have we completed a PIA for submission to the privacy council?
- [ ] Have we confirmed what data needs to be collected to support the use cases
- [ ] Describe who needs to access the data (incl. operations) and under what circumstances
- [ ] Are these access patterns using pre-established patterns of access?
- [ ] Do we have specific requirements around seeding production data into non-prod environments?
- [ ] Describe the flows of the PI data
- [ ] Are these patterns using pre-established patterns?
- [ ] Describe the components that are storing PI data
- [ ] Are these storage patterns using pre-established patterns?

Last Updated: 

## Appendix B - Document and Storage Policy Checklist

Complete the below checklist and maintain it in the document for future reference.

Does the solution store or process data relating to any of the following areas:

- [ ] Company Records
- [ ] Financial Records
- [ ] Risk, Regulatory and Compliance Records
- [ ] Contracts and Legal Documentation
- [ ] Employee Records
- [ ] Insurance/ Safety/ OHS / WorkCover Records
- [ ] Tax Records
- [ ] Personal Information
- [ ] Payment Card Industry (PCI) data
- [ ] None of the above

Last Updated: 

If the solution contains any of the above data, ensure it conforms to the retention periods outlined in the [Document Retention and Storage Policy](https://colesgroup.sharepoint.com/sites/mycoles/work/mypolicies/Documents/DocumentRetentionAndStoragePolicy.pdf), and ensure the solution conforms to the policy.
