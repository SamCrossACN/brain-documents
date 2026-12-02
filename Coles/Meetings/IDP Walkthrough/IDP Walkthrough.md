# IDP Walkthrough

**Date:** 2026-11-26 (taken from the recording file name; start time 15:34). 
**Attendees:** TBC. The recording is audio only and speakers are not labelled. Names heard in the transcript (the automatic transcript may have misspelt them): Ronnie (appears to chair, sends the plan and notes), Sam (eventing lead), Gaurav, Dave/David (RT CDP side, design authority), Heath (data), Phil, Thomas, Ted (BA, requirements), Rajni, Kushberg/Cush British, Sorav/Sarab (testing), Nav. Coles people mentioned: Rashmi (holds the pen on the IDP), Julia, Ankita, Katya, Sheila. Raj and Sheena are mentioned as leadership. None of these are in "Project Overview.md" except through the roles above, so treat all names and roles as TBC.

## Summary
A delivery-lead working session to walk through the IDP, which looks like the integrated delivery plan (the term is not expanded in the audio, so TBC), ahead of a leadership walkthrough on Monday. The main message is that the plan has to be broken down by use case so the teams can sequence work, test efficiently and reach the 17 March 2027 Adobe RT CDP decommission with confidence. RT CDP decommission is currently "in the red". Eventing is well detailed, and the data and RT CDP decommission work is still sparse. Jira hygiene, early engagement with Coles and the Christmas resourcing risk were also covered.

## Key discussion points

**Plan and fidelity**
- Coles has said "we don't have a plan". The agreed line is that a plan exists and is being rebaselined as discovery continues.
- The priority is high fidelity going into March, with a clear line of sight to the end-of-March RT CDP decommission.
- Checkpoint 1 is detailed design complete by "29" (probably 29 January, TBC). Data will not have detailed design done by then. Expect a high-level design and possibly one detailed design for one data product.
- Previous plans never had enough detail to sequence work, so every deadline looked missed. The plan should be broken down by use case and data product, with entry and exit criteria per task.
- Delivery follows a V-shaped waterfall, with testing planned alongside design and build. Where an integration pattern is already tested on one use case, the other use cases may not need a repeat. For example, the RT CDP decommission has 5 use cases but fewer distinct integration patterns, so perhaps only one end-to-end test is needed.
- Rashmi (Coles) currently holds the pen on the IDP. The team wants to take it back and own it. Who owns it is TBC.
- Dependencies between streams are not visible in the plan. Leadership (Raj) asks weekly whether the leads are coordinating.

**Eventing and vendor selection**
- Work should not wait for vendor selection (expected around January). Detailed design can start now because the pattern is the same. Sam is doing pre-work so that build can start once Coles signs.
- Aim to get a January release date to deploy the SDK ahead of signing. The SDK can be installed in UAT and SIT before contract signing, but it connects to nothing until provisioned. Coles must tell the vendor they were selected, and provisioning takes about 2 to 3 weeks.
- A memorandum of understanding before signing was asked about and rejected. Provisional access depends on the vendor. Eagle Eye has a similar arrangement (an assisted detailed design sign-off while the contract is worked through).
- Rudderstack is based on an open source SDK, which could allow work to start sooner. At the end of the recording someone says "still leaning Rudderstack", but this is inaudible in places and unconfirmed.
- Most eventing work could be done by February, with events going live mid-February (transcript unclear).
- The contract apparently has a clause requiring an eventing vendor to be selected (or signed) by 2 December (transcript says "22nd" and "2nd of December", TBC). The lead's view is not to remind Coles, so the team can point to the missed clause later.

**RT CDP decommission and data**
- RT CDP decommission is currently "well within the red". Anything that supports it is priority number one for all streams. A separate session was set up this afternoon to bring it back to green.
- The detail for data and RT CDP decommission is still sparse. Eventing has 100-plus plan rows and RT CDP decommission has about 40. The data side needs to break the work down by use case, named as RNS, Peak, Strata and CFC (spelling TBC). Currently the plan only says "RT CDP decommission support".
- RNS (registered not shopped) needs a purchase event. Plan B is to ask the business whether a 24-hour lag via EDP is tolerable for a few weeks or months, which would remove the pressure to deliver eventing early.
- Not everything should finish on 17 March. Stagger delivery, for example Strata by early January, so the testing lead is not testing everything in two weeks. Look for small wins before Christmas (Peak AI and Strata were the examples).
- System integration testing (SIT) should be planned per use case, with end-to-end testing and UAT run in parallel once events are ready. End-to-end testing was originally due about 14 March, and the plan now gains a few days of float. Decommission is targeted for about 15 March.

**HLD and design quality**
- Platform HLDs need to show how each platform changes for its users, not just boxes and lines. Examples: how a user creates a campaign in Braze, and how a user builds an audience in Amperity for Adobe Target versus for Responsys.
- Teams should not hide behind missing use cases. Capabilities can be designed from experience and nuance added later.
- Get Julia's (design authority) input and endorsement during design, not only at sign-off.

**Data and CEP detailed design**
- Data (Heath): detailed design will not reach 100% by the end of January, because of complexity (identity resolution, householding) and open design decisions. Example: cross-shop (an offer to Liquorland after a Coles shop) needs a real-time round trip of about 10 seconds, which affects real-time segmentation and offer allocation. Scope is not yet fully validated. A message to leadership about what lands in late January and why it is mitigated was agreed.
- CEP: detailed design depends on the CPT use cases, which come from value realisation and are expected in January. HLD is in progress. The Responsys instances (4 were mentioned) should not distract from the CPT focus.
- Eight use cases were sent to Coles today. They are said to cover about 95% of the business requirements and about 70% of functional and non-functional requirements. Everyone should read them and send the BAs gaps to probe.
- Ted is accountable for a unified requirements structure (currently scattered in Confluence under OM use cases) and for migrating requirements into Jira with tags.

**Jira and ways of working**
- Jira is under-used. Conversations on Teams are invisible to the client and tickets look static. Assign tickets to the named Coles person who must answer, and reassign them back when responding.
- The RT CDP Jira board lacks labels and detail and ignores capacity. Eventing was cited as the good example, and Ankita was named as someone who could help organise the RT CDP board. A Jira-focused call was due about 30 minutes after this meeting.
- Use AI to maintain hygiene: the plan can be pushed through GPT (onshore) or Rovo (offshore, transcribed as "Robo/Rover"). The team should dictate how it works, not Coles.
- The Coles environment is in strict freeze with no platform changes, likely to lift next week. Build work is planned through the code freeze, but environments are limited and there is nowhere confirmed to build. Deployments unlock from about 4 January (transcript unclear). Agree release dates early.

**Risks**
- Resourcing over Christmas: people on leave for about 3 weeks on both the Coles and Accenture sides while detailed design runs to end of January. The proposed mitigation is to interview Nav, put the notes into ChatGPT or Claude, and use that to review HLDs and detailed designs. The lead wants this to be the standard way of working, not a mitigation.
- Some HLDs will probably miss their dates. Most challenges sit with RT CDP decommission.

## Decisions
- Take back ownership of the IDP from Rashmi/Coles and have Coles adopt the team's version. Who holds it is TBC.
- Break plans down by use case, with entry and exit criteria, and plan SIT per use case, using a V-shaped waterfall.
- Treat anything supporting RT CDP decommission as priority number one.
- Do not remind Coles of the vendor-selection clause for now.
- Use Jira more, assigning tickets to named Coles owners, and use AI tools to maintain hygiene.
- Staggered delivery is preferred over a single 17 March finish.

## Action items
<table>
<colgroup><col style="width:208px"><col><col></colgroup>
<thead>
<tr><th data-colwidth="208">Owner</th><th>Action</th><th>Due</th></tr>
</thead>
<tbody>
<tr><td data-colwidth="208">All leads</td><td>Read the IDP; send a tick-off email, or comments, to Ronnie</td><td>Before midday tomorrow (2026-11-27)</td></tr>
<tr><td data-colwidth="208">Ronnie (TBC)</td><td>Share the session notes, the plan and the new view with everyone</td><td>After the meeting (TBC)</td></tr>
<tr><td data-colwidth="208">Ronnie (TBC)</td><td>Update the plan with suggested changes and update the walkthrough</td><td>Before Monday (2026-11-30, TBC)</td></tr>
<tr><td data-colwidth="208">Leads</td><td>Prepare to walk Raj through the plan on Monday: RT CDP decommission first, then each stream's detailed design, risks and mitigations</td><td>Monday (2026-11-30, TBC)</td></tr>
<tr><td data-colwidth="208">Ronnie / Sheena (TBC)</td><td>Send an email to Sheena covering risks and plan status</td><td>This week (2026-11-27, TBC)</td></tr>
<tr><td data-colwidth="208">Sam / Gaurav</td><td>Ask Coles now about provisional vendor access and an early SDK release slot (January)</td><td>TBC</td></tr>
<tr><td data-colwidth="208">Heath / data team</td><td>Detail the data work for RT CDP decommission by use case; sit with the team</td><td>TBC</td></tr>
<tr><td data-colwidth="208">Heath / solution architect</td><td>Raise the late-January data design risk (cross-shop, householding) with leadership</td><td>TBC</td></tr>
<tr><td data-colwidth="208">Ted</td><td>Create the unified requirements structure and migrate requirements to Jira</td><td>TBC</td></tr>
<tr><td data-colwidth="208">All streams</td><td>Read the 8 use cases and send gaps to the BAs</td><td>TBC</td></tr>
<tr><td data-colwidth="208">Sorav/Sarab and leads</td><td>Define SIT and end-to-end testing per use case and the testing commitments</td><td>TBC</td></tr>
<tr><td data-colwidth="208">Eventing / data leads</td><td>Raise the 24-hour EDP lag option for RNS with the business</td><td>TBC</td></tr>
<tr><td data-colwidth="208">All</td><td>Use Jira more, assigning tickets to named Coles owners; enable Ankita to organise the RT CDP board</td><td>TBC (a Jira call was set for about 30 minutes after this meeting)</td></tr>
</tbody>
</table>

## Open questions
- What does "IDP" stand for, and who will own and hold the pen going forward?
- Which date is "29" (checkpoint 1 for detailed design)? Is it 29 January?
- Is the vendor-selection date 2 December and is it contractual? Who selects: Snowplow or Rudderstack (the recording suggests leaning Rudderstack)?
- When will the freeze lift, and where will build work happen given limited environments?
- Which RT CDP decommission use cases need which data work? What is the full list (RNS, Peak, Strata, CFC)?
- Is the cross-shop use case in scope (validation pending)?
- Which dates apply to the stagger (for example Strata early January) and what is the final decommission date (15 or 17 March)?
- Who attended? Attendee list and names need confirming against the team.

## Sources
- Recording 2026-11-26 15-34.wav
- Recording 2026-11-26 15-34.wav.extracted.txt (automatic on-device transcript: audio quality is poor in places, with dropouts and some inaudible or garbled sections, so names, dates and numbers above need checking)
