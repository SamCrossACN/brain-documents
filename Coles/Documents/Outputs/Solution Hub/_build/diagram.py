"""Inline-SVG solution diagram, following Guidelines/Solution_Architecture_Diagrams.md.

Colour = scope status only. Icon = component type. Solid arrow = automated, dotted = manual.
Groups are neutral grey. Layout (x, y per component) comes from components.json.
"""
import html
import math
from collections import defaultdict

BOX_W, BOX_H = 200, 80
GROUP_PAD = dict(l=22, r=22, t=42, b=22)

STATUS = {
    "out_of_scope": dict(label="Out of scope", meaning="Exists, not part of this work", fill="#ffffff", stroke="#111111"),
    "future": dict(label="Future", meaning="Planned for a later phase", fill="#ece0f8", stroke="#7e57c2"),
    "new": dict(label="New", meaning="New component being introduced", fill="#d9e8fb", stroke="#1f6fd1"),
    "modify": dict(label="Modify", meaning="Existing component that will be changed", fill="#fde5c8", stroke="#e07b00"),
    "no_modification": dict(label="No modification", meaning="Existing component used as-is", fill="#d9f1de", stroke="#2e8b4a"),
    "decommission": dict(label="Decommission", meaning="Existing component to be retired", fill="#f9d6d6", stroke="#cc3b3b"),
}
STATUS_ORDER = ["out_of_scope", "future", "new", "modify", "no_modification", "decommission"]


def esc(s):
    return html.escape(str(s), quote=True)


def wrap(text, max_chars, max_lines):
    words, lines, cur = str(text).split(), [], ""
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) <= max_chars:
            cur = (cur + " " + w).strip()
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1][: max_chars - 1].rstrip() + "…"
    return lines


# ---------------------------------------------------------------- icons (flat, generic)
def icon_svg(kind, x, y, stroke, text=None):
    """18x18 icon with top-left at (x, y)."""
    s = 'fill="none" stroke="%s" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"' % stroke
    if kind == "database":
        return ('<g transform="translate(%d,%d)" %s><ellipse cx="9" cy="4" rx="6.5" ry="2.6"/>'
                '<path d="M2.5 4v10c0 1.5 2.9 2.6 6.5 2.6s6.5-1.1 6.5-2.6V4"/><path d="M2.5 9c0 1.5 2.9 2.6 6.5 2.6s6.5-1.1 6.5-2.6"/></g>') % (x, y, s)
    if kind == "api":
        return ('<g transform="translate(%d,%d)" %s><path d="M6 4 1.5 9 6 14"/><path d="M12 4l4.5 5L12 14"/><path d="M10.2 3 7.8 15"/></g>') % (x, y, s)
    if kind == "queue":
        return ('<g transform="translate(%d,%d)" %s><path d="M2 5h9M2 9h12M2 13h9"/><path d="M12 3.5l3 1.5-3 1.5"/><path d="M14.5 7.5l2 1.5-2 1.5" /></g>') % (x, y, s)
    if kind == "saas":
        return ('<g transform="translate(%d,%d)" %s><path d="M5 14.5h8a3.2 3.2 0 0 0 .6-6.3 4.6 4.6 0 0 0-8.9-.6A3.5 3.5 0 0 0 5 14.5z"/></g>') % (x, y, s)
    if kind == "user":
        return ('<g transform="translate(%d,%d)" %s><circle cx="9" cy="5.5" r="3"/><path d="M3 16c0-3.2 2.7-5 6-5s6 1.8 6 5"/></g>') % (x, y, s)
    if kind in ("file", "document", "csv", "xlsx", "json"):
        return ('<g transform="translate(%d,%d)" %s><path d="M4 1.8h7l3.5 3.5V16.2H4z"/><path d="M11 1.8v3.5h3.5"/><path d="M6.5 9h5M6.5 12h5"/></g>') % (x, y, s)
    if kind == "etl":
        return ('<g transform="translate(%d,%d)" %s><path d="M2 6h12M11 3l3 3-3 3"/><path d="M16 12H4M7 9l-3 3 3 3"/></g>') % (x, y, s)
    # tag + text
    t = esc((text or "TAG")[:4])
    return ('<g transform="translate(%d,%d)"><rect x="0" y="2.5" width="22" height="13" rx="3" fill="#fff" stroke="%s" stroke-width="1.2"/>'
            '<text x="11" y="12.2" text-anchor="middle" font-size="7.6" font-weight="700" fill="%s" font-family="inherit">%s</text></g>') % (x, y, stroke, stroke, t)


# ---------------------------------------------------------------- model helpers
class Layout:
    def __init__(self, components, groups, edges):
        self.components = {c["id"]: c for c in components}
        self.groups = {g["id"]: g for g in groups}
        self.edges = edges
        self.rects = {}
        for c in components:
            self.rects[c["id"]] = (c["x"], c["y"], BOX_W, BOX_H)
        self.group_rects = {}
        for g in groups:
            members = [c for c in components if c["group"] == g["id"]]
            if not members:
                continue
            x0 = min(c["x"] for c in members) - GROUP_PAD["l"]
            y0 = min(c["y"] for c in members) - GROUP_PAD["t"]
            x1 = max(c["x"] + BOX_W for c in members) + GROUP_PAD["r"]
            y1 = max(c["y"] + BOX_H for c in members) + GROUP_PAD["b"]
            self.group_rects[g["id"]] = (x0, y0, x1 - x0, y1 - y0)
            self.rects[g["id"]] = self.group_rects[g["id"]]
        xs = [r[0] + r[2] for r in self.rects.values()]
        ys = [r[1] + r[3] for r in self.rects.values()]
        self.width = max(xs) + 40
        self.height = max(ys) + 40
        self.routes = {}
        self._route_all()

    # --- routing -------------------------------------------------------
    def _sides(self, e):
        a, b = self.rects[e["from"]], self.rects[e["to"]]
        gap = 14
        if e.get("via"):
            return e.get("sides", ("auto", "auto"))
        if b[1] >= a[1] + a[3] + gap:
            return ("b", "t")
        if a[1] >= b[1] + b[3] + gap:
            return ("t", "b")
        if b[0] >= a[0] + a[2] + gap:
            return ("r", "l")
        if a[0] >= b[0] + b[2] + gap:
            return ("l", "r")
        return ("t", "t")

    def _route_all(self):
        # decide sides and spread anchors along each side
        attach = defaultdict(list)
        sides = {}
        for e in self.edges:
            s = self._sides(e)
            sides[e["id"]] = s
            a, b = self.rects[e["from"]], self.rects[e["to"]]
            acx, acy = a[0] + a[2] / 2, a[1] + a[3] / 2
            bcx, bcy = b[0] + b[2] / 2, b[1] + b[3] / 2
            attach[(e["from"], s[0])].append((e["id"], "from", bcx if s[0] in "tb" else bcy))
            attach[(e["to"], s[1])].append((e["id"], "to", acx if s[1] in "tb" else acy))
        anchor = {}
        for (bid, side), lst in attach.items():
            if side not in "tblr":
                continue
            lst.sort(key=lambda t: (t[2], t[0]))
            r = self.rects[bid]
            n = len(lst)
            for k, (eid, role, _) in enumerate(lst):
                frac = (k + 1) / (n + 1)
                if side in "tb":
                    span = r[2]
                    px = r[0] + span * (0.15 + 0.7 * frac)
                    py = r[1] if side == "t" else r[1] + r[3]
                else:
                    span = r[3]
                    py = r[1] + span * (0.15 + 0.7 * frac)
                    px = r[0] if side == "l" else r[0] + r[2]
                anchor[(eid, role)] = (px, py)
        self._astar_all(sides, anchor)

    # --- obstacle-avoiding orthogonal routing (A* on a 10px grid) -----------
    def _astar_all(self, sides, anchor):
        import heapq
        G = 10
        W, H = int(self.width // G) + 6, int(self.height // G) + 6
        blocked = set()
        margin = 10
        comp_rects = {cid: self.rects[cid] for cid in self.components}
        for cid, (x, y, w, h) in comp_rects.items():
            for cx in range(int((x - margin) // G), int((x + w + margin) // G) + 1):
                for cy in range(int((y - margin) // G), int((y + h + margin) // G) + 1):
                    px, py = cx * G, cy * G
                    if x - margin < px < x + w + margin and y - margin < py < y + h + margin:
                        blocked.add((cx, cy))
        occ_h, occ_v = set(), set()
        DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        out_dir = {"r": (1, 0), "l": (-1, 0), "b": (0, 1), "t": (0, -1)}
        order = sorted(range(len(self.edges)), key=lambda i: -self._span(self.edges[i]))
        for idx in order:
            e = self.edges[idx]
            s = sides[e["id"]]
            p0, p1 = anchor.get((e["id"], "from")), anchor.get((e["id"], "to"))
            if e.get("via") or p0 is None or p1 is None:
                pts = [p0 or tuple(e["via"][0])] + [tuple(p) for p in e.get("via", [])] + [p1 or tuple(e["via"][-1])]
                self.routes[e["id"]] = _dedupe(pts)
                continue

            def stub(p, side):
                dx, dy = out_dir[side]
                if dx > 0:
                    sx = math.ceil((p[0] + margin) / G) * G
                    return (sx, round(p[1] / G) * G)
                if dx < 0:
                    sx = math.floor((p[0] - margin) / G) * G
                    return (sx, round(p[1] / G) * G)
                sy = (math.ceil((p[1] + margin) / G) * G) if dy > 0 else (math.floor((p[1] - margin) / G) * G)
                return (round(p[0] / G) * G, sy)

            a0 = (round(p0[0] / G) * G, round(p0[1] / G) * G) if s[0] in "tb" else (p0[0], round(p0[1] / G) * G)
            a1 = (round(p1[0] / G) * G, round(p1[1] / G) * G) if s[1] in "tb" else (p1[0], round(p1[1] / G) * G)
            if s[0] in "tb":
                a0 = (a0[0], p0[1])
            if s[1] in "tb":
                a1 = (a1[0], p1[1])
            st0, st1 = stub(a0, s[0]), stub(a1, s[1])
            start = (int(st0[0] // G), int(st0[1] // G))
            goal = (int(st1[0] // G), int(st1[1] // G))
            TURN, OCC, CROSS = 14, 7, 5
            dist = {}
            heap = [(0, 0, start, -1)]
            prev = {}
            found = None
            best = {}
            cnt = 0
            while heap:
                f, g, cell, d = heapq.heappop(heap)
                key = (cell, d)
                if key in best and best[key] <= g:
                    continue
                best[key] = g
                if cell == goal:
                    found = key
                    break
                cnt += 1
                if cnt > 120000:
                    break
                for nd, (dx, dy) in enumerate(DIRS):
                    nx, ny = cell[0] + dx, cell[1] + dy
                    if not (0 <= nx < W and 0 <= ny < H):
                        continue
                    nc = (nx, ny)
                    if nc in blocked and nc != goal and nc != start:
                        continue
                    c = 1
                    if d != -1 and nd != d:
                        c += TURN
                    horiz = dx != 0
                    if horiz and nc in occ_h:
                        c += OCC
                    elif (not horiz) and nc in occ_v:
                        c += OCC
                    elif horiz and nc in occ_v:
                        c += CROSS
                    elif (not horiz) and nc in occ_h:
                        c += CROSS
                    ng = g + c
                    nk = (nc, nd)
                    if nk in best and best[nk] <= ng:
                        continue
                    prev[nk] = key
                    hh = abs(nx - goal[0]) + abs(ny - goal[1])
                    heapq.heappush(heap, (ng + hh, ng, nc, nd))
            if not found:
                self.routes[e["id"]] = self._fallback(e, s, a0, a1)
                continue
            cells = []
            k = found
            while True:
                cells.append(k[0])
                if k not in prev:
                    break
                k = prev[k]
            cells.reverse()
            pts = [(c[0] * G, c[1] * G) for c in cells]
            # mark occupancy
            for i in range(len(cells) - 1):
                if cells[i][1] == cells[i + 1][1]:
                    occ_h.add(cells[i]); occ_h.add(cells[i + 1])
                else:
                    occ_v.add(cells[i]); occ_v.add(cells[i + 1])
            full = [a0] + ([st0] if st0 != a0 else []) + pts + ([st1] if st1 != pts[-1] else []) + [a1]
            self.routes[e["id"]] = _dedupe(_orthogonalise(full))

    def _span(self, e):
        a, b = self.rects[e["from"]], self.rects[e["to"]]
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def _fallback(self, e, s, p0, p1):
        if s in (("b", "t"), ("t", "b")):
            my = (p0[1] + p1[1]) / 2
            return _dedupe([p0, (p0[0], my), (p1[0], my), p1])
        mx = (p0[0] + p1[0]) / 2
        return _dedupe([p0, (mx, p0[1]), (mx, p1[1]), p1])

    def neighbours(self, cid, views=("current", "future")):
        ids = set()
        for e in self.edges:
            if not set(e["views"]) & set(views):
                continue
            if e["from"] == cid:
                ids.add(e["to"])
            if e["to"] == cid:
                ids.add(e["from"])
        out = set()
        for i in ids:
            if i in self.groups:
                out.update(c for c in self.components if self.components[c]["group"] == i)
            else:
                out.add(i)
        return out


def _orthogonalise(pts):
    out = [pts[0]]
    for p in pts[1:]:
        q = out[-1]
        if abs(p[0] - q[0]) > 0.5 and abs(p[1] - q[1]) > 0.5:
            out.append((p[0], q[1]))
        out.append(p)
    return out


def _dedupe(pts):
    out = [pts[0]]
    for p in pts[1:]:
        if abs(p[0] - out[-1][0]) < 0.5 and abs(p[1] - out[-1][1]) < 0.5:
            continue
        out.append(p)
    # drop collinear middle points
    res = [out[0]]
    for i in range(1, len(out) - 1):
        a, b, c = res[-1], out[i], out[i + 1]
        if (abs(a[0] - b[0]) < 0.5 and abs(b[0] - c[0]) < 0.5) or (abs(a[1] - b[1]) < 0.5 and abs(b[1] - c[1]) < 0.5):
            continue
        res.append(b)
    res.append(out[-1])
    return res


def path_d(pts, r=9):
    if len(pts) < 2:
        return ""
    d = "M%.1f %.1f" % pts[0]
    for i in range(1, len(pts) - 1):
        p, c, n = pts[i - 1], pts[i], pts[i + 1]
        l1 = math.hypot(c[0] - p[0], c[1] - p[1])
        l2 = math.hypot(n[0] - c[0], n[1] - c[1])
        rr = min(r, l1 / 2, l2 / 2)
        if rr < 1:
            d += " L%.1f %.1f" % c
            continue
        ax, ay = c[0] + (p[0] - c[0]) * rr / l1, c[1] + (p[1] - c[1]) * rr / l1
        bx, by = c[0] + (n[0] - c[0]) * rr / l2, c[1] + (n[1] - c[1]) * rr / l2
        d += " L%.1f %.1f Q%.1f %.1f %.1f %.1f" % (ax, ay, c[0], c[1], bx, by)
    d += " L%.1f %.1f" % pts[-1]
    return d


def label_pos(pts):
    best, bl = None, -1
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        ln = abs(a[0] - b[0]) + abs(a[1] - b[1])
        if ln > bl:
            bl, best = ln, (a, b)
    a, b = best
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, abs(a[0] - b[0]) >= abs(a[1] - b[1]))


# ---------------------------------------------------------------- rendering
def render(layout, team_name, href_fn, focus=None, crop=None, extra_class="", show_legend=False, link_nodes=True):
    """Return an <svg> string.

    focus: set of component ids to emphasise (others dimmed). crop: (x, y, w, h) viewBox.
    """
    L = layout
    focus = set(focus or [])
    vb = crop or (0, 0, L.width, L.height)
    out = []
    out.append('<svg class="diagram %s" xmlns="http://www.w3.org/2000/svg" viewBox="%.0f %.0f %.0f %.0f" '
               'preserveAspectRatio="xMidYMin meet" role="img" aria-label="Solution architecture diagram">' % (extra_class, *vb))
    # groups
    for g in L.groups.values():
        r = L.group_rects.get(g["id"])
        if not r:
            continue
        cls = "group g-%s" % g["kind"]
        out.append('<g class="%s" data-id="%s" data-ws="%s">' % (cls, g["id"], " ".join(map(str, g.get("ws", [])))))
        out.append('<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" rx="12"/>' % r)
        out.append('<text x="%.0f" y="%.0f" class="gtitle">%s</text>' % (r[0] + 14, r[1] + 22, esc(g["name"])))
        out.append("</g>")

    # edges (under nodes)
    out.append('<g class="edges">')
    for e in L.edges:
        pts = L.routes[e["id"]]
        classes = ["edge", e["kind"]]
        if "current" in e["views"]:
            classes.append("vc")
        if "future" in e["views"]:
            classes.append("vf")
        if e.get("ghost") and "future" not in e["views"]:
            classes.append("ghost")
        if e.get("inferred"):
            classes.append("inferred")
        involved = set()
        for end in (e["from"], e["to"]):
            if end in L.groups:
                involved.update(c for c in L.components if L.components[c]["group"] == end)
            else:
                involved.add(end)
        if focus:
            if e["from"] in focus or e["to"] in focus or (focus & involved and False):
                classes.append("hi")
            else:
                classes.append("lo")
        d = path_d(pts)
        lx, ly, horiz = label_pos(pts)
        lab = e["label"]
        tw = len(lab) * 5.5 + 10
        marker_start = ' marker-start="url(#ah)"' if e.get("both") else ""
        out.append('<g class="%s" data-id="%s" data-from="%s" data-to="%s" data-kind="%s">' % (" ".join(classes), e["id"], e["from"], e["to"], e["kind"]))
        out.append('<path class="hit" d="%s"/>' % d)
        out.append('<path class="line" d="%s" marker-end="url(#ah)"%s/>' % (d, marker_start))
        out.append('<g class="elabel" transform="translate(%.1f,%.1f)"><rect x="%.1f" y="-8" width="%.1f" height="15" rx="7"/><text text-anchor="middle" y="3.5">%s</text></g>'
                   % (lx, ly, -tw / 2, tw, esc(lab)))
        out.append("<title>%s: %s → %s. %s</title>" % (esc(e["id"]), esc(_nm(L, e["from"])), esc(_nm(L, e["to"])), esc(lab)))
        out.append("</g>")
    out.append("</g>")

    # nodes
    for c in L.components.values():
        st = STATUS[c["status"]]
        x, y = c["x"], c["y"]
        owner = team_name(c.get("owner")) if c.get("owner") else "Owner TBC"
        classes = ["node", "st-%s" % c["status"]]
        if not c.get("exists_now", True):
            classes.append("absent")
        if focus:
            classes.append("focus" if c["id"] in focus else "dim")
        attrs = ('data-id="%s" data-status="%s" data-owner="%s" data-support="%s" data-ws="%s" data-group="%s" data-name="%s" data-owner-name="%s"'
                 % (c["id"], c["status"], c.get("owner") or "tbc", " ".join(c.get("support", [])), " ".join(map(str, c.get("ws", []))),
                    c["group"], esc(c["name"]), esc(owner)))
        parts = ['<g class="%s" %s tabindex="0">' % (" ".join(classes), attrs)]
        if link_nodes:
            parts.insert(0, '<a href="%s" aria-label="%s">' % (esc(href_fn(c["id"])), esc(c["name"])))
        parts.append('<rect class="box" x="%d" y="%d" width="%d" height="%d" rx="10" fill="%s" stroke="%s" stroke-width="1.6"/>' % (x, y, BOX_W, BOX_H, st["fill"], st["stroke"]))
        name_lines = wrap(c["name"], 20, 2)
        sub_lines = wrap(c.get("sub", ""), 31, 2) if c.get("sub") else []
        ty = y + 22
        for ln in name_lines:
            parts.append('<text class="nm" x="%d" y="%d">%s</text>' % (x + 12, ty, esc(ln)))
            ty += 16
        ty += 1
        for ln in sub_lines:
            parts.append('<text class="sb" x="%d" y="%d">%s</text>' % (x + 12, ty, esc(ln)))
            ty += 13
        parts.append(icon_svg(c.get("type", "tag"), x + BOX_W - 30, y + 8, st["stroke"], c.get("icon_text")))
        if not c.get("owner"):
            parts.append('<text class="tbc" x="%d" y="%d">owner TBC</text>' % (x + BOX_W - 10, y + BOX_H - 7))
        if link_nodes:
            parts.append("</g></a>")
        else:
            parts.append("</g>")
        out.append("".join(parts))

    out.append("</svg>")
    return "".join(out)


def _nm(L, i):
    if i in L.components:
        return L.components[i]["name"]
    return L.groups[i]["name"]


def minimap(layout, focus, crop=None, width=260):
    L = layout
    scale = width / L.width
    h = L.height * scale
    o = ['<svg class="minimap" viewBox="0 0 %.0f %.0f" width="%d" height="%.0f" role="img" aria-label="Location in the overall solution">' % (L.width, L.height, width, h)]
    o.append('<rect width="%.0f" height="%.0f" fill="#fff"/>' % (L.width, L.height))
    for gid, r in L.group_rects.items():
        o.append('<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" rx="14" fill="#f1f3f5" stroke="#c4ccd4" stroke-width="3"/>' % r)
    for c in L.components.values():
        st = STATUS[c["status"]]
        is_f = c["id"] in focus
        o.append('<rect x="%d" y="%d" width="%d" height="%d" rx="8" fill="%s" stroke="%s" stroke-width="%d"/>' %
                 (c["x"], c["y"], BOX_W, BOX_H, st["fill"], "#d11" if is_f else st["stroke"], 12 if is_f else 3))
    for c in L.components.values():
        if c["id"] in focus:
            cx, cy = c["x"] + BOX_W / 2, c["y"] + BOX_H / 2
            o.append('<circle cx="%.0f" cy="%.0f" r="70" fill="none" stroke="#d11" stroke-width="10"/>' % (cx, cy))
    if crop:
        o.append('<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" fill="none" stroke="#1f5fa8" stroke-width="8" stroke-dasharray="30 18"/>' % crop)
    o.append("</svg>")
    return "".join(o)


def defs_svg():
    return ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
            '<marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="#52606d"/></marker>'
            '</defs></svg>')


def legend_html():
    items = ['<span class="lg"><span class="sw" style="background:%s;border-color:%s"></span>%s<small>%s</small></span>' %
             (STATUS[k]["fill"], STATUS[k]["stroke"], STATUS[k]["label"], STATUS[k]["meaning"]) for k in STATUS_ORDER]
    lines = ('<span class="lg"><svg width="38" height="10"><path d="M2 5H34" stroke="#52606d" stroke-width="1.8" marker-end="url(#ah)"/></svg>Automated flow</span>'
             '<span class="lg"><svg width="38" height="10"><path d="M2 5H34" stroke="#52606d" stroke-width="2" stroke-dasharray="1.5 5" stroke-linecap="round"/></svg>Manual intervention</span>')
    return '<div class="legend">%s%s</div>' % ("".join(items), lines)


# ---------------------------------------------------------------- neighbourhood ("star") diagram
def render_star(L, cid, team_name, href_fn):
    """Focus component in the centre, inbound neighbours left, outbound right. Same classes as the master diagram
    so the current/target view toggle and hover highlighting work."""
    BW, BH, ROW = 210, 66, 92
    mine = L.components[cid]
    ins, outs = {}, {}   # neighbour id -> list of edges
    for e in L.edges:
        a, b = e["from"], e["to"]
        a_is = a == cid or (a in L.groups and L.components[cid]["group"] == a)
        b_is = b == cid or (b in L.groups and L.components[cid]["group"] == b)
        if a_is and not b_is:
            outs.setdefault(b, []).append(e)
        elif b_is and not a_is:
            ins.setdefault(a, []).append(e)
    # neighbours that are both: keep on the side with more edges, edges drawn either way
    left = list(ins.keys())
    right = [k for k in outs.keys() if k not in ins]
    both = [k for k in outs.keys() if k in ins]
    n = max(len(left), len(right), 1)
    H = max(n * ROW + 30, 190)
    W = 1000
    cx = (W - BW) / 2
    cy = (H - BH) / 2
    pos = {}
    for i, k in enumerate(sorted(left, key=lambda k: _sortkey(L, k))):
        pos[k] = (20, 20 + i * ROW + (H - 30 - len(left) * ROW) / 2)
    for i, k in enumerate(sorted(right, key=lambda k: _sortkey(L, k))):
        pos[k] = (W - BW - 20, 20 + i * ROW + (H - 30 - len(right) * ROW) / 2)

    def box(i, x, y, focus=False):
        if i in L.components:
            c = L.components[i]
            st = STATUS[c["status"]]
            nm, sub, fill, stroke, status = c["name"], c.get("sub", ""), st["fill"], st["stroke"], c["status"]
            absent = not c.get("exists_now", True)
            owner = team_name(c.get("owner")) if c.get("owner") else "Owner TBC"
            data = 'data-id="%s" data-status="%s" data-group="%s" data-name="%s" data-owner-name="%s"' % (i, status, c["group"], esc(nm), esc(owner))
            href = href_fn(i)
            kind = c.get("type", "tag")
            itext = c.get("icon_text")
        else:
            g = L.groups[i]
            nm, sub, fill, stroke, status = g["name"], "all components in this group", "#f1f3f5", "#8996a3", "group"
            absent = False
            data = 'data-id="%s" data-status="group" data-group="%s" data-name="%s" data-owner-name="-"' % (i, i, esc(nm))
            href = None
            kind, itext = None, None
        cls = "node st-%s%s%s" % (status, " absent" if absent else "", " focus" if focus else "")
        o = ['<g class="%s" %s>' % (cls, data)]
        if href:
            o.insert(0, '<a href="%s">' % esc(href))
        o.append('<rect class="box" x="%.0f" y="%.0f" width="%d" height="%d" rx="10" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (
            x, y, BW, BH, fill, stroke, "2.6" if focus else "1.6", ' stroke-dasharray="6 4"' if status == "group" else ""))
        ty = y + 22
        for ln in wrap(nm, 25, 2):
            o.append('<text class="nm" x="%.0f" y="%.0f">%s</text>' % (x + 12, ty, esc(ln)))
            ty += 16
        for ln in wrap(sub, 32, 1):
            o.append('<text class="sb" x="%.0f" y="%.0f">%s</text>' % (x + 12, ty + 1, esc(ln)))
        if kind:
            o.append(icon_svg(kind, x + BW - 30, y + 8, stroke, itext))
        o.append("</g>")
        if href:
            o.append("</a>")
        return "".join(o)

    parts = ['<svg class="diagram star" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" aria-label="Components connected to %s">' % (W, H, esc(mine["name"]))]
    # edges first
    def edge_path(x0, y0, x1, y1):
        mx = (x0 + x1) / 2
        return "M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f" % (x0, y0, mx, y0, mx, y1, x1, y1)

    def draw(e, other, incoming, k, total):
        ox, oy = pos.get(other, (20, 20))
        if other in both and other not in pos:
            ox, oy = pos[other] if other in pos else (20, 20)
        off = (k - (total - 1) / 2) * 16
        if incoming:
            if ox < cx:
                x0, y0, x1, y1 = ox + BW, oy + BH / 2 + off, cx, cy + BH / 2 + off
            else:
                x0, y0, x1, y1 = ox, oy + BH / 2 + off, cx + BW, cy + BH / 2 + off
        else:
            if ox > cx:
                x0, y0, x1, y1 = cx + BW, cy + BH / 2 + off, ox, oy + BH / 2 + off
            else:
                x0, y0, x1, y1 = cx, cy + BH / 2 + off, ox + BW, oy + BH / 2 + off
        d = edge_path(x0, y0, x1, y1)
        classes = ["edge", e["kind"]]
        if "current" in e["views"]:
            classes.append("vc")
        if "future" in e["views"]:
            classes.append("vf")
        if e.get("ghost") and "future" not in e["views"]:
            classes.append("ghost")
        if e.get("inferred"):
            classes.append("inferred")
        t = 0.7 if not incoming else 0.3
        if x1 < x0:
            t = 1 - t
        sm = 3 * t * t - 2 * t * t * t
        lx, ly = x0 + (x1 - x0) * t, y0 + (y1 - y0) * sm
        lab = e["label"]
        tw = len(lab) * 5.5 + 10
        both_attr = ' marker-start="url(#ah)"' if e.get("both") else ""
        return ('<g class="%s" data-id="%s" data-from="%s" data-to="%s"><path class="hit" d="%s"/><path class="line" d="%s" marker-end="url(#ah)"%s/>'
                '<g class="elabel" transform="translate(%.1f,%.1f)"><rect x="%.1f" y="-8" width="%.1f" height="15" rx="7"/><text text-anchor="middle" y="3.5">%s</text></g></g>'
                % (" ".join(classes), e["id"], e["from"], e["to"], d, d, both_attr, lx, ly, -tw / 2, tw, esc(lab)))

    # neighbours that appear on both sides sit on the left; outbound edges drawn back to them
    for k, lst in ins.items():
        for j, e in enumerate(lst):
            parts.append(draw(e, k, True, j, len(lst)))
    for k, lst in outs.items():
        if k in both:
            for j, e in enumerate(lst):
                parts.append(draw(e, k, False, j + len(ins[k]), len(lst) + len(ins[k])))
        else:
            for j, e in enumerate(lst):
                parts.append(draw(e, k, False, j, len(lst)))
    parts.append(box(cid, cx, cy, True))
    for k, (x, y) in pos.items():
        parts.append(box(k, x, y))
    if not pos:
        parts.append('<text x="%d" y="%d" text-anchor="middle" font-size="13" fill="#7b8794">No data flows recorded for this component yet.</text>' % (W / 2, H - 14))
    parts.append("</svg>")
    return "".join(parts)


def _sortkey(L, k):
    r = L.rects.get(k, (0, 0, 0, 0))
    return (round(r[1] / 120), r[0])
