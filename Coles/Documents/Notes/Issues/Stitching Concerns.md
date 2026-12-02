# Issue 1: Amperity Stitching Concerns

**Status:** Open
**Owner:** TBC
**Logged:** 2026-11-13
**Updated:** 2026-11-13 (Amperity response added; Stitch explorer view investigated; Amperity confirmed elevated access on a call)
**Related:** WS1 CDP Consolidation, WS5 Data Uplift, Task 1 (Amperity Writeback), Task 2 (EDP to Amperity Share)

## Summary

Luke Higgins (Accenture Level 2 MD, acting as Lead Enterprise Architect at Coles) has used AI to build a single view of customer (SVC) from all the Coles data they can access. The SVC links far more customer records together than Amperity Stitch does. The size of the gap has raised doubts about whether Amperity's stitching is right.

Amperity has since described the Coles Stitch configuration and the QA behind it (see [Amperity Response](#amperity-response)). Stitch resolves 23M source records to 17.9M Amperity IDs, a 22% dedupe rate. It is built to a person grain: households that share a Flybuys card or Coles ID are split on purpose, by given name. It passed four stages of QA with Coles testers and representatives from Paid Media, Coles360 and Privacy.

We still don't know the SVC's matching rules, so we can't yet say exactly where the two differ. The most likely cause is that the SVC joins records that Stitch keeps apart on purpose, such as households on a shared card. This still needs to be tested.

## Background

* Amperity Stitch resolves Coles ID and Flybuys ID records into clusters, each with an Amperity ID (the "golden ID")
* The programme has assumed the Amperity identity graph is proven (Project Overview, WS1). This issue challenges that assumption. Amperity's QA evidence supports it
* Activation doesn't use the golden ID. Every Flybuys and Coles ID profile is contacted on its own, with no dedupe. Stitching matters for analytics, attributes and measurement, not for who receives a send
* The scope matrix puts identity resolution in Amperity, but lists MDM and identity resolution *upstream* of Amperity as data team work. An EDP-built SVC could fall under that

## How Amperity Stitch Works for Coles

This is a summary of Amperity's response.

**Fixed (deterministic) rules** run first. The probabilistic model can't overrule them.

| Rule | Effect | Purpose |
|---|---|---|
| Given name doesn't match | Separate | Stops households that share a Flybuys card or Coles ID from being merged |
| Shared Flybuys card number | Cluster | Links records with the same card |
| Shared Coles ID | Cluster | Links records with the same Coles ID |
| Birth years differ (age 16 to 99) | Separate | Custom Coles rule, added after the blocklist review |

**Probabilistic model:** scores pairs of records on name, email, phone, address and birthdate, including fuzzy matches.

**Transitive matching:** if A matches B and B matches C, all three become one person, even if A and C score low against each other.

**Bad-value blocklist:** fake or overused values (test emails, shared numbers) are ignored for matching but kept on the record. Two custom Coles rules blocklist any Coles ID or Flybuys card linked to more than 20 given names. This stops a few bad values from pulling thousands of people into one cluster.

**Scale:** 23M source records resolve to 17.9M Amperity IDs (22% dedupe). Stitch runs daily and takes about 10 minutes.

**Validation:** QA had four stages, with about eight OmniTech testers and representatives from Paid Media, Coles360 and Privacy.

1. **Sample testing:** testers reviewed the 100 hardest clusters (3 to 15 records each, each with at least one probabilistic and one transitive match). Amperity says these covered 95.4% of the 7.9M clustering decisions. All 100 passed. Testers also checked how their own records were clustered
2. **Blocklist review:** testers reviewed the bad-value settings. This led to the birth year rule
3. **Scenarios chosen by Coles:** six gated scenarios, each proven with a real customer example and a decision tree (listed in the response)
4. **Analytics:** fixed rule tests and six benchmark reports on over- and under-clustering. All results were within expected ranges

## The Core Problem

**Linking more records isn't proof of better stitching.** There are two ways to be wrong:

* **Over-merging (false positives):** different people put in one cluster, e.g. a household sharing an email, a store phone number, a common name at the same address
* **Under-merging (false negatives):** the same person split across clusters, e.g. a changed email, a typo, a Flybuys card that was never linked to a Coles ID

A higher link count could mean the SVC catches real matches that Amperity misses. It could also mean the SVC is too aggressive. Without a record-level comparison and a reviewed sample, the counts alone can't tell us which.

**Burden of proof sits with the SVC.** The two results don't start on equal footing:

| | Amperity Stitch | AI-built SVC |
|---|---|---|
| Who designed it | Joint Amperity and Coles team | One person, with AI |
| How it was tested | Four QA stages; about eight OmniTech testers plus Paid Media, Coles360 and Privacy; 100% sample pass; benchmarks within range | Unknown; review appears to have been by AI only |
| Rules | Documented: four fixed rules, probabilistic scoring, transitive matching, blocklists | Not yet documented |
| Grain | Person (households split on given name) | Unknown |
| Inputs | Known Amperity sources (23M source records) | Likely different and broader, not yet documented |
| Explainable and repeatable | Yes, runs daily from a fixed configuration | Not yet shown |

Amperity Stitch is the reviewed baseline. The SVC is a challenger. It should only change identity policy once its differences have been explained and checked at record level. Until then, the size of the gap is a reason to investigate, not evidence that Amperity is wrong.

## What We Know

* The SVC links more records than Amperity
* The difference is large (exact SVC figures TBC)
* Amperity resolves 23M source records to 17.9M Amperity IDs, a 22% dedupe rate
* The SVC was built with AI from all the data Luke can access, which is likely more than Amperity receives
* The Amperity Stitch rules were designed by a joint Amperity and Coles team over an extended period, and passed four stages of QA before use
* Stitch is person-grain by design. Households that share a card or Coles ID are split on given name, and the scenarios Coles chose for QA confirm this behaviour
* Stitch already uses transitive matching and bad-value blocklists
* The SVC doesn't appear to have had any human peer review or testing beyond AI review (to be confirmed)

## What We Don't Know

* The SVC's matching rules
* Whether the two counts measure the same thing. We have Amperity's figures (source records in, IDs out). We need the SVC's equivalent for the same population and snapshot date
* Which sources and identifiers the SVC uses that Amperity doesn't
* How "built with AI" was applied: AI-written matching code, AI judging each match, or something else
* Whether the SVC's output is reproducible and explainable record by record
* When the Stitch QA was done, and whether Amperity's sources or data have changed since, which could leave reviewed rules out of date
* Whether the given-name and birth-year rules need an exact match or allow for nicknames and typos. Exact rules would split some records that belong to the same person

## Possible Explanations

These are hypotheses to test, not findings.

### 1. The counts aren't comparable

* Different metric: clusters vs records in multi-record clusters vs people
* Different population: active vs all accounts, closed or deleted accounts, test or staff accounts, Liquorland or Coles Plus included or not
* Different snapshot dates

### 2. The SVC joins records that Stitch keeps apart on purpose (most likely; test first)

Stitch's fixed rules keep apart records that a simpler approach would join:

* **Households on a shared card or Coles ID:** Stitch separates records whose given names differ. An SVC that links every record sharing a Flybuys card or Coles ID would merge partners, family members and others who share a card
* **Different birth years:** Stitch separates these (ages 16 to 99). An SVC without this rule would merge, for example, a parent and child with the same name at the same address
* **Overused IDs:** Stitch blocklists any Coles ID or Flybuys card linked to more than 20 given names. Without this, a few shared or test values can pull thousands of records into one cluster

If this is the cause, the SVC is closer to a household view than a person view. Its higher count would reflect a different grain, not better stitching.

### 3. Different input data

* The SVC may use sources Amperity doesn't get (e.g. Customer Insights spoke, online orders, delivery addresses, payment tokens, devices)
* **Transaction-level links:** Stitch already clusters records that share a Flybuys card number. The SVC would only add links where the card-to-Coles ID link appears in data Amperity doesn't receive (e.g. card scans on online orders). Even then, Stitch would still split the records if the given names differ
* Each extra identifier also bridges clusters together, so a few new sources can raise link counts a lot

### 4. Different matching logic

* **Thresholds:** Amperity clusters pairs above a score threshold. A looser SVC threshold, or generous AI fuzzy matching, links more
* **Chaining:** both approaches use transitive matching, so chaining alone doesn't explain the gap. It could if the SVC chains on weaker links (e.g. address alone) or doesn't use blocklists
* **Bad-value blocklists:** Stitch ignores shared or junk values (test emails, shared numbers). An SVC without a blocklist would merge on them
* **Normalisation:** email case and dots, phone format (+61 vs 04), address standardisation. This can push either way
* **Strict fixed rules (possible Stitch under-merging):** if the given-name or birth-year rules need an exact match, the same person recorded as "Kate" and "Katherine", or with a mistyped birth year, would be split. In these cases the SVC could be right

## Why It Matters

| Area | Impact if Amperity under-merges | Impact if the SVC over-merges (and is adopted) |
|---|---|---|
| Holdouts and control groups | One person can sit in treatment on one profile and control on another, which weakens measurement | Unrelated people share a control assignment |
| Calculated attributes (order count, total spend, LTV) | Person-level attributes are split and understated | Attributes blend different people |
| Spend-ladder offers (Eagle Eye, WS4) | If offers ever count spend across linked profiles, real spend is missed | Customers could reach a reward on someone else's spend |
| Customer 360 and the Task 1 writeback | EDP gets an incomplete person view | EDP gets merged people who shouldn't be |
| Privacy | Low | Merged PII can show one person's details on another person's view |
| Confidence in Amperity | Stakeholders lose trust in the CDP the programme is consolidating onto | n/a |

Per-profile activation limits the direct impact on sends. The risk is mostly in measurement, attributes and trust.

## Approach to Resolve

1. **Line up the numbers.** Amperity: 23M source records, 17.9M Amperity IDs. Get the SVC's source record count and ID count for the same population and snapshot date. Part of the gap may disappear here
2. **Document both rule sets.**
   * Amperity: mostly received (see above). Still needed: score threshold, full blocklist, and whether the given-name and birth-year rules allow for variations
   * SVC: sources, identifiers, normalisation, match logic, thresholds, separation rules, blocklists, where and how AI was used
3. **Compare at record level.** Join both outputs on source keys (Coles ID, Flybuys ID), using Amperity's Unified Coalesced crosswalk. Sort record pairs into: linked by both, SVC only, Amperity only
4. **Explain the differences.** Test explanation 2 first: for SVC-only pairs, count how many Stitch split with a fixed rule (given name, birth year) or a blocklisted value. Use the Component ID and blocklist (BLV) flags in Unified Coalesced. Unified Scores can't be used for this step: it only scores pairs that ended up in the *same* cluster, so SVC-only pairs never appear in it (see [Stitch Explorer View](#stitch-explorer-view-coles-request)). Ask Amperity how to explain why a pair was split. Group the differences by cause
5. **Test the SVC the way Stitch was tested.** Run the SVC through the six scenarios Coles chose for Stitch QA. Then have people review a random sample from each difference group (e.g. 100 to 200 pairs) to estimate how often each side is right. This needs PII access and privacy approval
6. **Check cluster sizes.** Stitch limits giant clusters with the 20-given-names rule. Compare the largest clusters in each output. Very large clusters usually point to over-merging
7. **Decide.** Options:
   * Tune Amperity (add sources or identifiers, adjust thresholds, blocklists or fixed rules)
   * Accept the differences and document why
   * Treat the SVC as upstream MDM in EDP and feed it into Amperity

## Questions

### For Luke

* Which sources and identifiers does the SVC use?
* What are the matching rules and thresholds? Are links chained across identifiers?
* Does the SVC link every record that shares a Flybuys card or Coles ID, whatever the given name or birth year?
* Does it ignore fake or overused values (test emails, shared phone numbers, cards linked to many names)?
* What is the largest SVC cluster, in number of records?
* What did the AI do: write the code, judge matches, or both? Is the output repeatable?
* Has anyone other than the AI reviewed the logic or checked a sample of matches?
* Is the output one row per person or per household?
* What exactly does the count measure? How many source records go in and how many SVC IDs come out, for which population and date?
* Did any customer PII go through an external AI service? Was that approved?
* Can the record-level output (source key → SVC ID) be shared for comparison?
* Can the SVC be run through the six Coles scenarios used for Stitch QA?

### For Amperity

Answered in the response: how the Stitch configuration works, the fixed rules, blocklists, and the QA done for Coles.

Still open:

* What is the probabilistic score threshold? Can Unified Scores be shared, or queried, to explain specific pairs?
* Does the given-name rule need an exact match, or does it allow nicknames, initials and typos? Same question for birth year
* When was the QA done, and which sources have been added or changed since?
* Can the six benchmark reports, their expected ranges, and the scenario decision trees be shared?
* How was the 95.4% coverage figure calculated?
* What is on the full bad-value blocklist?
* How would new sources (e.g. transaction-level card links) change clusters?

### For Coles

* Who owns identity resolution policy: the Amperity platform team or the data team?
* Can the business confirm a person grain? The Stitch QA scenarios (households split on given name) suggest Coles already chose it
* Is there any ground truth (e.g. verified Flybuys to Coles ID links) to test against?
* Where is the QA sign-off from OmniTech, Paid Media, Coles360 and Privacy recorded?
* Is Luke's SVC meant to become a production asset, or was it a one-off analysis?

## Risks

* Stakeholders lose confidence in Amperity before the March 17, 2027 RTCDP decommission, which could stall WS1. Sharing Amperity's QA evidence early reduces this risk
* Task 2 moves profile sources from CDH to EDP and will change clusters anyway. Without a baseline, it will be hard to tell migration effects from rule changes. Baseline Stitch output before Task 2 starts
* Two competing identity views (SVC in EDP, Amperity ID) in use at once, giving different answers to the same question
* An AI-built SVC may be hard to explain, audit or reproduce, which matters if it drives offers or measurement

## Next Steps

* Get the SVC's counts, defined the same way as Amperity's (source records in, IDs out, same population and date)
* Follow up with Amperity on the open questions above (Stitch configuration and QA summary received 2026-11-13)
* Request the benchmark reports, scenario decision trees and QA sign-off so the baseline is fully documented
* Share Amperity's response with Luke before the walkthrough
* Meet Luke to walk through the SVC sources and logic
* Agree who leads the comparison and who can access PII for the sample review
* Stitch explorer view: Amperity has confirmed elevated access is possible. Agree the named users with Coles, get Privacy approval, confirm the scope of access with Amperity, then book a walkthrough (see [Stitch Explorer View](#stitch-explorer-view-coles-request))

## Stitch Explorer View (Coles Request)

Added 2026-11-13. Coles has asked for a view to explore the stitch. This section is an initial investigation, based on Amperity's public documentation. It hasn't been confirmed against the Coles tenant.

**Update 2026-11-13:** On a call, Amperity confirmed they can give named people at Coles elevated access to see the stitched records. This unblocks Option A. Exactly what the access covers is still to be confirmed (see [Questions for Amperity](#questions-for-amperity)).

### What a view needs to answer

* **Look up:** find a customer by Coles ID, Flybuys card or email, and see every source record in their cluster
* **Why merged:** which rule or score linked each pair (fixed rule, probabilistic, transitive)
* **Why split:** why two records that look alike were kept apart (given name, birth year, blocklisted value, below threshold)
* **Overall health:** cluster size distribution, largest clusters, clusters that span sources, benchmark trends, ID churn between runs
* **Compare with the SVC:** where the SVC and Stitch disagree, record by record

### Option A: Use Amperity's built-in views (no build)

Amperity already has exploration tools. The Stitch QA testers probably used these.

| Tool | What it shows |
|---|---|
| Data Explorer, opened from the Stitch tab ("Explore Amperity IDs") or by clicking an Amperity ID in a query result | **Stitched Records:** every record in one cluster, with the differences shown. **Cluster Graph:** a line between each linked pair, with their PII side by side. **Pairwise Connections:** pairs grouped by match strength (exact to no match). **Profile attributes** and **Interactions** for the customer |
| Stitch tab: Summary and Benchmarks | Identity changes over time (merged, split, recognised), share of deterministic, probabilistic and transitive matches, cluster complexity. Over- and under-clustering benchmarks with their history over 5 runs (probably the "six benchmark reports" in Amperity's response) |
| Stitch QA database and query templates | Tables: Unified Coalesced, Unified Scores, Unified Preprocessed Raw, Unified Changes, Detailed Examples. Saved queries include cluster size distribution, split clusters, connections across sources, weakest match, common values, and many Amperity IDs |

* **Pros:** available now, made for this purpose, and already used in Coles QA
* **Cons:** needs Amperity logins with access to PII. Shows one cluster at a time. There is no documented search by email or source key, so users look up a customer by running a query on Unified Coalesced and clicking the Amperity ID. Can't be compared with the SVC

### Option B: A Coles-built explorer in Snowflake

Share the Stitch tables to EDP over the Task 1 bridge, then build a view on them (e.g. Streamlit in Snowflake or the Coles BI tool).

* Unified Coalesced is already in Task 1 scope. Unified Changes is listed as a possible addition. Unified Scores would be new
* **Pros:** search by any key. The SVC output can be joined for a side-by-side comparison (steps 3 to 6 of [Approach to Resolve](#approach-to-resolve)). Open to Coles users without Amperity logins
* **Cons:** depends on the Task 1 bridge being live. It is a build with ongoing maintenance, needs PII masking and Privacy approval, and copies Amperity functionality. Amperity's docs say Unified Scores "should not be used outside of the Customer 360 page", so sharing it needs Amperity's agreement

### Key limitation in both options: explaining why records were split

Unified Scores holds scores only for pairs that ended up in the **same** cluster, including links below the threshold that were pulled in transitively. Pairs that Stitch kept apart aren't stored. Both views can explain why records were merged, but only partly why they were split. The SVC question is mostly about splits.

Partial workarounds:
* **Component ID** (Unified Coalesced): records with the same Component ID but different Amperity IDs were split during identity resolution. This is the best sign that a separation rule (given name, birth year) was applied
* **BLV flags** (Unified Coalesced), plus a comparison with Unified Preprocessed Raw: show which values were blocklisted and ignored for matching
* **"Split clusters" QA query**

Ask Amperity whether they can show split reasons per pair (which rule fired, or the score if the pair fell below the threshold).

### Recommendation

1. **Now: Option A.** Amperity has confirmed it can give named Coles users elevated access to see stitched records. Agree the users (e.g. Luke and one data team analyst) and get Privacy approval, then ask Amperity to grant access to the Data Explorer, Stitch benchmarks and the Stitch QA queries. Add one saved lookup query (Coles ID, Flybuys or email → Amperity ID). Ask Amperity to run a walkthrough. This answers most look-up and health questions quickly, and shows the QA evidence directly
2. **Then decide on Option B**, based on whether Coles needs an ongoing comparison with the SVC or wider access than a few Amperity users. If so, scope it as an addition to Task 1 (share Unified Scores and Unified Changes), with the data team building the view

### Questions for Coles

* Who is the view for (Luke, the data team, the business) and what do they need to do with it: spot checks, the SVC comparison, or ongoing monitoring?
* Which named people should get elevated access, and who at Coles approves it?
* Does anyone at Coles already have Amperity access to the Data Explorer and Stitch QA queries?
* Is PII access in the view acceptable, or must it be masked? Does Privacy need to approve elevated access?

### Questions for Amperity

Answered on a call (2026-11-13): elevated access can be given to people at Coles to see the stitched records.

Still open:

* What does the elevated access cover: the Data Explorer only (Stitched Records, Cluster Graph, Pairwise Connections), or also the Stitch tab benchmarks and the Stitch QA database and queries?
* Which role is used? Does it show full PII or masked values? Is access logged for audit?
* Can it be read-only, so users can explore but not change Stitch configuration or run database jobs?
* Is it for a set period (for the SVC investigation) or ongoing?
* Will Amperity run a walkthrough for the new users?
* Can the explorer search by source key or email?
* Can split reasons be shown for a pair that wasn't clustered?
* Can Unified Scores, Unified Changes and Detailed Examples be shared over the bridge, and is that supported?
* Is the Stitch QA database still set up on the Coles tenant from the original QA?

### Sources

* [Review ID resolution (Stitch results, Data Explorer)](https://docs.amperity.com/operator/stitch_results.html)
* [Unified Scores table](https://docs.amperity.com/operator/table_unified_scores.html)
* [Stitch QA](https://docs.amperity.com/operator/qa_stitch.html)
* [Unified Coalesced table](https://docs.amperity.com/operator/table_unified_coalesced.html)

## Amperity Response

Added 2026-11-13. Reproduced verbatim.

> 1. How Stitch works
>
> The fixed (deterministic) rules always run before the probabilistic model and cannot be overruled. Coles has four deterministic rules:
>
> Separate records when the given name doesn’t match. This stops households that share a Flybuys card or Coles ID from being merged.
>
> Cluster records that share a Flybuys card number.
>
> Cluster records that share a Coles ID.
>
> Separate records when birth years differ, where the age is between 16 and 99 (a custom rule for Coles).
>
> Probabilistic models then score pairs of records on name, email, phone, address and birthdate, including fuzzy matches. For example, two records with subtly different data may be matched if there are enough indicators that the records should indeed be clustered together.
>
> Transitive matching: if A matches B and B matches C, then A, B and C become one person, even where A and C score low against each other.
>
> Bad-value blocklisting: fake or overused values (test emails, shared numbers) are ignored when matching but kept on the record. We added two rules for Coles: a Coles ID or a Flybuys card linked to more than 20 given names is blocklisted. This stops a few bad values from pulling thousands of people into one giant cluster.
>
> At scale: 23M source records were resolved to 17.9M Amperity IDs, a 22% dedupe rate. The run takes about 10 minutes and runs daily.
>
> 2. How we validated it with Coles
>
> The QA had four stages, and about eight OmniTech testers took part, along with representatives from Paid Media, Coles360 and Privacy.
>
> Sample testing: we reviewed 100 clusters chosen to be the hardest cases. Each had 3 to 15 records and at least one probabilistic match and one transitive match. Records that score alike reflect the same data pattern, so those 100 clusters covered 95.4% of the 7.9M clustering decisions in the model. 100% of the sample tests passed. Testers also looked up their own records to check how they had been clustered.
>
> Blocklist review: testers reviewed the bad-value settings and their effects. As a result, birth year was added as a Stitch rule.
>
> Scenarios Coles chose: Coles introduced specific gated scenarios we needed to prove Stitch against. Each had real customer/cluster example and a decision tree explaining the outcome:
>
> Linked and unlinked Flybuys, matched 1:1 to Coles accounts
>
> The same Flybuys card with different emails, which merged
>
> Two people sharing a Flybuys card who aren’t a household, which split
>
> Households sharing a card, such as a husband and wife, which split on given name
>
> Different emails and no card link, which merged through probabilistic and transitive matches
>
> Several orphaned Flybuys accounts belonging to one person, which merged
>
> Analytics: Fixed rule tests and 6 benchmark reports measuring over- and under-clustering against expected ranges. All results were within acceptable ranges.
