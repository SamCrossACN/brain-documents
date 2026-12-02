# Workstream 2: CEP Uplift

## Summary

Replace Responsys with Braze as Coles' customer engagement platform, fed by automated audiences from Amperity.

## Teams and SMEs

| Team | Onshore SME | Offshore Architect |
|---|---|---|
| Braze platform team | TBC | TBC |
| Responsys team | TBC | TBC |
| Amperity platform team | TBC | TBC |
| Data team (Snowflake) | TBC | TBC |

## Current State

- Responsys handles all outbound, batched customer communications
- Audiences arrive from Adobe RT CDP through a semi-manual process:
  1. RT CDP drops a CSV in a staging folder on the Responsys FTP
  2. Someone downloads, cleans and updates the file by hand
  3. They re-upload it to a second FTP folder
  4. It is imported into a Responsys Profile Extension Table (PET)
- Responsys also holds **four customer lists of orphaned records** from legacy systems that are now offline. They are still used for marketing

## Future State

- Braze replaces Responsys
- Integrated with Amperity (audiences and profiles), event collection (real-time events via Kafka), and Eagle Eye (offers)
- Real-time messaging (email, push, in-app) replaces batch-only sends

## Interim (Before Braze Go-Live)

- Amperity sends audiences to **Responsys** via an automated destination, so RT CDP can be decommissioned by March 17, 2027 even if Braze isn't live yet
- Once Braze is live, Amperity's destination switches to Braze. Audience logic in Amperity doesn't change

## Scope

- Implement Braze (workspaces, configuration)
- Configure Braze to receive audiences and profiles from Amperity
- Migrate templates, campaigns and workflows from Responsys
- Integrate with event collection and Eagle Eye
- Preference centre and consent management
- Interim Amperity → Responsys destination (shared with Workstream 1)

## Responsys Decommission

- Responsys stays live for a while after Braze go-live
- The four orphaned customer lists need a new home before Responsys can be switched off. **Rehoming decision deferred until after Braze go-live**
- The manual CSV cleaning rules used today must be documented before the old process is retired (see Workstream 1)

## Discovery Questions

- How often does the RT CDP → Responsys export run, and who does the manual cleaning and re-upload?
- What cleaning rules are applied, and are they documented?
- Is the PET import a scheduled Connect job or manually triggered? Which PETs are populated, and which campaigns use them?
- Can Amperity deliver into Responsys PETs, and by what mechanism (SFTP plus Connect import, or API)?
- What are the four orphaned lists, how big are they, and which campaigns use them?
