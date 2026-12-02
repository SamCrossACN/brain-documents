# Design guidelines: high-level component diagrams for a platform stack

These guidelines support [Solution_Architecture_Diagrams.md](Solution_Architecture_Diagrams.md) and apply whatever the output format (draw.io, HTML/SVG, PNG, PowerPoint, etc.).

## Contents
1. What an HLD component diagram is for
2. Typical martech layering (adapt to the real stack)
3. Mapping source material to the diagram
4. Labelling arrows and boxes
5. Scope status and colour
6. Splitting a large stack
7. Common mistakes

## 1. What an HLD component diagram is for

It answers: *what are the building blocks of the new stack, how do they connect, and what is deliberately not part of this work?* It is read by stakeholders and architects who need the shape of the whole, so every box should earn its place and every arrow should say what moves.

Component level = deployable or purchasable building blocks and the data stores/files between them. A **platform** (e.g. the customer data platform, the marketing automation platform) is drawn as a group; its **components** (modules, data stores, feeds, files) are boxes inside it. Don't go below component level (no tables, classes or fields) at HLD.

## 2. Typical martech layering

Use as a starting point for rows, then fit it to what the user actually describes - never add a layer or platform the user hasn't mentioned just to be "complete".

| Row (top -> bottom) | Typical contents | Typically drawn as |
|---|---|---|
| Data sources | web/app events, CRM, e-commerce, POS/store sales, call centre, offline files, third-party data | Layer group, or standalone components |
| Collection, consent, identity | tag/event collection, consent management, identity resolution | Components inside a Platform group |
| Data foundation | customer data platform, data warehouse/lake, master data | Platform groups |
| Decisioning & orchestration | marketing automation, journey tools, personalisation/decisioning, content & asset management | Platform groups |
| Activation channels | email, SMS, push, web/app personalisation, paid media, social, call centre, direct mail | Layer group |
| Measurement | BI/dashboards, attribution, reporting, experimentation | Platform group or standalone components |

Side concerns (data governance, consent) can span rows as a Boundary group, or be drawn as components that other components reference with labelled arrows.

## 3. Mapping source material to the diagram

| Source | Extract |
|---|---|
| Vendor/platform shortlist or RFP | one Platform group per platform; modules named in scope become boxes |
| Requirements or capability map | capabilities -> components; owner platform -> the group they belong to |
| Existing architecture diagram | keep their names; re-draw in house style using these conventions |
| Verbal description | nouns -> components, verbs -> arrows ("the CRM feeds the CDP nightly" -> arrow CRM -> CDP, label "Customers (nightly)") |
| Spreadsheets / file drops mentioned | a CSV or Excel file component between the two systems, plus a dotted (manual) arrow if a person moves it |

When presenting, say which links, directions or frequencies you inferred.

## 4. Labelling arrows and boxes

- Box label: the component or platform name as the team says it. Second line: one short line of purpose or content ("profile stitching", "weekly export"). Leave it empty if unknown.
- Arrow label: **the data entity** (Customer profiles, Orders, Consent events, Audience segments) and, when known, the mechanism or cadence in brackets: `Orders (daily batch)`, `Events (real-time API)`, `Audience (weekly file)`. Keep to ~30 characters.
- **Solid vs dotted** is the only line distinction: solid = fully automated, dotted = a person or manual process is in the loop (upload a file, approve, re-key). If a flow is automated for part of the path and manual for another, split it at the file/component in the middle (e.g. a CSV file box) so each arrow is honest.
- Arrow direction = direction data moves, not who initiates the call. Use a double-headed arrow only when data genuinely flows both ways (and prefer two labelled arrows if the two directions carry different data).
- Intermediate files, queues and staging stores are components: draw them (with the right icon) rather than hiding them inside an arrow.

## 5. Scope status and colour

Colour is reserved for status, and status is required on every component:

| Status | Use for |
|---|---|
| **Out of scope** | Systems that exist and interact with the stack but aren't part of this programme |
| **Future** | Components planned for a later phase; draw them so the target state is visible, but they aren't being delivered now |
| **New** | Components being introduced (new platform, new module, new feed) |
| **Modify** | Existing components that need configuration, integration or functional change |
| **No modification** | Existing components used as they are |
| **Decommission** | Existing components being retired |

- Groups are neutral grey so they never compete with these colours. A platform's status is carried by the components inside it; if a whole platform is new, mark each of its boxes *New*.
- Don't guess quietly. If the user hasn't said which bucket something belongs in, state the assumption when presenting (or ask once, grouped).
- Migration stories read well when a *Decommission* box and its *New*/*Modify* replacement are both visible, with the arrow from the old one showing what it does today.
- Don't add statuses beyond these six unless the user asks; the legend always shows the full palette.

## 6. Splitting a large stack

Over ~30 components, or when rows need long arrows across the whole canvas:
1. One **overview** diagram: platforms only (a few boxes each, or one box each) and the main flows.
2. One **detail** diagram per platform or domain (e.g. "Customer data & identity", "Orchestration & channels"), repeating neighbouring platforms as single *Out of scope* or plain boxes so each page stands alone.

Create separate diagrams (separate files or pages) and say which is the overview.

## 7. Common mistakes

| Mistake | Fix |
|---|---|
| Unlabelled arrows | Every arrow names the data (and cadence if known) |
| Everything connected to a central hub | Group the hub's neighbours and connect the group, or label one arrow "all channels" and say so |
| Using colour for type (e.g. all databases green) | Type is the icon; colour is status only |
| Leaving a component's status vague | Pick one of the six and flag the assumption |
| Arrow means "calls" in some places and "data moves" in others | Always data direction |
| Platform box connected instead of the component that actually sends/receives | Connect the specific components |
| Invented integrations to make the picture tidy | Only draw documented flows; list gaps when presenting |
| Vendor logos / vendor-specific shapes | Generic boxes with labels; vendor names go in the label |
| Too many rows / very tall diagram | Split (section 6) |
