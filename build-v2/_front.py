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

def _beats_json():
    return json.dumps([{"cmd": c, "lines": [quote(l) for l in ls]} for c, ls in BEATS])

CSS = r"""
/* ---------- sales front door ---------- */
.s-hero{padding:48px 0 64px}
.s-grid{display:grid;grid-template-columns:1fr 1.02fr;gap:52px;align-items:center}
@media(max-width:980px){.s-grid{grid-template-columns:1fr;gap:36px}}
.s-hero h1{font-size:clamp(44px,6vw,78px);line-height:.98;letter-spacing:-.025em}
.s-sub{margin-top:20px;font-size:21px;line-height:1.45;color:var(--ink-soft);max-width:30ch}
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
      <p class="s-sub">One morning, five people. You leave with <b>an AI job search system</b> running on your own laptop, pointed at your real targets.</p>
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

<section class="rule">
  <div class="wrap">
    <div class="head"><span class="eyebrow">You Walk Out With</span><h2>Your search, set up in four hours.</h2></div>
    <div class="wow" id="wowRow">
      <div class="wo">{pixel("target")}<b>5 to 10 targets</b><span>Each with a reason, and the problem you would fix.</span></div>
      <div class="wo">{pixel("resume")}<b>Your resume, read</b><span>The way a hiring manager reads it. Rewrite started.</span></div>
      <div class="wo">{pixel("people")}<b>Three people</b><span>You already know. A first note to each, about them.</span></div>
      <div class="wo">{pixel("prep")}<b>A prep sheet</b><span>For your next interview, round by round.</span></div>
    </div>
  </div>
</section>

<section class="rule ring-sec">
  <div class="wrap ring-grid">
    <div>
      <span class="eyebrow">The System · Job OS</span>
      <h2 style="font-size:clamp(30px,3.6vw,46px);line-height:1.05">Eight stages. One loop.</h2>
      <p class="s-sub" style="max-width:34ch">25 kits in one folder, one shared memory. Every morning, one command tells you the next move.</p>
      <p style="margin-top:22px"><a class="arrow" href="system/">See every stage at work</a></p>
    </div>
    <div>{ring()}</div>
  </div>
</section>

<section class="rule">
  <div class="wrap">
    <div class="head"><span class="eyebrow">Real Output · Not Slides</span><h2>What the kits make.</h2></div>
    <div class="reel">
      <figure class="frame" style="margin:0"><div class="fb"><i></i><i></i><i></i></div>
        <div class="win scroll"><img src="system/img/my-job-os.png" alt="A real my-job-os page built by the /launch kit" width="2200" height="3000"></div>
        <figcaption><code>/launch</code> · your whole system on one page</figcaption></figure>
      <figure class="frame" style="margin:0"><div class="fb"><i></i><i></i><i></i></div>
        <div class="win scroll"><img src="system/img/tailor.png" alt="A real tailored resume, each change with its reason" width="1800" height="2500"></div>
        <figcaption><code>/tailor</code> · every change says why</figcaption></figure>
      <figure class="frame" style="margin:0"><div class="fb"><i></i><i></i><i></i></div>
        <div class="win slides">{''.join(f'<img src="system/img/carousel-{i}.png" alt="Carousel slide {i} of 6" width="720" height="900">' for i in range(1, 7))}</div>
        <figcaption><code>/teaser-video</code> · one true story, six slides</figcaption></figure>
    </div>
    <p style="margin-top:26px"><a class="arrow" href="system/">See all 25 kits at work</a></p>
  </div>
</section>

<section class="rule" id="morning">
  <div class="wrap">
    <div class="head"><span class="eyebrow">10am To 2pm</span><h2>The morning.</h2></div>
    <div class="morning" id="morningRow">
      <div class="mo">{pixel("target", 5)}<span class="t">01</span><b>Aim</b><span>Pick your targets.</span></div>
      <div class="mo">{pixel("resume", 5)}<span class="t">02</span><b>Get Answered</b><span>Fix your resume.</span></div>
      <div class="mo">{pixel("people", 5)}<span class="t">03</span><b>Connect</b><span>Three people, three notes.</span></div>
      <div class="mo">{pixel("prep", 5)}<span class="t">04</span><b>Interviews</b><span>Prep one real round.</span></div>
      <div class="mo">{pixel("launch", 5)}<span class="t">05</span><b>Launch</b><span>Your system, running.</span></div>
    </div>
  </div>
</section>

<section class="rule" id="seats">
  <div class="wrap s-close">
    <div>
      <span class="eyebrow">Two Mornings · Five Seats Each</span>
      <h2 style="font-size:clamp(30px,3.6vw,44px)">Pick your morning.</h2>
      <div class="seats" style="max-width:600px">{seats}</div>
      <p class="term-note">You need a laptop and a paid Claude plan, about $20 USD a month. No code.</p>
    </div>
    <div class="me">
      <img src="jose.jpg" alt="Jose Platero" width="76" height="76">
      <p><b>Jose Platero.</b> I hire product, design and marketing people, and I read applications every week. Not sure it fits? <a href="{LINKEDIN}" rel="noopener">Message me and we'll do 15 minutes first.</a></p>
    </div>
  </div>
</section>

<section class="rule faq" id="faq">
  <div class="wrap">
    <div class="head"><span class="eyebrow">Questions</span></div>
    <details><summary>Who is it for?</summary><div class="ans">Anyone job hunting. Switching careers, coming back, a first job, or trained somewhere else.</div></details>
    <details><summary>Will it get me a job?</summary><div class="ans">No one can promise that. You leave with the system built. The job comes from running it in the weeks after.</div></details>
    <details><summary>Do I need to code?</summary><div class="ans">No. If you can write an email, you can run it. I send a setup guide when you register.</div></details>
    <p class="quiet-links" style="margin-top:28px"><a class="arrow" href="{POST_PRODUCT}" rel="noopener">Read the free idea first ↗</a> <a class="arrow" href="{POST_NEVER}" rel="noopener">Why you hear nothing back ↗</a></p>
  </div>
</section>

<script>
(() => {{
  const moved = {{"#price": "#seats", "#dates": "#seats", "#cta": "#seats", "#room": "#seats", "#outcomes": "#seats", "#founder": "#seats",
    "#agenda": "#morning", "#kits": "system/#box", "#interviews": "system/#interviews", "#machine": "system/#answered"}};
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
    mark(1); return;
  }}
  (async () => {{
    for (let i = 0; ; i = (i + 1) % beats.length) {{
      const b = beats[i]; const d = block(b); mark(i);
      const cmd = d.querySelector('.cmd'); const caret = document.createElement('span'); caret.className = 'caret';
      for (let k = 1; k <= b.cmd.length; k++) {{ cmd.textContent = b.cmd.slice(0, k); cmd.appendChild(caret); await wait(70); }}
      await wait(400); caret.remove();
      for (const ln of d.querySelectorAll('.ln')) {{ ln.classList.add('on'); await wait(900); }}
      await wait(3400);
    }}
  }})();
  const wow = document.getElementById('wowRow');
  new IntersectionObserver((es, o) => es.forEach(e => {{ if (e.isIntersecting) {{ wow.classList.add('seen'); o.disconnect(); }} }}), {{threshold: .3}}).observe(wow);
  const row = document.getElementById('morningRow');
  new IntersectionObserver((es, o) => es.forEach(e => {{ if (e.isIntersecting) {{ row.classList.add('seen'); o.disconnect(); }} }}), {{threshold: .4}}).observe(row);
}})();
</script>
"""
    return page("index.html", title="Job OS workshop: run your job search like a product",
                desc="One morning, five people. Leave with an AI job search system running on your own laptop. Sat Jan 16 in Toronto or Sun Jan 17 online, 10am to 2pm.",
                canonical="https://joseplatero.com/build/", current="home", body=body, depth=0)
