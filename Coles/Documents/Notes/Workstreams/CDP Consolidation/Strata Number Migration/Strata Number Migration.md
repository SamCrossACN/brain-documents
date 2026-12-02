# Task 10: Strata Number Migration

## Purpose

This task moves holdout group and strata number assignment off Adobe RTCDP, which is decommissioned on **March 17, 2027**.

An Adobe Journey Optimizer (AJO) journey, running on RTCDP profiles, calculates **strata numbers** (customer stratification for testing and campaign design) and **holdout groups** (control groups excluded from campaigns, to measure incrementality). They are used across campaigns and measurement, so they must keep working through and after the decommission. Holdout groups use the same mechanism as strata numbers, so this task covers both.

This task owns the use case: the assignment logic, where it runs in future, and what happens to existing assignments. It follows the WS1 section "Holdout Groups and Strata Numbering".

**AJO is decommissioned with RTCDP** (same contract). Known AJO journeys: Abandon Cart, Abandon Browse and Strata number calculation. The business has agreed to switch off Abandon Cart and Abandon Browse until Braze is available, so they need no migration. **The strata number process must be migrated before the RTCDP decommission**, so this task is a mandatory decommission dependency.

**Nothing is decided yet.** Two architecture decisions come first (see Key Decisions). Until they are made, this task defines the options and the discovery needed to choose between them.

Scope:
* Holdout group and strata number assignment, for new and existing customers
* The decision on whether existing assignments are kept or reset
* The decision on where assignments are calculated in future (Snowflake or Amperity)
* The migration of existing assignments, if continuity is required (execution playbook, see below)
* Delivery of assignments to the consumers that use them today

Out of scope:
* Redesigning the stratification or holdout method. Continuity of the current process is the aim
* Building campaign or measurement reports on the assignments (consumers own these)
* Anonymous profiles, unless discovery shows they are assigned today (see Open Questions)

## Architecture

### Current Architecture

#### Platforms

* Adobe RTCDP: holds the profile that triggers the journey and stores the resulting assignment
* Adobe Journey Optimizer (AJO): runs the journey that creates and assigns the strata number
* Consumers of the assignments: campaigns, channels and measurement reports (not yet identified)

#### Process

* A new profile arrives in RTCDP
* The profile drops into an AJO journey (campaign)
* The journey creates the strata number and assigns it to the profile
* Assignments are used to exclude holdout customers from campaigns and to measure results
* Still unknown: how the journey picks the number (hash, random, rules or a counter), where the assignment is stored, how holdout groups are set, and whether it runs per event or in batches. Task 9 and the discovery questions below establish them

So the assignment is event-driven and happens as each profile is created, not in a nightly batch. A Snowflake batch replacement would be slower than today. This makes the new-customer timing question a real requirement to check, not a nice-to-have.

### Target Architecture

#### Platforms

* Snowflake
  * Enterprise Data Platform (EDP): proposed home of the assignment (current lean)
  * Share Out to Amperity
* Amperity
  * Receives assignments as customer attributes, for activation and suppression
  * Writes them back to EDP through the Task 1 writeback if Amperity is the calculation home

#### Process (current lean)

* Assignments are calculated once in EDP, the system of record
* They are shared to Amperity as attributes (Task 2 share)
* Amperity uses them to suppress holdout customers in activation
* EDP holds the single version used for measurement and reporting

Why Snowflake: assignments are deterministic and stable. Once a customer is in stratum 3, they stay there. They behave like foundational customer attributes, not reactive audiences. Amperity's strength is real-time audience evaluation, which these assignments don't obviously need.

### Alternative: Amperity or hash-based assignment

If new customers must be assigned before their first campaign exposure, a nightly Snowflake batch leaves a gap. During the gap, a new customer has no holdout group and could be messaged when they should be held out. Options:

* Assign in Amperity
* Use a deterministic hash on the customer ID, so any system calculates the same group instantly
* Exclude unassigned customers from campaigns until the next batch

## Key Decisions

Both are architecture decisions. They need business owner input (no business owner is named yet).

**Decision 1: continuity with RTCDP's assignments**

| | Keep continuity | Reset |
|---|---|---|
| What it needs | Migrate current assignments, map them into the new system, run both in parallel and reconcile | A business cut-over date |
| Benefit | Keeps in-flight tests and historical measurement comparable | No migration |
| Cost | Migration work, parallel run, risk of mismatches | Breaks comparability with in-flight tests and history |

**Decision 2: where assignments are calculated in future**

Current lean is Snowflake (see Target Architecture). It changes if new customers need an immediate assignment.

## Migration Approach (if continuity is required)

The architecture only needs to allow for this. The detailed mechanics go in a separate migration playbook during execution. The outline is:

1. **Extract:** export every current assignment from RTCDP (customer ID, holdout group, strata number, assigned date). Coles cannot use the RTCDP APIs, so the route (UI export, Query Service or an Adobe request) is confirmed through Task 9
2. **Load:** land the extract in EDP as the baseline assignment table
3. **Validate:** check counts, distribution by stratum and holdout, and duplicates or missing customers
4. **Reproduce:** if the method is deterministic (hash or rules), recalculate in the new home and compare against the baseline. If it is random, the baseline is the only source of truth and is never recalculated
5. **Parallel run:** both systems assign new customers. Differences are reconciled until they are within the agreed tolerance
6. **Cut over:** the new home becomes the source and RTCDP assignment is switched off, before March 17, 2027

Identity: Flybuys and Coles ID profiles stay separate, so each profile keeps its own assignment. There is no golden ID dedupe.

## Key Considerations

* **AJO goes with RTCDP:** AJO is decommissioned alongside RTCDP (same contract), so the option of keeping the existing journey running is gone. The assignment must move to a new home. AJO is not yet listed in the WS1 decommission scope, so add it
* **Other AJO journeys:** three are known (Abandon Cart, Abandon Browse, Strata number calculation). Abandon Cart and Abandon Browse are switched off by business agreement until Braze is available, so they are out of scope here. Confirm in Task 9 that no other journeys exist, and record the switch-off agreement (who, when) so it is not lost
* **Journey logic is hidden:** the assignment rule is inside the journey configuration (conditions, any counter or random split, and the profile field it writes). Capture it in Task 9, because Coles has no API access to export it
* **Timing:** the continuity decision gates everything else. Get it early. The extract must also be taken while RTCDP access exists, and the data is gone after March 17, 2027
* **Random assignment:** if RTCDP assigns at random, the existing assignments can't be recreated. Losing the extract means a forced reset
* **In-flight tests:** a change in assignment during a live test invalidates it. Find all running tests before the cut-over
* **New customer gap:** see the alternative above. A gap means unintended messaging of holdout customers
* **Anonymous profiles:** RTCDP can hold anonymous profiles. If they are assigned today, that capability needs a new home, because Snowflake and Amperity mainly hold known customers
* **One version:** measurement and activation must read the same assignment. Two copies that drift apart break the holdout
* **Reassignment:** if customers are ever moved between strata today, the new home needs the same rules and history

## Cutover Criteria

Before RTCDP assignment is switched off:

* The continuity decision and the calculation home are signed off by the business owner
* The baseline extract is loaded, validated and archived
* Assignment of new customers in the new home matches the agreed rule, within the agreed time of registration
* No holdout customer was messaged during the parallel run
* Every identified consumer reads assignments from the new source
* Reports and in-flight tests give the same or an agreed comparable result

## Dependencies

* Task 9: RTCDP audit, to confirm the method, volume, refresh and consumers of the assignments
* Task 2: EDP share to Amperity, to carry assignments as attributes
* Task 1: Amperity writeback, if Amperity is the calculation home
* Data team (Snowflake): calculation and storage in EDP
* Amperity platform team: attributes and suppression in activation
* Adobe platform team (RTCDP and AJO): extract of current assignments, and the journey configuration
* Business owners of campaigns and measurement: continuity decision, cut-over date, in-flight tests

## Open Questions

* How does the AJO journey choose the strata number (hash, random split, rules, counter)? Is the logic documented?
* Where is the number stored after the journey runs (RTCDP profile attribute, dataset, other)? Is it written anywhere outside Adobe?
* Does the journey trigger on profile creation in real time, or on a batch or audience entry?
* Are there any AJO journeys beyond the three known (Abandon Cart, Abandon Browse, Strata number calculation)?
* Have Abandon Cart and Abandon Browse actually been switched off, and by what date? Who signed off the pause until Braze?
* Who is the business owner for holdout and strata?
* Do existing assignments need to be preserved after RTCDP is decommissioned, or can they be reset? If reset, from what date?
* How are holdout groups and strata numbers calculated today (hash, random, rules)? Are they ever reassigned?
* Do new customers (anonymous or just registered) need an assignment immediately, or is a daily batch acceptable?
* Are anonymous profiles assigned today?
* Which campaigns, channels and measurement reports use them?
* Which tests are in flight, and when do they end?
* How many profiles are assigned, and how many strata and holdout groups exist?
* Can the current assignments be exported from RTCDP (UI export, Query Service or Adobe support)?
* Do Flybuys profiles and Coles ID profiles each carry their own assignment today?

## References

* WS1: Holdout Groups and Strata Numbering section ([01_WS1_CDP_Consolidation.md](../01_WS1_CDP_Consolidation.md))
* Discovery_Questions_Jira.csv: "Holdout/strata" items
