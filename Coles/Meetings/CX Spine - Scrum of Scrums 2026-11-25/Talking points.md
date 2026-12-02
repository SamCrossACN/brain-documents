# Talking points: CX Spine - Scrum of Scrums, 2026-11-25

**Date and time:** 2026-11-25, 09:30. **Attendees:** Ronnie, Katia, David, Julia, Sandi, Moumita, Thomas, Phil, Ankita, Heath, Amina.
**Your role:** Stream Lead, Event Collection (WS3) [[PRJ-01]].

> Source dating: the Event Collection plan [[KMPP-01]] and the IDP walkthrough [[IW-02]] are dated after 2026-11-25 (1 Dec and 26 Nov). Use them as the latest view only if you are reading this after those dates. Anything marked "TBC: check before the meeting" is not in the Brain.

## Purpose of the meeting
Stream Leads align on the programme delivery position. Surface cross-stream dependencies, blockers and impacts early, and agree actions and escalations for the next fortnight.

## Program delivery pulse: key milestones and material changes

**Current position**
- Hard deadline is 17 Mar 2027. Adobe RT CDP and the Adobe Web SDK stop that day [[PRJ-01]]
- Event Collection: tool decision (Snowplow vs Rudderstack) is still open. The APIM endpoint does not exist yet [[EC-01]], [[AE-01]]
- Christmas freeze is already in force (23 Nov to 4 Jan). First production Web FE deploy is 7 Jan [[PRO-01]]

**What I need to say**
- Event Collection MVP is Phase 1 (Meta CAPI replacement): supermarket web, iOS, Android. Liquorland is excluded [[EC-01]]
- Programme target for the MVP is 10 Feb 2027. That leaves about 5 weeks for CX Spine end-to-end testing and the Meta parallel run before 17 Mar [[ECMS-01]]
- Pre-freeze work is non-production only: audits, design, tool selection [[KMPP-01]]
- Other streams' milestones: TBC: check before the meeting

**Decisions I need from the group**
- Confirm the MVP date of 10 Feb is the shared reference for CX Spine testing
- Agree how each stream reports milestone changes (format and cadence)

**Questions to ask**
- WS1 (Moumita): what is the current status of the RT CDP decommission? TBC: check before the meeting
- WS2 (Thomas): what is the Braze go-live date? Not in the notes
- WS5 (Heath): what lands by the end of January, and what slips? TBC: check before the meeting
- WS4 (Offer Management): who represents this stream? TBC: check before the meeting

## Cross-stream dependencies and upcoming hand-offs

**Current position**
- Event Collection feeds Kafka, then Snowflake (EDP), Braze and others. Downstream streams depend on our events [[EC-01]]
- No Kafka-to-Amperity route is documented. This needs a decision with WS1 and Amperity [[KMPP-01]]
- Kafka to Braze is outside the MVP unless the CX Spine needs it [[ECMS-01]]

**What I need to say**
- From WS1: I need to know how events get into Amperity, and whether Amperity can take Kafka events [[KMPP-01]]
- From WS2: I need the Braze go-live date and the external_id decision, if the CX Spine needs Kafka to Braze [[ECMS-01]]
- From WS5 and Data: Kafka to Snowflake is needed only if the CX Spine needs events in EDP [[ECMS-01]]
- RNS (registered not shopped) needs a purchase event. A 24-hour lag via EDP is a possible plan B, to be raised with the business [[IW-02]], [[CC-01]]
- Eagle Eye (WS4) needs behaviour and redemption events from event collection [[OM-01]]

**Decisions I need from the group**
- What does the CX Spine need from event collection? "CX Spine" is not defined in the Brain, so agree a definition
- Who owns the Kafka-to-Amperity route (WS1 or Integrations)?

**Questions to ask**
- Is a 24-hour EDP lag acceptable for RNS for a few weeks or months? [[IW-02]]
- Does the CX Spine need events in EDP or Braze for end-to-end testing, or is Snowflake batch data enough? [[ECMS-01]]
- Who is the named owner for Integrations (APIM and Kafka)? [[AE-01]]

## Blockers, risks and issues requiring cross-stream attention

**Current position**
- Tool decision is the critical-path gate for tool setup, wrappers and all channel work [[ECMS-01]]
- APIM lead time is unknown and Integrations has no named owner [[AE-01]]
- App release slots and store review times are unknown [[ECMS-01]]

**What I need to say**
- Risks to the Event Collection MVP: tool decision timing, APIM lead time, app releases, Christmas capacity [[ECMS-01]], [[KMPP-01]]
- Contingency: if Kafka is not ready, use the tool's native Meta CAPI destination for the MVP. This needs sign-off from the Event Collection lead, Integrations and Architecture [[KRC-01]]
- The Meta baseline has not been captured. All BRD baseline values are "?" today [[ECMS-01]]
- Christmas resourcing: leave of about 3 weeks on both sides while detailed design runs to the end of January [[IW-02]]
- RT CDP decommission was described as "in the red" on 26 Nov. Anything that supports it is priority one [[IW-02]]

**Decisions I need from the group**
- Agree that RT CDP decommission support is priority one across streams [[IW-02]]
- Agree who raises the Integrations lead-time question and by when

**Questions to ask**
- What is each stream's capacity over 23 Dec to 4 Jan? Not in the notes: TBC: check before the meeting
- Are there other blockers from Data, CEP or Offers that touch event collection? TBC: check before the meeting

## Decisions or escalations required

**Current position**
- Needed this week: confirm what the CX Spine needs from event collection, confirm freeze dates, name the tool decision owner, ask Integrations for an APIM lead time [[ECMS-01]]
- Tool decision target is 18 Dec (proposed, not agreed) [[KMPP-01]]
- Vendor selection is expected around January. Contract clause date of 2 Dec is unconfirmed [[IW-02]]

**What I need to say**
- Escalate: no named owner for the tool decision. Who owns it? [[KMPP-01]]
- Escalate: Integrations lead time for APIM and Kafka topics [[AE-01]]
- Escalate: whether provisional vendor access and an early SDK release slot in January are possible. Provisioning takes about 2 to 3 weeks after selection [[IW-02]]
- Kafka-first go/no-go is proposed for 11 Jan [[KMPP-01]], [[KRC-01]]

**Decisions I need from the group**
- Name an owner and date for the tool decision
- Agree who takes the APIM lead-time request to Integrations

**Questions to ask**
- Which freeze dates apply to Easter? The release calendar lists releases on 23 to 25 Mar inside the freeze [[PRO-01]]
- Does any other stream have a decision that blocks Event Collection?

## Key activities and impacts for the next fortnight

**Current position**
- Event Collection activities for 1 to 18 Dec: Adobe SDK audit, supermarket data layer audit, canonical schema, tool selection, APIM requirements [[KMPP-01]]
- App release slots and store review time to be known by 11 Dec (proposed) [[KMPP-01]]
- Other streams' activities: TBC: check before the meeting

**What I need to say**
- By 8 Dec (proposed): confirm MVP scope and send APIM requirements to Integrations [[KMPP-01]]
- By 11 Dec (proposed): iOS and Android slots known. Meta baseline capture started [[KMPP-01]]
- By 18 Dec (proposed): tool decision, SDK audit and data layer audit complete [[KMPP-01]]
- Impact on others: we will ask WS1 and Amperity how Kafka events get in. We will ask Integrations for a lead time [[KMPP-01]]
- All dates above are proposals still to be agreed with the teams [[KMPP-01]]

**Decisions I need from the group**
- Agree the dates above, or counter-propose

**Questions to ask**
- What will each stream need from Event Collection over the next two weeks?
- Which of your activities in the next fortnight depend on another stream?

## Confirm actions, owners and due dates

**Current position**
- No earlier actions for this series are recorded in the Brain
- Actions from the 26 Nov IDP walkthrough are in [[IW-02]]

**What I need to say**
- Read back each action, owner and due date before the meeting ends
- My candidate actions: ask Integrations for the APIM lead time and a named owner; ask Amperity how events get in; confirm freeze dates [[ECMS-01]], [[KMPP-01]]

**Decisions I need from the group**
- Every action has a named owner and a date. Ask Ronnie who records and circulates them

**Questions to ask**
- Who sends out the action list, and when?

## Follow up from last time
- No earlier notes exist for this series. Nothing carried over
- Open items I know of from other sources:
  - Tool decision (Snowplow vs Rudderstack) is open [[EC-01]]
  - Freeze dates are in the calendar [[PRO-01]]. Easter overlap still unconfirmed
  - Who owns the IDP? TBC [[IW-02]]
  - Holiday freeze dates are listed as TBC in [[PRJ-01]], but [[PRO-01]] now gives them
- Open actions from the IDP walkthrough relevant to me: ask Coles about provisional vendor access and an early SDK slot (Sam / Gaurav, due TBC); raise the 24-hour EDP lag option for RNS (eventing and data leads, due TBC) [[IW-02]]

## My asks
- Integrations (via the group): a named owner and lead time for the APIM endpoint and Kafka topics [[AE-01]]
- WS1 and Amperity: how Kafka events get in, and a decision date [[KMPP-01]]
- Programme: a definition of "CX Spine" and what its end-to-end testing needs from event collection [[ECMS-01]]
- Programme: a named owner for the tool decision [[KMPP-01]]
- All streams: Christmas capacity and key dates for 23 Dec to 4 Jan. TBC: check before the meeting
- WS2: Braze go-live date. Not in the notes

## Risks and things to watch
- **Tool decision slips past 18 Dec.** Tool setup, wrappers and channel work cannot start. Fallback: web first via the Amperity Event Streams SDK from Launch [[KMPP-01]], [[ECMS-01]]
- **APIM lead time unknown.** Kafka-first at risk. Fallback: native Meta CAPI destination [[KRC-01]]
- **Squeeze on production time.** About 4 weeks of release time between 7 Jan and 2 Feb. Only two fix slots remain before 10 Feb [[KMPP-01]]
- **Meta parallel run and CX Spine testing share the same 5 to 6 weeks.** Length of a valid parallel run is TBC [[KMPP-01]]
- **App release dates and store review time unknown** [[ECMS-01]]
- **Backend dependency.** If the site needs data from GQL or AEM that it lacks, that release must go first. GQL has one slot a week [[KMPP-01]]
- **Christmas capacity unconfirmed** [[KMPP-01]], [[IW-02]]
- **RT CDP decommission "in the red"** (26 Nov). Real-time logic (RNS, holdout and strata) still has to be rehomed [[IW-02]], [[CC-01]]
- **Eligibility could be defined in three places** (spoke, Amperity, Eagle Eye). Needs alignment between WS1 and WS4 [[OM-01]]
- **Data detailed design will not be 100% by the end of January** (identity resolution, householding, cross-shop) [[IW-02]]
