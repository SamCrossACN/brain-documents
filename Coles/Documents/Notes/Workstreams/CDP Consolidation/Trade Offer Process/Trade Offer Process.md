# Task 3: Trade Offer Process Migration

## Purpose

This task outlines the migration of the trade offer communication process from Adobe RTCDP to Amperity.

The current trade offer process is highly manual, batch-based and not personalised. The objective of this migration is to ensure continuity of the existing trade offer process once Adobe RTCDP is decommissioned. It is not intended to redesign or optimise the process.

When Braze (Customer Engagement Platform) and EagleEye (Offer Management Platform) come online, the trade offer process will change fundamentally (see Target Architecture). The interim solution should therefore be treated as a tactical, short-term bridge.

## Notes

* Recently, the trade offer process has not included an email (i.e. no Responsys send). However, the team has still been creating trade offers and audiences, and these audiences are still used in Adobe Target.

## Architecture

### Current Architecture

#### Platforms

* Snowflake
  * Enterprise Data Platform (EDP)
  * Insights Spoke
  * Marketing Spoke
  * Customer Data Hub (CDH) - but this is acting as a spoke
    * CDH - Share Out
* Adobe RTCDP
* Amperity
  * Amperity Platform
  * Snowflake
    * DB - Share In
* Personalisation\Experimentation Tool (Adobe Target)
* Customer Engagement Platform (Responsys)
* Offer Management Platform (HCLC Management Center)

#### Process

* User manually creates audience in Insights Spoke, using SQL statements
* Audience is exported to CSV
* Data is manually sent to Adobe RTCDP via SFTP
* Audiences are created within Adobe RTCDP
* Adobe Target is tightly integrated with Adobe RTCDP, and can "see" the audience
* Audience is manually exported (to CSV), and sent to Responsys via SFTP
* The audiences are manually imported (using the CSV exported from Insights Spoke) into HCLC Management Center


### Target Architecture

#### Platforms

* Snowflake
  * Enterprise Data Platform (EDP) 
* Customer Data Platform (Amperity)
  * Amperity Platform
  * Snowflake
    * DB - Share In
    * DB - Share Out
* Personalisation\Experimentation Tool (Adobe Target)
* Customer Engagement Platform (Braze)
* Offer Management Platform (EagleEye)

#### Process

* User creates the audiences within Amperity
* Amperity sends audience to Adobe Target, custom connector using Adobe Customer Attributes
* Amperity sends audience to Braze, using OOTB connector
* Amperity sends audience to EagleEye, using OOTB connector
* EagleEye send customer wallet to Braze, using OOTB connector

### Interim Architecture

Due to the tight deadline, to decommission RTCDP there is not enough time to meet the full target state.
The following is a suggested target state.

#### Platforms

* Snowflake
  * Enterprise Data Platform (EDP)
  * Insights Spoke
  * Marketing Spoke
  * Customer Data Hub (CDH) - but this is acting as a spoke
    * CDH - Share Out
* Adobe RTCDP
* Amperity
  * Amperity Platform
  * Snowflake
    * DB - Share In
* Personalisation\Experimentation Tool (Adobe Target)
* Customer Engagement Platform (Responsys)
* Offer Management Platform (HCLC Management Center)

#### Process 

* User manually creates audience in Insights Spoke, using SQL statements
* Audience is transferred into EDP, into a temp table
* Audience is shared with Amperity, via the secure data share (from EDP)
* Amperity sends audience to Adobe Target, custom connector using Adobe Customer Attributes
* Amperity sends audience to Responsys, using OOTB connector
* The audiences are manually imported (using the CSV exported from Insights Spoke) into HCLC Management Center

