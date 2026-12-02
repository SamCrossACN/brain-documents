# Solution Hub: how to rebuild

The HTML in the folder above is generated. Do not edit it by hand: change the source and rebuild.

    python3 build.py      # or /usr/local/bin/managed_python3 build.py

The build finds the brain folder by itself (the folder with `Project Overview.md` and `Notes/` above this one), so the Solution Hub can live anywhere inside it.

Takes about a second. Needs no packages and no internet.

## What feeds the site

| Source | What it drives |
|---|---|
| Project notes: `Project Overview.md`, `Notes/Workstreams/<workstream>/Workstream Overview.md`, the task notes in each workstream (a note whose first line is `# Task N: Title`), `Notes/Current State Solution`, `Notes/Issues`, and the scope matrix and BRD in `Outputs/` | Task pages, workstream pages, reference pages, open questions, task dependencies |
| `Discovery_Questions_Jira.csv` if it is anywhere in the brain, otherwise the saved copy in `data/discovery_questions.json` | Open questions page, questions on component pages |
| `data/components.json` | Components, platform groups, status colour, owner, text, position on the diagram |
| `data/edges.json` | Data flows (arrows), current and target views, manual vs automated |
| `data/teams.json` | Teams and the people in them |
| `data/tasks_meta.json` | Task type (capability / use case / …), which components each task touches, workstream colours |
| `data/status.json` | Build status per component or task |
| `../Questions_and_Information_Gaps.md` (in the Solution Hub folder) | "Information gaps" reference page |

## Common edits

- **Add an owner:** `components.json` → `owner` (team id from `teams.json`) and `named_owner`; people go in `teams.json` → `people`.
- **Change a status colour:** `components.json` → `status` (`out_of_scope`, `future`, `new`, `modify`, `no_modification`, `decommission`).
- **Add a component:** copy an entry in `components.json`; set `group`, `x`, `y` (boxes are 200 x 80; keep a 20+ px gap). Add its flows to `edges.json`.
- **Track build status:** add the component id or task id (e.g. `ws3-t13`) to `status.json` → `items`.
- **New task note:** create it in the workstream folder under `Notes/Workstreams/` with `# Task N: Title` as its first line; add a line for it in `tasks_meta.json`.
- The build stops with a message if an id in the JSON doesn't exist.

Diagram rules follow `Guidelines/Solution_Architecture_Diagrams.md`: colour is status only, icons are component type, solid arrows are automated and dotted are manual.
