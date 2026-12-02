# Task 9: RTCDP Audit

## Purpose

This task produces a complete inventory of what is configured in Adobe Real-Time CDP (RTCDP), so that nothing is missed when RTCDP is decommissioned on **March 17, 2027**.

The workstream documents describe RTCDP at a high level (5 inbound sources, 2 destinations, a few pieces of in-platform logic). That list comes from interviews, not from the platform itself. Anything not on it, such as a forgotten segment, a computed attribute or a dataflow used by another team, will stop working at decommission without anyone noticing.

**Constraint:** Coles cannot get access to the RTCDP APIs, so the structure cannot be exported programmatically. The audit has to be done through the RTCDP UI, any available query access, Adobe support, and the people who run the platform.

This is a discovery task. It builds nothing. Its output is the migration list that the other WS1 tasks draw from.

## Scope

In scope, everything configured in the Coles RTCDP tenant, across all sandboxes (production first, then any others that are in use):

| Layer | What to capture | Where it feeds |
|---|---|---|
| Sources and dataflows | Source type, schedule, batch or streaming, field mapping, owner, last successful run | Task 2 (EDP share), Task 3, Task 6, Task 7 |
| Schemas and field groups | XDM class, custom field groups, primary identity, which fields are populated | Amperity data model, Task 2 |
| Datasets | Profile-enabled or not, record count, retention, owner | Task 2 |
| Identity | Namespaces and the identity graph configuration (Coles ID, Flybuys ID, ECID, others) | Task 1 and the Amperity Stitch configuration |
| Merge policies | Which are in use, and by which segments and destinations | Amperity profile logic |
| Computed attributes | Definition, source field, and who consumes it | EDP precalculated attributes, or Amperity attributes |
| Audiences (segments) | Name, rule logic, evaluation type (batch, streaming or edge), size, owner, last evaluated, destinations it feeds | Tasks 3, 4, 5, 7 and the Amperity segment build |
| Destinations | Type, audiences and attributes mapped, schedule, activation volume, last successful run | Tasks 4, 5, 8 |
| Governance | Data usage labels and consent policies applied | Privacy step in the Task 2 share process |
| Other | Journeys or any other consumers of the profile, sandboxes, user roles, alerts | Retire list |

Out of scope: rebuilding any item in Amperity. This task only decides what needs to be rebuilt, and hands that list to the owning task.

## Approach

### 1. Prepare

* Get the list of RTCDP admins and power users from the Adobe platform team (WS1 team list)
* Agree the audit template (see Output) and a shared place to hold it
* Confirm which sandboxes exist and which are in active use
* Confirm what read access we can get: UI read-only role at minimum, and Query Service or data lake access if it can be granted

### 2. Collect the structure

Use these methods in parallel, and cross-check them against each other. Each one has gaps on its own.

| Method | What it gives us | Limit |
|---|---|---|
| **UI walkthrough** with an RTCDP admin, recorded, one session per layer | Everything visible in the UI, plus the reasoning behind it | Depends on the admin's memory. Slow |
| **UI exports and screenshots.** Download schema JSON, and any list or segment export the UI offers. Screenshot the rest | Evidence that can be kept | Export options vary by screen, so confirm what is available in the Coles tenant |
| **Query Service / data lake queries** (if access is granted). List datasets, record counts and the audience metadata tables | Counts, dataset list and audience definitions without the API | Needs access and a person who can write the queries |
| **Adobe support or CSM request** for a tenant configuration export | Adobe can often extract what the customer cannot | Turnaround time. Start early |
| **Audit logs and usage in the UI** | What has changed or run recently. Separates live items from dead ones | Retention period limits how far back this goes |

### 3. Check the consumers

A destination list in RTCDP doesn't show everything that depends on it. For each audience and destination, confirm who uses it downstream:

* Adobe Target (activities and audiences)
* Responsys, including the manual CSV process
* Any other team or system consuming files or the profile (not yet known)
* Reports or journeys that read RTCDP audiences

### 4. Classify each item

Every inventory row gets exactly one disposition:

* **Already covered:** Amperity or EDP already does this
* **Migrate:** needs to be rebuilt in Amperity, or the data moved to EDP. Assign it to a WS1 task, or raise a new one
* **Retire:** no longer used, with the owner's confirmation
* **Unknown:** can't establish use. Escalate to the owner or the Adobe platform team. Nothing stays Unknown after the review

### 5. Validate

* Walk the inventory back through the RTCDP admins and each downstream owner. They confirm it is complete
* Reconcile against the WS1 current-state documents. Differences are findings
* Sign off the migration list

## Output

One inventory spreadsheet, with one tab per layer in the table above and these columns on every tab:

* Name and ID
* Layer
* Description or purpose
* Source or definition (rule logic for audiences, mapping for sources)
* Volume and refresh schedule
* Owner (team and named person)
* Downstream consumers
* Last used or last run
* Disposition (Already covered, Migrate, Retire, Unknown)
* Target task or component
* Evidence (screenshot, export or query reference)
* Notes and open questions

Plus a summary tab: counts by layer and disposition, the items still Unknown, and the new migration work found that no existing task owns.

## Key Considerations

* **Timing:** other WS1 tasks depend on the output. Audiences and destinations come first, because they define what Amperity must replicate. Run the layers in that order, not all at once
* **Real-time logic:** registered not shopped, and holdout groups and strata numbering, run inside RTCDP. Confirm there is no further logic of this kind
* **Hidden dependencies:** the manual Responsys process and the manual Customer Insights imports are known. Look specifically for others of this kind
* **Dead items:** RTCDP tenants accumulate old audiences and test datasets. Use last-used evidence to retire them rather than rebuilding everything
* **Identity:** Flybuys and Coles ID profiles stay separate. Record which RTCDP identity namespaces and merge policies are in use, but don't assume they need to be recreated
* **Evidence:** screenshots and exports must be kept after the access ends. RTCDP is gone in March 2027, so the inventory is the only record
* **Access risk:** if neither Query Service nor an Adobe export is available, completeness depends entirely on the UI walkthroughs. Raise this as a risk early

## Dependencies

* Adobe platform team (RTCDP admins): walkthroughs, read access, access to the audit logs
* Adobe support or CSM: configuration export request
* Data team (Snowflake): to match RTCDP source feeds to the CDH and EDP objects
* Owners of Tasks 1 to 8: to receive and accept the items assigned to them
* Privacy team: classification of the consent and data usage labels found

## Open Questions

* Which sandboxes exist in the Coles tenant, and which are active?
* Can we get Query Service or data lake read access, or is it UI only?
* What export options does the Coles tenant UI offer for segments, destinations and dataflows?
* Will Adobe run a tenant configuration export, and how long does it take?
* How far back do the audit logs go?
* Who owns each audience and destination today?
* Are there consumers of RTCDP beyond Target and Responsys (other teams, files, reports)?
* Are any audiences or attributes used by Flybuys or other partners?
* What is the process for adding new items to the migration list once the audit is signed off?
