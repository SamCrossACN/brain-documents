#!/usr/bin/env python3
"""Rebuild the Coles MarTech Solution Hub (static HTML) from the project's markdown files and the JSON in data/.

Usage:   python3 build.py
Output:  ../  (index.html and sub-folders next to this _build folder)
No third-party packages are needed.
"""
import csv
import datetime
import glob
import html
import json
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import diagram  # noqa: E402
import mdconv  # noqa: E402

OUT = os.path.abspath(os.path.join(HERE, ".."))


def find_root():
    """The brain folder (holds "Project Overview.md" and Notes/). The Solution Hub can sit anywhere inside it."""
    d = OUT
    for _ in range(6):
        if os.path.exists(os.path.join(d, "Project Overview.md")) and os.path.isdir(os.path.join(d, "Notes")):
            return d
        d = os.path.dirname(d)
    sys.exit("Could not find the brain folder (the one containing 'Project Overview.md' and Notes/) above %s" % OUT)


ROOT = find_root()  # the brain folder holding the notes
WS_DIR = "Notes/Workstreams"
TODAY = datetime.date.today()
DEADLINE = datetime.date(2027, 3, 17)

esc = diagram.esc
STATUS = diagram.STATUS
STATUS_ORDER = diagram.STATUS_ORDER


# ====================================================================== data
def load(name):
    with open(os.path.join(HERE, "data", name), encoding="utf-8") as f:
        return json.load(f)


COMP = load("components.json")
EDGES = load("edges.json")["edges"]
TEAMS = {t["id"]: t for t in load("teams.json")["teams"]}
TMETA = load("tasks_meta.json")
STATUS_DATA = load("status.json")
WS = TMETA["workstreams"]
GROUPS = {g["id"]: g for g in COMP["groups"]}
COMPS = {c["id"]: c for c in COMP["components"]}
LAYOUT = diagram.Layout(COMP["components"], COMP["groups"], EDGES)
SEL = None


def team_name(tid):
    return TEAMS[tid]["name"] if tid in TEAMS else "Owner TBC"


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


def validate():
    errs = []
    for c in COMP["components"]:
        if c["status"] not in STATUS:
            errs.append("component %s: bad status %s" % (c["id"], c["status"]))
        if c["group"] not in GROUPS:
            errs.append("component %s: bad group" % c["id"])
        for t in ([c.get("owner")] if c.get("owner") else []) + c.get("support", []):
            if t not in TEAMS:
                errs.append("component %s: unknown team %s" % (c["id"], t))
    ids = set(COMPS) | set(GROUPS)
    for e in EDGES:
        for k in ("from", "to"):
            if e[k] not in ids:
                errs.append("edge %s: unknown %s %s" % (e["id"], k, e[k]))
    for tid, m in TMETA["tasks"].items():
        for c in m["components"]:
            if c not in COMPS:
                errs.append("task %s: unknown component %s" % (tid, c))
    if errs:
        print("\n".join(errs))
        sys.exit("Data validation failed")


validate()


# ====================================================================== markdown sources
class Task:
    pass


def ws_folder(w):
    return WS_DIR + "/" + w["name"]


def parse_tasks():
    tasks = {}
    for wsn, w in WS.items():
        folder = ws_folder(w)
        # a task is any note in the workstream whose first line is "# Task N: Title" (one folder per task, or loose)
        for path in sorted(glob.glob(os.path.join(ROOT, folder, "*.md")) + glob.glob(os.path.join(ROOT, folder, "*", "*.md"))):
            base = os.path.basename(path)
            md = open(path, encoding="utf-8").read()
            first = md.strip().split("\n")[0] if md.strip() else ""
            mt = re.match(r"#\s*Task\s*(\d+)\s*:\s*(.*)", first)
            if not mt:
                continue
            t = Task()
            t.ws = int(wsn)
            t.n = int(mt.group(1))
            t.id = "ws%s-t%d" % (wsn, t.n)
            t.file = os.path.relpath(path, ROOT).replace(os.sep, "/")
            t.base = base
            t.md = md
            t.title = mt.group(2).strip()
            body = t.md.split("\n", 1)[1] if "\n" in t.md else ""
            t.summary = summary_of(body)
            t.meta = TMETA["tasks"].get(t.id, {"type": "capability", "components": []})
            t.type = t.meta["type"]
            t.phase = t.meta.get("phase")
            t.components = t.meta["components"]
            t.questions = bullets_in(body, "Open Questions")
            t.deps_text = section(body, "Dependencies")
            t.deps = []
            t.dep_ws = set()
            tasks[t.id] = t
    for t in tasks.values():
        t.deps, t.dep_ws = parse_deps(t, tasks)
    for t in tasks.values():
        t.blocks = sorted([o.id for o in tasks.values() if t.id in o.deps], key=task_key)
    return tasks


def task_key(tid):
    m = re.match(r"ws(\d+)-t(\d+)", tid)
    return (int(m.group(1)), int(m.group(2)))


def section(body, name):
    lines = body.split("\n")
    out, on = [], False
    for ln in lines:
        m = re.match(r"^(#{2,3})\s+(.*)", ln)
        if m and len(m.group(1)) == 2:
            if on:
                break
            on = m.group(2).strip().lower().startswith(name.lower())
            continue
        if on:
            out.append(ln)
    return "\n".join(out)


def bullets_in(body, name):
    txt = section(body, name)
    return [re.sub(r"\*\*|__", "", re.sub(r"^\s*[*-]\s+", "", l)).strip() for l in txt.split("\n") if re.match(r"^\s*[*-]\s+", l)]


def summary_of(body):
    paras, cur = [], []
    for ln in body.split("\n"):
        if ln.startswith("#"):
            if paras or cur:
                if cur:
                    paras.append(" ".join(cur))
                    cur = []
                if paras:
                    break
            continue
        if ln.strip():
            if re.match(r"^\s*([*-]|\d+\.)\s", ln) or ln.strip().startswith("|") or ln.strip().startswith("```"):
                if cur:
                    paras.append(" ".join(cur))
                    cur = []
                    break
                continue
            cur.append(ln.strip())
        elif cur:
            paras.append(" ".join(cur))
            cur = []
    if cur:
        paras.append(" ".join(cur))
    s = paras[0] if paras else ""
    return s


def parse_deps(t, tasks):
    deps, ws = [], set()
    pat = re.compile(r"(?:(WS)\s?(\d)\s+)?Tasks?\s+(\d+(?:\s*(?:,|and|to)\s*\d+)*)")
    for m in pat.finditer(t.deps_text):
        w = int(m.group(2)) if m.group(2) else t.ws
        nums = m.group(3)
        parts = re.split(r"\s*(,|and|to)\s*", nums)
        vals = [int(p) for p in parts if p.isdigit()]
        seps = [p for p in parts if p in (",", "and", "to")]
        ids = []
        i = 0
        while i < len(vals):
            if i < len(seps) and seps[i] == "to" and i + 1 < len(vals):
                ids += list(range(vals[i], vals[i + 1] + 1))
                i += 2
            else:
                ids.append(vals[i])
                i += 1
        for n in ids:
            tid = "ws%d-t%d" % (w, n)
            if tid in tasks and tid != t.id and tid not in deps:
                deps.append(tid)
    for m in re.finditer(r"\bWS(\d)\b", t.deps_text):
        if int(m.group(1)) != t.ws:
            ws.add(int(m.group(1)))
    return sorted(deps, key=task_key), ws


TASKS = parse_tasks()


def parse_ws_doc(wsn):
    w = WS[str(wsn)]
    md = read(ws_folder(w) + "/Workstream Overview.md")
    body = md.split("\n", 1)[1] if "\n" in md else md
    return md, summary_of(section_after(body, "Summary"))


def section_after(body, name):
    s = section(body, name)
    return s if s.strip() else body


WS_DOCS = {int(k): parse_ws_doc(int(k)) for k in WS}

DOCS = [
    ("project-overview", "Project overview", "Project Overview.md", "Purpose, business driver, principles, deadline"),
    ("current-state", "Current state overview", "Notes/Current State Solution/Current State Solution.md", "Every current component and integration path (IP-01 to IP-19)"),
    ("scope-matrix", "Platform vs Data team scope matrix", "Outputs/Platform vs Data Team Scope Matrix/Platform vs Data Team Scope Matrix.md", "Who does what across workstreams"),
    ("meta-capi-brd", "Meta CAPI business requirements", "Outputs/Meta CAPI Migration HLD/Meta CAPI BRD.md", "Requirements for replacing the Meta CAPI feed"),
    ("issue-1", "Issue 1: Amperity stitching concerns", "Notes/Issues/Stitching Concerns.md", "Open issue on identity stitching"),
]
GAPS_FILE = os.path.join(OUT, "Questions_and_Information_Gaps.md")

# Discovery CSV
# Source: Discovery_Questions_Jira.csv if it is anywhere in the brain, otherwise the saved copy in data/discovery_questions.json
QUESTIONS_CSV = []
_csv = next(iter(glob.glob(os.path.join(ROOT, "**", "Discovery_Questions_Jira.csv"), recursive=True)), None)
if _csv:
    with open(_csv, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            QUESTIONS_CSV.append(row)
else:
    QUESTIONS_CSV = load("discovery_questions.json")
    print("Note: Discovery_Questions_Jira.csv not found; using the saved questions in data/discovery_questions.json")

KEYWORDS = [
    ("adobe sdk", ["adobe_sdk"]), ("cdh", ["cdh"]), ("peak ai", ["peak_ai"]), ("customer insights", ["ci_spoke"]),
    ("trade offer", ["ci_spoke", "hcl"]), ("responsys", ["resp_import", "resp_pet", "resp_stage"]), ("rt cdp", ["rtcdp"]),
    ("amperity", ["amperity"]), ("bridge", ["edp", "amperity"]), ("target", ["target"]), ("registered not shopped", ["audience_api", "rtcdp"]),
    ("holdout", ["rtcdp", "edp"]), ("flybuys", ["flybuys"]), ("abandoned", ["rtcdp", "event_tool"]), ("edp", ["edp"]),
]


def csv_components(row):
    text = (row["Summary"] + " " + row["Description"]).lower()
    found = []
    for kw, ids in KEYWORDS:
        if kw in text:
            for i in ids:
                if i not in found:
                    found.append(i)
    return found


# ====================================================================== page chrome
def ws_chip(n):
    w = WS[str(n)]
    return '<a class="ws-chip" style="background:%s" href="%s" title="%s">%s</a>'  # filled by caller


def wschip(n, root):
    w = WS[str(n)]
    return '<a class="ws-chip" style="background:%s" href="%sworkstreams/ws%s.html" title="%s">%s</a>' % (w["colour"], root, n, esc(w["name"]), w["short"])


def pill(status):
    return '<span class="pill %s">%s</span>' % (status, STATUS[status]["label"])


def comp_link(cid, root, cls="chip"):
    if cid in COMPS:
        return '<a class="%s" href="%scomponents/%s.html">%s</a>' % (cls, root, cid, esc(COMPS[cid]["name"]))
    return '<a class="%s" href="%sgroups/%s.html">%s</a>' % (cls, root, cid, esc(GROUPS[cid]["name"]))


def team_link(tid, root):
    if tid in TEAMS:
        return '<a href="%sowners.html#%s">%s</a>' % (root, tid, esc(TEAMS[tid]["name"]))
    return '<span class="tag-tbc">Owner TBC</span>'


def nav(root, active):
    def a(href, label, key):
        return '<a class="nav%s" href="%s%s">%s</a>' % (" on" if active == key else "", root, href, label)

    wsmenu = "".join('<a href="%sworkstreams/ws%s.html"><b>%s</b> %s</a>' % (root, n, w["short"], esc(w["name"])) for n, w in WS.items())
    wsmenu += '<a href="%stasks.html">All tasks</a>' % root
    refmenu = "".join('<a href="%sreference/%s.html">%s</a>' % (root, d[0], esc(d[1])) for d in DOCS)
    refmenu += '<a href="%sreference/gaps.html"><b>Information gaps &amp; proposed changes</b></a>' % root
    return ('<nav class="topbar"><a class="brand" href="%sindex.html">Coles MarTech <small>Solution Hub</small></a>' % root
            + a("index.html", "Solution overview", "home") + a("integrations.html", "Integrations", "integ") + a("owners.html", "Owners", "owners")
            + a("status.html", "Build status", "status")
            + '<div class="dd"><button>Workstreams ▾</button><div class="dd-menu">%s</div></div>' % wsmenu
            + a("questions.html", "Open questions", "questions")
            + '<div class="dd"><button>Reference ▾</button><div class="dd-menu">%s</div></div>' % refmenu
            + '<span class="spacer"></span><input id="siteSearch" class="search" type="search" placeholder="Search components, tasks…" autocomplete="off"><div id="searchResults"></div></nav>')


SEARCH = []


def page(title, body, root="", active="", body_class="", default_view=None, lock_view=False, head_extra=""):
    attrs = ' class="%s"' % body_class if body_class else ""
    if default_view:
        attrs += ' data-default-view="%s"' % default_view
    if lock_view:
        attrs += ' data-lock-view="1"'
    return ("<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            "<title>%s · Coles MarTech Solution Hub</title><link rel=\"stylesheet\" href=\"%sassets/style.css\">%s</head><body%s>%s%s%s<div id=\"tip\"></div>"
            "<script>window.SITE_ROOT=%s;</script><script src=\"%sassets/search-index.js\"></script><script src=\"%sassets/app.js\"></script></body></html>"
            % (esc(title), root, head_extra, attrs, diagram.defs_svg(), nav(root, active), body, json.dumps(root), root, root))


def foot():
    return ('<footer class="foot">Built %s from the project markdown files and <code>_build/data/*.json</code>. This site is static: edit the source files and re-run <code>_build/build.py</code> to refresh it.</footer>'
            % TODAY.strftime("%d %b %Y"))


def write(rel, content):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


# ---------------------------------------------------------------------- shared bits
def status_info(item_id, is_decom=False):
    rec = STATUS_DATA.get("items", {}).get(item_id)
    stages = STATUS_DATA["decommission_stages"] if is_decom else STATUS_DATA["stages"]
    return rec, stages


def status_panel(item_id, is_decom=False):
    rec, stages = status_info(item_id, is_decom)
    if not rec:
        return ('<div class="empty-note"><b>Build status not yet tracked.</b> Add an entry for <code>%s</code> to <code>_build/data/status.json</code> '
                '(stage, progress, target date, next step, blocker) and rebuild. Stages: %s.</div>' % (esc(item_id), esc(" → ".join(stages))))
    stage = rec.get("stage", "Not started")
    idx = stages.index(stage) if stage in stages else -1
    bar = "".join('<div class="%s">%s</div>' % ("cur" if i == idx else ("done" if i < idx else ""), esc(s)) for i, s in enumerate(stages))
    prog = int(rec.get("progress", 0))
    rows = []
    for k, label in (("target", "Target date"), ("next", "Next step"), ("blocker", "Blocker"), ("note", "Note"), ("updated", "Last updated")):
        if rec.get(k):
            rows.append("<dt>%s</dt><dd>%s</dd>" % (label, esc(rec[k])))
    blocked = '<p><span class="tag-tbc">Blocked</span></p>' if stage == "Blocked" or rec.get("blocker") else ""
    return ('<div class="stagebar">%s</div><div class="progress" title="%d%%"><i style="width:%d%%"></i></div><p class="small muted">%d%% complete</p>%s<dl class="facts">%s</dl>'
            % (bar, prog, prog, prog, blocked, "".join(rows)))


def stage_label(item_id, is_decom=False):
    rec = STATUS_DATA.get("items", {}).get(item_id)
    if not rec:
        return "Not yet tracked"
    return rec.get("stage", "Not started")


def edge_rows(cid, root, direction):
    rows = []
    for e in EDGES:
        ends = {"in": e["to"], "out": e["from"]}[direction]
        other = {"in": e["from"], "out": e["to"]}[direction]
        if ends != cid and not (ends in GROUPS and COMPS[cid]["group"] == ends):
            continue
        views = " + ".join(v.capitalize() for v in e["views"])
        kind = "Manual" if e["kind"] == "manual" else "Automated"
        rows.append("<tr><td><b>%s</b></td><td>%s</td><td>%s%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (
            esc(e["id"]), comp_link(other, root), esc(e["label"]), ' <span class="faint small">(inferred)</span>' if e.get("inferred") else "",
            kind, esc(views), esc(e.get("future", "") if "future" in e["views"] or e.get("ghost") else e.get("change", ""))))
    if not rows:
        return '<p class="muted small">None recorded.</p>'
    title = "From" if direction == "in" else "To"
    return ('<div class="table-wrap"><table><thead><tr><th>ID</th><th>%s</th><th>Data</th><th>Mode</th><th>View</th><th>What happens</th></tr></thead><tbody>%s</tbody></table></div>'
            % (title, "".join(rows)))


def all_questions_for(cid):
    qs = []
    for t in TASKS.values():
        if cid in t.components:
            for q in t.questions:
                qs.append(("task", t, q))
    for i, row in enumerate(QUESTIONS_CSV):
        if cid in csv_components(row):
            qs.append(("csv", row, row["Description"]))
    return qs


def neighbourhood_crop(focus, pad=60):
    ids = set(focus)
    for f in list(focus):
        ids |= LAYOUT.neighbours(f)
    rects = [LAYOUT.rects[i] for i in ids if i in LAYOUT.rects]
    for i in list(ids):
        g = COMPS[i]["group"] if i in COMPS else None
        if g and g in LAYOUT.group_rects:
            rects.append(LAYOUT.group_rects[g])
    x0 = min(r[0] for r in rects) - pad
    y0 = min(r[1] for r in rects) - pad
    x1 = max(r[0] + r[2] for r in rects) + pad
    y1 = max(r[1] + r[3] for r in rects) + pad
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(LAYOUT.width, x1), min(LAYOUT.height, y1)
    return (x0, y0, x1 - x0, y1 - y0)


def view_toggle():
    return ('<div class="seg" role="group" aria-label="View"><button data-view-btn="current">Current state</button>'
            '<button data-view-btn="future">Target state</button></div>')


# ====================================================================== pages
def build_home():
    n_comp = len(COMPS)
    by = {}
    for c in COMPS.values():
        by[c["status"]] = by.get(c["status"], 0) + 1
    tbc = sum(1 for c in COMPS.values() if not c.get("owner"))
    nq = sum(len(t.questions) for t in TASKS.values()) + len(QUESTIONS_CSV)
    days = (DEADLINE - TODAY).days
    owners = sorted({t for c in COMPS.values() for t in ([c["owner"]] if c.get("owner") else [])}, key=lambda t: team_name(t))
    allteams = sorted(TEAMS, key=lambda t: team_name(t))
    opt_owner = '<option value="">All owners</option><option value="tbc">Owner TBC</option>' + "".join('<option value="%s">%s</option>' % (t, esc(team_name(t))) for t in allteams)
    opt_ws = '<option value="">All workstreams</option>' + "".join('<option value="%s">%s %s</option>' % (n, w["short"], esc(w["name"])) for n, w in WS.items())
    opt_st = '<option value="">All statuses</option>' + "".join('<option value="%s">%s</option>' % (k, STATUS[k]["label"]) for k in STATUS_ORDER)
    svg = diagram.render(LAYOUT, team_name, lambda i: "components/%s.html" % i, extra_class="nolabels")
    ws_cards = "".join(
        '<a class="card" href="workstreams/ws%s.html" style="border-top:4px solid %s;color:inherit;display:block"><b>%s · %s</b><p class="small muted" style="margin:6px 0 0">%s</p></a>'
        % (n, w["colour"], w["short"], esc(w["name"]), esc(trim(WS_DOCS[int(n)][1], 170))) for n, w in WS.items())
    body = f"""
<div class="page wide">
  <div class="hero">
    <div>
      <div class="eyebrow">Coles MarTech Stack Modernisation</div>
      <h1>Solution overview</h1>
      <p class="lede" style="margin-bottom:0">Every component in the solution, who owns it, and where it sits. Click a component for its detail, owner, flows, tasks and build status.</p>
    </div>
    <div class="kpis">
      <div class="deadline"><b>{days} days</b>to Adobe RT CDP + Web SDK switch-off<br>17 Mar 2027</div>
      <div class="kpi"><b>{n_comp}</b><span>components</span></div>
      <div class="kpi"><b>{by.get('new', 0)}</b><span>new</span></div>
      <div class="kpi"><b>{by.get('decommission', 0)}</b><span>to decommission</span></div>
      <a class="kpi alert" href="owners.html#gaps"><b>{tbc}</b><span>with no owner named</span></a>
      <a class="kpi" href="questions.html"><b>{nq}</b><span>open questions</span></a>
    </div>
  </div>

  <div class="controls">
    {view_toggle()}
    <label>Owner <select id="fOwner">{opt_owner}</select></label>
    <label>Workstream <select id="fWs">{opt_ws}</select></label>
    <label>Status <select id="fStatus">{opt_st}</select></label>
    <label><input id="fText" type="search" placeholder="Find component…"></label>
    <button class="btn" id="fReset">Reset</button>
    <span id="filterCount" class="small muted"></span>
    <span style="flex:1"></span>
    <label><input type="checkbox" id="toggleLabels"> Arrow labels</label>
    <label><input type="checkbox" id="toggleFit" checked> Fit to width</label>
  </div>
  <p class="small muted" data-view-note="current" style="margin:0 0 8px">Current state: integration paths IP-01 to IP-19 from the Current State Solution Overview. Components that do not exist yet are faded.</p>
  <p class="small muted" data-view-note="future" style="margin:0 0 8px">Target state: the design for 17 March 2027 and beyond. Faint grey arrows are flows that are being retired. Hover a component to light up its flows; hover an arrow to read its label.</p>
  <div class="diagram-shell"><div class="diagram-scroll fit">{svg}</div></div>
  {diagram.legend_html()}

  <h2>Workstreams</h2>
  <div class="grid c3" style="grid-template-columns:repeat(5,1fr)">{ws_cards}</div>

  <h2>How to read this</h2>
  <div class="grid c3">
    <div class="card"><h4>Colour = scope status</h4><p class="small muted">Box colour shows whether a component is new, modified, unchanged, being retired, deferred, or out of scope. Colour is never used for anything else. Icons show the component type.</p></div>
    <div class="card"><h4>Rows = layers</h4><p class="small muted">Sources at the top, then collection and integration, data foundation, decisioning and engagement, then activation channels. Grey boxes are platforms; dashed boxes are layers.</p></div>
    <div class="card"><h4>Owners and gaps</h4><p class="small muted">Boxes marked <i style="color:#a82a2a">owner TBC</i> have no owning team named in the project documents. See <a href="owners.html">Owners</a> for the full list and the gaps to close.</p></div>
  </div>
  {foot()}
</div>"""
    write("index.html", page("Solution overview", body, "", "home", default_view="future"))


def trim(s, n):
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s or "")
    s = re.sub(r"[*`]", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"


def build_components():
    for cid, c in COMPS.items():
        g = GROUPS[c["group"]]
        focus = {cid}
        svg = diagram.render_star(LAYOUT, cid, team_name, lambda i: ('%s.html' % i) if i in COMPS else ('../groups/%s.html' % i))
        mm = diagram.minimap(LAYOUT, focus, None, 300)
        st = STATUS[c["status"]]
        is_decom = c["status"] == "decommission"
        owner_html = team_link(c["owner"], "../") if c.get("owner") else '<span class="tag-tbc">No owner named in the documents</span>'
        support = ", ".join(team_link(t, "../") for t in c.get("support", [])) or '<span class="muted">None recorded</span>'
        named = esc(c["named_owner"]) if c.get("named_owner") else '<span class="tag-tbc">Not yet recorded</span>'
        wsc = " ".join(wschip(n, "../") for n in c.get("ws", []))
        ctasks = [t for t in TASKS.values() if cid in t.components]
        extra_ws = [n for n, lst in TMETA["workstream_components"].items() if cid in lst]
        task_rows = "".join(
            '<div class="t"><span class="id">%s T%d</span><span><a href="../tasks/%s.html">%s</a></span><span><span class="type-chip %s">%s</span> <span class="small faint">%s</span></span></div>'
            % (WS[str(t.ws)]["short"], t.n, t.id, esc(t.title), t.type, t.type.replace("_", " "), esc(stage_label(t.id)))
            for t in sorted(ctasks, key=lambda t: task_key(t.id))) or '<p class="muted small">No task files reference this component yet.</p>'
        ws_note = ""
        if extra_ws:
            ws_note = '<p class="small muted">Also in scope of %s (no task breakdown yet).</p>' % ", ".join(wschip(n, "../") for n in sorted(set(extra_ws) - {str(t.ws) for t in ctasks}))
            if not (set(extra_ws) - {str(t.ws) for t in ctasks}):
                ws_note = ""
        notes = "".join("<li>%s</li>" % esc(n) for n in c.get("notes", []))
        qs = all_questions_for(cid)
        q_html = ""
        for kind, src, text in qs[:40]:
            if kind == "task":
                label = '<a href="../tasks/%s.html">%s T%d</a>' % (src.id, WS[str(src.ws)]["short"], src.n)
            else:
                label = '<span class="faint">Discovery</span>'
            q_html += "<li>%s <span class='small'>%s</span></li>" % (esc(text), label)
        q_block = ("<ul class='note-list'>%s</ul>" % q_html) if q_html else '<p class="muted small">None recorded.</p>'
        sources = "".join('<li><code>%s</code></li>' % esc(s) for s in c.get("sources", []))
        assumption = ('<div class="empty-note" style="margin-top:10px"><b>Assumption to confirm:</b> %s</div>' % esc(c["assumption"])) if c.get("assumption") else ""
        existing = "Exists today" if c.get("exists_now", True) else "Does not exist yet"
        up = LAYOUT.neighbours(cid)
        body = f"""
<div class="page">
  <div class="crumbs"><a href="../index.html">Solution overview</a> › <a href="../groups/{g['id']}.html">{esc(g['name'])}</a> › {esc(c['name'])}</div>
  <div class="eyebrow">{esc(g['layer'])} · {esc(c.get('type','')).upper() if c.get('type')!='tag' else esc(c.get('icon_text','TAG'))}</div>
  <h1>{esc(c['name'])}</h1>
  <p class="lede" style="margin-bottom:10px">{esc(c.get('sub',''))}</p>
  <p>{pill(c['status'])} <span class="muted small">{esc(st['meaning'])} · {existing}</span> &nbsp; {wsc}</p>

  <div class="two-col">
    <div>
      <h2 style="margin-top:14px">Where it sits in the solution</h2>
      <div class="controls">{view_toggle()}<label><input type="checkbox" id="toggleLabels" checked> Arrow labels</label></div>
      <div class="diagram-shell"><div class="diagram-scroll fit" style="min-height:0;max-height:none">{svg}</div></div>
      <p class="small muted">{esc(c['name'])} and the {len(up)} components it exchanges data with. Inbound flows come in from the left, outbound go out to the right. Click any neighbour to move across.</p>
    </div>
    <aside>
      <h2 style="margin-top:14px">Location in the overall solution</h2>
      <div class="minimap-box">{mm}</div>
      <p class="small muted">Red = this component, in the context of the whole solution. It sits in <b>{esc(g['layer'])}</b>, inside <a href="../groups/{g['id']}.html">{esc(g['name'])}</a>. <a href="../index.html">Open the full overview</a>.</p>
    </aside>
  </div>

  <h2>Ownership</h2>
  <div class="card"><dl class="facts">
    <dt>Accountable team</dt><dd>{owner_html}</dd>
    <dt>Supporting teams</dt><dd>{support}</dd>
    <dt>Named owner</dt><dd>{named}</dd>
    <dt>Platform</dt><dd><a href="../groups/{g['id']}.html">{esc(g['name'])}</a> ({esc(g['kind'])})</dd>
  </dl>{assumption}</div>

  <h2>Build status</h2>
  <div class="card">{status_panel(cid, is_decom)}</div>

  <div class="grid c2" style="margin-top:6px">
    <div><h2>Today</h2><p>{esc(c['current'])}</p></div>
    <div><h2>Target</h2><p>{esc(c['target'])}</p></div>
  </div>
  {('<h3>Notes and risks</h3><ul class="note-list">%s</ul>' % notes) if notes else ''}

  <h2>Data flows</h2>
  <h3>Inbound</h3>{edge_rows(cid, '../', 'in')}
  <h3>Outbound</h3>{edge_rows(cid, '../', 'out')}

  <h2>Tasks that touch this component</h2>
  <div class="card tasklist">{task_rows}</div>{ws_note}

  <h2>Open questions ({len(qs)})</h2>
  {q_block}

  <h2>Sources</h2>
  <ul>{sources}</ul>
  {foot()}
</div>"""
        default = "current" if is_decom or not c.get("exists_now", True) and False else ("current" if is_decom else "future")
        write("components/%s.html" % cid, page(c["name"], body, "../", "home", default_view=default, lock_view=False))
        SEARCH.append({"t": c["name"], "k": c.get("sub", "") + " " + cid, "u": "components/%s.html" % cid, "c": "Component · %s" % STATUS[c["status"]]["label"]})


def build_groups():
    for gid, g in GROUPS.items():
        members = [c for c in COMPS.values() if c["group"] == gid]
        if not members:
            continue
        focus = {c["id"] for c in members}
        svg = diagram.render(LAYOUT, team_name, lambda i: "../components/%s.html" % i, focus=focus, extra_class="nolabels")
        rows = "".join("<tr><td><a href='../components/%s.html'>%s</a><div class='small faint'>%s</div></td><td>%s</td><td>%s</td><td>%s</td></tr>" % (
            c["id"], esc(c["name"]), esc(c.get("sub", "")), pill(c["status"]), team_link(c.get("owner"), "../") if c.get("owner") else '<span class="tag-tbc">TBC</span>', esc(stage_label(c["id"]))) for c in members)
        body = f"""<div class="page">
<div class="crumbs"><a href="../index.html">Solution overview</a> › {esc(g['name'])}</div>
<div class="eyebrow">{esc(g['layer'])} · {esc(g['kind'])}</div><h1>{esc(g['name'])}</h1>
<p class="lede">{len(members)} component(s) in this {esc(g['kind'])}. Components inside a platform are owned individually; connect to the specific component, not the platform box.</p>
<div class="controls">{view_toggle()}<label><input type="checkbox" id="toggleLabels" checked> Arrow labels</label></div>
<div class="diagram-shell"><div class="diagram-scroll fit">{svg}</div></div>
<h2>Components</h2>
<div class="table-wrap"><table><thead><tr><th>Component</th><th>Status</th><th>Owner</th><th>Build stage</th></tr></thead><tbody>{rows}</tbody></table></div>
{foot()}</div>"""
        write("groups/%s.html" % gid, page(g["name"], body, "../", "home", default_view="future"))
        SEARCH.append({"t": g["name"], "k": "platform group", "u": "groups/%s.html" % gid, "c": "Platform group"})


def build_integrations():
    rows = []
    for e in EDGES:
        views = " ".join(e["views"])
        kind = "Manual" if e["kind"] == "manual" else "Automated"
        a, b = e["from"], e["to"]
        rows.append(
            '<tr data-views="%s" data-kind="%s" data-chg="%s"><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s%s</td><td>%s</td><td>%s</td><td>%s</td><td class="small">%s</td></tr>' % (
                views + (" current" if e.get("ghost") and "current" not in views else ""), e["kind"], esc((e.get("change") or "").split(" ")[0].lower()), esc(e["id"]),
                comp_link(a, ""), comp_link(b, ""), esc(e["label"]), ' <span class="faint small">(inferred)</span>' if e.get("inferred") else "",
                kind, esc(e.get("mechanism", "")), esc(e.get("change", "") or ("New" if e["id"].startswith("F-") else "")),
                esc((e.get("future") or "") + (" Unknowns: " + e["unknowns"] if e.get("unknowns") else "") + (" " + e["note"] if e.get("note") else ""))))
    body = f"""<div class="page wide"><h1>Integration paths</h1>
<p class="lede">Every data flow between components. <b>IP-nn</b> paths are the current-state register from the Current State Solution Overview; <b>F-nn</b> paths are the target-state flows drawn from the workstream and task files (they do not yet have IDs in the source documents). Solid = automated, dotted = manual.</p>
<div class="filterbar" data-filter-table="#integTable">
  <input type="search" placeholder="Filter…">
  <select data-col="views"><option value="">Current + target</option><option value="current">Current state</option><option value="future">Target state</option></select>
  <select data-col="kind"><option value="">Any mode</option><option value="auto">Automated</option><option value="manual">Manual</option></select>
</div>
<div class="table-wrap"><table id="integTable"><thead><tr><th>ID</th><th>From</th><th>To</th><th>Data</th><th>Mode</th><th>Mechanism</th><th>Change</th><th>Target state / unknowns</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>
{foot()}</div>"""
    write("integrations.html", page("Integrations", body, "", "integ"))


def build_owners():
    by_team = {}
    for c in COMPS.values():
        if c.get("owner"):
            by_team.setdefault(c["owner"], {"own": [], "sup": []})["own"].append(c)
        for t in c.get("support", []):
            by_team.setdefault(t, {"own": [], "sup": []})["sup"].append(c)
    cards = []
    for tid in sorted(TEAMS, key=lambda t: team_name(t)):
        t = TEAMS[tid]
        d = by_team.get(tid, {"own": [], "sup": []})
        own = "".join('<li>%s %s</li>' % (comp_link(c["id"], "", "chip"), pill(c["status"])) for c in d["own"]) or '<li class="muted small">Owns nothing yet</li>'
        sup = " ".join(comp_link(c["id"], "") for c in d["sup"]) or '<span class="muted small">None</span>'
        people = ", ".join(esc(p) for p in t["people"]) or '<span class="tag-tbc">No named people</span>'
        cards.append(f'<div class="card" id="{tid}"><h4>{esc(t["name"])} <span class="type-chip">{esc(t["kind"])}</span></h4>'
                     f'<p class="small">{people}</p><p class="small faint">Source: <code>{esc(t["source"])}</code></p><b class="small">Owns</b><ul class="plain">{own}</ul>'
                     f'<b class="small">Supports</b><p>{sup}</p><a class="small" href="index.html?owner={tid}">Highlight on the overview →</a></div>')
    rows = []
    for c in sorted(COMPS.values(), key=lambda c: (list(GROUPS).index(c["group"]), c["name"])):
        sup = ", ".join(team_link(t, "") for t in c.get("support", [])) or "—"
        rows.append('<tr data-owner="%s"><td><a href="components/%s.html">%s</a></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
            c.get("owner") or "tbc", c["id"], esc(c["name"]), esc(GROUPS[c["group"]]["name"]), pill(c["status"]),
            team_link(c.get("owner"), "") if c.get("owner") else '<span class="tag-tbc">TBC</span>', sup,
            esc(c["named_owner"]) if c.get("named_owner") else '<span class="tag-tbc">TBC</span>'))
    gaps = [c for c in COMPS.values() if not c.get("owner")]
    gap_list = "".join("<li>%s: %s</li>" % (comp_link(c["id"], ""), esc(c.get("assumption") or "no owning team stated in the documents")) for c in gaps)
    teams_no_people = sum(1 for t in TEAMS.values() if not t["people"])
    teams_opts = '<option value="">All owners</option><option value="tbc">Owner TBC</option>' + "".join('<option value="%s">%s</option>' % (t, esc(team_name(t))) for t in sorted(TEAMS, key=team_name))
    body = f"""<div class="page wide"><h1>Who owns what</h1>
<p class="lede">Ownership is recorded at <b>team</b> level, taken from the Platform vs Data Team Scope Matrix and the task files. <b>No individual is named</b> as owner of any component in the project documents (only the lead enterprise architect appears), so named owners show as TBC until they are added to <code>_build/data/components.json</code>.</p>
<div class="grid c4" style="margin-bottom:10px">
  <div class="kpi"><b>{len(COMPS)}</b><span>components</span></div>
  <div class="kpi alert"><b>{len(gaps)}</b><span>with no owning team</span></div>
  <div class="kpi alert"><b>{len(COMPS)}</b><span>with no named person</span></div>
  <div class="kpi"><b>{len(TEAMS)}</b><span>teams ({teams_no_people} with no named people)</span></div>
</div>
<h2>Component ownership</h2>
<div class="filterbar" data-filter-table="#ownTable"><input type="search" placeholder="Filter components or teams…"><select data-col="owner">{teams_opts}</select></div>
<div class="table-wrap"><table id="ownTable"><thead><tr><th>Component</th><th>Platform</th><th>Status</th><th>Accountable team</th><th>Supporting teams</th><th>Named owner</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<h2 id="gaps">Ownership gaps to close</h2>
<div class="card"><p class="small muted">Components with no owning team named anywhere in the documents:</p><ul>{gap_list}</ul>
<p class="small muted">Also missing everywhere: a named person per component and per team. The Platform vs Data scope matrix leaves the platform column blank for WS4 offer analytics and all WS5 rows, and does not cover Coles ID, digital receipts, Audience API, Peak AI, Flybuys, Topsort or HCL Commerce. See <a href="reference/gaps.html">Information gaps &amp; proposed changes</a>.</p></div>
<h2>Teams</h2><div class="grid c3">{"".join(cards)}</div>
<h2>Platform vs Data team split</h2>
<p>The full responsibility matrix (Platform teams vs the Data team, by workstream and platform) is on the <a href="reference/scope-matrix.html">scope matrix page</a>.</p>
{foot()}</div>"""
    write("owners.html", page("Owners", body, "", "owners"))
    for tid, t in TEAMS.items():
        SEARCH.append({"t": t["name"], "k": "team owner", "u": "owners.html#%s" % tid, "c": "Team"})


def build_status():
    stages = STATUS_DATA["stages"] + ["Blocked"]
    cols = ["Not yet tracked"] + stages
    items = []
    for c in COMPS.values():
        items.append(("Component", c["id"], c["name"], "components/%s.html" % c["id"], stage_label(c["id"], c["status"] == "decommission")))
    for t in sorted(TASKS.values(), key=lambda t: task_key(t.id)):
        items.append(("Task", t.id, "%s T%d %s" % (WS[str(t.ws)]["short"], t.n, t.title), "tasks/%s.html" % t.id, stage_label(t.id)))
    cols_html = []
    for col in cols:
        its = [i for i in items if i[4] == col or (col not in cols[1:] and False)]
        its = [i for i in items if i[4] == col]
        body = "".join('<a class="item" href="%s"><span class="faint small">%s</span><br>%s</a>' % (i[3], i[0], esc(trim(i[2], 60))) for i in its[:40])
        if len(its) > 40:
            body += '<div class="small faint">+ %d more</div>' % (len(its) - 40)
        cols_html.append('<div class="col"><h4>%s <span class="faint">(%d)</span></h4>%s</div>' % (esc(col), len(its), body))
    tracked = sum(1 for i in items if i[4] != "Not yet tracked")
    ws_rows = []
    for n, w in WS.items():
        ts = [t for t in TASKS.values() if t.ws == int(n)]
        comps = [c for c in COMPS.values() if int(n) in c.get("ws", [])]
        ws_rows.append("<tr><td>%s <a href='workstreams/ws%s.html'>%s</a></td><td>%d</td><td>%d</td><td>%d</td></tr>" % (
            wschip(n, ""), n, esc(w["name"]), len(comps), len(ts), sum(1 for t in ts if stage_label(t.id) != "Not yet tracked")))
    body = f"""<div class="page wide"><h1>Build status</h1>
<p class="lede">Where each component and task is up to. Status is read from <code>_build/data/status.json</code>, so it only changes when that file is updated and the site rebuilt. <b>{tracked} of {len(items)}</b> items have a status recorded so far.</p>
<div class="empty-note" style="margin-bottom:16px"><b>How to track an item:</b> add it to <code>items</code> in <code>status.json</code> using its id (e.g. <code>kafka</code> or <code>ws3-t13</code>) with <code>stage</code>, <code>progress</code>, <code>target</code>, <code>next</code>, <code>blocker</code> and <code>updated</code>, then run <code>build.py</code>. Component pages and this board update together.</div>
<h2>Critical dates and constraints</h2>
<div class="grid c3">
<div class="card"><b>17 Mar 2027</b><p class="small muted">Adobe RT CDP licence renewal. RT CDP and the Adobe Web SDK must be decommissioned. {(DEADLINE - TODAY).days} days from this build.</p></div>
<div class="card"><b>4-month design phase</b><p class="small muted">All workstreams run in parallel. The start date is not recorded in the documents.</p></div>
<div class="card"><b>Holiday freeze</b><p class="small muted">Code and release freezes expected over Christmas. Dates TBC.</p></div></div>
<h2>Workstream roll-up</h2>
<div class="table-wrap"><table><thead><tr><th>Workstream</th><th>Components</th><th>Task files</th><th>Tasks with status</th></tr></thead><tbody>{"".join(ws_rows)}</tbody></table></div>
<p class="small muted">WS2, WS4 and WS5 have no task breakdown yet, so progress there can only be tracked at component level.</p>
<h2>Board</h2><div class="kanban">{"".join(cols_html)}</div>
{foot()}</div>"""
    write("status.html", page("Build status", body, "", "status"))


def norm(s):
    """File name without a leading number, ignoring case, spaces and underscores: '03_WS3_Event_Collection.md' ~ 'ws3 event collection.md'."""
    return re.sub(r"[\s_]+", " ", re.sub(r"^\d+[ ._-]+", "", s)).strip().lower()


def file_index():
    """ID -> (path, title) from the brain's Index/Files.csv, so [[EC-03]] references in notes can be shown as links."""
    out = {}
    f = os.path.join(ROOT, "Index", "Files.csv")
    if os.path.exists(f):
        with open(f, encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                if r.get("Status") == "active":
                    out[r["ID"]] = (r["Path"], r.get("Title") or os.path.splitext(r["Name"])[0])
                    for a in (r.get("Previous IDs") or "").split():
                        out.setdefault(a, (r["Path"], r.get("Title") or os.path.splitext(r["Name"])[0]))
    return out


FILE_INDEX = file_index()


def render_md(md, root, current_dir_rel=None):
    linkmap = {}
    for t in TASKS.values():
        linkmap[norm(t.base)] = "tasks/%s.html" % t.id
    for slug, _, path, _ in DOCS:
        linkmap[norm(os.path.basename(path))] = "reference/%s.html" % slug
    ws_by_name = {}
    for n, w in WS.items():
        ws_by_name[norm(w["name"])] = n
        ws_by_name["ws%s %s" % (n, norm(w["name"]))] = n
        linkmap[norm("%02d_WS%s_%s.md" % (int(n), n, w["name"].replace(" ", "_")))] = "workstreams/ws%s.html" % n  # the older file name

    def ref(m):  # [[EC-03]] -> a link when the target has a page on this site, otherwise its title
        hit = FILE_INDEX.get(m.group(1))
        if not hit:
            return m.group(0)
        path_, title = hit
        b = norm(os.path.basename(path_))
        if b in linkmap or b == "workstream overview.md":
            return "[%s](%s)" % (title, path_)
        return "%s (%s)" % (title, m.group(1))

    md = re.sub(r"\[\[([A-Z][A-Z0-9]{1,5}-\d+)\]\]", ref, md)

    def link_fn(url):
        if re.match(r"^(https?:|mailto:|#)", url):
            return url
        base, _, frag = url.partition("#")
        b = os.path.basename(base)
        if norm(b) == "workstream overview.md":  # every workstream has one: the folder in the link says which
            for seg in reversed(base.replace("\\", "/").split("/")[:-1]):
                n = ws_by_name.get(norm(seg))
                if n:
                    return root + "workstreams/ws%s.html" % n + ("#" + frag if frag else "")
        if norm(b) in linkmap:
            return root + linkmap[norm(b)] + ("#" + frag if frag else "")
        if b.endswith(".md") or b.endswith(".csv") or b.endswith(".png"):
            return "#"
        return url

    return mdconv.convert(md, link_fn)


def toc_html(heads):
    return "".join('<a class="l%d" href="#%s">%s</a>' % (l, i, esc(t)) for l, i, t in heads if l in (2, 3))


def build_workstreams():
    for n, w in WS.items():
        wn = int(n)
        md, summ = WS_DOCS[wn]
        body_md = md.split("\n", 1)[1] if "\n" in md else md
        content, heads = render_md(body_md, "../")
        comps = [c for c in COMPS.values() if wn in c.get("ws", [])]
        focus = {c["id"] for c in comps}
        svg = diagram.render(LAYOUT, team_name, lambda i: "../components/%s.html" % i, focus=focus, extra_class="nolabels")
        ts = sorted([t for t in TASKS.values() if t.ws == wn], key=lambda t: task_key(t.id))
        trows = "".join('<div class="t"><span class="id">T%d</span><span><a href="../tasks/%s.html">%s</a></span><span><span class="type-chip %s">%s</span>%s</span></div>' % (
            t.n, t.id, esc(t.title), t.type, t.type.replace("_", " "), (' <span class="small faint">Phase %s</span>' % t.phase) if t.phase else "") for t in ts)
        crow = " ".join('<a class="chip" href="../components/%s.html">%s</a>' % (c["id"], esc(c["name"])) for c in comps)
        tasks_block = ('<h2>Tasks (%d)</h2><div class="card tasklist">%s</div>' % (len(ts), trows)) if ts else '<h2>Tasks</h2><div class="empty-note">No task breakdown exists for this workstream yet. Add task files to a folder for this workstream to track them here.</div>'
        body = f"""<div class="page wide">
<div class="crumbs"><a href="../index.html">Solution overview</a> › Workstreams</div>
<div class="eyebrow" style="color:{w['colour']}">{w['short']}</div><h1>{esc(w['name'])}</h1>
<p class="lede">{esc(trim(summ, 600))}</p>
<div class="controls">{view_toggle()}<label><input type="checkbox" id="toggleLabels"> Arrow labels</label><label><input type="checkbox" id="toggleFit" checked> Fit to width</label></div>
<div class="diagram-shell"><div class="diagram-scroll fit">{svg}</div></div>
<p class="small muted">Highlighted: the {len(comps)} components this workstream touches.</p>
<div class="grid c2"><div><h2>Components</h2><p>{crow}</p></div><div>{tasks_block}</div></div>
<h2>Workstream document</h2>
<div class="doc-layout"><div class="doc">{content}</div><nav class="toc">{toc_html(heads)}</nav></div>
{foot()}</div>"""
        write("workstreams/ws%s.html" % n, page("%s %s" % (w["short"], w["name"]), body, "../", "ws", default_view="future"))
        SEARCH.append({"t": "%s %s" % (w["short"], w["name"]), "k": summ, "u": "workstreams/ws%s.html" % n, "c": "Workstream"})


def build_tasks():
    for t in TASKS.values():
        body_md = t.md.split("\n", 1)[1] if "\n" in t.md else t.md
        content, heads = render_md(body_md, "../")
        focus = set(t.components)
        mm = diagram.minimap(LAYOUT, focus, None, 300)
        comps = " ".join(comp_link(c, "../") for c in t.components)
        deps = " ".join('<a class="chip" href="../tasks/%s.html">%s T%d</a>' % (d, WS[str(TASKS[d].ws)]["short"], TASKS[d].n) for d in t.deps) or '<span class="muted small">None parsed</span>'
        blocks = " ".join('<a class="chip" href="../tasks/%s.html">%s T%d</a>' % (d, WS[str(TASKS[d].ws)]["short"], TASKS[d].n) for d in t.blocks) or '<span class="muted small">None</span>'
        dws = " ".join(wschip(n, "../") for n in sorted(t.dep_ws))
        phase = ' <span class="type-chip">Phase %s</span>' % t.phase if t.phase else ""
        qn = len(t.questions)
        body = f"""<div class="page">
<div class="crumbs"><a href="../index.html">Solution overview</a> › <a href="../workstreams/ws{t.ws}.html">{WS[str(t.ws)]['short']} {esc(WS[str(t.ws)]['name'])}</a> › Task {t.n}</div>
<div class="eyebrow">{WS[str(t.ws)]['short']} · Task {t.n}</div><h1>{esc(t.title)}</h1>
<p>{wschip(t.ws, '../')} <span class="type-chip {t.type}">{t.type.replace('_', ' ')}</span>{phase}</p>
<p class="lede">{esc(trim(t.summary, 420))}</p>
<div class="two-col"><div>
  <h2 style="margin-top:6px">Build status</h2><div class="card">{status_panel(t.id)}</div>
  <h2>Components this task touches</h2><p>{comps}</p>
  <div class="grid c2"><div><h3>Depends on</h3><p>{deps} {dws}</p></div><div><h3>Enables / blocks</h3><p>{blocks}</p></div></div>
  <p class="small muted">Dependencies are read from the Dependencies section of the task file; non-task dependencies (teams, access, sign-offs) are in the full text below. {qn} open question(s) listed in the task.</p>
</div><aside><h2 style="margin-top:6px">Where it touches the solution</h2><div class="minimap-box">{mm}</div></aside></div>
<h2>Task document</h2>
<div class="doc-layout"><div class="doc">{content}</div><nav class="toc">{toc_html(heads)}</nav></div>
{foot()}</div>"""
        write("tasks/%s.html" % t.id, page("%s T%d %s" % (WS[str(t.ws)]["short"], t.n, t.title), body, "../", "ws"))
        SEARCH.append({"t": "%s Task %d: %s" % (WS[str(t.ws)]["short"], t.n, t.title), "k": t.summary, "u": "tasks/%s.html" % t.id, "c": "Task · %s" % t.type.replace("_", " ")})

    # all tasks page
    rows = []
    for t in sorted(TASKS.values(), key=lambda t: task_key(t.id)):
        rows.append('<tr data-ws="%d" data-type="%s"><td>%s</td><td>T%d</td><td><a href="tasks/%s.html">%s</a></td><td><span class="type-chip %s">%s</span></td><td>%s</td><td class="small">%s</td><td class="small">%s</td></tr>' % (
            t.ws, t.type, wschip(t.ws, ""), t.n, t.id, esc(t.title), t.type, t.type.replace("_", " "), esc("Phase %s" % t.phase) if t.phase else "",
            ", ".join('%s T%d' % (WS[str(TASKS[d].ws)]["short"], TASKS[d].n) for d in t.deps) or "—", esc(stage_label(t.id))))
    wsopts = '<option value="">All workstreams</option>' + "".join('<option value="%s">%s</option>' % (n, w["short"]) for n, w in WS.items())
    typeopts = '<option value="">All types</option>' + "".join('<option value="%s">%s</option>' % (k, k.replace("_", " ")) for k in ["capability", "use_case", "discovery", "decision", "decommission"])
    body = f"""<div class="page wide"><h1>All tasks</h1>
<p class="lede">Task files in WS1 and WS3. <b>Capability</b> tasks build a pipe or platform; <b>use case</b> tasks own the data, filtering and cutover for one use case. WS2, WS4 and WS5 have no task files yet.</p>
<div class="filterbar" data-filter-table="#taskTable"><input type="search" placeholder="Filter tasks…"><select data-col="ws">{wsopts}</select><select data-col="type">{typeopts}</select></div>
<div class="table-wrap"><table id="taskTable"><thead><tr><th>WS</th><th>#</th><th>Task</th><th>Type</th><th>Phase</th><th>Depends on</th><th>Build stage</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>{foot()}</div>"""
    write("tasks.html", page("All tasks", body, "", "ws"))


def build_questions():
    rows = []
    for t in sorted(TASKS.values(), key=lambda t: task_key(t.id)):
        for q in t.questions:
            rows.append('<tr data-ws="%d" data-src="task"><td>%s</td><td><a href="tasks/%s.html">T%d %s</a></td><td>%s</td><td>%s</td></tr>' % (
                t.ws, wschip(t.ws, ""), t.id, t.n, esc(trim(t.title, 40)), esc(q), " ".join(comp_link(c, "") for c in t.components[:4])))
    for row in QUESTIONS_CSV:
        comps = csv_components(row)
        rows.append('<tr data-ws="" data-src="csv"><td><span class="faint small">Discovery</span></td><td class="small">%s</td><td>%s</td><td>%s</td></tr>' % (
            esc(row["Labels"]), esc(row["Summary"] + ": " + row["Description"]), " ".join(comp_link(c, "") for c in comps[:4])))
    wsopts = '<option value="">All workstreams</option>' + "".join('<option value="%s">%s</option>' % (n, w["short"]) for n, w in WS.items())
    body = f"""<div class="page wide"><h1>Open questions</h1>
<p class="lede">{len(rows)} questions gathered from the open-question sections of every task file and from <code>Discovery_Questions_Jira.csv</code>. Component links are inferred from the task or from keywords in the question. The questions about the <i>information itself</i> (missing owners, inconsistencies, proposed edits) are in <a href="reference/gaps.html">Information gaps &amp; proposed changes</a>.</p>
<div class="filterbar" data-filter-table="#qTable"><input type="search" placeholder="Filter questions…"><select data-col="ws">{wsopts}</select><select data-col="src"><option value="">All sources</option><option value="task">Task files</option><option value="csv">Discovery CSV</option></select></div>
<div class="table-wrap"><table id="qTable"><thead><tr><th>Workstream / source</th><th>Task / label</th><th>Question</th><th>Components</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>{foot()}</div>"""
    write("questions.html", page("Open questions", body, "", "questions"))


def build_reference():
    for slug, title, path, desc in DOCS:
        md = read(path)
        body_md = md.split("\n", 1)[1] if md.startswith("# ") else md
        content, heads = render_md(body_md, "../")
        body = f"""<div class="page wide"><div class="crumbs"><a href="../index.html">Solution overview</a> › Reference</div>
<div class="eyebrow">Reference · <code>{esc(path)}</code></div><h1>{esc(title)}</h1><p class="lede">{esc(desc)}</p>
<div class="doc-layout"><div class="doc">{content}</div><nav class="toc">{toc_html(heads)}</nav></div>{foot()}</div>"""
        write("reference/%s.html" % slug, page(title, body, "../", "ref"))
        SEARCH.append({"t": title, "k": desc, "u": "reference/%s.html" % slug, "c": "Reference"})
    if os.path.exists(GAPS_FILE):
        md = open(GAPS_FILE, encoding="utf-8").read()
        body_md = md.split("\n", 1)[1] if md.startswith("# ") else md
        content, heads = render_md(body_md, "../")
        body = f"""<div class="page wide"><div class="crumbs"><a href="../index.html">Solution overview</a> › Reference</div>
<div class="eyebrow">Reference · <code>Questions_and_Information_Gaps.md</code></div><h1>Information gaps &amp; proposed changes</h1>
<p class="lede">Questions that would improve the information behind this site, and changes proposed to the underlying files. Maintained as markdown next to the HTML.</p>
<div class="doc-layout"><div class="doc">{content}</div><nav class="toc">{toc_html(heads)}</nav></div>{foot()}</div>"""
        write("reference/gaps.html", page("Information gaps", body, "../", "ref"))
        SEARCH.append({"t": "Information gaps & proposed changes", "k": "questions owners inconsistencies", "u": "reference/gaps.html", "c": "Reference"})


def copy_assets():
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    for f in ("style.css", "app.js"):
        shutil.copy(os.path.join(HERE, "assets", f), os.path.join(OUT, "assets", f))


def main():
    # clean generated output (never touches _build or the gaps markdown)
    for d in ("components", "groups", "workstreams", "tasks", "reference", "assets"):
        shutil.rmtree(os.path.join(OUT, d), ignore_errors=True)
    for f in ("index.html", "integrations.html", "owners.html", "status.html", "questions.html", "tasks.html"):
        p = os.path.join(OUT, f)
        if os.path.exists(p):
            os.remove(p)
    copy_assets()
    build_components()
    build_groups()
    build_workstreams()
    build_tasks()
    build_integrations()
    build_owners()
    build_status()
    build_questions()
    build_reference()
    build_home()
    for t in TASKS.values():
        pass
    write("assets/search-index.js", "window.SEARCH_INDEX = %s;" % json.dumps(SEARCH, ensure_ascii=False))
    n = sum(len(fs) for _, _, fs in os.walk(OUT) if True)
    print("Built %s | components %d, tasks %d, edges %d, files under %s" % (TODAY, len(COMPS), len(TASKS), len(EDGES), OUT))


if __name__ == "__main__":
    main()
