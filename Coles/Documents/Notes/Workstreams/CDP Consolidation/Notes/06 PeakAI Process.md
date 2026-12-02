# Task 6: PeakAI Process Migration

## Purpose

This task outlines the migration of the PeakAI audience process from Adobe RTCDP to Amperity.
PeakAI is a data modelling tool that Coles uses to power primarily recommender models.

## Architecture

### Current Architecture

#### Platforms

* Snowflake
  * Enterprise Data Platform (EDP)
  * Customer Data Hub (CDH) - but this is acting as a spoke
    * CDH - Share Out
* Peak.AI
* Adobe RTCDP
* Amperity
  * Amperity Platform
  * Snowflake
    * DB - Share In
* Personalisation\Experimentation Tool (Adobe Target)

### Process

* Peak.AI connected to the CDH spoke
* Peak.AI shares model output back to CDH
* Audience list is created in CDH, basically a list of customers with recommendations (i.e. the customer has recommended products)
* Audience is shared with the CLC team, via PSG within EDP
* CLC team export the audience as CSV, and import it into RTCDP
* Audience is created in RTCDP and shared with Adobe Target

### Target Architecture

#### Platforms

* Snowflake
  * Enterprise Data Platform (EDP)
    * EDP - Share Out
* Peak.AI
* Amperity
  * Amperity Platform
  * Snowflake
    * DB - Share In
* Personalisation\Experimentation Tool (Adobe Target)

#### Process

* Peak.AI connected to EDP
* Peak.AI shares model output back EDP
* EDP shares recommender output with Amperity
* Audiences are created within Amperity
* Audiences are sent to Adobe Target

### Interim Architecture

#### Platforms

* Snowflake
  * Enterprise Data Platform (EDP)
  * Customer Data Hub (CDH) - but this is acting as a spoke
    * CDH - Share Out
* Peak.AI
* Amperity
  * Amperity Platform
  * Snowflake
    * DB - Share In
* Personalisation\Experimentation Tool (Adobe Target)

#### Process

* Peak.AI connected to the CDH spoke
* Peak.AI shares model output back to CDH
* Audience list is created in CDH, basically a list of customers with recommendations (i.e. the customer has recommended products)
* Audience is shared with Amperity, via PSG within EDP, to the EDP Share Out
* Audience is created in Amperity
* Audiences are sent to Adobe Target
