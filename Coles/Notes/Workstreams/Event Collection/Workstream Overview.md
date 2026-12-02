# Workstream 3: Event Collection

## Summary

Replace the Adobe SDK (part of the Adobe RT CDP licence, switched off March 17, 2027) with a new event collection tool, Snowplow or Rudderstack. Route events through a Kafka-first architecture to Snowflake, Braze and other destinations.

## Teams and SMEs

| Team | Onshore SME | Offshore Architect |
|---|---|---|
| Event Collection team (lead) | TBC | TBC |
| Integrations / API Management team | TBC | TBC |
| AEM development team | TBC | TBC |
| Sitecore development team | TBC | TBC |
| iOS development team | TBC | TBC |
| Android development team | TBC | TBC |
| Coles ID platform team | TBC | TBC |
| Digital receipts team | TBC | TBC |
| Paid Social team | TBC | TBC |
| Data team (Snowflake) | TBC | TBC |

## Current State

- The Adobe SDK collects events on web and mobile and sends them to Adobe RT CDP
- A maximum of 10 events are configured, used mainly for abandoned cart and abandoned browse journeys
- The Adobe Web SDK also forwards events to the Meta Conversions API (see Meta CAPI BRD.md)
- The Web SDK is part of the RT CDP licence and goes on March 17, 2027

## Future State

- A new event collection tool replaces the Adobe SDK. **Snowplow vs Rudderstack decision pending**
- Events flow through APIM into Kafka, then fan out to downstream systems

## Scope

- Select and implement the event collection tool
- Capture events from the supermarket website, Liquorland website, iOS app and Android app
- Design and build data layers (precursor to SDK work)
- Route events into the new architecture and downstream systems
- Replace the Meta CAPI feed currently sent via the Web SDK
- Decommission the Adobe SDK

## Phased Implementation

| Phase | Use case | Channels |
|---|---|---|
| 1 (MVP) | Meta CAPI events (replace Web SDK forwarding) | Supermarket (AEM), iOS, Android. Liquorland excluded |
| 2 | Abandoned cart and abandoned browse | Adds Liquorland |
| 3 | Loyalty journey events | All four channels |

---

## Tag Management and Data Layer

| Site | CMS | Tag manager | Data layer |
|---|---|---|---|
| Supermarket | AEM | Adobe Launch | Exists. Unknown whether it's generated on the backend or frontend |
| Liquorland | Sitecore | Google Tag Manager | **None.** Must be designed and built |

**Critical dependency:** The data layer must be designed and built before SDK implementation, not in parallel with it.

```
1. Data layer design (Supermarket + Liquorland)
        ↓
2. Tag manager configuration (Adobe Launch + GTM)
        ↓
3. SDK implementation (event collection tool)
        ↓
4. Event routing (APIM → Kafka → downstream)
```

**Supermarket (AEM + Adobe Launch):**
- Document the current data layer and how it's generated
- Confirm it works with Adobe Launch event firing
- Use it as the reference for other channels

**Liquorland (Sitecore + GTM):**
- Design a new data layer from scratch
- Choose backend, frontend or hybrid generation
- Align with the supermarket approach where possible
- Make sure GTM can consume it

**Cross-site alignment:** Both data layers follow one consistent schema, aligned with the canonical event schema used by the mobile SDKs and the event collection tool.

## Analytics and Personalisation (Out of Scope)

- Supermarket: Adobe Analytics and Adobe Target run on **legacy JavaScript snippets**, not the Web SDK. **Not changing**
- Liquorland: analytics and personalisation unchanged
- These are separate from the Web SDK being decommissioned and aren't affected by the March 17, 2027 deadline

---

## SDK Implementation Approach

- **Canonical event schema** (JSON Schema or YAML) as the single source of truth, in a version-controlled repo
- **Wrapper libraries** per platform: Java (AEM and Sitecore), Swift (iOS), Kotlin (Android)
- **Governance:** breaking changes need agreement from all dev teams; the schema is versioned
- **APIM endpoint doesn't exist yet.** It must be created with the Integrations team

## Event Sources and Routing

**External sources (customer-facing):** supermarket website, Liquorland website, iOS app, Android app

**Internal sources (Coles systems):** Coles ID (sign-up, authentication, profile updates), digital receipts (online and offline purchases), other internal customer events

```
External sources ──→ Event collection tool ──→ APIM ──┐
                                                       ├─→ Kafka ──→ Snowflake (EDP)
Internal sources ──────────────────────────────────────┘          ──→ Braze
                                                                   ──→ Other destinations
```

**Why internal events bypass the tool:**
- **Cost:** event collection tools charge per event or per user, so routing high-volume internal events through them would inflate licence costs
- **Simplicity:** internal systems already sit inside Coles' infrastructure
- **Control:** system-generated events can have their own validation rules

**Requirements:**
- A Kafka producer integration for each internal system
- A topic strategy: shared or split by source type
- Schema validation on both paths
- Error handling, monitoring and alerting on all producers
- A common metadata schema (timestamp, source, user ID, event type) so downstream systems treat all events the same way

**Coordination:**
- Integrations team: Kafka provisioning and access
- Event Collection lead: decide which internal systems feed Kafka directly
- Early commitment from internal system owners (Coles ID, digital receipts) on timelines and SLAs

## Contingency: Native Event Forwarding

If Kafka-first is constrained, events can be forwarded using Snowplow's or Rudderstack's native destinations. This needs sign-off from the Event Collection lead, Integrations and Architecture.

---

## Meta CAPI (Phase 1)

Full requirements are in **Meta CAPI BRD.md**. Key points:
- **Acceptance criterion:** no drop in Meta ad performance compared with today
- The current server-side feed (Web SDK → Meta CAPI) stops on March 17, 2027 and must be replaced, deduplicated against the pixel, and validated in a parallel run before then
- The pixel stays on the website
- Pixel and CAPI events must share an event_id (order number for purchases) so Meta can deduplicate them
- Purchase and add-to-cart need explicit instrumentation whichever tool sends them
- Server-side digital receipt events are an enhancement for guaranteed purchase data

---

## Discovery Questions

**Data layer:**
- Is the supermarket data layer generated on the backend or frontend?
- What attributes and events does it capture?
- What is the architecture and timeline for the Liquorland data layer?
- Who owns data layer governance across both sites?

**Internal events:**
- Which internal systems should feed Kafka directly?
- What event volume comes from each?
- Do they already have Kafka producer capability?
- What latency and throughput does each need?
- What schema and metadata should internal events carry?

**Adobe SDK today:**
- Which events are configured, and what are their schemas?

**Mobile:**
- Is the Meta SDK integrated in the iOS and Android apps?

**Digital receipts:**
- What is the actual latency of receipt generation (real time, batch, 24 hours)?
