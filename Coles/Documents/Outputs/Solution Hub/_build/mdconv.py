"""Small, dependency-free Markdown to HTML converter.

Covers what the project documents use: headings, paragraphs, bullet and numbered lists
(nested), tables, fenced code blocks, block quotes, horizontal rules, bold, italic,
inline code and links. Not a general-purpose converter.
"""
import html
import re

_slug_re = re.compile(r"[^a-z0-9]+")
_STATUS = re.compile(r'<span data-status="(grey|purple|blue|red|yellow|green)"( data-subtle(?:="[^"]*")?)?>([^<]*)</span>')


def slugify(text):
    return _slug_re.sub("-", text.lower()).strip("-") or "section"


def inline(text, link_fn=None):
    """Convert inline markdown to HTML."""
    # Protect code spans first
    codes = []

    def _code(m):
        codes.append(html.escape(m.group(1)))
        return "\x00C%d\x00" % (len(codes) - 1)

    text = re.sub(r"`([^`]+)`", _code, text)
    statuses = []

    def _status(m):
        statuses.append((m.group(1), bool(m.group(2)), m.group(3)))
        return "\x00S%d\x00" % (len(statuses) - 1)

    text = _STATUS.sub(_status, text)
    text = html.escape(text, quote=False)

    def _link(m):
        label, url = m.group(1), m.group(2).strip()
        url = re.sub(r'\s+"[^"]*"$', "", url)  # optional "title"
        if url.startswith("&lt;") and url.endswith("&gt;"):  # <url with spaces>
            url = url[4:-4]
        url = html.unescape(url)
        if link_fn:
            url = link_fn(url)
        ext = ' target="_blank" rel="noopener"' if re.match(r"https?://", url) else ""
        return '<a href="%s"%s>%s</a>' % (html.escape(url, quote=True), ext, label)

    text = re.sub(r"\[([^\]]+)\]\(([^)\n]+)\)", _link, text)  # urls may contain spaces (names like "03 Event Collection.md")
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(r"(?<![\w_])_([^_\n]+)_(?![\w_])", r"<em>\1</em>", text)
    text = re.sub(r"\x00C(\d+)\x00", lambda m: "<code>%s</code>" % codes[int(m.group(1))], text)
    text = re.sub(r"\x00S(\d+)\x00", lambda m: '<span class="status s-%s%s">%s</span>' % (statuses[int(m.group(1))][0], " sub" if statuses[int(m.group(1))][1] else "", html.escape(html.unescape(statuses[int(m.group(1))][2]))), text)
    return text


_li_re = re.compile(r"^(\s*)([*+-]|\d+[.)])\s+(.*)$")
_table_sep_re = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")


def _split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|") and not line.endswith("\\|"):
        line = line[:-1]
    cells, cur, in_code = [], "", False
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == "`":
            in_code = not in_code
        if ch == "\\" and i + 1 < len(line) and line[i + 1] == "|":
            cur += "|"
            i += 2
            continue
        if ch == "|" and not in_code:
            cells.append(cur.strip())
            cur = ""
        else:
            cur += ch
        i += 1
    cells.append(cur.strip())
    return cells


def _render_list(items, link_fn):
    """items: list of (indent, ordered, text). Returns html for a nested list."""
    out = []

    def build(pos, base):
        ordered = items[pos][1]
        tag = "ol" if ordered else "ul"
        res = ["<%s>" % tag]
        while pos < len(items) and items[pos][0] >= base:
            indent, _, text = items[pos]
            li = "<li>%s" % inline(text, link_fn)
            pos += 1
            if pos < len(items) and items[pos][0] > indent:
                sub, pos = build(pos, items[pos][0])
                li += sub
            li += "</li>"
            res.append(li)
        res.append("</%s>" % tag)
        return "".join(res), pos

    html_out, _ = build(0, items[0][0])
    return html_out


def _convert_core(md, link_fn=None, heading_offset=0):
    """Return (html, headings) where headings is a list of (level, id, text)."""
    lines = md.replace("\r\n", "\n").split("\n")
    out, headings = [], []
    used_ids = {}
    i, n = 0, len(lines)

    def heading_id(text):
        base = slugify(re.sub(r"[`*_]", "", text))
        k = used_ids.get(base, 0)
        used_ids[base] = k + 1
        return base if k == 0 else "%s-%d" % (base, k + 1)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Fenced code
        if stripped.startswith("```"):
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            out.append("<pre><code>%s</code></pre>" % html.escape("\n".join(buf)))
            continue

        # Heading
        m = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)
        if m:
            level = min(6, len(m.group(1)) + heading_offset)
            text = m.group(2)
            hid = heading_id(text)
            headings.append((level, hid, re.sub(r"[`*]", "", text)))
            out.append('<h%d id="%s">%s</h%d>' % (level, hid, inline(text, link_fn), level))
            i += 1
            continue

        # Horizontal rule
        if re.match(r"^\s*([-*_])\s*(\1\s*){2,}$", line):
            out.append("<hr>")
            i += 1
            continue

        # Table
        if "|" in line and i + 1 < n and _table_sep_re.match(lines[i + 1]) and "|" in lines[i + 1]:
            header = _split_row(line)
            i += 2
            rows = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                rows.append(_split_row(lines[i]))
                i += 1
            t = ['<div class="table-wrap"><table><thead><tr>']
            t += ["<th>%s</th>" % inline(c, link_fn) for c in header]
            t.append("</tr></thead><tbody>")
            for r in rows:
                r = (r + [""] * len(header))[: len(header)]
                t.append("<tr>" + "".join("<td>%s</td>" % inline(c, link_fn) for c in r) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t))
            continue

        # Block quote
        if stripped.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            inner, _ = _convert_core("\n".join(buf), link_fn, heading_offset)
            out.append("<blockquote>%s</blockquote>" % inner)
            continue

        # List
        if _li_re.match(line):
            items = []
            while i < n:
                lm = _li_re.match(lines[i])
                if lm:
                    indent = len(lm.group(1).replace("\t", "    "))
                    items.append([indent, lm.group(2)[0].isdigit(), lm.group(3)])
                    i += 1
                elif lines[i].strip() == "":
                    # blank line: continue the list only if the next non-blank is a list item or indented text
                    j = i + 1
                    while j < n and lines[j].strip() == "":
                        j += 1
                    if j < n and (_li_re.match(lines[j]) or lines[j].startswith("  ")) and not lines[j].lstrip().startswith("```"):
                        i = j
                    else:
                        break
                elif lines[i].startswith("  ") and items and not lines[i].lstrip().startswith(("```", "|", "#", ">")):
                    items[-1][2] += " " + lines[i].strip()
                    i += 1
                else:
                    break
            # normalise indents to levels
            levels = sorted({it[0] for it in items})
            lvl = {v: k for k, v in enumerate(levels)}
            norm = [(lvl[it[0]], it[1], it[2]) for it in items]
            out.append(_render_list(norm, link_fn))
            continue

        # Paragraph
        buf = [stripped]
        i += 1
        while i < n and lines[i].strip() and not re.match(r"^(#{1,6}\s|```|>|\s*([*+-]|\d+[.)])\s)", lines[i]) and not ("|" in lines[i] and i + 1 < n and _table_sep_re.match(lines[i + 1])):
            buf.append(lines[i].strip())
            i += 1
        out.append("<p>%s</p>" % inline(" ".join(buf), link_fn))

    return "\n".join(out), headings


# ---- Confluence-style macros the notes can contain ----
# <details><summary>Title</summary> ... </details>  -> a collapsible section (the content between is ordinary Markdown)
# <table>...</table>                                -> a table with merged cells / sizes (sanitised: only table tags and a few inline ones)
from html.parser import HTMLParser

_OK_TAGS = {"table", "thead", "tbody", "tfoot", "tr", "th", "td", "caption", "colgroup", "col", "br", "strong", "b", "em", "i", "u", "s", "del", "code", "a", "span", "sup", "sub", "p", "ul", "ol", "li", "blockquote", "details", "summary", "input"}
_OK_ATTRS = {"colspan", "rowspan", "align", "valign", "width", "style", "href", "title", "data-status", "data-subtle", "open", "checked"}


class _SafeTable(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []

    def handle_starttag(self, tag, attrs):
        if tag not in _OK_TAGS:
            return
        a = dict(attrs)
        if tag == "span" and a.get("data-status") in ("grey", "purple", "blue", "red", "yellow", "green"):
            self.out.append('<span class="status s-%s%s">' % (a["data-status"], " sub" if "data-subtle" in a else ""))
            return
        if tag == "input":  # task checkboxes inside cells: shown, not clickable
            if a.get("type") == "checkbox":
                self.out.append('<input type="checkbox" disabled%s>' % (" checked" if "checked" in a else ""))
            return
        parts = []
        for k, v in attrs:
            if k not in _OK_ATTRS:
                continue
            if v is None:
                if k == "open":
                    parts.append(" open")
                continue
            if k == "href" and not re.match(r"^(https?:|mailto:|#|[\w./%-]+$)", v):
                continue
            if k == "style":
                v = ";".join(x for x in v.split(";") if re.match(r"^\s*(width|height|min-width|text-align)\s*:\s*[\w.%\s-]+$", x))
                if not v:
                    continue
            parts.append(' %s="%s"' % (k, html.escape(v, quote=True)))
        self.out.append("<%s%s>" % (tag, "".join(parts)))

    def handle_endtag(self, tag):
        if tag in _OK_TAGS:
            self.out.append("</%s>" % tag)

    def handle_data(self, data):
        self.out.append(html.escape(data, quote=False))


def _safe_table(raw):
    p = _SafeTable()
    p.feed(raw)
    return '<div class="table-wrap">%s</div>' % "".join(p.out)


def _protect_macros(md, store):
    lines = md.replace("\r\n", "\n").split("\n")
    out, i = [], 0

    def ph(h):
        store.append(h)
        return "XXRAWHTML%dXX" % (len(store) - 1)

    while i < len(lines):
        ln = lines[i]
        m = re.match(r"^\s*<details(?:\s[^>]*)?>\s*(?:<summary[^>]*>(.*?)</summary>)?\s*$", ln)
        if m:
            title, j = m.group(1), i + 1
            if title is None and j < len(lines):
                m2 = re.match(r"^\s*<summary[^>]*>(.*?)</summary>\s*$", lines[j])
                if m2:
                    title, j = m2.group(1), j + 1
            out += ["", ph("<details><summary>%s</summary>" % html.escape(re.sub(r"<[^>]+>", "", html.unescape(title or "Details")))), ""]
            i = j
            continue
        if re.match(r"^\s*</details>\s*$", ln):
            out += ["", ph("</details>"), ""]
            i += 1
            continue
        if re.match(r"^\s*<table[\s>]", ln):
            j, buf = i, []
            while j < len(lines):
                buf.append(lines[j])
                if "</table>" in lines[j].lower():
                    break
                j += 1
            out += ["", ph(_safe_table("\n".join(buf))), ""]
            i = j + 1
            continue
        out.append(ln)
        i += 1
    return "\n".join(out)


def convert(md, link_fn=None, heading_offset=0):
    store = []
    md = _protect_macros(md, store)
    html_, heads = _convert_core(md, link_fn, heading_offset)
    if store:
        html_ = re.sub(r"<p>\s*XXRAWHTML(\d+)XX\s*</p>", lambda m: store[int(m.group(1))], html_)
        html_ = re.sub(r"XXRAWHTML(\d+)XX", lambda m: store[int(m.group(1))], html_)
    return html_, heads
