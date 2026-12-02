# Solution Architecture diagrams

These diagrams describe the components of a platform stack, at high level or in more detail (e.g. a martech rebuild where many platforms come together). The job is to show which components exist, what data moves between them, and what is in or out of scope - not every internal detail.

These rules apply whatever the output format (draw.io, HTML/SVG, PNG, PowerPoint, etc.).

| Element | Convention |
|---|---|
| Component | Generic rounded box with a bold name, and an optional short second line saying what it does or holds. **No vendor logos or vendor icons**; vendor names go in the label. |
| Box colour | Scope **status**, **required on every component**. The six statuses are below. Only add extra statuses if the user asks. |
| Icon in the box | Small, simple, flat icon showing the component *type*: database, CSV file, Excel file, JSON file, generic file, document, API, queue, SaaS application, user/person, ETL/integration. For anything else, use a short text tag (e.g. `SFTP`). |
| Arrow | Data flow, pointing the way the data moves. **Solid = automated** (default). **Dotted = manual intervention**. Use a double-headed arrow only for genuinely two-way flows. |
| Group | A platform, layer or boundary containing components. Always neutral grey, so colour only ever means status. |
| Legend | Always present. Shows all six statuses, plus the arrow types and icons actually used in the diagram. |

### Statuses (box colour)

| Status | Meaning | Look |
|---|---|---|
| **Out of scope** | Exists, not part of this work | black outline, white fill |
| **Future** | Planned for a later phase | pastel purple fill, purple outline |
| **New** | New component being introduced | pastel blue fill, blue outline |
| **Modify** | Existing component that will be changed | pastel orange fill, orange outline |
| **No modification** | Existing component used as-is | pastel green fill, green outline |
| **Decommission** | Existing component to be retired | pastel red fill, red outline |

Choose the status from what the user has said. If it isn't stated or clearly implied for a component, don't guess quietly: ask one grouped question, or pick the most likely status and list those assumptions so the user can correct them.

## Workflow

1. **Establish the purpose and scope.** Which platforms/components are being rebuilt, which stay as-is or are excluded (those become *Out of scope*), and what the diagram must show. Infer from the request and attached material; ask at most one question, and only if something essential is missing. Work out each component's status (table above).
2. **Gather facts.** Read any supplied documents, vendor lists, requirements or existing diagrams. Use the names the team uses. Never invent platforms, integrations or technology. If a connection is inferred or a frequency is unknown, say so rather than guessing silently (leave the frequency out of the label rather than make it up).
3. **Plan the content and layout** (see rules below): list the components, their status and owning group, the flows between them, and which row each sits in. Aim for roughly **10-30 components** at HLD level; if it needs more, split by domain across several diagrams and say why.
4. **Produce the diagram** in the requested format. Prefer formats that keep text as real text and remain editable (draw.io, SVG/HTML, PowerPoint); if a raster image (PNG) is needed, export at a resolution where the smallest label is still readable.
5. **Check it** against this list before handing over:
   - every component has a status colour, and the legend matches what is used;
   - every arrow is labelled and points in the direction data moves;
   - components sit fully inside their group, and no boxes or labels overlap;
   - arrows avoid crossing boxes and cross each other as little as possible;
   - text is legible at the size the diagram will be viewed.
   If you can't render or view the output, say which checks you could not do visually.
6. **Present** it with a brief summary: what the diagram shows, assumptions and inferred links, anything left out, and what the user will probably want to adjust.

## Layout and content rules

Reasoning and examples are in [High Level Design Diagram.md](High Level Design Diagram.md) - read it for non-trivial requests, especially martech layering. The essentials:

- **Rows and groups.** Rows stack top to bottom, centred; items in a row sit side by side. Groups can nest and are sized to fit their contents. Use three kinds of group:
  - **Platform** - solid outline, light grey fill: a system or vendor boundary.
  - **Layer** - dashed outline, no fill: a capability tier such as "Sources" or "Channels"; usually one horizontal strip.
  - **Boundary** - heavy dotted outline: e.g. a trust or ownership boundary.
- **Components live inside the platform that owns them.** Draw the platform as a group, put its modules inside it, and connect the components - not the platform box - unless the whole platform is genuinely the endpoint (e.g. "everything in this platform").
- **Flow left to right, top to bottom**: sources -> collection/identity/data platforms -> decisioning/orchestration -> activation channels, with analytics/reporting at the bottom or side. Put things that exchange data in the same or adjacent rows; arrows that skip rows get long and cross everything.
- **Label every arrow with the data that moves** (e.g. "Customer profiles", "Consent events") and the frequency/mechanism *when known* (daily batch, real-time, API, file drop). Manual (dotted) arrows should say who or what performs the manual step, if known.
- **Icons say what a thing is, colour says whether it's in scope.** Don't use colour for anything else, and don't add decorative shapes.
- **Keep it visually consistent**: similar box sizes for similar components, even spacing, aligned rows, orthogonal (right-angled) arrow routing where possible, one font family, and a clear title.
- Show *Out of scope* systems (and *Decommission* ones still sending data today) when they exchange data with other components; that boundary and the migration picture are useful information.
- A *Decommission* component should normally have an arrow showing the flow it currently carries, and a *New* or *Modify* component taking over that role elsewhere on the diagram.
- Omit what isn't the subject (monitoring, CI/CD, IAM) and mention that when presenting.
