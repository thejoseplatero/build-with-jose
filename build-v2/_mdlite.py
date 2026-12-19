"""Tiny markdown to HTML, enough for Job OS memory files. Plus redaction.

Redaction blacks out anything that names the real company behind the
sample job post. The words stay in the source files; only the page hides
them, the same way the /decode sample does.
"""
import re, html as H

# Real company and the details that identify it. Order matters: longest first.
REDACT = [
    r"Caseware Working Papers", r"Caseware's", r"Caseware", r"CaseWare", r"caseware",
    r"Hg Capital", r"351 King St E", r"Domain Platform",
    # every other real company the /aim run named
    r"Thomson Reuters", r"Wolters Kluwer", r"MindBridge", r"Prophix", r"Blue J", r"Optro", r"AuditBoard",
    r"DataSnipper", r"Xero", r"Fieldguide", r"Wealthsimple", r"BlackLine", r"Intuit", r"FloQast", r"CoCounsel",
    r"\bWave\b", r"\bFloat\b",
    # product, partner and customer names from /dossier and /prep that point at the company
    r"Risk Suggestion Agent", r"Response Validation Agent", r"Client Requests", r"Verity", r"SmartSync",
    r"EisnerAmper", r"Allinial", r"AICPA DAS", r"\bDAS\b",
]
LINK_REDACT = re.compile(r"https?://[^\s)\]>\"]*(builtin|swooped\.co|tealhq\.com|caseware|lever\.co|gem\.com|ashbyhq|workable|myworkdayjobs|mindbridge|cpapracticeadvisor|jobs\.intuit|casewarecloud|bnnbloomberg|betakit|hgcapital|accountingtoday)[^\s)\]>\"]*", re.I)

def redact_text(s):
    s = s.replace(" — ", ": ").replace("—", ": ")   # house rule: no em dashes, even inside quotes
    s = LINK_REDACT.sub("[link hidden]", s)
    for pat in REDACT:
        s = re.sub(pat, lambda m: "\x00" + "X" * max(6, len(m.group(0))) + "\x01", s)
    return s

def unbox(h):
    return h.replace("\x00", '<span class="x" aria-label="company hidden">').replace("\x01", "</span>")

def inline(s):
    s = H.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![*\w])\*([^*\s][^*]*)\*(?!\w)", r"<i>\1</i>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2" rel="noopener">\1</a>', s)
    s = re.sub(r"(?<![\"=>])(https?://[^\s<)]+)", r'<a href="\1" rel="noopener">\1</a>', s)
    s = s.replace("[link hidden]", '<span class="inf">link hidden</span>')
    s = re.sub(r"\bINFERENCE\b", '<span class="inf">Inference</span>', s)
    return s

def md(text, drop_h1=True):
    text = redact_text(text)
    lines = text.split("\n")
    out, i = [], 0
    def para(buf):
        if buf: out.append("<p>" + inline(" ".join(x.strip() for x in buf)) + "</p>")
    buf = []
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            para(buf); buf = []; i += 1; continue
        m = re.match(r"^(#{1,4})\s+(.*)", ln)
        if m:
            para(buf); buf = []
            lvl = len(m.group(1))
            if lvl == 1 and drop_h1:
                i += 1; continue
            out.append(f"<h5>{inline(m.group(2))}</h5>"); i += 1; continue
        if ln.lstrip().startswith("|"):
            para(buf); buf = []
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(lines[i].strip()); i += 1
            cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
            cells = [r for r in cells if not all(re.fullmatch(r":?-{2,}:?", c) or c == "" for c in r)]
            if not cells: continue
            head, body = cells[0], cells[1:]
            t = "<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(t + "</tbody></table>"); continue
        if ln.lstrip().startswith(">"):
            para(buf); buf = []
            q = []
            while i < len(lines) and lines[i].lstrip().startswith(">"):
                q.append(re.sub(r"^\s*>\s?>?\s?", "", lines[i])); i += 1
            out.append("<blockquote>" + "<br>".join(inline(x) for x in q if x.strip() or True) + "</blockquote>"); continue
        m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)", ln)
        if m:
            para(buf); buf = []
            tag = "ol" if m.group(2)[0].isdigit() else "ul"
            items = []
            while i < len(lines):
                mm = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)", lines[i])
                if mm:
                    items.append([len(mm.group(1)), mm.group(3)]); i += 1
                elif lines[i].startswith("   ") and lines[i].strip() and items:
                    items[-1][1] += " " + lines[i].strip(); i += 1
                else:
                    break
            sub = ' style="margin-left:18px"'
            out.append(f"<{tag}>" + "".join(
                f'<li{sub if ind >= 2 else ""}>{inline(t)}</li>' for ind, t in items) + f"</{tag}>")
            continue
        if re.match(r"^```", ln):
            para(buf); buf = []; i += 1; code = []
            while i < len(lines) and not lines[i].startswith("```"):
                code.append(lines[i]); i += 1
            i += 1
            out.append("<pre>" + H.escape("\n".join(code)) + "</pre>"); continue
        buf.append(ln); i += 1
    para(buf)
    return unbox("\n".join(out))

def quote(s):
    """One redacted inline string, for excerpts written by hand from real output."""
    return unbox(inline(redact_text(s)))
