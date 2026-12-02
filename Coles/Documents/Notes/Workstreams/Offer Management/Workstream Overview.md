# Workstream 4: Offer Management

## Summary

Implement Eagle Eye as Coles' offer management platform. This is a greenfield build that underpins the value-based offers in Coles Plus Transformation.

## Teams and SMEs

| Team | Onshore SME | Offshore Architect |
|---|---|---|
| Eagle Eye platform team | TBC | TBC |
| Amperity platform team | TBC | TBC |
| Braze platform team | TBC | TBC |
| Data team (Snowflake) | TBC | TBC |

## Current State

- No offer management platform
- Only very simple offers, created manually and imported into the offer execution system
- Trade offer eligibility is decided in the Customer Insights spoke and manually loaded into the E-Commerce Management Center (HCL Commerce), which applies the offer at purchase (see Workstream 1)
- The registered not shopped offer relies on a real-time audience in Adobe RT CDP to stop repeat display and repeat acceptance (see Workstream 1)

## Future State

- Eagle Eye manages offers and is integrated across the Coles ecosystem
- Supports the Coles Plus offer types:
  - dollars-off specific products
  - spend-ladder offers (e.g. spend $300 in a month → $30 off)
  - category promotions

## Scope

- Implement Eagle Eye
- Integrate with Amperity (eligibility audiences and attributes), Braze (offer communication), event collection (behaviour and redemption events) and e-commerce (offer at purchase)
- Define offer types, rules and distribution channels

## Design Considerations

- **Ownership of offer eligibility:** Trade offer eligibility currently lives in the Customer Insights spoke, with a possible future rebuild in Amperity. Eagle Eye may become the long-term owner. This decision needs to be aligned with Workstream 1 so eligibility isn't defined in three places
- **Single-use enforcement:** Offers like registered not shopped must only be accepted once. Enforcing that at redemption in Eagle Eye is more reliable than relying on audience freshness
- **Relationship with HCL Commerce:** How Eagle Eye and the E-Commerce Management Center divide responsibilities at checkout is to be defined

## Discovery Questions

- What offers exist today, and how are they created and loaded into the offer execution system?
- Which system will own offer eligibility long term: the spoke, Amperity or Eagle Eye?
- How will Eagle Eye integrate with HCL Commerce at checkout?
- How do spend-ladder offers track spend progress, and what data feeds them?
