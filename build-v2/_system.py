"""The System page: every Job OS kit, by stage, with real output.

Structure follows the system map (8 stages plus the daily loop):
  journey strip  one job post through the kits, one real line each
  01 to 08       a section per stage: kits, what went in, what came out
  the loop       /today, /scout, /retro, /launch
  the box        all 25 kits plus 2 helpers, one line each
  won't do       the rules the kits run on

Every excerpt is copied from a real kit run on one real public job post
and one made-up candidate. Trimmed, never reworded. Full files sit under
each stage, redacted.
"""
import pathlib, shutil
from _mdlite import md, quote

HERE = pathlib.Path(__file__).resolve().parent
RUN = pathlib.Path("/private/tmp/claude-501/s/747101681171/scratchpad/ana/memory")
SNAP = HERE / "_run"   # raw run files, unredacted. Never deploy this folder.
IMG = HERE / "system" / "img"   # rendered stills of real output, checked for redaction

STAGES = [("setup", "Set Up"), ("aim", "Aim"), ("position", "Position"), ("found", "Get Found"),
          ("answered", "Get Answered"), ("connect", "Connect"), ("interviews", "Interviews"),
          ("offer", "Offer"), ("loop", "Loop")]
NUM = {sid: (f"0{i}" if sid != "loop" else "Daily") for i, (sid, _) in enumerate(STAGES, 1)}

def snap():
    if RUN.exists():
        if SNAP.exists():
            shutil.rmtree(SNAP)
        shutil.copytree(RUN, SNAP, ignore=shutil.ignore_patterns("SCHEMA.md"))
    return SNAP

def read(rel):
    p = SNAP / rel
    return p.read_text() if p.exists() else ""

def first(glob):
    hits = sorted(SNAP.glob(glob))
    return hits[-1] if hits else None

def full(rel_or_path, label):
    p = rel_or_path if isinstance(rel_or_path, pathlib.Path) else (SNAP / rel_or_path if rel_or_path else None)
    if not p or not p.exists():
        return ""
    return (f'<details class="full"><summary>Open the whole file · {label}</summary>'
            f'<div class="out-body">{md(p.read_text())}</div></details>')

def out(cmd, file, body):
    return (f'<div class="out"><div class="out-bar"><span>{cmd}</span><span class="file">{file}</span></div>'
            f'<div class="out-body">{body}</div></div>')

def shot(src, alt, cap, href=None):
    """A still of a real rendered output. src is relative to system/."""
    import struct
    w = h = None
    f = HERE / "system" / src
    if f.exists():
        with open(f, "rb") as fh:
            head = fh.read(24)
        if head[:8] == b"\x89PNG\r\n\x1a\n":
            w, h = struct.unpack(">II", head[16:24])
    size = f' width="{w}" height="{h}"' if w else ""
    img = f'<img src="{src}" alt="{alt}" loading="lazy"{size}>'
    if href:
        img = f'<a href="{href}">{img}</a>'
    return f'<figure class="shot">{img}<figcaption>{cap}</figcaption></figure>'

def kits(rows):
    li = []
    for cmd, line, flags in rows:
        tags = ""
        if "new" in flags: tags += '<span class="new">New</span>'
        if "ran" in flags: tags += '<span class="ran">Shown</span>'
        li.append(f"<li><span><code>{cmd}</code>{tags}</span><span>{line}</span></li>")
    return '<ul class="kits">' + "".join(li) + "</ul>"

def stage(sid, n, name, job, why, kit_rows, inputs, outputs, extra=""):
    ins = "".join(f"<li>{x}</li>" for x in inputs)
    n = NUM.get(sid, n)
    label = f"Stage {n} · {name}" if n != "Daily" else "Every Day · The Loop"
    cls = "stage loop" if sid == "loop" else "stage"
    return f"""
<section class="{cls}" id="{sid}">
  <div class="wrap">
    <div class="stage-top">
      <div>
        <span class="eyebrow">{label}</span>
        <h2>{job}</h2>
        <p class="job">{why}</p>
      </div>
      {kits(kit_rows)}
    </div>
    <div class="io">
      <div>
        <div class="in"><span class="lab">What went in</span><ul>{ins}</ul></div>
        <p class="io-arrow">What came out →</p>
      </div>
      <div>{outputs}</div>
    </div>
    {extra}
  </div>
</section>"""

def build(page):
    snap()
    import _stages as C
    nav = "".join(f'<li><a href="#{sid}"><b>{NUM[sid] if NUM[sid] != "Daily" else "··"}</b>{name}</a></li>' for sid, name in STAGES)
    nav += '<li><a href="#box"><b>25</b>Kits</a></li>'
    body = (C.intro() + f'<nav class="stagenav" aria-label="Stages"><ol>{nav}</ol></nav>'
            + C.journey(quote)
            + "".join(f(stage, out, full, read, first, quote, md, shot) for f in C.STAGE_FNS)
            + C.box() + C.wont() + C.outro())
    body += """
<script>
(() => {
  const links = [...document.querySelectorAll('.stagenav a')];
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    links.forEach(a => {
      const on = a.getAttribute('href') === '#' + e.target.id;
      a.classList.toggle('on', on);
      if (on) { const ol = a.closest('ol'); ol.scrollTo({left: a.parentElement.offsetLeft - 32, behavior: 'smooth'}); }
    });
  }), { rootMargin: '-45% 0px -50% 0px' });
  document.querySelectorAll('.stage, #box').forEach(s => io.observe(s));
})();
</script>"""
    return page("system/index.html", title="Job OS at work: every kit, real output",
                desc="Run your job search like a product. Every Job OS kit, in eight stages and a daily loop, run on a real job post with a made-up candidate.",
                canonical="https://joseplatero.com/build/system/", current="system", body=body, depth=1)
