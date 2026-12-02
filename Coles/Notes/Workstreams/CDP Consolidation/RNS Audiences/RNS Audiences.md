# Task 7: Registered Not Shopped audiences

## Purpose

This task outlines the migration of the Registered Not Shopped (RNS) audience off Adobe RTCDP, which is decommissioned on **March 17, 2027**.

RNS customers have registered for a Coles ID but haven't shopped yet. They are shown an offer to encourage their first shop. The audience must update in near real time so that:
* a customer who has just shopped stops seeing the offer
* the offer isn't shown again once it's been used

This is the first use case for a **real-time audience capability** on the website. The pattern is built to be reused:
1. Capture events (e.g. purchase) on the client side and send them to Amperity Real-time Profiles
2. Amperity combines the events with batch attributes from the customer 360 in a real-time segment
3. The website reads the logged-in customer's real-time audiences through a server-side API and adds them to the data layer
4. A Launch script reads the audiences from the data layer and passes them to Adobe Target as mbox parameters
5. Target audiences built on those mbox parameters decide which experience to show

**Why not Customer Attributes (Task 4):** Customer Attributes takes up to 24 hours to refresh. A customer who shops would keep seeing the offer for up to a day. Customer Attributes stays the route for batch audiences (Tasks 3 and 4).

Scope:
* Supermarket website (AEM, legacy at.js)
* iOS and Android apps TBC. The Event Streams SDK is a JavaScript library for websites, so the apps would need a server-side event and their own read path
* Liquorland is excluded
* Single-use enforcement at redemption (Eagle Eye / HCL Commerce) is owned by WS4. This task suppresses display. It doesn't stop redemption (see Key Considerations)

## Architecture

### Current Architecture

#### Platforms

* Adobe RTCDP
  * RNS audience (streaming or edge, TBC)
  * Adobe Target destination (native)
* Inbound signals to RTCDP
  * Coles ID events (registration)
  * Adobe Web SDK / Mobile SDK events
  * First purchase signal (source TBC)
* Supermarket website (AEM)
  * Adobe Launch
  * Data layer
  * Adobe Target (legacy at.js)
* Personalisation\Experimentation Tool (Adobe Target)
  * RNS activity and offer (location and channel TBC)
* Amperity: not involved today

#### Process

* Customer registers for a Coles ID. The registration event reaches RTCDP
* RTCDP qualifies the customer into the RNS audience
* RTCDP shares the audience with Target through the native destination
* On a visit, Target recognises the customer (ECID and/or customer ID, TBC) and shows the offer
* On first purchase, a signal reaches RTCDP (source and latency TBC) and the customer exits the audience
* Target stops showing the offer once the exit reaches Target (latency TBC)

### Target Architecture

#### Platforms

* Snowflake
  * Enterprise Data Platform (EDP)
    * EDP - Share Out
* Coles ID (registration events, server-side)
* Amperity
  * Amperity Platform (customer 360 database, refreshed on each database run)
  * Real-time Profiles
    * Event stream: web (Event Streams SDK)
    * Event stream: server (Real-time API)
    * Profile collection, bound to the customer 360 database, with Coles ID as a linking key
    * Real-time segment: RNS
  * Real-time API (server-side reads)
* Audience API (new, Coles-hosted server-side proxy. Host TBC: AEM backend, APIM or serverless)
* Supermarket website (AEM)
  * Adobe Launch
    * Amperity Event Streams SDK
    * Real-time audience loader (new)
    * Target mbox parameter bridge (new)
  * Data layer, with a new `audiences` object
  * Adobe Target (legacy at.js)
* Personalisation\Experimentation Tool (Adobe Target)
  * Audiences built on mbox parameters
  * RNS activity

#### Process

```
BATCH (each database run)
EDP ──(Snowflake share)──→ Amperity customer 360 ──→ Profile collection (database attributes)

EVENTS (real time)
Coles ID registration ──(Real-time API, server)──┐
Order confirmation page ──(Event Streams SDK)────┴──→ Event stream ──→ Profile collection ──→ RNS segment

READ (per session, and after purchase)
Browser ──→ Audience API ──(Real-time API + token)──→ Amperity
Browser ←── audience codes only, no PII ──┘
Data layer ──→ Launch bridge ──→ at.js mbox parameters ──→ Target ──→ RNS offer or default
```

1. EDP shares profiles and transactions with Amperity (Task 2). After each database run, the profile collection refreshes its database attributes (e.g. registration date, lifetime order count across all channels)
2. When a customer registers, Coles ID sends a registration event to Amperity through the Real-time API. This is needed because a new registrant isn't in the customer 360 until the next database run. Amperity creates the profile just in time
3. When a customer places an online order, the Event Streams SDK on the order confirmation page sends a purchase event to Amperity
4. Amperity evaluates the RNS segment continuously, combining database attributes and event attributes. The customer exits as soon as the purchase event is processed
5. When a logged-in customer starts a session, the loader calls the Audience API. The API identifies the customer from the authenticated session, looks up the profile by Coles ID, reads its real-time segment memberships, filters them to an allowlist of web audiences and returns short codes
6. The loader writes the codes to the data layer and caches them for the session
7. The Launch bridge passes the codes to Target as mbox parameters
8. Target audience rules check the parameter. The activity shows the RNS offer or the default experience
9. After a purchase, the cached audiences are cleared and RNS is dropped locally straight away. The next read confirms the exit from Amperity

### Interim Architecture

RTCDP is live until March 17, 2027, so the new path runs alongside it.

#### Platforms

* Everything in the current architecture, plus everything in the target architecture

#### Process

* The Amperity real-time path is built and switched on end to end: events, segment, Audience API, data layer and mbox parameters
* The Target activity keeps using the RTCDP RNS audience
* A new Target audience, "RNS (Amperity)", is built on the mbox parameters but isn't used for targeting yet
* **Parallel run:** both memberships are captured for the same visits and compared. Method TBC, e.g. an Analytics prop for `rtAudiences` alongside the RTCDP audience in A4T or Target reporting
* Exit latency is measured with test purchases: the time from order to RNS being removed in Target
* Once parity is proven, the activity is re-pointed to the Amperity audience and the RTCDP audience is switched off

**Contingency:** if Amperity real-time isn't enabled and proven in time, use Customer Attributes (Task 4) for RNS, plus the local exit after purchase (step 9) and single use enforced at redemption. This accepts up to 24 hours of display for customers who shop on another device or in store.

## Integration Design

### Amperity real-time setup

| Component | Proposal | To confirm |
|---|---|---|
| Real-time features | Enabled on the Coles tenant by Amperity (required before any collection, stream or segment can be created) | Contract, Amps consumption cost, enablement timeline |
| Profile collection | Bound to the customer 360 database. Profiles refresh automatically after each database run | Which database, run schedule |
| Linking keys | Coles ID as top priority. Flybuys ID and email as secondary keys if needed | Coles ID format (raw or hashed) is identical in EDP, the Coles ID system and the website |
| Event stream: web | Event Streams SDK in Launch, public write key | Event types, payload, consent handling |
| Event stream: server | Real-time API, called by Coles ID for registrations | Whether Coles ID can call the API directly or goes through APIM / Kafka (WS3) |
| Event types | `registration`, `purchase`, `rns_offer_redeemed`, and optionally `rns_offer_viewed` | Which are needed (see Key Decisions) |
| Segment | RNS (draft logic below) | Business rules |

### RNS segment logic (draft)

Attribute names are illustrative.

| Attribute | Type | Source | Refresh |
|---|---|---|---|
| `coles_id_registered_at` | Database | Coles ID data via EDP | Each database run |
| `lifetime_orders` | Database | EDP transactions, all channels (online and in store) | Each database run |
| `registrations_all_time` | Event | `registration` event | Real time |
| `online_orders_all_time` | Event | `purchase` event | Real time |
| `rns_redemptions_all_time` | Event | `rns_offer_redeemed` event | Real time |

```
(coles_id_registered_at is not null or registrations_all_time >= 1)
and lifetime_orders = 0
and online_orders_all_time = 0
and rns_redemptions_all_time = 0
-- TBC: offer window, e.g. registered in the last 30 days (date_in_last on the registration date)
```

* Database attributes catch purchases in every channel, including in store, but only after the next database run
* Event attributes catch online purchases straight away
* Time-based conditions (`date_in_last`) are recalculated automatically, so customers age out of the offer window without a new event
* **Option:** expose the same rule as a computed attribute (`rns_eligible`), so a single profile lookup returns it. That halves the API calls per read (see the rate limit in Key Considerations). Confirm with Amperity

### Audience API (server-side proxy)

The browser can't call the Amperity Real-time API directly:
* Reads need a bearer token with `pii:read` scope. Amperity's guidance is that API keys and tokens must not be on the website
* A profile read returns all of the profile's attributes. The website should only get audience codes
* The customer must be identified from the authenticated session. If the browser could pass a Coles ID, anyone could query anyone else's audiences
* The proxy shields the website from changes to the Real-time API, which Amperity classes as unstable
* The proxy can cache responses and protect the tenant rate limit

Flow:
1. Read the Coles ID from the authenticated session. If the customer is anonymous, return `anonymous`
2. Real-time API: look up the profile by Coles ID through the collection keychain
3. Real-time API: read the profile's real-time segment memberships (or the `rns_eligible` computed attribute)
4. Filter to the allowlist of web audiences and map each one to a short code (RNS → `rns`)
5. Cache per customer for a short time (e.g. 60 seconds)
6. Return the codes

Don't store the Amperity ID between calls. Amperity IDs can change between runs, and a real-time merge removes a profile's segment memberships until they are re-evaluated.

```
GET /api/customer/realtime-audiences      (same origin, session cookie)

200 { "status": "ok",        "audiences": ["rns"], "maxAgeSeconds": 300 }
200 { "status": "anonymous", "audiences": [] }
200 { "status": "not_found", "audiences": [] }
503 { "status": "error",     "audiences": [] }
```

`not_found` needs a rule. It most likely means a brand-new registrant whose registration event hasn't been processed yet, so the customer is probably eligible.

### Data layer

```js
digitalData.user.audiences = {
  status: "ok",            // ok | pending | anonymous | not_found | timeout | error
  list: ["rns"],
  source: "amperity_rt",
  fetchedAt: 1762750000000
};
```

* The object name and location are TBC. They must match the existing supermarket data layer (WS3)
* Use short codes, not descriptive audience names. Every tag on the page can read the data layer
* An `rtAudiencesReady` event is fired when the audiences are known, for Launch rules to listen to

### Launch scripts: loader and Target bridge

**Timing problem:** at.js sends its page load request early in the page. The Audience API call is asynchronous. If at.js fires before the audiences arrive, Target decides without them.

Approach:
* **Cached page views (most of them):** the audiences are read synchronously from sessionStorage before at.js loads, so the page load request carries them
* **First page of the session (no cache):** the whole page isn't held back. The RNS offer location uses its own mbox (`rns-offer`), requested once the audiences arrive or the timeout is reached
* **Use mbox parameters, not profile parameters** (`profile.` prefix). Profile parameters are stored in the Target profile and persist, which brings back the stale membership problem. Mbox parameters are only evaluated on the request that carries them, so an exit applies on the next request
* **Fail closed:** the RNS audience requires `rtAudienceStatus = ok`. Timeout, error or unknown status gets the default experience (see Key Decisions)

Sketch below, written for at.js 2.x (the at.js version is TBC; 1.x uses `getOffer` / `applyOffer`). Endpoint, data layer fields and mbox name are placeholders.

```js
/* Real-time audiences: loader + Target bridge (sketch)
 * Runs in Adobe Launch at the top of the page, before the Target extension loads at.js.
 */
(function (w, d) {
  var CACHE_KEY = 'rtAudiences';
  var SUPPRESS_KEY = 'rtAudiencesSuppress';
  var ENDPOINT = '/api/customer/realtime-audiences';
  var TIMEOUT_MS = 800;
  var OFFER_MBOX = 'rns-offer';

  var dl = (w.digitalData = w.digitalData || {});
  dl.user = dl.user || {};

  function isLoggedIn() {
    return dl.user.loginStatus === 'logged_in'; // TBC: existing data layer field
  }

  function readJSON(key) {
    try { return JSON.parse(w.sessionStorage.getItem(key)); } catch (e) { return null; }
  }

  function readCache() {
    var c = readJSON(CACHE_KEY);
    return c && Date.now() - c.fetchedAt < c.maxAgeSeconds * 1000 ? c : null;
  }

  // Writes audiences to the data layer, minus anything suppressed locally after a purchase
  function publish(result) {
    var drop = readJSON(SUPPRESS_KEY) || [];
    dl.user.audiences = {
      status: result.status,
      list: (result.audiences || []).filter(function (a) { return drop.indexOf(a) === -1; }),
      source: 'amperity_rt',
      fetchedAt: result.fetchedAt
    };
    w.dispatchEvent(new CustomEvent('rtAudiencesReady', { detail: dl.user.audiences }));
  }

  function fetchAudiences() {
    var ctrl = new AbortController();
    var timer = setTimeout(function () { ctrl.abort(); }, TIMEOUT_MS);
    return fetch(ENDPOINT, { credentials: 'same-origin', signal: ctrl.signal })
      .then(function (r) { return r.json(); })
      .then(function (body) {
        body.fetchedAt = Date.now();
        body.maxAgeSeconds = body.maxAgeSeconds || 0;
        if (body.status === 'ok') w.sessionStorage.setItem(CACHE_KEY, JSON.stringify(body));
        return body;
      })
      .catch(function (e) {
        return { status: e.name === 'AbortError' ? 'timeout' : 'error', audiences: [], fetchedAt: Date.now() };
      })
      .finally(function () { clearTimeout(timer); });
  }

  // Codes are wrapped in commas so the Target rule "contains ,rns," can't match a longer code
  function targetParams() {
    var a = dl.user.audiences || { status: 'pending', list: [] };
    return {
      rtAudiences: a.list.length ? ',' + a.list.join(',') + ',' : '',
      rtAudienceStatus: a.status
    };
  }

  function targetReady() {
    return new Promise(function (resolve) {
      if (w.adobe && w.adobe.target && w.adobe.target.getOffers) return resolve();
      d.addEventListener('at-library-loaded', function () { resolve(); }, { once: true });
    });
  }

  function requestOffer() {
    w.adobe.target.getOffers({
      request: { execute: { mboxes: [{ index: 0, name: OFFER_MBOX, parameters: targetParams() }] } }
    }).then(function (response) {
      w.adobe.target.applyOffers({ response: response });
    }).catch(function () { /* default content stays in place */ });
  }

  // Page load request: carries whatever is known synchronously (cache, pending or anonymous).
  // Alternative: use the Target extension's "Add Params to Page Load Request" action with data elements.
  w.targetPageParams = function () { return targetParams(); };

  // Called by the order confirmation rule, after the purchase event has been sent to Amperity
  w.rtAudiences = {
    onPurchase: function () {
      w.sessionStorage.removeItem(CACHE_KEY);
      w.sessionStorage.setItem(SUPPRESS_KEY, JSON.stringify(['rns']));
    },
    onLogout: function () {
      w.sessionStorage.removeItem(CACHE_KEY);
      w.sessionStorage.removeItem(SUPPRESS_KEY);
    }
  };

  var loggedIn = isLoggedIn();
  var cached = loggedIn && readCache();
  if (cached) publish(cached);
  else dl.user.audiences = { status: loggedIn ? 'pending' : 'anonymous', list: [] };

  var result = cached ? Promise.resolve()
    : loggedIn ? fetchAudiences().then(publish)
    : Promise.resolve();

  Promise.all([result, targetReady()]).then(requestOffer);
})(window, document);
```

Notes:
* If another script already defines `targetPageParams`, merge the parameters instead of overwriting the function
* Rendering of the `rns-offer` mbox depends on how the activity is built (form-based with a selector, or custom rendering). Confirm with the Target team
* The local suppression lasts for the session and only covers this browser. Other devices rely on Amperity's exit

### Target setup

* Audience **"RNS (Amperity real time)"**: mbox parameter `rtAudiences` contains `,rns,` **and** `rtAudienceStatus` equals `ok`
* Activity: experience targeting on the `rns-offer` mbox. The RNS audience gets the offer, everyone else gets the default
* VEC activities on the page load request can use the same audience, but only on cached page views (from the second page of the session)

### Event capture

**Purchase event (website, Event Streams SDK)**, fired on the order confirmation page:

| Field | Value | Notes |
|---|---|---|
| Event type | `purchase` | |
| Coles ID | Logged-in customer's Coles ID | Linking key. Must match the collection's key format exactly |
| Order ID | Order number | Same value as the Meta event_id (Task 8) |
| Order total, channel, timestamp | From the data layer | Confirm availability on the confirmation page |

**Registration event (server-side, Real-time API)**, from Coles ID on successful registration. Fallback: send it client-side from the registration confirmation page. That is faster to build but less reliable.

**Offer redeemed event:** ideally server-side from the offer or checkout system (HCL Commerce / Eagle Eye). Fallback: client-side when a confirmed order includes the RNS offer.

## Key Decisions

| Decision | Options | Recommendation |
|---|---|---|
| Behaviour when audiences are unknown (timeout, error, `not_found`) | Fail closed (default experience) / fail open (show offer) | Fail closed, with single use enforced at redemption. Revisit `not_found` for brand-new registrants |
| "Not shown again" rule | Suppress after purchase only / after redemption / after first view / after N views | Purchase or redemption. If views count, add `rns_offer_viewed` events and an impression condition |
| Registration event source | Coles ID server-side / client-side on the registration page | Server-side, with client-side as the interim fallback |
| Audience API host | AEM backend / APIM / serverless or edge function | AEM backend or APIM, whichever already holds the authenticated session. Confirm ownership |
| Purchase signal | Client-side (Event Streams SDK) / server-side order event (later, via Kafka in WS3) | Client-side now, with the daily batch as backstop. Add a server-side event when WS3 delivers |

## Key Considerations

* **Platform maturity:** Amperity classes the Real-time API as unstable (endpoints may change without notice), and real-time features must be enabled by Amperity. Get a support commitment before using it for a production offer
* **Rate limit:** the Real-time API accepts up to 500 requests per second per tenant. Reads are limited to one per session plus one after purchase, cached in the browser and the proxy. Estimate peak logged-in session starts per second on the supermarket site and confirm with Amperity. A computed attribute (`rns_eligible`) halves the calls
* **Latency:** event sends are asynchronous and Amperity publishes no figure for event-to-segment latency. Test it end to end and agree an acceptable exit time with the business
* **Client-side purchase gaps:** ad blockers, tracking prevention, consent opt-outs or a closed tab can stop the purchase event. In-store first shops aren't captured client-side at all. These customers exit after the next database run. Single use at redemption (WS4) is the real guard against a second acceptance
* **New registrants:** customers who registered today aren't in the customer 360 until the next run, so the registration event is required. Without it, the newest (most valuable) RNS customers are missing
* **Identity:** Coles ID must be configured as a linking key, in the same format in EDP, the Coles ID system, the website and the events. A mismatch fails silently (no profile found)
* **Flicker:** the `rns-offer` location needs a placeholder or hidden state until Target responds, with a timeout that shows the default
* **Privacy:** the purchase event sends the Coles ID from the browser. Confirm consent rules and whether the ID should be hashed. The data layer only holds audience codes
* **Reuse:** the allowlist in the Audience API controls which real-time segments reach the website. New real-time use cases add a segment and a code, with no Launch changes
* **Mobile apps:** if the RNS offer also appears in the apps, they need a server-side purchase event and an app-side read through the same Audience API

## Cutover Criteria

Before the RTCDP RNS audience is switched off:

* Amperity RNS membership matches the RTCDP audience within an agreed tolerance for logged-in customers
* Exit latency is measured with test purchases (P50 and P95) and is within the agreed time
* New registrants appear in the RNS audience within the agreed time of registering
* The Audience API meets its latency and error budget at peak traffic, with no Amperity 429 responses
* Fail-closed behaviour is tested (API down, timeout, anonymous visitor)
* The Target activity is re-pointed and tested, and offer conversion doesn't drop after the switch

## Dependencies

* Amperity: real-time features enabled, profile collection, event streams and RNS segment set up
* Task 2: EDP share providing profiles and transactions (database attributes)
* Coles ID team: server-side registration event
* AEM / Integrations: Audience API build and hosting
* WS3: supermarket data layer documented, and the order confirmation page data available
* Adobe Launch access to deploy the Event Streams SDK, loader and bridge
* Target admin access for the audience, mbox and activity
* WS4: single-use enforcement at redemption
* Privacy sign-off on sending the Coles ID from the browser

## Open Questions

* Where is the RNS offer shown today (which pages and locations, app as well as web)? Is it a Target activity, and which at.js version is deployed?
* What are the exact rules (registration window, which channels count as shopped, does viewing the offer count)?
* How does RTCDP get the first purchase signal today, and how fast?
* Is single use enforced at redemption today, or only by the audience?
* What exit latency is acceptable?
* How many registrations per day, and what is the peak rate of logged-in session starts per second?
* Does the Coles Amperity contract include Real-time Profiles? What is the Amps cost, and how long does enablement take?
* What does the keychain lookup endpoint accept (Coles ID as a linking key), and does a single call return segment membership or a computed attribute?
* Can the Coles ID system send events to an external API, or must it go through APIM / Kafka?
* Is the Coles ID available client-side on the order confirmation page, and in what format?
* Which platform holds the authenticated session that the Audience API can use (AEM, Coles ID, APIM)?

## References

* [Amperity APIs](https://docs.amperity.com/reference/api.html): Real-time API vs Profile API, authentication, rate limits
* [Real-time Profiles](https://docs.amperity.com/reference/real_time_profiles.html)
* [Real-time identity](https://docs.amperity.com/reference/real_time_identity.html): keychain and just-in-time profiles
* [Real-time segments](https://docs.amperity.com/reference/real_time_segments.html) and [building real-time segments](https://docs.amperity.com/user/segments_real_time.html)
* [Event Streams SDK](https://docs.amperity.com/reference/event_streams_sdk.html) and [write keys](https://docs.amperity.com/reference/event_streams_sdk_write_keys.html)
