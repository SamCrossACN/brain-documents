# META CONVERSIONS API (CAPI) INTEGRATION - BUSINESS REQUIREMENTS DOCUMENT


---

## ⚠️ CRITICAL VALIDATION REQUIRED - BASELINE ESTABLISHMENT & NON-DEGRADATION

**Business Constraint:** This implementation is a **like-for-like replacement** of the current Adobe Web SDK → Meta pixel approach with a server-side Meta CAPI implementation. The primary business requirement is **non-degradation of Meta ad performance**. 

Before finalising these requirements, the current state must be fully documented to establish a performance baseline. Any degradation in event completeness, latency, attribution accuracy, or campaign performance will be considered a failure.

### Current State - Events Sent to Meta via Adobe Web SDK

1. **Website (Supermarket AEM)**
   - What events are currently being captured and sent to Meta?
   - Full funnel (view content, add to cart, initiate checkout, purchase) or purchase-only?
   - What product attributes are included (SKU, category, price, quantity, brand)?
   - What user identifiers are being sent (email hash, phone hash, Coles ID)?
   - Is the pixel firing on 100% of transactions or are there gaps?

2. **Mobile Apps (iOS and Android)**
   - Are the mobile apps currently sending events to Meta?
   - If yes, what events and via what method?
   - Is the event completeness the same as the website or are there gaps?
   - What user identifiers are being used for matching?

3. **Current Performance Baseline**
   - What is the current event delivery latency (time from event occurrence to Meta receipt)?
   - What is the current event completeness rate (% of transactions where Meta receives the event)?
   - What are the current campaign metrics in Meta Ads Manager (CPA, ROAS, conversion rate)?
   - Are there known issues or gaps in current tracking that CAPI should fix?

### Success Criteria: Non-Degradation

The new Meta CAPI implementation must maintain or exceed current performance on all metrics:

| Metric | Current Baseline | CAPI Target | Acceptance Criteria |
|--------|------------------|-------------|-------------------|
| Event Completeness | ? | ≥ Current baseline | No degradation |
| Event Match Quality (EMQ) score | ? | ≥ Current baseline | No degradation |
| Server-side events received by Meta (vs pixel) | ? | ≥ Current baseline | No loss of server-side coverage after Web SDK decommission |
| Event Latency (P50) | ? | ≤ Current baseline | No meaningful increase |
| Event Latency (P95) | ? | ≤ Current baseline | No meaningful increase |
| Campaign CPA | ? | ≤ Current baseline | No increase |
| Campaign ROAS | ? | ≥ Current baseline | Maintain or improve |
| Conversion Attribution Accuracy | ? | ≥ Current baseline | No loss of accuracy |

### Discovery Questions for Stakeholders

**Marketing & Paid Social:**
- What events do you currently see firing in Meta Ads Manager?
- What is your confidence level in current Meta campaign measurement?
- Are there known gaps or issues with current tracking?
- What would success look like in terms of campaign performance improvement?

**Analytics & Measurement:**
- Can you provide current event completeness, latency, and attribution metrics?
- How is current conversion tracking validated (e.g., cross-checking Meta events vs website analytics)?
- Are there discrepancies between Meta-reported conversions and your internal systems?

**E-Commerce & Product:**
- What product attributes are critical for Meta retargeting and lookalike audiences?
- Are purchase events currently sent with full product detail or just transaction totals?
- Are there any issues with order/product data completeness from the e-commerce system?

**Technical & Privacy:**
- What user identifiers can be sent to Meta (email, phone, Coles ID) given privacy constraints?
- Are there any current limitations on pixel firing (e.g., consent barriers, tracking prevention)?
- How is current tracking tested and validated for completeness?



**Mobile Teams (iOS & Android):**
- Is the Meta SDK currently integrated in the iOS and Android apps?
- If yes, what events are currently being sent to Meta and via what version of the SDK?
- If no, what would be the effort to add Meta SDK integration?
- Are there any privacy/consent constraints on sending data to Meta from mobile apps?
- Would mobile apps send events directly to Meta SDK, or would you prefer to route through your event collection infrastructure?

### Implications for This Document

Once the current baseline is established:
1. Update success metrics with actual current-state numbers
2. Confirm all currently-tracked events are captured in the use cases
3. Identify any gaps where current tracking could be improved via CAPI
4. Define explicit non-degradation acceptance criteria for each metric
5. Plan for a validation/testing phase to confirm parity before full production cutover

---

## Executive Summary

Coles currently sends conversion events to Meta Conversions API (CAPI) via event forwarding in the Adobe Web SDK. The Web SDK is part of the Adobe RT CDP licence and must be decommissioned by **March 17, 2027**. When it is removed, the existing server-side feed to Meta stops.

This document defines the business requirements for replacing that feed as the first phase of Coles' event collection modernisation programme. The primary requirement is **non-degradation**: Meta ad measurement, optimisation and audience performance must be maintained or improved through the transition. Scope covers the supermarket website (AEM) and the iOS and Android apps.

---

## Business Objectives

### Primary Objectives

1. **Maintain Meta Ad Performance Through Web SDK Decommission (Primary Driver)**
   - Replace the Adobe Web SDK → Meta CAPI feed before March 17, 2027
   - No degradation in event coverage, match quality, attribution or campaign performance (see Non-Degradation criteria)
   - Parallel run of old and new feeds before cutover to prove parity

2. **Improve Ad Campaign ROI**
   - Provide Meta with first-party conversion data from Coles' owned channels
   - Enable more accurate attribution and performance measurement
   - Support better campaign optimisation through server-side event data

3. **Enable Audience Building**
   - Create high-quality lookalike audiences seeded from real conversion events
   - Build retargeting audiences based on website and app behaviour
   - Support dynamic product ads with accurate conversion signals

4. **Reduce Reliance on Third-Party Cookies**
   - Server-side event tracking via Meta CAPI is not dependent on browser cookies
   - Provides data continuity as browser cookie restrictions increase
   - Improves measurement in Safari and other privacy-focused browsers

### Secondary Objectives

1. **Prove Event Collection Architecture**
   - Validate the standardised event schema and SDK implementation approach across channels
   - Test the event routing pipeline (event tool → APIM → Kafka)
   - Demonstrate reusability of the same events for multiple downstream destinations

2. **Build Internal Capability**
   - Train development teams on canonical event schema and SDK implementation standards
   - Establish cross-team collaboration model (AEM, Sitecore, iOS, Android)
   - Create reusable event collection patterns for future workstreams

---

## Use Cases

### Use Case 1: Purchase Event Tracking

**Description:**
Capture purchase events from the supermarket website and mobile apps in real time, and send them to Meta with product-level detail.

**User:**
Digital marketing team managing paid social campaigns; Meta Ads Manager users optimising campaigns.

**Goal:**
Measure conversion ROI accurately at the campaign, ad set, and ad level.

**Business Outcome:**
- Understand which ad campaigns drive the most valuable purchases
- Optimise ad spend allocation based on accurate conversion data
- Improve bid strategies using server-side conversion signals

**Success Criteria:**
- Purchase event coverage at or above current baseline (target TBC — set against current baseline)
- Event latency comparable to current Web SDK forwarding (target TBC — set against current baseline)
- Event data includes product SKU, category, value, and quantity
- Conversion data is attributed to the correct Meta campaign and ad

---

### Use Case 2: Add-to-Cart and Checkout Events

**Description:**
Capture funnel events (add-to-cart, initiate checkout, view product) to understand abandonment points and create retargeting audiences.

**User:**
Digital marketing team building retargeting campaigns; e-commerce analytics team.

**Goal:**
Retarget customers who abandoned their cart or browsing session with relevant ads.

**Business Outcome:**
- Recover abandoned carts through targeted Meta ads
- Increase conversion rate by reaching engaged (but non-converting) users
- Reduce wasted ad spend on users not engaged with products

**Success Criteria:**
- Add-to-cart and checkout events are captured accurately
- Retargeting audience can be built from these events in Meta Ads Manager within 24 hours
- Retargeting campaign performance at or above current baseline (target TBC — set against current baseline)

---

### Use Case 3: Audience Building and Lookalikes

**Description:**
Use conversion event data to build custom audiences and lookalike audiences in Meta.

**User:**
Paid social manager building audience strategies.

**Goal:**
Create high-quality seed audiences for lookalike expansion.

**Business Outcome:**
- Reach new customers with similar behaviour/characteristics to proven converters
- Expand addressable audience while maintaining quality
- Reduce customer acquisition cost through better targeting

**Success Criteria:**
- Lookalike audiences can be built from conversion event data
- Lookalike audience size and performance at or above current baseline (target TBC — set against current baseline)

---

## Success Metrics

### Primary KPIs

1. **Data Completeness**
   - Percentage of transactions where purchase event is successfully sent to Meta (Target: TBC — set against current baseline)
   - Percentage of events with all required fields populated (Target: TBC — set against current baseline)

2. **Data Latency**
   - Median time from event occurrence to Meta receipt (Target: TBC — set against current baseline)
   - 95th percentile latency (Target: TBC — set against current baseline)

3. **Campaign Performance**
   - Cost per acquisition (CPA) trending for Meta campaigns using CAPI data (Target: no increase vs current baseline; any improvement target TBC with marketing)
   - Return on ad spend (ROAS) for CAPI-tracked campaigns vs cookie-based tracking (Target: at or above current baseline)

4. **Attribution Accuracy**
   - Conversion events correctly attributed to source campaign/ad in Meta Ads Manager (Target: TBC — set against current baseline)
   - Cross-browser/device attribution (e.g., user browses on desktop, purchases on mobile) (Target: TBC — set against current baseline)

### Secondary KPIs

1. **Audience Quality**
   - Lookalike audience conversion rate vs seed audience (Target: TBC — set against current baseline)
   - Retargeting audience conversion rate (Target: TBC — set against current baseline)

2. **System Health**
   - Event processing error rate (Target: TBC with Integrations team)
   - APIM endpoint uptime (Target: TBC with Integrations team)
   - End-to-end pipeline uptime from event capture to Meta delivery (Target: TBC with Integrations team)

---

## Constraints and Assumptions

### Constraints

1. **Timeline:** The replacement Meta CAPI feed must be live, deduplicated against the pixel, and validated through a parallel run **before March 17, 2027**, when the Adobe Web SDK (and its Meta CAPI forwarding) is decommissioned. Holiday code freeze dates may further constrain the build window (TBC).

2. **Scope:** Phase 1 includes only the supermarket website (AEM) and mobile apps (iOS and Android). Liquorland website is excluded and will be addressed in Phase 2.

3. **Data Privacy:** All event data must comply with Australian privacy laws (Privacy Act 1988) and Meta's data processing requirements. Customer consent for Meta pixel tracking must be in place.

4. **Identity Matching:** Meta matches CAPI events to users using customer information parameters, primarily hashed email and phone, plus external_id (e.g. a hashed Coles ID), the Meta browser identifiers (fbp/fbc cookies), client IP and user agent. Which of these Coles can send, subject to privacy and consent, directly determines Event Match Quality.

### Assumptions

1. **Event Data Availability:** The supermarket website data layer will be complete and available by the end of the design phase.

2. **Meta Configuration:** Coles has a Meta Business Account with appropriate permissions to configure CAPI events.

3. **Kafka Infrastructure:** Kafka topic provisioning and APIM endpoint creation will be completed by Integrations team on schedule.

4. **Development Capacity:** AEM, iOS, and Android development teams have capacity to implement the canonical event schema SDK during the design phase.

5. **No Major Platform Changes:** No major changes to the supermarket website or mobile app architecture will occur during implementation.

---

## Architectural Considerations

### 1. Replacing the Existing Server-Side Feed (Critical for Non-Degradation)

Today, the Adobe Web SDK forwards events to Meta CAPI. That is a server-side feed running alongside the Meta pixel. When the Web SDK is decommissioned on March 17, 2027, this feed stops.

If nothing replaces it, Coles falls back to the pixel alone. Pixel-only tracking is more exposed to ad blockers, browser tracking prevention and consent loss. Meta would therefore receive fewer conversions with weaker match quality, which is exactly the degradation this BRD defines as failure.

**Requirement:** Phase 1 must deliver a replacement server-side feed that is live, deduplicated against the pixel, and validated through a parallel run before March 17, 2027.

**Options for the Phase 1 replacement feed:**

| Aspect | A: Event collection tool forwarding | B: Server-side order / digital receipt events |
|--------|-------------------------------------|-----------------------------------------------|
| **How it works** | Rudderstack/Snowplow captures events and forwards to Meta CAPI (via Kafka or the tool's native destination) | Order/receipt system sends purchase events to Meta CAPI |
| **Like-for-like with today** | Closest equivalent to current Web SDK forwarding | Different model; purchase events only |
| **Event coverage** | Full funnel (view, add to cart, checkout, purchase) | Purchases only |
| **Reliability** | Still originates in the browser/app, so some events can be lost; more resilient if collected via a first-party domain | Guaranteed: every order produces a record |
| **Latency** | Near real time | Depends on receipt generation (discovery: may be up to 24 hours) |
| **Dependency** | Event collection tool selection and Phase 1 SDK build | Engagement with order/commerce team |

**Recommendation:** Treat Option A as the Phase 1 like-for-like replacement, because it maps directly to what the Web SDK does today and can be delivered within the event collection workstream. Explore Option B in parallel as an enhancement for purchase events. The two can be combined.

**Open point:** Option A is still client-originated, so for events the pixel already captures it adds less value than a true server-side source. Its main value is replacing the existing feed without a coverage drop. Option B is where Coles gains genuinely guaranteed conversion data.

### 2. Hybrid Pixel + Server-Side CAPI

Meta's recommended setup is the pixel and CAPI together, not one or the other. The pixel remains on the website in all scenarios.

**Deduplication requirements (must be designed in):**
- Meta only deduplicates a pixel event and a CAPI event when both have the **same event_name and the same event_id**, and they arrive within Meta's deduplication window (currently 48 hours; confirm with Meta account team)
- For purchases, the natural shared event_id is the **order number**, which must be available to the pixel on the order confirmation page and to the server-side source
- Without a shared event_id, every purchase would be counted twice

### 3. Latency of Server-Side Receipt Events

- Meta recommends sending server events as close to real time as possible. Events with an event_time older than 7 days are rejected
- A 24-hour delay sits within the deduplication window, so delayed receipt events can still deduplicate against the pixel if they share the order-number event_id
- Delayed events still contribute to reporting, attribution and match quality, but contribute less to Meta's real-time delivery optimisation
- With the pixel and the Phase 1 near-real-time feed providing timely signals, delayed receipt events act as a supplementary, guaranteed layer
- Caveat: where the pixel is blocked, the delayed receipt event may be the only signal for that purchase, so that conversion reaches Meta late
- Confirm current recommended timeframes with the Meta account team before finalising design

### 4. Event Collection Tool (Rudderstack/Snowplow) vs Native Meta SDK

**Correction to earlier assumption:** The Meta pixel and app SDKs do not automatically capture grocery purchases or add-to-cart. Automatic events are generic (page views, button clicks and page metadata on web; installs, app launches and App Store in-app purchases on mobile). Purchase, add-to-cart and checkout events must be explicitly instrumented whichever tool sends them.

**The real differences:**
- **Browser context:** The pixel sets and reads Meta's browser identifiers (fbp/fbc cookies). If the event collection tool sends events to CAPI, it must also pass fbp/fbc, client IP, user agent and hashed customer identifiers to achieve good match quality
- **Multi-destination:** The event collection tool sends one canonical event to Meta, Braze, the data warehouse and others. Native Meta SDKs only serve Meta
- **Mobile:** Meta supports app events through CAPI, but requires additional app-specific fields (e.g. iOS ATT status). Whether the apps keep or adopt the Meta SDK depends on mobile discovery

| Aspect | Native Meta pixel / SDK | Event collection tool → CAPI |
|--------|------------------------|------------------------------|
| **Instrumentation of commerce events** | Required | Required |
| **Browser identifiers (fbp/fbc)** | Native | Must be captured and passed through |
| **Multi-destination reuse** | No | Yes |
| **Canonical schema** | No | Yes |
| **Server-side delivery** | Pixel is browser-side; app SDK is client-side | Yes (server-to-server to Meta) |

**Recommendation:**
- **Web:** Keep the Meta pixel. Add the event collection tool → CAPI feed as the Phase 1 replacement for Web SDK forwarding, deduplicated by event_id
- **Mobile:** Decide after discovery (Meta SDK presence, current events, effort). Either keep/add the Meta SDK or send app events via CAPI through the event collection tool
- **Future:** Add server-side receipt events for purchases (Option B)

### Additional Discovery Questions

- Does the current Web SDK → Meta CAPI forwarding send an event_id, and is deduplication with the pixel configured and working today?
- What is the current Event Match Quality score for key events in Meta Events Manager?
- Is the order number available client-side on the order confirmation page, so it can be used as the shared event_id?
- What is the actual latency of digital receipt generation (real time, batch, 24 hours)?
- Can the event collection tool capture and forward fbp/fbc cookies, client IP and user agent?

---


## Out of Scope

- Liquorland website Meta CAPI integration (Phase 2 — future)
- Server-side conversion tracking for other ad platforms (Google, TikTok, etc.) — to be addressed in later phases
- Advanced Meta features like Conversions Lift Testing or attribution modelling — out of scope for Phase 1
- Historical data backfill into Meta (only forward-looking events)
- Integration with other Meta tools (Catalog, Collection Ads, etc.) — Phase 1 focuses on conversion tracking only

---

## Next Steps

1. Validate use cases and success metrics with stakeholder group (marketing, analytics, product)
2. Confirm technical constraints (data layer readiness, APIM timeline, Kafka provisioning)
3. Align on KPI baselines and success thresholds with CFO/revenue team
4. Proceed to detailed technical requirements and design phase

