#!/usr/bin/env python3
"""Stills of real kit output (the HTML records the kits wrote), redacted.

Each record is opened in headless Chrome. Every text node that names a real
company, product, partner or job-board link is replaced by a black box
before the screenshot. Then the page text is checked: if any name is still
there, the still is not saved.

    python3 build-v2/_shots.py
"""
import json, pathlib, re, sys
from playwright.sync_api import sync_playwright
import _mdlite

HERE = pathlib.Path(__file__).resolve().parent
SNAP = HERE / "_run"
OUT = HERE / "system" / "img"
OUT.mkdir(parents=True, exist_ok=True)

# (source file under _run or absolute, output name, viewport width, max height to keep)
SHOTS = [
    ("decode-sample-existing.html", "decode.png", 900, 1200),
    ("audits/2026-12-18-audit.html", "audit.png", 1000, 1300),
    ("target-list.html", "target-list.png", 1100, 1300),
    ("resume/2026-12-18-caseware.html", "tailor.png", 900, 1250, "Northfold"),
    ("resume/2026-12-18-rewrite.html", "rewrite.png", 900, 1250),
    ("/private/tmp/claude-501/s/747101681171/scratchpad/ana/my-job-os.html", "my-job-os.png", 1100, 1500),
    ("prep/2026-12-18-caseware-hiring-manager.html", "prep.png", 1000, 1400),
]

def patterns():
    url = r"https?://[^\s)\]>\"]*(?:builtin|swooped|tealhq|caseware|lever\.co|gem\.com|ashbyhq|workable|myworkdayjobs|mindbridge|cpapracticeadvisor|intuit|casewarecloud|bnnbloomberg|betakit|hgcapital|accountingtoday|floqast|xero|datasnipper|optro|fieldguide|wealthsimple|blackline|prophix)[^\s)\]>\"]*"
    return [url] + list(_mdlite.REDACT) + ["[Oo]ptro", "auditboard", "floqast", r"[\w.-]*mindbridge[\w./-]*", r"[\w.-]*intuit\.com[\w./-]*"]

JS = r"""
(pats) => {
  const res = pats.map(p => new RegExp(p, 'g'));
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const nodes = []; while (walker.nextNode()) nodes.push(walker.currentNode);
  for (const n of nodes) {
    let t = n.nodeValue, hit = false;
    for (const r of res) { r.lastIndex = 0; if (r.test(t)) { hit = true; break; } }
    if (!hit) continue;
    const span = document.createElement('span');
    let html = t.replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
    for (const r of res) html = html.replace(r, m => '<b style="background:#15171c;color:#15171c;padding:0 .15em;outline:1.5px solid #9a9287;outline-offset:-1.5px">' + 'X'.repeat(Math.max(6, m.length)) + '</b>');
    span.innerHTML = html; n.replaceWith(span);
  }
  document.querySelectorAll('a[href]').forEach(a => {
    if (/builtin|lever\.co|caseware|ashbyhq|gem\.com|workable|myworkday|mindbridge|casewarecloud/i.test(a.href)) a.removeAttribute('href');
  });
  return document.body.innerText;
}
"""

def main(only=None):
    pats = patterns()
    bad = re.compile("|".join(pats), re.I)
    extra = [(t + (None,))[:5] for t in SHOTS if (only is None or t[1] in only)]
    with sync_playwright() as p:
        br = p.chromium.launch(channel="chrome", headless=True)
        for src, name, w, h, start in extra:
            path = pathlib.Path(src) if src.startswith("/") else SNAP / src
            if not path.exists():
                print("skip, missing:", src); continue
            pg = br.new_page(viewport={"width": w, "height": 900}, device_scale_factor=2)
            pg.goto(path.as_uri()); pg.wait_for_timeout(900)
            text = pg.evaluate(JS, pats)
            left = bad.findall(text)
            if left:
                print("NOT SAVED, names left:", name, set(left)); pg.close(); continue
            full_h = pg.evaluate("document.documentElement.scrollHeight")
            y0 = 0
            if start:
                y0 = pg.evaluate("""(t) => { const els=[...document.querySelectorAll('h1,h2,h3,h4,p,div,section')].filter(e=>e.children.length<4 && e.textContent.trim().startsWith(t)); return els.length ? Math.max(0, els[0].getBoundingClientRect().top + scrollY - 40) : 0; }""", start)
            pg.screenshot(path=str(OUT / name), clip={"x": 0, "y": y0, "width": w, "height": min(h, full_h - y0)}, full_page=True)
            print("saved", name, w, "x", min(h, full_h)); pg.close()
        br.close()

if __name__ == "__main__":
    main(set(sys.argv[1:]) or None)
