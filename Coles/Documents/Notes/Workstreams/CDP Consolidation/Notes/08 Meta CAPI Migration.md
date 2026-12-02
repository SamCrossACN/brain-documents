# Task 8: Meta CAPI Migration

## Purpose

This task outlines the migration of the Meta Conversions API (CAPI) feed off the Adobe RTCDP licence.
Today, conversion events go to Meta CAPI through event forwarding in the Adobe Web SDK. The Web SDK is part of the RTCDP licence, so this server-side feed stops on **March 17, 2027**.

The primary requirement is **non-degradation**. Meta ad measurement, optimisation and audience performance must stay the same or improve. Full requirements are in Meta_CAPI_BRD.md.

Scope:
* Supermarket website (AEM)
* iOS and Android apps
* Liquorland is excluded (Phase 2)

## Architecture

### Current Architecture

#### Platforms

* Supermarket website (AEM)
  * Adobe Launch (tag manager)
  * Data layer (backend or frontend generation TBC)
* Mobile apps (iOS and Android)
  * Adobe Mobile SDK
  * Meta SDK (presence TBC)
* Adobe Web SDK (part of the RTCDP licence)
  * Adobe Edge Network, event forwarding
* Adobe RTCDP
* Meta pixel (browser)
* Meta
  * Events Manager
  * Ads Manager
* Amperity
  * Amperity Platform
  * Meta (Facebook) destination, for audiences (not affected by this task)
  * MetaCAPI destination, for in-store purchase events (already live, not affected by the Web SDK shutdown)
  * Daily orchestration in the main "Daily Workflow"

#### Process

* Customer browses and purchases on the website or app
* Meta pixel fires browser-side events straight to Meta
* Adobe Web SDK sends the same events to the Adobe Edge Network
* Edge Network event forwarding sends the events server-side to Meta CAPI
* Meta deduplicates pixel and CAPI events (TBC whether an event_id is sent and dedup is working today)
* Mobile app events to Meta: method TBC (Meta SDK, Adobe Mobile SDK forwarding, or none)
* Amperity separately sends audiences to Meta through its native destination. This is unchanged
* Amperity also already sends **in-store** purchases to Meta CAPI (see below). This is unchanged and is not the online purchase feed

#### Existing Amperity MetaCAPI Feed (in-store purchases)

A daily orchestration in the main "Daily Workflow" runs a query and sends the results to the MetaCAPI destination.

* **Consent:** transactions are joined to the `Opted_In_HEMs_for_Digital_ads` table on `amperity_id`. Only customers who have consented have their transactions sent
* **Lookback:** transactions from the last 3 days only
* **Filters:**
  * purchase channel = "InStore"
  * order quantity > 0
  * customer has an email
* **Schedule:** daily batch

Observations:

* Online (website and app) purchases are not in this feed. The `InStore` filter excludes them, so it does not replace the Web SDK feed
* The 3-day lookback means a transaction can be sent on up to 3 consecutive daily runs. Whether Meta deduplicates these (shared event_id) is TBC
* Consent is already enforced for this feed through `Opted_In_HEMs_for_Digital_ads`. The same table is a candidate for gating online purchases under option 3
* **No product exclusions, by design.** The feed is transaction-level and sends no SKU or product data, so product exclusions don't apply. The RTCDP event forwarding does apply product exclusions, so the two feeds differ. This is also why the batch feed can't replace the RTCDP forwarding for online purchases (see Key Decision)
* Matching uses the email only (hashed). Phone and Coles ID are not in the feed today (TBC)

### Target Architecture

#### Platforms

* Supermarket website (AEM)
  * Adobe Launch
  * Data layer (aligned to the canonical event schema)
* Mobile apps (iOS and Android)
  * Event collection tool SDK
  * Meta SDK (decision after mobile discovery)
* Event collection tool (Snowplow or Rudderstack, decision pending in WS3)
* APIM
* Kafka
* Digital receipts (internal source)
* Meta pixel (browser)
* Meta
  * Events Manager
  * Ads Manager
* Snowflake
  * Enterprise Data Platform (EDP)
* Amperity
  * Amperity Platform
  * Real Time Profile and Meta CAPI destination (only if option 3 is chosen, see Key Decision)

#### Process

* Meta pixel stays on the website and keeps firing browser-side events
* Event collection tool captures the same events (view content, add to cart, initiate checkout, purchase) on web and app
* Events go through APIM into Kafka
* Kafka forwards the events server-side to Meta CAPI
* Events carry the identifiers Meta needs for matching: fbp/fbc cookies, client IP, user agent, hashed email and phone, external_id (hashed Coles ID)
* Pixel and CAPI events share the same event_name and event_id (order number for purchases), so Meta deduplicates them
* The route and source of the server-side events is an open decision between four options (see Key Decision). This section describes option 1. Option 2 is the interim architecture
* The same events also go to EDP and other destinations (reuse of the canonical event)

### Interim Architecture

The Kafka-first route depends on APIM and Kafka being provisioned by the Integrations team. If that isn't ready in time for a parallel run before March 17, 2027, the WS3 contingency (native event forwarding) is used.

#### Platforms

* Supermarket website (AEM)
  * Adobe Launch
  * Data layer
* Mobile apps (iOS and Android)
* Event collection tool (Snowplow or Rudderstack)
  * Native Meta CAPI destination
* Adobe Web SDK (until cutover)
* Meta pixel (browser)
* Meta
  * Events Manager
  * Ads Manager

#### Process

* Meta pixel stays on the website
* Event collection tool captures the events on web and app
* Event collection tool sends events straight to Meta CAPI using its native destination, bypassing APIM and Kafka
* **Parallel run:** the Adobe Web SDK feed and the new feed run side by side. Both use the same event_id, so Meta deduplicates and nothing is counted twice
* Parity is checked against the baseline (see Cutover Criteria)
* Once parity is proven, the Adobe Web SDK forwarding is switched off
* Later, the native destination is swapped for the Kafka route, with no change to the event schema
* Needs sign-off from the Event Collection lead, Integrations and Architecture

## Key Decision: Purchase Event Source and Route

### Question

How should the server-side events for Meta CAPI be produced and routed once the Adobe Web SDK feed stops?

Today, events are captured on the client side twice: once by the Meta pixel and once by the Adobe Web SDK, which forwards them to CAPI.

### Preferred Solution

**Option 1 (Client side > Event Collection > Kafka > MetaCAPI) is the Coles preferred solution.** It is the target architecture.

* Option 2 (native destination) is the interim and contingency route if APIM and Kafka aren't ready for a parallel run before March 17, 2027. It uses the same events and schema, so moving to option 1 later needs no schema change
* Option 7 (Amperity batch) can run alongside as a server-side backstop for orders the client-side route misses. Meta deduplicates on event_id. This is optional and still needs the order number as event_id and consent applied for online orders
* The other options are not preferred. Their trade-offs are in the comparison below

### Options

Client-side capture (browser or app):

1. **Client side (web/app) > Event Collection > Kafka > MetaCAPI** (target architecture)
2. **Client side (web/app) > Event Collection > MetaCAPI** (interim architecture, native destination)
3. **Client side (web/app) > Event Collection > Amperity Real Time Profile (RTP) > MetaCAPI**

Server-side capture (backend or source system):

4. **Server side (digital receipts) > Kafka > MetaCAPI**
5. **Server side > Event Collection > Kafka > MetaCAPI**
6. **Server side > Event Collection > Amperity RTP > MetaCAPI**
7. **Server side (batch) > Amperity > scheduled MetaCAPI** (the existing in-store feed pattern, extended to online purchases)

Options 5 and 6 assume the backend (for example the order or checkout service) emits the events to the event collection tool instead of the browser or app. The exact server-side source is TBC.

| Aspect | 1: EC > Kafka | 2: EC > CAPI | 3: EC > RTP | 4: Receipts > Kafka | 5: Server EC > Kafka | 6: Server EC > RTP | 7: Amperity batch |
|---|---|---|---|---|---|---|---|
| **Capture point** | Client | Client | Client | Server (receipt) | Server (backend) | Server (backend) | Server (transaction data) |
| **Exposed to blockers and consent loss** | Yes | Yes | Yes | No | No | No | No |
| **Guaranteed record of every order** | No | No | No | Yes | Yes | Yes | Yes |
| **Latency** | Near real time | Near real time | Near real time (RTP TBC) | Receipt generation, up to 24h | Near real time | Near real time (RTP TBC) | Daily batch plus pipeline delay |
| **fbp/fbc, IP, user agent** | Yes | Yes | Yes | Probably no | Only if the client passes them to the backend | Only if the client passes them | No |
| **Hashed email, phone, external_id** | Yes | Yes | Yes, plus profile enrichment (TBC) | Whatever the receipt holds | Yes, from the order | Yes, plus enrichment (TBC) | Email today. Phone and Coles ID TBC |
| **Product-level data (SKU)** | Yes | Yes | Yes | Yes | Yes | Yes | No today. Would need to be built |
| **Funnel events (view, add to cart, checkout)** | Yes | Yes | Yes | No | No, unless the client also sends them | No, unless the client also sends them | No |
| **Consent gating** | In the route | In the tool (TBC) | RTP, `Opted_In_HEMs_for_Digital_ads` | In the route | In the route | RTP, `Opted_In_HEMs_for_Digital_ads` | Already in place |
| **Dependencies** | WS3 tool, APIM, Kafka | WS3 tool | WS3 tool, Amperity RTP | APIM, Kafka, receipt team | WS3 tool, APIM, Kafka, backend change | WS3 tool, Amperity RTP, backend change | None new. Destination is live |
| **Deadline risk (March 17, 2027)** | APIM and Kafka timing | Lowest of 1 to 3 | Amperity RTP unknown | APIM, Kafka, receipt team | Backend, APIM, Kafka | Backend, Amperity RTP | Lowest overall |
| **In-store purchases** | No | No | No | Possible | Possible, if the backend covers them | Possible | Already sent |

EC = Event Collection tool. RTP = Amperity Real Time Profile.

### Considerations

* **Non-degradation:** options 1 to 3 keep the same capture point as today, so they are the closest like-for-like. Options 4 to 7 change the source. They gain a guaranteed record and escape blockers, but lose funnel events and, unless passed through, the browser identifiers
* **Deduplication:** every option needs the pixel and CAPI events to share the event_id (order number for purchases). Server-side options need the order number in the same format the pixel uses
* **Option 1 vs 2:** same events and schema. Option 2 is the fallback if APIM and Kafka are late. Moving from 2 to 1 later needs no schema change
* **Options 3 and 6 (via Amperity RTP):** add a hop and a dependency on Amperity real-time. They are only worth it if Amperity adds value on the way through, such as consent from `Opted_In_HEMs_for_Digital_ads`, identity enrichment or product exclusions. If it only passes events through, it is option 1/2 or 5 with extra risk
* **Options 4 and 5 (server-side to Kafka):** both give a truly server-side purchase. Option 5 is near real time and carries the full order, but needs a backend change. Option 4 uses the existing receipt but may take up to 24 hours. Both are purchase-only, so funnel events stay on the pixel or on a client-side option
* **Option 7 (Amperity batch):** the only option with no new dependency, and the lowest deadline risk. Today it sends less than the RTCDP forwarding: transaction level, hashed email only, no SKU, daily, purchases only. Extending it to online purchases and adding fields (phone, Coles ID, product data) is possible, but it still has the batch latency and no fbp/fbc, IP or user agent. It is a realistic fallback or complement, but it is hard to show it meets non-degradation on its own
* **Combinations:** a server-side option (4, 5 or 7) can run alongside a client-side one (1 or 2). Meta deduplicates on event_id, so the server-side event acts as a backstop for events the pixel and client-side route miss. This may be a better answer than choosing a single option
* **Product exclusions:** the RTCDP event forwarding excludes certain products. Options carrying product data (1 to 6) need the same exclusions applied in the route. Option 7 doesn't send product data today, so they don't apply unless that changes. Confirm the exclusion list and where each option applies it
* **Consent:** the RTCDP forwarding and the existing in-store feed both apply consent. Each option needs a defined point where consent is enforced

### Questions to resolve

* Which fields, events and product exclusions does the RTCDP event forwarding send today? (Capture the payload from Events Manager to set the baseline)
* Which funnel events does the Web SDK forward today? Is pixel-only acceptable for them?
* Does Amperity have a real-time capability (Real Time Profile or streaming) that can receive events and send them to MetaCAPI? What latency, volume and licence implications?
* For options 5 and 6: which backend system can emit server-side events (order or checkout service), who owns it, and can the client pass fbp/fbc, IP and user agent to it?
* For option 7: can the batch run more often than daily, and can phone, Coles ID, product data and an event_id be added to the feed?
* What would Amperity add in options 3 and 6 that the event collection tool or Kafka route can't (consent, identity, exclusions)?
* Is the order number available client-side on the order confirmation page, and on the digital receipt, in the same format?
* What is the end-to-end latency for digital receipt generation?
* Can the chosen event collection tool capture and pass through fbp/fbc, client IP and user agent?
* Does the existing in-store feed send an event_id? If not, how does Meta deduplicate the overlapping 3-day lookback?
* Are in-store purchases (already sent by Amperity) in the same Meta dataset as online events, and does Paid Social want that?
* Does Privacy approve the identifiers sent in each option (hashed email, phone, Coles ID)?

## Product Exclusions (Requirements)

Reverse engineered from the Adobe Launch custom code that applies the exclusions today. The script reads the data element `DL | Order | Order Products`, removes restricted line items and returns the remaining products. Whatever replaces the Web SDK feed must reproduce this behaviour, or Meta receives products it does not receive today.

The rationale below is inferred from the list and is not stated in the script. Confirm it with Privacy and Paid Social.

### How the current logic works

* **Input:** the order's product array. Each item carries a merchandise hierarchy at `product.merchandiseHeir` (spelled this way in the data layer) with five levels: `tradeProfitCentre` (L1), `categoryGroup` (L2), `category` (L3), `subCategory` (L4), `className` (L5)
* **Rule shape:** each rule is a partial hierarchy path. A product is excluded when **every field in the rule equals** the product's value. A rule with fewer fields acts as a prefix match. It excludes everything under that node
* **Rule levels in use:**
  * L1 (1 rule): all of `LIQUOR`
  * L3 (7 rules): whole categories (see groups below)
  * L4 (19 rules): sub-categories, mostly `MEDICINAL PRODUCTS`, plus `CLEANING GOODS > SOLVENTS`
  * L5 (54 rules): individual classes, mostly `OVERHEAD > SUNDRY DEPTS`
  * L2-only rules are not used
* **Unit of exclusion:** the line item, not the order. The order still goes to Meta with the remaining products
* **Matching behaviour:**
  * exact string match, case-sensitive, no trimming
  * the hierarchy values are used as they appear in the product data, including quirks such as `HEALTH  BEAUTY BABY` (two spaces), `SELECT CTOMR DISCNT` and `GIFT CARD PMO ONLY 2`
  * a product with a missing or unrecognised hierarchy is **kept** (the check fails open)
* **Maintenance:** the list is hard-coded in the tag manager. A new sub-category or class under a restricted area is not excluded until someone adds it

### What is excluded (inferred intent)

| Group | Examples | Likely reason |
|---|---|---|
| Alcohol and tobacco | `LIQUOR` (L1), `CIGARETTES/TOBACCO` | Meta restricted goods and policy |
| Medicines and health | `MEDICINAL PRODUCTS` sub-categories (analgesics, birth control, COVID, nicotine replacement, sexual wellbeing and others), `VITAMINS > OTHER` | Health and sensitive data must not go to Meta |
| Non-merchandise lines | gift cards (own and third party), coupon and customer discount adjustments, `NON SCAN SALES`, subscriptions, online samples, ancillary services, shopping bags | Not real product purchases. They would distort revenue and product signals |
| Store operating expenses | `STORE EXPENSES` classes (cleaning, uniforms, office supplies, register rolls, departments, sundries) | Internal cost lines, not customer products |
| Other general merchandise | kitchen utensils (cutlery, gadgets, utensils), LBI merch, school equipment accessories, hair clips, sewing accessories, seasonal events, best buys, solvents | Unclear. Confirm with the business |

### Requirements

1. **Parity:** the new feed excludes exactly the same products as the RTCDP event forwarding, for every event and every channel in scope
2. **Single source of truth:** the exclusion list lives in one place and is version controlled, not copied into each tool or route. The owner, the change process and the review cadence are defined. Today it is a hard-coded array
3. **Applied before sending, in the route:** the filter runs before any product data leaves Coles for Meta, wherever it is placed (data layer, Adobe Launch, event collection tool, Kafka consumer). Note that the Meta pixel is a separate path. Check whether pixel events are filtered today, because the pixel sends product data straight to Meta
4. **Same semantics:** prefix matching on the five-level hierarchy, exact and case-sensitive, line-item level, order kept. Any rewrite (for example a lookup table or a JSON config) must give identical results on the same input
5. **Fields that depend on products are recalculated:** `contents`, `content_ids`, `num_items`, and `value` must reflect only the retained products. The script only filters the array, so confirm where `value` is calculated today. If the order total still includes excluded items, the new feed must either match that or fix it deliberately and agree the change with Paid Social
6. **Empty result:** define what happens when every product in an order is excluded (for example a gift card only order). Options: send the event without product data, or suppress it. Match what happens today
7. **Failure behaviour:** decide the behaviour when the hierarchy is missing. Today the product is sent. For health and alcohol, fail-closed (do not send) is safer. Agree this with Privacy, as it deliberately differs from today
8. **Data dependency:** the event payload must carry the full five-level hierarchy per product, with the same values as the current data layer. If the event collection tool or Kafka route gets products from a different source (for example the digital receipt in option 4), that source must expose the same hierarchy or the filter can't run
9. **Coverage across events:** apply the filter to every event with product data (purchase, add to cart, view content, initiate checkout). Confirm which events the current script covers. It reads order products, so it may cover purchase only
10. **Coverage across channels:** web and the iOS and Android apps. Confirm if the app feed is filtered today. If apps send product data to Meta by another path (Meta SDK), that path also needs the exclusions
11. **Option 7 (Amperity batch):** no product data today, so no exclusions. If product data is added, the same list applies. If the transaction total is sent, define whether excluded items are removed from it
12. **Testing:** run the same set of sample orders through the current and new feed and compare. Cover one case per rule level (L1, L3, L4, L5), a mixed basket, an all-excluded basket, a missing hierarchy, and a near-match (case or spacing difference). Include the result in the cutover evidence
13. **Monitoring:** after cutover, report the number of excluded line items and orders per day. A sudden drop to zero indicates the filter is broken and restricted products are going to Meta

### Questions to resolve (product exclusions)

* Who owns the exclusion list, and where does the source list come from (Privacy, Merchandise, Paid Social)? Is the reason for each group documented?
* Is the Meta pixel filtered for these products today, or only the Web SDK forwarding?
* Is `value` calculated before or after the filter?
* What happens today when all products are excluded?
* Is the hierarchy data (`merchandiseHeir`) available in the new event payload, and in the same format and case?
* Should the list move to fail-closed matching and cover new sub-categories automatically (for example all of `MEDICINAL PRODUCTS`, not 18 named sub-categories)?
* What are `LBI MERCH` and the kitchenware exclusions for? Are they still wanted?
* `LIQUOR` is excluded here, but Liquorland is out of scope (Phase 2). Is Liquorland covered by the same list when it moves in?
* Are product exclusions applied to the app events, and by which mechanism?

## Cutover Criteria

The new feed must match or beat the current baseline on all of these before the Web SDK feed is switched off:

* Event completeness (% of transactions where Meta receives the purchase)
* Event Match Quality (EMQ) score per event
* Server-side events received by Meta
* Event latency (P50 and P95)
* Campaign CPA and ROAS
* Attribution accuracy
* Product exclusion parity: no excluded product reaches Meta, and retained products match the current feed on the sample order test (see Product Exclusions)

The baseline must be captured from Meta Events Manager and Ads Manager **before** the parallel run starts.

## Dependencies

* Event collection tool selection (WS3)
* Supermarket data layer documented and confirmed with Adobe Launch (WS3)
* APIM endpoint and Kafka topics provisioned (Integrations team)
* Meta CAPI baseline metrics captured (Paid Social and Data team)
* Privacy and consent sign-off on which identifiers can be sent to Meta
* Holiday code freeze dates (TBC)

## Open Questions

* What events does the Web SDK forward to Meta today, and with which parameters and identifiers?
* Does the current feed send an event_id, and is dedup with the pixel working?
* What is the current EMQ score for each key event?
* Do the mobile apps send events to Meta today? If so, how (Meta SDK or Adobe Mobile SDK)?
* Is the order number available client-side on the order confirmation page, for use as the shared event_id?
* Can the chosen event collection tool capture and pass through fbp/fbc, client IP and user agent?
* What is the real latency of digital receipt generation?
* What is Meta's current deduplication window? (48 hours assumed; confirm with the Meta account team)
