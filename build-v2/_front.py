"""The /build front door as a sales page. Few words, real output in motion.

Above the fold: what is for sale (the January Job OS workshop), the two
dates, the price, a ticket button, and a terminal that plays real kit
output line by line. Every output line is copied from the sample run
(company names blacked out). Respects prefers-reduced-motion.
"""
import json
from _mdlite import quote

LUMA_SAT = "https://luma.com/743dr3f5"
LUMA_SUN = "https://luma.com/txduhxnz"
LINKEDIN = "https://www.linkedin.com/in/joseplatero"
POST_PRODUCT = "https://loopsandletters.substack.com/p/you-are-the-product-the-interviewer"
POST_NEVER = "https://loopsandletters.substack.com/p/im-the-person-who-never-wrote-back"

# Real output, one short beat per kit. (command, [lines]). Copied from the run, trimmed.
BEATS = [
    ("/aim", ["Rank: 1 of 7. Skill 5, Market 5, Pull 5",
              "First move: Apply to Product Manager, Assurance Platform on Caseware's own board by Tuesday, December 22."]),
    ("/decode", ["The job in one sentence:",
                 "be the auditor inside the product team, so the AI that audit firms build on this platform holds up in an audit file."]),
    ("/tailor", ["moved up to first because signal 1:",
                 "'help define what AI-assisted audit should look like, what makes sense methodologically'. Same words."]),
    ("/chemistry practice", ["Bent fact, so the whole answer scores 0.",
                             "The one habit to fix: Say the result first, in the record's exact words, before any context."]),
    ("/offer", ["The equity has no number at all, so it cannot be counted and needs a question before anything else."]),
    ("/today", ["Do this first: /circle draft Priya",
                "You owe her a short write-up on the human review step, promised in 2026-10."]),
]


ICONS = {
  "target": ["..#####..", ".#.....#.", "#..###..#", "#.#...#.#", "#.#.O.#.#", "#.#...#.#", "#..###..#", ".#.....#.", "..#####.."],
  "resume": [".#######.", ".#.....#.", ".#.OOO.#.", ".#.....#.", ".#.###.#.", ".#.....#.", ".#.###.#.", ".#.....#.", ".#######."],
  "people": ["...........", ".#...O...#.", "...........", "###.OOO.###", "###.OOO.###", "###.OOO.###"],
  "qa":     [".#######.", "#.......#", "#.OOOOO.#", "#.......#", "#.OOO...#", "#.......#", ".##.####.", "..#......"],
  "launch": [".........", "##.......", ".##......", "..##.....", ".##......", "##..OOOOO"],
  "prep":   ["...OOO...", ".#######.", ".#.....#.", ".#O.##.#.", ".#.....#.", ".#O.##.#.", ".#.....#.", ".#O.##.#.", ".#######."],
}

def pixel(name, px=8):
    rows = ICONS[name]; h = len(rows); w = len(rows[0]); out = []; k = 0
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c == ".": continue
            fill = "var(--orange)" if c == "O" else "var(--ink)"
            out.append(f'<rect x="{x*px}" y="{y*px}" width="{px}" height="{px}" fill="{fill}" style="--d:{k*18}ms"/>')
            k += 1
    return f'<svg class="pix" viewBox="0 0 {w*px} {h*px}" width="{w*px}" height="{h*px}" aria-hidden="true" shape-rendering="crispEdges">{"".join(out)}</svg>'

def barcode(seed):
    """A pixel barcode for the ticket stub. Decorative, deterministic."""
    bars, x = [], 0
    for i in range(22):
        wdt = 1 + ((seed * (i + 3)) % 3)
        if (seed + i) % 4 != 0:
            bars.append(f'<rect x="{x}" y="0" width="{wdt}" height="40" fill="var(--ink)"/>')
        x += wdt + 1
    return f'<svg class="bar" viewBox="0 0 {x} 40" preserveAspectRatio="none" aria-hidden="true" shape-rendering="crispEdges">{"".join(bars)}</svg>'

RING = [("setup", "Set Up"), ("aim", "Aim"), ("position", "Position"), ("found", "Get Found"),
        ("answered", "Get Answered"), ("connect", "Connect"), ("interviews", "Interviews"), ("offer", "Offer")]

def ring():
    import math
    cx = cy = 260; r = 190; nodes = []
    for i, (sid, name) in enumerate(RING):
        a = -math.pi / 2 + i * 2 * math.pi / len(RING)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        lx, ly = cx + (r + 0) * math.cos(a), cy + (r + 0) * math.sin(a)
        anchor = "middle"
        tx = x + (34 if math.cos(a) > .3 else -34 if math.cos(a) < -.3 else 0)
        ty = y + (5 if abs(math.cos(a)) > .3 else (-26 if math.sin(a) < 0 else 36))
        anchor = "start" if math.cos(a) > .3 else "end" if math.cos(a) < -.3 else "middle"
        nodes.append(
            f'<a href="system/#{sid}" class="rn" style="--i:{i}"><rect x="{x-16:.1f}" y="{y-16:.1f}" width="32" height="32" class="rbox"/>'
            f'<text x="{x:.1f}" y="{y+5:.1f}" text-anchor="middle" class="rnum">0{i+1}</text>'
            f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" class="rlab">{name}</text></a>')
    return f"""<svg class="ring" viewBox="-110 -30 740 580" role="img" aria-label="Eight stages around one daily loop: Set Up, Aim, Position, Get Found, Get Answered, Connect, Interviews, Offer. Every morning, /today.">
  <circle cx="{cx}" cy="{cy}" r="{r}" class="rtrack"/>
  <g class="orbit"><circle cx="{cx}" cy="{cy - r}" r="7" class="rdot"/></g>
  <rect x="{cx-92}" y="{cy-50}" width="184" height="100" class="rcore"/>
  <text x="{cx}" y="{cy-12}" text-anchor="middle" class="rcore-k">EVERY MORNING</text>
  <text x="{cx}" y="{cy+24}" text-anchor="middle" class="rcore-c">/today</text>
  {''.join(nodes)}
</svg>"""


# What you walk out with: (step, title, file you keep, still or None, real lines, icon)
STACK = [
    ("01 · Aim", "A ranked target list", "memory/target-list.md", "system/img/target-list.png",
     ["Rank: 1 of 7. Skill 5, Market 5, Pull 5",
      "MindBridge builds AI that flags unusual journal entries for audit teams, and you wrote your old firm's guidance for testing journal entries before you moved into product."], "target"),
    ("02 · Get Answered", "Your resume, audited and rewritten", "memory/resume/…-rewrite.md", "system/img/tailor.png",
     ["Your best result is in bullet 2. Bullet 1 is a task.",
      "Made human review a required step, because an auditor will ask who approved the explanation."], "resume"),
    ("03 · Connect", "Three people, three first notes", "memory/warm-circle.md", None,
     ["Hi Priya, here is the short write-up on the human review step that I promised you at lunch in October. Sorry it took two months.",
      "Would you have 30 minutes for a video call in January? I would like to hear where your AI policy group landed."], "people"),
    ("04 · Interviews", "A prep sheet for your next round", "memory/prep/…-hiring-manager.md", "system/img/prep.png",
     ["The real goal of this round: show you can tell an auditor's request from an auditor's need, and turn it into platform work other teams build on."], "prep"),
    ("05 · Launch", "Your system, running", "my-job-os.html", "system/img/my-job-os.png",
     ["Tomorrow, Saturday 2026-12-19, at 7:30 a.m.: open this folder and type /today."], "launch"),
]

SIZES = {"system/img/target-list.png": (2200, 1800), "system/img/tailor.png": (1800, 2500),
         "system/img/prep.png": (2000, 2800), "system/img/my-job-os.png": (2200, 3000)}

def stack_tabs():
    out = []
    for i, (step, title, keep, img, lines, icon) in enumerate(STACK):
        out.append(f'<li><button type="button" role="tab" id="st-t{i}" aria-controls="st-p{i}" aria-selected="{"true" if i == 0 else "false"}" class="st-tab{" on" if i == 0 else ""}">'
                   f'{pixel(icon, 4)}<span class="st-s">{step}</span><span class="st-h">{title}</span><i class="st-bar"></i></button></li>')
    return "".join(out)

def stack_panels():
    out = []
    for i, (step, title, keep, img, lines, icon) in enumerate(STACK):
        if img:
            w, h = SIZES[img]
            vis = f'<div class="st-win"><img src="{img}" alt="{title}: the real file the kit wrote, company names hidden" width="{w}" height="{h}" loading="lazy"></div>'
        else:
            vis = ('<div class="st-win st-note"><div class="mail"><span class="mk">Draft for Priya · you send it</span>'
                   + "".join(f"<p>{quote(l)}</p>" for l in lines) + "</div></div>")
        ls = "" if not img else "".join(f'<p class="st-ln">{quote(l)}</p>' for l in lines)
        out.append(f'<div class="st-panel{" on" if i == 0 else ""}" role="tabpanel" id="st-p{i}" aria-labelledby="st-t{i}"{"" if i == 0 else " hidden"}>'
                   f'{vis}<div class="st-cap">{ls}<p class="st-keep"><span>You keep</span><code>{keep}</code></p></div></div>')
    return "".join(out)


# The reframes. Old belief: Jose's "seven fallacies" (docs/frameworks.md). New: his frame.
# Each "seen" line is real output from Ana's run where the reframe was applied.
REFRAMES = [
    ("Match the title, get the job.", "You are the product. The hiring team is the user.", "/position",
     "Four years auditing, five building audit readiness software: I know the difference between what an auditor asks for and what they need."),
    ("More applications, more chances.", "A job post is the team telling you what they are losing.", "/decode",
     "The job in one sentence: be the auditor inside the product team, so the AI that audit firms build on this platform holds up in an audit file."),
    ("One great story works in every room.", "Each interviewer is a different user.", "/prep",
     "What would make them look bad if they hired wrong: INFERENCE. A PM who passes partner and firm requests straight onto the roadmap, or who ships something a regulator or a partner's methodology team rejects."),
    ("Networking is asking for things.", "A few people you keep up with. Give first.", "/coffee",
     "No referral ask. If she offers one, thank her and say “only if you feel you know my work well enough”."),
    ("Silence means no.", "Count actions, not replies.", "/retro",
     "Total actions: 22 (1 application, 1 match, 1 tailored resume, 3 people added, 1 coffee plan, 1 kept draft, 2 company reads, 1 prep sheet, 2 case files, 1 drill, 1 brief, 7 other pieces)."),
]

def reframes():
    out = []
    for i, (old, new, kit, seen) in enumerate(REFRAMES):
        out.append(f'<div class="rf" style="--k:{i}"><span class="rf-n">0{i+1}</span>'
                   f'<p class="rf-old"><span>{old}</span></p><p class="rf-new">{new}</p>'
                   f'<p class="rf-seen"><code>{kit}</code> {quote(seen)}</p></div>')
    return "".join(out)

def _beats_json():
    return json.dumps([{"cmd": c, "lines": [quote(l) for l in ls]} for c, ls in BEATS])

CSS = r"""
/* ---------- sales front door ---------- */
.s-hero{padding:38px 0 56px}
.s-grid{display:grid;grid-template-columns:1fr 1.02fr;gap:52px;align-items:center}
@media(max-width:980px){.s-grid{grid-template-columns:1fr;gap:36px}}
.s-hero h1{font-size:clamp(44px,6vw,78px);line-height:.98;letter-spacing:-.025em}
.s-sub{margin-top:18px;font-size:20px;line-height:1.45;color:var(--ink-soft);max-width:34ch}
.s-sub b{color:var(--ink)}
.seats{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:30px}
@media(max-width:520px){.seats{grid-template-columns:1fr}}
.seat{display:flex;flex-direction:column;gap:6px;border:var(--border);background:var(--paper);padding:16px 16px 18px;box-shadow:var(--shadow);text-decoration:none;transition:transform .12s ease,box-shadow .12s ease}
.seat:hover{transform:translate(-2px,-2px);box-shadow:var(--shadow-hover)}
.seat .w{font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-mute)}
.seat .d{font-family:var(--serif);font-size:22px;font-weight:700}
.seat .p{font-family:var(--serif);font-size:34px;font-weight:700;line-height:1}
.seat .p small{font-family:var(--mono);font-size:11px;letter-spacing:.12em;color:var(--ink-mute)}
.seat .e{font-size:13px;color:var(--ink-mute)}
.seat .go{margin-top:8px;background:var(--orange-deep);color:#fff;border:1.5px solid var(--ink);font-family:var(--mono);font-size:11.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;padding:11px 12px;text-align:center}
.s-fine{margin-top:16px;font-family:var(--mono);font-size:11px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-mute)}

/* the terminal */
.term{background:var(--char);color:var(--ink-inverse);border:1.5px solid var(--ink);box-shadow:8px 8px 0 var(--orange);height:470px;display:flex;flex-direction:column}
@media(max-width:520px){.term{height:440px}}
.term-bar{display:flex;align-items:center;gap:7px;padding:11px 14px;border-bottom:1px solid var(--char-line);font-family:var(--mono);font-size:11px;letter-spacing:.1em;color:var(--ink-inverse-mute)}
.term-bar i{width:10px;height:10px;border-radius:50%;background:#3a3934;display:inline-block}
.term-bar span{margin-left:8px}
.term-body{padding:20px 22px 24px;font-family:var(--mono);font-size:14.5px;line-height:1.6;flex:1}
.term .cmd{color:var(--ink-inverse)}
.term .cmd::before{content:"> ";color:var(--orange-on-dark)}
.term .caret{display:inline-block;width:9px;height:17px;background:var(--orange-on-dark);vertical-align:-3px;margin-left:2px;animation:blink 1s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
.term .blk{transition:opacity .5s ease}
.term .blk.old{opacity:.42}
.term .blk+.blk{margin-top:22px;padding-top:18px;border-top:1px dashed var(--char-line)}
.term-body{overflow:hidden;display:flex;flex-direction:column;justify-content:flex-end}
.term .ln{margin-top:12px;font-family:var(--serif);font-size:18px;line-height:1.45;color:var(--ink-inverse);opacity:0;transform:translateY(6px);transition:opacity .5s ease,transform .5s ease}
.term .ln.on{opacity:1;transform:none}
.term .x{background:var(--ink-inverse-mute);color:var(--ink-inverse-mute)}
.term-foot{display:flex;gap:6px;padding:0 22px 18px}
.term-foot b{flex:1;height:3px;background:#3a3934}
.term-foot b.on{background:var(--orange-on-dark)}
.term-note{margin-top:12px;font-size:13px;color:var(--ink-mute)}

/* walk out with */
.wow{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
@media(max-width:900px){.wow{grid-template-columns:1fr 1fr}}
@media(max-width:520px){.wow{grid-template-columns:1fr}}
.wo{border-top:3px solid var(--ink);padding-top:14px}
.wo b{display:block;font-family:var(--serif);font-size:21px;line-height:1.2}
.wo span{display:block;margin-top:6px;color:var(--ink-soft);font-size:15px}

/* real output in motion */
.reel{display:grid;grid-template-columns:repeat(3,1fr);gap:26px}
@media(max-width:900px){.reel{grid-template-columns:1fr}}
.frame{border:var(--border);background:var(--paper);box-shadow:var(--shadow)}
.frame .fb{display:flex;gap:6px;padding:9px 12px;border-bottom:1.5px solid var(--ink);background:var(--surface-container)}
.frame .fb i{width:9px;height:9px;border-radius:50%;border:1.5px solid var(--ink)}
.frame .win{height:400px;overflow:hidden;position:relative}
.frame .win img{width:100%;height:auto;display:block}
.frame .scroll img{animation:pan 22s ease-in-out infinite alternate}
@keyframes pan{0%,8%{transform:translateY(0)}92%,100%{transform:translateY(calc(-100% + 400px))}}
.frame .slides img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#FBF6EF;opacity:0;animation:fade 18s infinite}
.frame .slides img:nth-child(1){animation-delay:0s}.frame .slides img:nth-child(2){animation-delay:3s}
.frame .slides img:nth-child(3){animation-delay:6s}.frame .slides img:nth-child(4){animation-delay:9s}
.frame .slides img:nth-child(5){animation-delay:12s}.frame .slides img:nth-child(6){animation-delay:15s}
@keyframes fade{0%{opacity:0}3%,16%{opacity:1}19%,100%{opacity:0}}
.frame figcaption{padding:12px 14px;font-size:14px}
.frame figcaption code{font-family:var(--mono);font-weight:700;font-size:13px}

/* the morning */
.morning{display:grid;grid-template-columns:repeat(5,1fr);border:var(--border);background:var(--paper)}
@media(max-width:900px){.morning{grid-template-columns:1fr}}
.mo{padding:18px 18px 22px;border-left:1px solid var(--ink-10);position:relative}
.mo:first-child{border-left:0}
@media(max-width:900px){.mo{border-left:0;border-top:1px solid var(--ink-10)}.mo:first-child{border-top:0}}
.mo .pix{height:32px;margin-bottom:12px}
.morning.seen .pix rect{opacity:1;transform:none}
.mo .t{font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.14em;color:var(--ink-mute)}
.mo b{display:block;font-family:var(--serif);font-size:20px;margin-top:6px}
.mo span{display:block;margin-top:4px;font-size:14.5px;color:var(--ink-soft)}
.mo::after{content:"";position:absolute;left:0;top:0;height:3px;width:0;background:var(--orange);transition:width .6s ease}
.morning.seen .mo::after{width:100%}
.morning.seen .mo:nth-child(2)::after{transition-delay:.25s}.morning.seen .mo:nth-child(3)::after{transition-delay:.5s}
.morning.seen .mo:nth-child(4)::after{transition-delay:.75s}.morning.seen .mo:nth-child(5)::after{transition-delay:1s}

.s-close{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr);gap:40px;align-items:center}
@media(max-width:820px){.s-close{grid-template-columns:1fr}}
.me{display:flex;gap:18px;align-items:center}
.me img{width:76px;height:76px;border-radius:50%;object-fit:cover;border:var(--border)}
.me p{color:var(--ink-soft);max-width:52ch}
.me b{color:var(--ink)}
.quiet-links{display:flex;gap:26px;flex-wrap:wrap;margin-top:8px}

/* tickets */
.seat{flex-direction:row;padding:0;gap:0;position:relative;overflow:visible}
.tk-main{display:flex;flex-direction:column;gap:5px;padding:16px 16px 0;flex:1;min-width:0}
.tk-main .m{font-size:14px;color:var(--ink-soft);margin-top:-4px}
.seat .go{margin-top:auto !important}
.seat .e{margin-bottom:10px}
.tk-stub{width:58px;flex:0 0 58px;border-left:2px dashed var(--ink);display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:14px 0;background:var(--surface-low)}
.tk-stub .adm{writing-mode:vertical-rl;transform:rotate(180deg);font-family:var(--mono);font-size:9.5px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--ink-mute)}
.tk-stub .bar{width:34px;height:40px}
.seat::before,.seat::after{content:"";position:absolute;right:50px;width:16px;height:16px;border-radius:50%;background:var(--surface);border:1.5px solid var(--ink)}
.seat::before{top:-9px;clip-path:inset(50% 0 0 0)}
.seat::after{bottom:-9px;clip-path:inset(0 0 50% 0)}
.seat .go{margin:10px -16px 0;border-width:1.5px 0 0;display:flex;justify-content:space-between;align-items:center;padding:12px 16px}
.seat .go i{font-style:normal;font-family:var(--sans);transition:transform .15s ease}
.seat:hover .go i{transform:translateX(4px)}
.seat:hover{transform:translate(-2px,-2px) rotate(-.6deg)}
/* pixel icons */
.pix{display:block;margin-bottom:14px;height:56px;width:auto}
.pix rect{opacity:0;transform:scale(.4);transform-box:fill-box;transform-origin:center;transition:opacity .25s ease,transform .25s ease;transition-delay:var(--d)}
.wow.seen .pix rect{opacity:1;transform:none}
/* the ring */
.ring-grid{display:grid;grid-template-columns:.8fr 1.2fr;gap:40px;align-items:center}
@media(max-width:900px){.ring-grid{grid-template-columns:1fr}}
.ring{width:100%;height:auto;max-height:560px;overflow:visible}
.rtrack{fill:none;stroke:var(--ink);stroke-width:1.5;stroke-dasharray:4 6}
.rdot{fill:var(--orange)}
.orbit{transform-origin:260px 260px;animation:orbit 16s linear infinite}
@keyframes orbit{to{transform:rotate(360deg)}}
.rcore{fill:var(--char);stroke:var(--ink);stroke-width:1.5}
.rcore-k{font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.16em;fill:var(--orange-on-dark)}
.rcore-c{font-family:var(--mono);font-size:28px;font-weight:700;fill:var(--ink-inverse)}
.rbox{fill:var(--paper);stroke:var(--ink);stroke-width:1.5;transition:fill .2s ease}
.rnum{font-family:var(--mono);font-size:11px;font-weight:700;fill:var(--ink);pointer-events:none}
.rlab{font-family:var(--serif);font-size:19px;font-weight:700;fill:var(--ink)}
.rn:hover .rbox,.rn:focus .rbox{fill:var(--orange)}
@media(max-width:600px){.rlab{font-size:27px}.rnum{font-size:13px}.rcore-c{font-size:34px}.rcore-k{font-size:13px}}
.rbox{animation:lit 16s linear infinite;animation-delay:calc(var(--i) * 2s - .5s)}
@keyframes lit{0%,9%{fill:var(--orange)}13%,100%{fill:var(--paper)}}
@media (prefers-reduced-motion: reduce){
  .orbit{animation:none}
  .rbox{animation:none}
  .pix rect{opacity:1;transform:none;transition:none}
  .seat:hover{transform:none}
}

/* proof strip */
.proof{padding:34px 0;border-top:1.5px solid var(--ink);background:var(--surface-low)}
.proof-row{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}
@media(max-width:900px){.proof-row{grid-template-columns:1fr;gap:22px}}
.pq{margin:0;border-left:4px solid var(--orange);padding:2px 0 2px 18px;font-family:var(--serif);font-size:19px;line-height:1.4}
.pq cite{display:block;margin-top:8px;font-style:normal;font-family:var(--sans);font-size:13.5px;color:var(--ink-mute)}
/* the stack */
.stack{display:grid;grid-template-columns:330px 1fr;border:var(--border);background:var(--paper);box-shadow:var(--shadow)}
@media(max-width:900px){.stack{grid-template-columns:1fr}}
.st-list{list-style:none;margin:0;padding:0;border-right:1.5px solid var(--ink)}
@media(max-width:900px){.st-list{border-right:0;border-bottom:1.5px solid var(--ink);display:flex;overflow-x:auto}.st-list li{flex:0 0 210px}}
.st-tab{all:unset;box-sizing:border-box;cursor:pointer;display:grid;grid-template-columns:auto 1fr;gap:2px 14px;align-items:center;width:100%;padding:18px 20px;border-bottom:1px solid var(--ink-10);position:relative}
.st-tab .pix{grid-row:span 2;width:40px;height:30px;margin:0}
.st-tab .pix rect{opacity:1;transform:none}
.st-s{font-family:var(--mono);font-size:10.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-mute)}
.st-h{font-family:var(--serif);font-size:18px;font-weight:700;line-height:1.2}
.st-tab.on{background:var(--surface-low)}
.st-tab.on .st-h{color:var(--ink)}
.st-tab:not(.on) .pix rect[fill="var(--orange)"]{fill:var(--ink-20)}
.st-tab:focus-visible{outline:3px solid var(--orange);outline-offset:-3px}
.st-bar{position:absolute;left:0;bottom:-1px;height:3px;width:0;background:var(--orange)}
.st-tab.on .st-bar{animation:fill var(--dwell,6500ms) linear forwards}
.stack.paused .st-tab.on .st-bar{animation:none;width:100%}
@keyframes fill{to{width:100%}}
.st-view{position:relative;min-width:0}
.st-panel{display:grid;grid-template-rows:auto auto;animation:rise .45s ease}
.st-panel[hidden]{display:none}
@keyframes rise{from{opacity:0;transform:translateY(10px)}}
.st-win{height:420px;overflow:hidden;border-bottom:1.5px solid var(--ink);background:var(--surface-low)}
.st-win img{width:100%;height:auto;display:block;animation:pan2 16s ease-in-out infinite alternate}
@keyframes pan2{0%,10%{transform:translateY(0)}90%,100%{transform:translateY(calc(-100% + 420px))}}
.st-note{display:grid;place-items:center;padding:26px}
.mail{background:var(--paper);border:var(--border);box-shadow:var(--shadow);padding:22px 24px;max-width:520px;font-family:var(--serif);font-size:19px;line-height:1.5}
.mail .mk{display:block;font-family:var(--mono);font-size:10.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-mute);margin-bottom:12px}
.mail p+p{margin-top:12px}
.st-cap{padding:18px 22px 20px}
.st-ln{font-family:var(--serif);font-size:18px;line-height:1.45}
.st-ln+.st-ln{margin-top:8px}
.st-keep{margin-top:14px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.st-keep span{font-family:var(--mono);font-size:10.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;background:var(--ink);color:var(--ink-inverse);padding:3px 7px}
.st-keep code{font-family:var(--mono);font-size:13px}
@media(max-width:520px){.st-win{height:320px}@keyframes pan2{0%,10%{transform:translateY(0)}90%,100%{transform:translateY(calc(-100% + 320px))}}}
/* offer box */
.offer{display:grid;grid-template-columns:1.1fr .9fr;gap:0;border:var(--border);background:var(--paper);box-shadow:var(--shadow-accent)}
@media(max-width:900px){.offer{grid-template-columns:1fr}}
.of-l{padding:32px 34px;border-right:1.5px solid var(--ink)}
@media(max-width:900px){.of-l{border-right:0;border-bottom:1.5px solid var(--ink)}}
.of-l h2{font-size:clamp(28px,3.2vw,40px);margin-bottom:18px}
.ticks{list-style:none;margin:0;padding:0}
.ticks li{position:relative;padding:8px 0 8px 32px;border-top:1px solid var(--ink-10);font-size:16px}
.ticks li::before{content:"";position:absolute;left:0;top:12px;width:16px;height:16px;background:var(--orange);clip-path:polygon(0 55%,15% 40%,40% 62%,85% 10%,100% 25%,40% 92%)}
.small-on{margin-top:16px;color:var(--ink-mute);font-size:14.5px}
.of-r{padding:32px 30px;background:var(--surface-low);display:flex;flex-direction:column;justify-content:center}
.seats.stackd{grid-template-columns:1fr;margin-top:0}
.risk{margin-top:18px;font-size:15px;color:var(--ink-soft)}
.risk b{color:var(--ink)}
@media (prefers-reduced-motion: reduce){
  .st-panel{animation:none}.st-win img{animation:none}
  .st-tab.on .st-bar{animation:none;width:100%}
}

/* reframes */
.rfs{display:grid;grid-template-columns:repeat(5,1fr);gap:18px}
@media(max-width:1100px){.rfs{grid-template-columns:1fr 1fr}}
@media(max-width:620px){.rfs{grid-template-columns:1fr}}
.rf{border:1.5px solid var(--ink-inverse);background:var(--char-2);padding:18px 18px 20px;display:flex;flex-direction:column;gap:10px}
.rf-n{font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.14em;color:var(--ink-inverse-mute)}
.rf-old{font-size:15px;color:var(--ink-inverse-mute)}
.rf-old span{background:linear-gradient(var(--orange-on-dark),var(--orange-on-dark)) no-repeat 0 55%/0% 2px;transition:background-size .6s ease;transition-delay:calc(var(--k) * .25s)}
.rfs.seen .rf-old span{background-size:100% 2px}
.rf-new{font-family:var(--serif);font-size:21px;line-height:1.2;font-weight:700;color:var(--ink-inverse);opacity:0;transform:translateY(8px);transition:opacity .5s ease,transform .5s ease;transition-delay:calc(var(--k) * .25s + .5s)}
.rfs.seen .rf-new{opacity:1;transform:none}
.rf-seen{margin-top:auto;padding-top:12px;border-top:1px dashed var(--char-line);font-size:13.5px;line-height:1.45;color:var(--ink-inverse-soft)}
.rf-seen code{display:block;font-family:var(--mono);font-size:11px;font-weight:700;color:var(--accent-text);margin-bottom:4px}
.rf-seen .x{background:var(--ink-inverse-mute);color:var(--ink-inverse-mute)}
.arrow.on-dark{color:var(--ink-inverse);border-bottom-color:var(--orange-on-dark)}
.arrow.on-dark:hover{background:transparent;color:var(--accent-text)}
.ticks li b{font-weight:700}
@media (prefers-reduced-motion: reduce){
  .rf-old span{transition:none;background-size:100% 2px}
  .rf-new{opacity:1;transform:none;transition:none}
}

@media (prefers-reduced-motion: reduce){
  .seat{transition:none}.seat:hover{transform:none}
  .term .caret{animation:none}
  .term .ln{opacity:1;transform:none;transition:none}
  .frame .scroll img{animation:none}
  .frame .slides img{animation:none;opacity:0}.frame .slides img:first-child{opacity:1}
  .mo::after{transition:none}
}
"""

def seat(day, where, mode, price, later, href, seed):
    return (f'<a class="seat" href="{href}" rel="noopener" aria-label="Get a seat: {day}, {where}, {mode}, from {price} dollars CAD">'
            f'<span class="tk-main"><span class="w">{where}</span>'
            f'<span class="d">{day}</span><span class="m">{mode}</span><span class="p">${price} <small>CAD</small></span>'
            f'<span class="e">First 2 seats · then ${later}</span><span class="go">Get a seat <i aria-hidden="true">→</i></span></span>'
            f'<span class="tk-stub" aria-hidden="true"><span class="adm">Admit one · 10 to 2</span>{barcode(seed)}</span></a>')

def front(page):
    seats = (seat("Sat Jan 16", "Toronto", "In person", 299, 349, LUMA_SAT, 7)
             + seat("Sun Jan 17", "Online", "Live", 199, 249, LUMA_SUN, 11))
    seats_html = f'<div class="seats">{seats}</div><p class="s-fine">10am to 2pm · 5 seats each · sales close Jan 14</p>'
    beats = len(BEATS)
    body = f"""
<section class="s-hero">
  <div class="wrap s-grid">
    <div>
      <span class="eyebrow">Job OS · A Workshop In January</span>
      <h1>Run your job search like a product.</h1>
      <p class="s-sub"><b>Your search, read from the hiring side.</b> Then the system to run it. By 2pm: targets ranked, resume rewritten, three first notes, a prep sheet.</p>
      {seats_html}
    </div>
    <div>
      <div class="term" aria-label="Real output from the Job OS kits, playing one at a time">
        <div class="term-bar"><i></i><i></i><i></i><span>job-os · real output</span></div>
        <div class="term-body" id="termBody"></div>
        <div class="term-foot" id="termFoot">{'<b></b>' * beats}</div>
      </div>
      <p class="term-note">Real lines from the kits, run on a real job post with a made-up candidate. Company names blacked out.</p>
    </div>
  </div>
</section>

<section class="proof">
  <div class="wrap proof-row">
    <div class="me"><img src="jose.jpg" alt="Jose Platero" width="76" height="76"><p><b>Jose Platero.</b> I hire product, design and marketing people. I read applications every week. This is how I would run a search today.</p></div>
    <blockquote class="pq">“Networking is about relationships, not transactions: the ROI shows up later, not immediately.” <cite>Leah · Product Designer</cite></blockquote>
  </div>
</section>

<section class="rule" id="stack">
  <div class="wrap">
    <div class="head"><span class="eyebrow">You Walk Out With</span><h2>Five things, built on your own search.</h2>
      <p>Each one is a file you keep. Real output, from one real job post and a made-up candidate.</p></div>
    <div class="stack" id="stackBox">
      <ol class="st-list" role="tablist" aria-label="What you walk out with">{stack_tabs()}</ol>
      <div class="st-view">{stack_panels()}</div>
    </div>
  </div>
</section>

<section class="rule dark" id="reframes">
  <div class="wrap">
    <div class="head"><span class="eyebrow">The Reframes</span><h2>How to think about it, from my seat.</h2>
      <p>Five beliefs that cost good people the job. What I would think instead, shown on the real sample.</p></div>
    <div class="rfs" id="rfRow">{reframes()}</div>
    <p style="margin-top:28px"><a class="arrow on-dark" href="{POST_PRODUCT}" rel="noopener">Read it free ↗</a></p>
  </div>
</section>

<section class="rule ring-sec">
  <div class="wrap ring-grid">
    <div>
      <span class="eyebrow">The System · Job OS</span>
      <h2 style="font-size:clamp(30px,3.6vw,46px);line-height:1.05">Eight stages. One loop.</h2>
      <p class="s-sub" style="max-width:34ch">25 kits in one folder, one shared memory. Every morning, one command tells you the next move.</p>
      <p style="margin-top:22px"><a class="arrow" href="system/">See every stage</a></p>
    </div>
    <div>{ring()}</div>
  </div>
</section>



<section class="rule" id="seats">
  <div class="wrap">
    <div class="offer">
      <div class="of-l">
        <span class="eyebrow">Two Mornings · Five Seats Each</span>
        <h2>Everything in one morning.</h2>
        <ul class="ticks">
          <li><b>The reframes:</b> how the hiring side reads you, used on your own search</li>
          <li><b>Live Q&amp;A from the hiring seat:</b> your questions, answered the way a hiring manager would</li>
          <li>A ranked target list, each company with a reason</li>
          <li>Your resume, audited and rewritten</li>
          <li>One job post, decoded against your resume</li>
          <li>Three people, and a first note to each</li>
          <li>A prep sheet for your next interview</li>
          <li>Your Job OS page, with week one planned</li>
          <li>Every kit, yours to keep, with updates</li>
          <li>A setup guide before the day, so you start building at 10</li>
        </ul>
        <p class="small-on">Five people, so your own search gets set up, not just watched.</p>
      </div>
      <div class="of-r">
        <div class="seats stackd">{seats}</div>
        <p class="s-fine">10am to 2pm · sales close Jan 14</p>
        <p class="risk"><b>Not sure it fits?</b> <a href="{LINKEDIN}" rel="noopener">Message me and we'll do 15 minutes first.</a></p>
      </div>
    </div>
  </div>
</section>

<section class="rule faq" id="faq">
  <div class="wrap">
    <div class="head"><span class="eyebrow">Questions</span></div>
    <details><summary>Who is it for?</summary><div class="ans">Anyone job hunting. Switching careers, coming back, a first job, or trained somewhere else.</div></details>
    <details><summary>What do I bring?</summary><div class="ans">A laptop, a job post you want, and your resume. You need a paid Claude plan, about US$20 a month.</div></details>
    <details><summary>Will it get me a job?</summary><div class="ans">No one can promise that. You leave with the system built. The job comes from running it in the weeks after.</div></details>
    <details><summary>I am busy. Is it worth a Saturday?</summary><div class="ans">The kits do the slow parts: the research, the first drafts, the prep sheet. You spend the four hours deciding, not typing. Then one command each morning keeps it moving.</div></details>
    <details><summary>Do I need to code?</summary><div class="ans">No. If you can write an email, you can run it. I send a setup guide when you register.</div></details>
    <p class="quiet-links" style="margin-top:28px"><a class="arrow" href="{POST_PRODUCT}" rel="noopener">The free idea ↗</a> <a class="arrow" href="{POST_NEVER}" rel="noopener">Why no one replies ↗</a></p>
  </div>
</section>

<script>
(() => {{
  const moved = {{"#price": "#seats", "#dates": "#seats", "#cta": "#seats", "#room": "#seats", "#outcomes": "#seats", "#founder": "#seats",
    "#agenda": "#stack", "#morning": "#stack", "#kits": "system/#box", "#interviews": "system/#interviews", "#machine": "system/#answered"}};
  if (moved[location.hash]) location.replace(moved[location.hash]);
}})();
(() => {{
  const beats = {_beats_json()};
  const body = document.getElementById('termBody');
  const bars = [...document.querySelectorAll('#termFoot b')];
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const block = (b) => {{
    const d = document.createElement('div'); d.className = 'blk';
    d.innerHTML = '<div class="cmd"></div>' + b.lines.map(l => '<p class="ln">' + l + '</p>').join('');
    body.appendChild(d);
    const all = body.querySelectorAll('.blk');
    all.forEach((x, j) => x.classList.toggle('old', j < all.length - 1));
    if (all.length > 2) all[0].remove();
    return d;
  }};
  const mark = i => bars.forEach((x, j) => x.classList.toggle('on', j <= i));
  if (still) {{
    [0, 1].forEach(i => {{ const d = block(beats[i]); d.querySelector('.cmd').textContent = beats[i].cmd; d.querySelectorAll('.ln').forEach(l => l.classList.add('on')); }});
    mark(1);
  }} else (async () => {{
    for (let i = 0; ; i = (i + 1) % beats.length) {{
      const b = beats[i]; const d = block(b); mark(i);
      const cmd = d.querySelector('.cmd'); const caret = document.createElement('span'); caret.className = 'caret';
      for (let k = 1; k <= b.cmd.length; k++) {{ cmd.textContent = b.cmd.slice(0, k); cmd.appendChild(caret); await wait(70); }}
      await wait(400); caret.remove();
      for (const ln of d.querySelectorAll('.ln')) {{ ln.classList.add('on'); await wait(900); }}
      await wait(3400);
    }}
  }})();
  const rf = document.getElementById('rfRow');
  if (rf) new IntersectionObserver((es, o) => es.forEach(e => {{ if (e.isIntersecting) {{ rf.classList.add('seen'); o.disconnect(); }} }}), {{threshold: .3}}).observe(rf);
  const box = document.getElementById('stackBox');
  if (box) {{
    const tabs = [...box.querySelectorAll('.st-tab')], panels = [...box.querySelectorAll('.st-panel')];
    let cur = 0, timer = null;
    const go = (n, user) => {{
      cur = (n + tabs.length) % tabs.length;
      tabs.forEach((t, k) => {{ const on = k === cur; t.classList.toggle('on', on); t.setAttribute('aria-selected', on); }});
      panels.forEach((p, k) => {{ p.hidden = k !== cur; p.classList.toggle('on', k === cur); }});
      const t = tabs[cur]; const bar = t.querySelector('.st-bar'); bar.style.animation = 'none'; bar.offsetWidth; bar.style.animation = '';
      if (user) {{ box.classList.add('paused'); clearTimeout(timer); timer = null; }}
    }};
    tabs.forEach((t, k) => t.addEventListener('click', () => go(k, true)));
    box.querySelector('.st-list').addEventListener('keydown', e => {{
      if (e.key === 'ArrowDown' || e.key === 'ArrowRight') {{ e.preventDefault(); go(cur + 1, true); tabs[cur].focus(); }}
      if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') {{ e.preventDefault(); go(cur - 1, true); tabs[cur].focus(); }}
    }});
    if (!still) {{
      const tick = () => {{ if (box.classList.contains('paused')) return; go(cur + 1); timer = setTimeout(tick, 6500); }};
      new IntersectionObserver((es, o) => es.forEach(e => {{ if (e.isIntersecting) {{ timer = setTimeout(tick, 6500); o.disconnect(); }} }}), {{threshold: .35}}).observe(box);
    }} else box.classList.add('paused');
  }}
}})();
</script>
"""
    return page("index.html", title="Job OS workshop: run your job search like a product",
                desc="One morning, five people. Leave with an AI job search system running on your own laptop. Sat Jan 16 in Toronto or Sun Jan 17 online, 10am to 2pm.",
                canonical="https://joseplatero.com/build/", current="home", body=body, depth=0)
