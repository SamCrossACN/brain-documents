# Task 5: Amperity to Responsys Integration

## Purpose

This task builds the **integration capability** between Amperity and the Responsys FTP. It replaces the file transfer in the semi-manual Adobe RTCDP → Responsys process (IP-10, IP-11, IP-12), which stops when RTCDP is decommissioned on **March 17, 2027**.

Responsys is being replaced by Braze (WS2), but Braze may not be live by March 17, 2027. This integration lets RTCDP be switched off on time, regardless of Braze timing. Once Braze is live, the Amperity destination is switched to Braze and the audience logic in Amperity doesn't change.

This task is shared between WS1 (CDP Consolidation) and WS2 (CEP Uplift).

This task is about the pipe, not what flows through it. The audiences, the data in each file, and any filtering or cleaning of that data belong to the use case tasks that use this integration:
* Task 3: Trade offer audiences
* Task 7: Registered not shopped (only if the offer is delivered by email and a batch feed is acceptable)

## Scope

**In scope:** Amperity to the Responsys FTP environments. The task ends when a file lands in the correct Responsys FTP folder.
* The Amperity Responsys destinations (Flybuys and Coles ID)
* SFTP connectivity, credentials and the Responsys FTP folders
* Routing Flybuys files and Coles ID files to their folders
* The standard file conventions all use cases follow (format, key column, filename, completion file)
* Delivery monitoring and alerts

**Out of scope:**
* Which audiences are sent, what data they contain, and any filtering or cleaning (owned by the use case tasks)
* Reading the files in Responsys (Connect jobs, imports into PETs)
* Activation within Responsys (campaigns, programs, sends)
* Any change to the Responsys profile tables (profiles, email addresses or permissions)
* The Responsys REST API
* The four orphaned legacy lists in Responsys. Rehoming is deferred until after Braze go-live (WS2)
* Abandoned cart and browse journeys (see Open Questions)

The Responsys-side steps are owned by the Responsys team. The audience-side steps are owned by the use case tasks.

## Architecture

### Current Architecture

#### Platforms

* Adobe RTCDP
  * File export destination (CSV to SFTP)
* Customer Engagement Platform (Responsys)
  * FTP - staging folder
  * FTP - import folder
  * Profile tables
    * Flybuys profile table (keyed on Flybuys ID)
    * Coles ID profile table (keyed on Coles ID)
  * Profile Extension Tables (PETs)
* Amperity
  * Amperity Platform
    * User keys: Flybuys ID and Coles ID
  * No Responsys destination today

#### Process

* RTCDP exports audience files as CSV to a staging folder on the Responsys FTP (automated)
* Someone manually downloads each file, cleans it, and uploads it to an import folder on the Responsys FTP. The cleaning is covered by the use case tasks
* The file is imported from the import folder into a Responsys PET

### Interim Architecture

This is the main scope of the task: the state that must be live before RTCDP is switched off.

#### Platforms

In scope:
* Amperity
  * Amperity Platform
    * Flybuys profiles (user key: Flybuys ID)
    * Coles ID profiles (user key: Coles ID, not merged with Flybuys profiles)
  * Two Responsys destinations (SFTP, see Amperity destinations)
    * Responsys - Flybuys (remote folder: Flybuys import folder)
    * Responsys - Coles ID (remote folder: Coles ID import folder)
* Responsys FTP
  * FTP - Flybuys import folder
  * FTP - Coles ID import folder

Out of scope (shown for context):
* Use case tasks: audiences, data and filtering in Amperity
* Responsys team: Connect jobs, profile tables, PETs and campaigns

#### Process

* A use case task builds an audience in Amperity and sends it through the destination that matches its key
* Flybuys files go through the Responsys - Flybuys destination and land in the Flybuys import folder
* Coles ID files go through the Responsys - Coles ID destination and land in the Coles ID import folder
* Every file follows the standard file conventions (see File conventions)
* A .DONE file is sent after each file, and failed deliveries raise an alert
* No manual download or re-upload
* The Responsys team reads the files from each folder (out of scope)

### Target Architecture

The target state belongs to WS2. It's included here so the interim design doesn't block it.

* Amperity sends audiences and attributes to Braze, using the OOTB connector
* Both Amperity → Responsys destinations (Flybuys and Coles ID) are switched off. Audience logic in Amperity doesn't change
* Responsys stays live for the four orphaned lists until they're rehomed, then is decommissioned

## Integration Design

### Delivery

Amperity's OOTB Responsys destination sends CSV files to the Responsys SFTP (files.responsys.net). This is the only delivery method in scope. The Responsys REST API isn't used.

### Amperity destinations

Flybuys and Coles ID files go to different folders on the Responsys FTP. In Amperity's Responsys destination, the **remote folder is a required setting on the destination itself**. The Amperity docs don't describe a way to change it per orchestration or per campaign. So two destinations are needed:

| Destination | Remote folder | Sends |
|---|---|---|
| **Responsys - Flybuys** | Flybuys import folder | Files keyed on Flybuys ID |
| **Responsys - Coles ID** | Coles ID import folder | Files keyed on Coles ID |

* **No audience information needed.** The destinations only need connection and file format settings, so they can be built and tested before any use case is ready
* **Credentials:** both destinations can use the same Responsys SFTP credential if that user has permission on both folders. Otherwise each needs its own
* **Use:** a use case sends each audience through the destination that matches its key. An audience with both profile types is sent through both destinations
* **Settings kept the same:** file format, header, compression and the .DONE success file should match across both destinations, so the Responsys team can read both folders the same way
* **To confirm with Amperity:** that the remote folder can't be set per orchestration or campaign. This is based on the docs, which don't mention an override. If an override exists, one destination could serve both folders
* **Alternative:** if the Responsys team can read from a single import folder, one destination is enough. Flybuys and Coles ID files would then be told apart by filename pattern instead of folder

### Profile keys

Amperity has two user keys today: **Flybuys ID** and **Coles ID**. Responsys has two profile tables, one for each. The integration supports both.

**Assumption:** the Flybuys IDs and Coles IDs in Amperity are the same IDs as in the two Responsys profile tables. If the formats differ (hashing, leading zeros, case, prefixes), records won't match when the Responsys team loads the files. This needs to be confirmed with the Responsys team early (see Dependencies).

* **Profiles are not merged.** There is no golden ID or single customer profile. Each Flybuys profile and each Coles ID profile is its own record
* **One key per file.** Flybuys IDs and Coles IDs are never mixed in one file
* **Routing by key.** Flybuys files go to the Flybuys folder, Coles ID files to the Coles ID folder

| Aspect | Flybuys | Coles ID |
|---|---|---|
| **Amperity user key** | Flybuys ID | Coles ID |
| **Key in the file** | Flybuys ID | Coles ID |
| **Amperity destination** | Responsys - Flybuys | Responsys - Coles ID |
| **FTP folder** | Flybuys import folder | Coles ID import folder |

### File conventions

These are the standard conventions every use case follows, agreed once with the Responsys team. Each use case then defines its own columns.

| Item | Proposal | To confirm with the Responsys team |
|---|---|---|
| Key column | Flybuys ID in Flybuys files, Coles ID in Coles ID files. Always the first column | The column name and format they expect for each ID |
| Format | CSV with header, consistent across both destinations | Delimiter, quoting, encoding, line ending, compression, encryption |
| Filename | A standard pattern, for example `<use case>_<audience>_<key type>_<timestamp>.csv` | The pattern their Connect jobs expect |
| Completion | .DONE success file after each file | Whether their jobs use it |
| Refresh | Each file is a full current audience, not a delta | That this suits how they load PETs |

## Key Considerations

* **Braze timing:** if Braze go-live is close to March 17, 2027, confirm whether building this interim destination is still worth it. If Braze is live in time, Amperity could go straight to Braze
* **Capability first:** the destinations don't depend on any use case, so they can be built and tested early. Use cases can then plug in as they're ready
* **Handover to Responsys:** this task ends at the FTP folder. The Responsys team must be ready to read files from both folders before any use case cuts over. A named owner on the Responsys side is needed
* **Handover to use cases:** each use case owns its audiences, data, filtering, consent and cutover from RTCDP. This includes the manual cleaning rules applied today
* **Identity:** it's assumed the Flybuys IDs and Coles IDs in Amperity are the same as in the Responsys profile tables. If they differ, records will be rejected on the Responsys side. Confirm this first
* **Real-time journeys:** abandoned cart and browse are driven by RTCDP's SDK event stream. A batch Amperity feed can't replace them. Their future home needs a decision (WS2 or WS3)
* **Monitoring:** once automated, failed deliveries from either destination need alerts. Load failures inside Responsys are monitored by the Responsys team

## Acceptance Criteria

The integration is ready for use cases when:

* Both destinations (Responsys - Flybuys and Responsys - Coles ID) are configured in Amperity, in sandbox and production
* A small test audience for each key lands in the correct folder
* Test files meet the agreed file conventions
* A .DONE file is sent after each file
* Failed deliveries raise an alert to an owner
* The Responsys team confirms the test IDs match their profile tables, and their Connect jobs can read files from both folders (confirmed by them, out of scope for this task)

## Dependencies

### Required

* Responsys admin access to set up the Flybuys and Coles ID FTP folders and the SFTP credentials
* The Responsys team: agree the file conventions, confirm the IDs match, and have Connect jobs ready to read both folders
* Amperity admin access to create the destinations
* WS2: Braze go-live date, and the Amperity → Braze destination

### Nice to have

These aren't needed to deliver files to the Responsys FTP, but add value once the integration is live.

* Task 1: Amperity writeback. Writes audience membership back to EDP, so sends can be reconciled and measured

## Open Questions

* Who on the Responsys team owns reading the files and agrees the file conventions?
* What file conventions do the Responsys team need (ID column name and format, filename pattern, completion file)?
* Are the Flybuys IDs and Coles IDs in the Responsys profile tables exactly the same as the Amperity user keys (format, hashing, leading zeros)?
* Can the remote folder on an Amperity Responsys destination be set per orchestration or campaign? If not, two destinations are needed (see Amperity destinations)
* Do Flybuys and Coles ID files need separate folders, or can one folder be used with separate filename patterns?
* Can one Responsys SFTP user access both folders, or is a separate credential needed for each?
* Are the abandoned cart and browse journeys run in Responsys today? If so, what replaces them after RTCDP?
* What is the Braze go-live date, and does it make this interim integration unnecessary?

## References

* [Configure destinations for Oracle Responsys](https://docs.amperity.com/operator/destination_oracle_responsys.html): Amperity's OOTB Responsys destination. Sends CSV files to the Responsys SFTP (files.responsys.net). Covers credentials, remote folder, file settings, split outputs and the .DONE success file
* [Configure campaigns for Oracle Responsys](https://docs.amperity.com/operator/campaign_oracle_responsys.html): the campaign version of the Responsys destination. Remote folder is a required destination setting, with no documented per-campaign override
