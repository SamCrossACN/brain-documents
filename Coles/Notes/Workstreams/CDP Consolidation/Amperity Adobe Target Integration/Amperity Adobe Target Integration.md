# Task 4: Amperity to Adobe Target Integration

## Purpose

This task outlines the new integration from Amperity to Adobe Target. It replaces the native Adobe RTCDP → Adobe Target destination (IP-09), which stops when RTCDP is decommissioned on **March 17, 2027**.

Adobe Target stays. It runs on the supermarket website through legacy at.js and isn't affected by the Web SDK decommission. Only the source of its audiences changes.

The proposed mechanism is **Adobe Customer Attributes**. Amperity sends customer-level attributes and audience flags as a batch file. Target reads them as profile attributes and uses them to build audiences.

This integration is shared by other tasks:
* Task 3: Trade offer audiences
* Task 6: PeakAI recommender audiences
* Task 7: Registered not shopped (only if a batch feed is acceptable, see Key Considerations)

Scope:
* Supermarket website (AEM, legacy at.js)
* iOS and Android apps (TBC, depends on how Target is implemented in the apps)
* Liquorland is excluded (TBC whether Liquorland uses RTCDP audiences in Target today)
* Rebuilding Target activities and personalisation rules is out of scope (see Scope Matrix). Re-pointing existing activities to the new audiences is a dependency (see Open Questions)

## Architecture

### Current Architecture

#### Platforms

* Adobe RTCDP
  * Audiences (batch, streaming and edge)
  * Adobe Target destination (native)
* Personalisation\Experimentation Tool (Adobe Target)
  * Audiences shared from RTCDP
  * Activities (A/B tests, experience targeting, recommendations)
* Supermarket website (AEM)
  * Adobe Launch
  * Adobe Target (legacy at.js)
  * Adobe Analytics (legacy at.js)
* Mobile apps (iOS and Android), Target implementation TBC
* Amperity
  * Amperity Platform
  * No Adobe Target destination today

#### Process

* Audiences are built in RTCDP from its inbound sources (CDH attributes, Peak AI, Customer Insights trade offer lists, Coles ID events, SDK events)
* RTCDP shares audiences with Target through the native destination
* Target can "see" the RTCDP audiences and uses them in activities
* at.js requests content from Target. Target checks audience membership for the visitor and returns the matching experience
* Membership is matched on the visitor's identity (ECID and/or a customer ID, TBC). Whether anonymous visitors are targeted today is TBC

### Target Architecture

#### Platforms

* Snowflake
  * Enterprise Data Platform (EDP)
    * EDP - Share Out
    * EDP - Share In
* Amperity
  * Amperity Platform
  * Adobe Customer Attributes destination (SFTP)
  * Snowflake
    * DB - Share In
    * DB - Share Out
* Adobe Experience Cloud
  * Customer Attributes (attribute source)
* Personalisation\Experimentation Tool (Adobe Target)
* Supermarket website (AEM)
  * Adobe Launch
  * Adobe Target (legacy at.js), passing the customer ID on login

#### Process

* EDP shares customer data, transactions and pre-calculated attributes with Amperity
* Audiences are built in Amperity
* Amperity creates a file per attribute source. One row per customer, keyed on the customer ID Target knows. Columns are attributes and audience flags
* Amperity sends the file to the Adobe Customer Attributes SFTP on a schedule
* Customer Attributes processes the file and makes the attributes available in Target as profile attributes
* Target audiences are built on those attributes (e.g. `trade_offer_xyz = true`)
* When a logged-in customer visits, at.js passes the customer ID, Target matches it to the attributes and returns the right experience
* Amperity writes audience membership back to EDP (Task 1), so Target audiences can be reconciled and measured

### Interim Architecture

RTCDP is still live, so both feeds run side by side until the Amperity feed is proven.

#### Platforms

* Snowflake
  * Enterprise Data Platform (EDP)
    * EDP - Share Out
  * Customer Data Hub (CDH) - but this is acting as a spoke
    * CDH - Share Out
* Adobe RTCDP (until decommission)
* Amperity
  * Amperity Platform
  * Adobe Customer Attributes destination (SFTP)
  * Snowflake
    * DB - Share In
* Adobe Experience Cloud
  * Customer Attributes (attribute source)
* Personalisation\Experimentation Tool (Adobe Target)

#### Process

* Amperity is fed by both the CDH share (current) and the EDP share (new), as per Task 2
* Interim audiences come into Amperity through the EDP share: trade offer lists (Task 3) and Peak AI recommender lists (Task 6)
* Amperity sends these audiences to Customer Attributes, as per the target process
* **Parallel run:** RTCDP keeps sending its audiences to Target. The equivalent Amperity audiences are built in Target from Customer Attributes
* Membership of each pair (RTCDP audience vs Amperity audience) is compared for the same customers (see Cutover Criteria)
* Once parity is proven, each Target activity is re-pointed from the RTCDP audience to the Amperity audience
* After all activities are re-pointed, the RTCDP → Target destination is switched off

## Integration Design

### How Customer Attributes works

* An **attribute source** is set up in Experience Cloud (Customer Attributes). Each source has an alias ID, also called the integration code
* Data is uploaded as a delimited file through the browser or SFTP. SFTP is the option for automated delivery from Amperity
* The file's first column is the customer ID. The other columns are attributes
* The website must declare the same customer ID, with the same integration code, when the customer is logged in. With at.js this is done either through the Experience Cloud ID Service (`setCustomerIDs`) or the `mbox3rdPartyId` parameter. Which one Coles uses is TBC
* Target exposes the attributes as profile attributes (prefixed `crs.<alias>.`) and they can be used in audience rules
* Attributes only apply to **known, logged-in customers**. Anonymous visitors can't be targeted this way

### File design

| Item | Proposal | To confirm |
|---|---|---|
| Customer key | The customer ID at.js sets on login (likely Coles ID, hashed or raw TBC) | ID type, format, hashing |
| Attribute sources | One source for all CDP audiences, or one per use case (trade offers, recommendations) | Number of sources allowed on the Coles licence |
| Columns | One flag per audience, plus supporting attributes (e.g. offer ID, recommended product IDs) | Attribute limit on the Coles licence |
| Values | Explicit values for every customer in the file, including exits (e.g. `false` or blank) | How Adobe handles blanks and deletes |
| Refresh | Full file per audience refresh | Schedule per use case and campaign lead times |
| Delivery | Amperity → Customer Attributes SFTP | Amperity OOTB destination vs custom; SFTP credentials and folder |

### Audience exits

Customer Attributes uploads are upserts. A customer who is left out of the next file keeps their old values, so they stay in the Target audience.

* Amperity must send explicit exit values for customers who leave an audience, not just a list of current members
* The approach for retiring an audience (and its column) must be agreed, so old flags don't keep triggering experiences

## Key Considerations

* **Latency:** Customer Attributes is batch. Processing time after upload must be confirmed with Adobe. RTCDP streaming and edge audiences in Target today will become batch
* **Real-time audiences:** Registered not shopped (Task 7) needs near real-time exits. Customer Attributes on its own can't meet that. Its home is decided in Task 7
* **Anonymous visitors:** if any RTCDP audiences in Target target anonymous visitors (ECID only), they can't be replaced by Customer Attributes. They need another approach or are dropped
* **Customer ID alignment:** the ID Amperity sends must exactly match the ID at.js sets for logged-in customers (same value, case, hashing and integration code). A mismatch means zero matches, with no error
* **Licence:** confirm Customer Attributes is licensed through Target (or Analytics) and isn't tied to the RTCDP licence. Confirm the attribute and source limits for the Coles contract
* **Mobile apps:** if the apps use Target, confirm how they pass the customer ID and whether Customer Attributes works for them in the same way
* **Privacy:** confirm which attributes can be sent to Adobe (e.g. recommendation and offer data), and that consent rules are applied in Amperity before export

## Cutover Criteria

For each RTCDP audience used in Target, before the RTCDP version is switched off:

* The Amperity audience exists in Target as a Customer Attributes audience
* Membership matches the RTCDP audience within an agreed tolerance, for logged-in customers
* The match rate (customers in the file vs customers recognised by Target) is measured and accepted
* Exits are proven: a customer removed in Amperity is removed in Target within the agreed time
* Each Target activity using the audience is re-pointed and tested
* Activity performance (conversion, reach) doesn't drop after the switch

## Dependencies

* Task 1: Amperity writeback (audience membership writeback)
* Task 2: EDP to Amperity share (audience inputs)
* Task 3: Trade offer audiences
* Task 6: PeakAI recommender audiences
* Task 7: Registered not shopped (decides whether this integration is used for it)
* Adobe Experience Cloud admin access to set up the attribute source and SFTP
* Target admin access to build audiences and re-point activities
* Inventory of RTCDP audiences used in Target, and the activities that use them

## Open Questions

* Which RTCDP audiences are used in Target today, and by which activities?
* Are any of them streaming, edge or anonymous (ECID-only) audiences?
* Which customer ID does at.js set for logged-in customers, and how (`setCustomerIDs` or `mbox3rdPartyId`)? Is the Experience Cloud ID Service deployed alongside at.js?
* Does Amperity have an OOTB Adobe Customer Attributes destination, or does it need a custom SFTP export?
* Is Customer Attributes part of the Coles Target/Analytics licence, separate from RTCDP? What are the attribute and attribute source limits?
* How long does Customer Attributes take to process a file and make it available in Target?
* How are blanks and deletes handled, and how should an audience be retired?
* Do the mobile apps use Target? If so, which SDK, and how is the customer ID passed?
* Does Liquorland use RTCDP audiences in Target?
* Who re-points Target activities to the new audiences? The Scope Matrix lists migrating Target rules as out of scope, but re-pointing is needed before RTCDP can be switched off

## References

* [Send query results to Adobe Customer Attributes](https://docs.amperity.com/user/destination_adobe_customer_attributes.html): Amperity's guide to the Adobe Customer Attributes destination. Covers shaping the output with a SQL query, the orchestration steps (query, destination, manual then automatic run) and sample-audience validation. Output is CSV. It doesn't state the required column names, the customer ID column, Boolean flag handling, exits or the schedule
