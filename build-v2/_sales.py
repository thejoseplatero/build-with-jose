"""The /build front door, v4: recognition first.

Built on the old /build/system page Jose liked: each stuck point opens in
the visitor's own words, then the hiring-side read, the mindset shift,
the payoff, and what the morning does about it. One real kit line per
stuck point, set as a designed card (no screenshots).
"""
from _mdlite import quote
from _front import seat, pixel, ring, LUMA_SAT, LUMA_SUN, LINKEDIN, POST_PRODUCT, POST_NEVER

# (stage, the visitor's words, from my side of the table, old belief, the shift, the payoff, in the morning, kit, real line)
STUCK = [
    ("Aim", "I apply to everything I can find. Forty this month. Nothing sticks.",
     "From my side of the table, a generic application is obvious in about ten seconds. If you cannot say why this company, I cannot argue for you in a hiring meeting.",
     "More applications, more chances.", "Aim at problems you have already solved.",
     "Eight companies you can talk about, instead of forty you cannot.",
     "You build your target list, a reason beside every name.",
     "/aim", "MindBridge builds AI that flags unusual journal entries for audit teams, and you wrote your old firm's guidance for testing journal entries before you moved into product.", "target"),
    ("Get Found", "Nobody knows I exist.",
     "When your application does well, somebody types your name into a search box. What they find decides whether you are a person or a PDF.",
     "Posting is self promotion.", "Be the person they think of for one thing.",
     "Some roles start to come to you, because someone already links your name to that problem.",
     "You leave with the kits that write your one-liner and your posts, in your own voice.",
     "/position", "Four years auditing, five building audit readiness software: I know the difference between what an auditor asks for and what they need.", "resume"),
    ("Get Answered", "I get no reply. Not even a no. Just silence.",
     "Most of what I get sent describes duties. Vague loses, because I cannot tell what you actually did.",
     "The resume is the thing to fix.", "A job post is the team telling you what they are losing. Answer that.",
     "The same years, read properly. Replies instead of silence.",
     "You read one real post for what the team is losing, and rewrite your resume against it.",
     "/rewrite", "Made human review a required step, because an auditor will ask who approved the explanation.", "resume"),
    ("Connect", "I don't have a network.",
     "A referred candidate does not wait in the same queue. Someone is vouching, so the risk of interviewing you drops.",
     "Networking is asking for things.", "Keep up with a few people. Give first.",
     "When a role opens, you are not a stranger. Someone already knows what you are working on.",
     "You find the people who could vouch for you, and write each a first note about them, not your ask.",
     "/coffee", "No referral ask. If she offers one, thank her and say “only if you feel you know my work well enough”.", "people"),
    ("Interviews", "I get to the interview and then it just ends.",
     "There is no such thing as the interview. Each round is a different person, judging a different thing.",
     "One great story works in every room.", "Each interviewer is a different user.",
     "You walk into each round knowing what that person needs to hear. And the first number is rarely the last.",
     "You build a prep sheet for one real round, and practise the salary answer out loud.",
     "/prep", "The real goal of this round: show you can tell an auditor's request from an auditor's need, and turn it into platform work other teams build on.", "prep"),
]

def stuck_tabs():
    return "".join(
        f'<li><button type="button" role="tab" id="sk-t{i}" aria-controls="sk-p{i}" aria-selected="{"true" if i == 0 else "false"}" class="sk-tab{" on" if i == 0 else ""}">'
        f'<span class="sk-n">0{i+1} · {st}</span><span class="sk-q">“{q}”</span><i class="sk-bar"></i></button></li>'
        for i, (st, q, *_rest) in enumerate(STUCK))

def stuck_panels():
    out = []
    for i, (st, q, side, old, new, pay, morning, kit, real, icon) in enumerate(STUCK):
        out.append(f'''<div class="sk-panel" role="tabpanel" id="sk-p{i}" aria-labelledby="sk-t{i}"{"" if i == 0 else " hidden"}>
  <p class="sk-k">From the hiring side</p>
  <p class="sk-side">{side}</p>
  <div class="sk-shift"><p class="sk-old"><span>{old}</span></p><p class="sk-new">{new}</p></div>
  <div class="sk-grid">
    <div class="sk-pay"><p class="sk-k">What changes</p><p>{pay}</p></div>
    <div class="sk-am"><p class="sk-k">In the morning</p><p>{morning}</p></div>
  </div>
  <figure class="card"><div class="card-top">{pixel(icon, 4)}<code>{kit}</code><span>Real output</span></div>
    <blockquote>{quote(real)}</blockquote>
    <figcaption>From the sample run: a real public job post, a made-up candidate, company names hidden.</figcaption></figure>
</div>''')
    return "".join(out)

INBOX = """<div class="inbox" aria-hidden="true">
  <div class="ib-bar"><i></i><i></i><i></i><span>your inbox</span></div>
  <div class="ib-rows">
    <div class="ib-row"><span>Sent</span><b class="ib-num" data-to="200">0</b></div>
    <div class="ib-row"><span>Replies</span><b class="ib-num" data-to="2">0</b></div>
    <div class="ib-row ib-mute"><span>Interviews</span><b>0</b></div>
  </div>
  <div class="ib-list">
    <p><i></i><b>Thank you for applying</b><span>We received your application and will be in touch if...</span></p>
    <p><i></i><b>Your application status</b><span>After careful consideration...</span></p>
    <p><i></i><b>Thank you for applying</b><span>We received your application and will be in touch if...</span></p>
  </div>
  <div class="ib-stamp">Nothing is wrong with you.<br>You are being read by the wrong rules.</div>
</div>"""

CSS = r"""
/* ---------- v4 ---------- */
.v4-hero{padding:40px 0 60px}
.v4-hero .s-sub{max-width:36ch}
.inbox{background:var(--paper);border:var(--border);box-shadow:8px 8px 0 var(--orange);position:relative;overflow:hidden}
.ib-bar{display:flex;gap:7px;align-items:center;padding:11px 14px;border-bottom:1.5px solid var(--ink);background:var(--surface-container);font-family:var(--mono);font-size:11px;letter-spacing:.1em;color:var(--ink-mute)}
.ib-bar i{width:10px;height:10px;border-radius:50%;border:1.5px solid var(--ink)}
.ib-bar span{margin-left:8px}
.ib-rows{display:grid;grid-template-columns:repeat(3,1fr);border-bottom:1.5px solid var(--ink)}
.ib-row{padding:18px 18px 16px;border-left:1px solid var(--ink-10)}
.ib-row:first-child{border-left:0}
.ib-row span{display:block;font-family:var(--mono);font-size:10.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-mute)}
.ib-row b{display:block;font-family:var(--serif);font-size:54px;line-height:1;margin-top:6px}
.ib-mute b{color:var(--ink-20)}
.ib-list p{display:grid;grid-template-columns:12px 1fr;gap:2px 12px;padding:13px 18px;border-bottom:1px solid var(--ink-10);font-size:14px}
.ib-list i{grid-row:span 2;width:8px;height:8px;border-radius:50%;background:var(--ink-20);margin-top:6px}
.ib-list b{font-weight:600}
.ib-list span{color:var(--ink-mute);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ib-list p{opacity:0;transform:translateY(-8px);transition:opacity .4s ease,transform .4s ease}
.inbox.run .ib-list p{opacity:1;transform:none}
.inbox.run .ib-list p:nth-child(2){transition-delay:.5s}.inbox.run .ib-list p:nth-child(3){transition-delay:1s}
.ib-stamp{margin:18px;padding:16px 18px;background:var(--char);color:var(--ink-inverse);font-family:var(--serif);font-size:22px;font-weight:700;line-height:1.25;transform:rotate(-1.2deg) scale(.96);opacity:0;transition:opacity .5s ease 2.2s,transform .5s ease 2.2s}
.inbox.run .ib-stamp{opacity:1;transform:rotate(-1.2deg)}

/* sound familiar */
.sk{display:grid;grid-template-columns:400px 1fr;border:var(--border);background:var(--paper);box-shadow:var(--shadow)}
@media(max-width:980px){.sk{grid-template-columns:1fr}}
.sk-list{list-style:none;margin:0;padding:0;border-right:1.5px solid var(--ink);background:var(--surface-low)}
@media(max-width:980px){.sk-list{border-right:0;border-bottom:1.5px solid var(--ink);display:flex;overflow-x:auto}.sk-list li{flex:0 0 260px}}
.sk-tab{all:unset;box-sizing:border-box;cursor:pointer;display:block;width:100%;padding:20px 22px;border-bottom:1px solid var(--ink-10);position:relative}
.sk-tab:focus-visible{outline:3px solid var(--orange);outline-offset:-3px}
.sk-n{display:block;font-family:var(--mono);font-size:10.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-mute)}
.sk-q{display:block;margin-top:6px;font-family:var(--serif);font-size:19px;line-height:1.3;color:var(--ink-soft)}
.sk-tab.on{background:var(--paper)}
.sk-tab.on .sk-q{color:var(--ink);font-weight:700}
.sk-bar{position:absolute;left:0;bottom:-1px;height:3px;width:0;background:var(--orange)}
.sk-tab.on .sk-bar{animation:fill 9000ms linear forwards}
.sk.paused .sk-tab.on .sk-bar{animation:none;width:100%}
.sk-panel{padding:30px 34px 32px;animation:rise .45s ease}
.sk-panel[hidden]{display:none}
@media(max-width:620px){.sk-panel{padding:22px 20px 24px}}
.sk-k{font-family:var(--mono);font-size:10.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--accent-text);margin-bottom:8px}
.sk-side{font-family:var(--serif);font-size:23px;line-height:1.35;max-width:46ch}
.sk-shift{margin:24px 0;padding:18px 20px;background:var(--char);color:var(--ink-inverse)}
.sk-old{font-size:15px;color:var(--ink-inverse-mute)}
.sk-old span{background:linear-gradient(var(--orange-on-dark),var(--orange-on-dark)) no-repeat 0 55%/0% 2px;transition:background-size .6s ease .2s}
.sk-panel.go .sk-old span{background-size:100% 2px}
.sk-new{margin-top:6px;font-family:var(--serif);font-size:26px;font-weight:700;line-height:1.2;opacity:0;transform:translateY(6px);transition:opacity .5s ease .8s,transform .5s ease .8s}
.sk-panel.go .sk-new{opacity:1;transform:none}
.sk-grid{display:grid;grid-template-columns:1fr 1fr;gap:24px}
@media(max-width:620px){.sk-grid{grid-template-columns:1fr}}
.sk-grid p:not(.sk-k){font-size:16.5px;line-height:1.5}
.card{margin:24px 0 0;border:var(--border);background:var(--surface-low)}
.card-top{display:flex;align-items:center;gap:12px;padding:10px 14px;border-bottom:1px solid var(--ink-10)}
.card-top .pix{height:20px;width:auto;margin:0}
.card-top .pix rect{opacity:1;transform:none}
.card-top code{font-family:var(--mono);font-size:13px;font-weight:700}
.card-top span{margin-left:auto;font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-mute)}
.card blockquote{margin:0;padding:16px 18px 6px;font-family:var(--serif);font-size:19px;line-height:1.45}
.card figcaption{padding:4px 18px 14px;font-size:12.5px;color:var(--ink-mute)}

/* the morning */
.am{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:start}
@media(max-width:900px){.am{grid-template-columns:1fr;gap:28px}}
.am-steps{list-style:none;margin:0;padding:0;border:var(--border);background:var(--paper)}
.am-steps li{display:grid;grid-template-columns:44px 1fr;gap:4px 14px;padding:16px 20px;border-top:1px solid var(--ink-10);align-items:center}
.am-steps li:first-child{border-top:0}
.am-steps .pix{height:28px;width:auto;margin:0;grid-row:span 2}
.am-steps .pix rect{opacity:1;transform:none}
.am-steps b{font-family:var(--serif);font-size:19px}
.am-steps span{color:var(--ink-soft);font-size:15px}
.am-steps li.qa{background:var(--char);color:var(--ink-inverse)}
.am-steps li.qa span{color:var(--ink-inverse-soft)}
.am-steps li.qa .pix rect[fill="var(--ink)"]{fill:var(--ink-inverse)}

/* why not just ask AI */
.why-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border:var(--border);background:var(--paper)}
@media(max-width:820px){.why-grid{grid-template-columns:1fr}}
.wy{padding:22px 24px;border-left:1px solid var(--ink-10)}
.wy:first-child{border-left:0}
@media(max-width:820px){.wy{border-left:0;border-top:1px solid var(--ink-10)}.wy:first-child{border-top:0}}
.wy-k{display:block;font-family:var(--mono);font-size:10.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-mute);margin-bottom:8px}
.wy p{font-size:16.5px;line-height:1.5;color:var(--ink-soft)}
.wy-on{background:var(--char);color:var(--ink-inverse)}
.wy-on .wy-k{color:var(--accent-text)}
.wy-on p{color:var(--ink-inverse);font-family:var(--serif);font-size:19px;line-height:1.4}
.ba{margin:28px 0 0;display:grid;grid-template-columns:1fr auto 1.3fr;gap:20px;align-items:center}
@media(max-width:820px){.ba{grid-template-columns:1fr}.ba-arrow{transform:rotate(90deg);justify-self:start}}
.ba-col{border:var(--border);background:var(--paper);padding:18px 20px}
.ba-col p{font-family:var(--serif);font-size:18px;line-height:1.45}
.ba-col:not(.ba-after) p{color:var(--ink-mute)}
.ba-after{box-shadow:var(--shadow-accent)}
.ba-k{display:block;font-family:var(--mono);font-size:10.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-mute);margin-bottom:8px}
.ba-after .ba-k{color:var(--accent-text)}
.ba-arrow{font-size:28px;color:var(--ink-mute)}
.ba figcaption{grid-column:1/-1;font-size:13px;color:var(--ink-mute)}

@media (prefers-reduced-motion: reduce){
  .ib-list p,.ib-stamp{opacity:1;transform:none;transition:none}
  .ib-stamp{transform:rotate(-1.2deg)}
  .sk-panel{animation:none}
  .sk-old span{background-size:100% 2px;transition:none}
  .sk-new{opacity:1;transform:none;transition:none}
  .sk-tab.on .sk-bar{animation:none;width:100%}
}
"""

def front(page):
    seats = (seat("Sat Jan 16", "Toronto", "In person", 299, 349, LUMA_SAT, 7)
             + seat("Sun Jan 17", "Online", "Live", 199, 249, LUMA_SUN, 11))
    body = f"""
<section class="s-hero v4-hero">
  <div class="wrap s-grid">
    <div>
      <span class="eyebrow">Job OS · A Workshop In January</span>
      <h1>Run your job search like a product.</h1>
      <p class="s-sub">Sending applications and hearing nothing back? One morning with me, from the hiring side. You see how you are being read, and leave with a system that fixes it.</p>
      <div class="seats">{seats}</div>
      <p class="s-fine">10am to 2pm · 5 seats each · sales close Jan 14</p>
    </div>
    <div>{INBOX}</div>
  </div>
</section>

<section class="rule" id="familiar">
  <div class="wrap">
    <div class="head"><span class="eyebrow">Sound Familiar?</span><h2>Five places good people get stuck.</h2>
      <p>Pick the one that sounds like you. Here is what I see from the hiring side, the shift, and what the morning does about it.</p></div>
    <div class="sk" id="skBox">
      <ol class="sk-list" role="tablist" aria-label="Where people get stuck">{stuck_tabs()}</ol>
      <div class="sk-view">{stuck_panels()}</div>
    </div>
  </div>
</section>

<section class="rule why" id="why">
  <div class="wrap">
    <div class="head"><span class="eyebrow">Why Not Just Ask AI?</span><h2>Free advice is everywhere. A hiring read on your search is not.</h2></div>
    <div class="why-grid">
      <div class="wy"><span class="wy-k">Free advice</span><p>Rules written for everyone. Nobody has read your resume.</p></div>
      <div class="wy"><span class="wy-k">AI on its own</span><p>It writes whatever you ask. It does not know what the reader will skip.</p></div>
      <div class="wy wy-on"><span class="wy-k">The morning</span><p>I read your post, your resume and your notes the way I read applications. Five people, so I get to all of yours.</p></div>
    </div>
    <figure class="ba">
      <div class="ba-col"><span class="ba-k">Before</span><p>{quote("Launched an AI draft of variance explanations as a beta to 40 customers, with a required human review step.")}</p></div>
      <div class="ba-arrow" aria-hidden="true">→</div>
      <div class="ba-col ba-after"><span class="ba-k">After</span><p>{quote("Launched an AI draft of variance explanations as a beta to 40 customers. Made human review a required step, because an auditor will ask who approved the explanation. Reviewers kept about 6 in 10 drafts with small edits. Released to all customers in 2025 with review still required.")}</p></div>
      <figcaption>One resume line, before and after the read. Real output from the sample run, a made-up candidate. In the room, it is your line.</figcaption>
    </figure>
  </div>
</section>

<section class="rule" id="morning">
  <div class="wrap am">
    <div>
      <span class="eyebrow">The Morning · 10am To 2pm</span>
      <h2 style="font-size:clamp(30px,3.6vw,44px);line-height:1.08">Your own search, on your own laptop.</h2>
      <p class="s-sub" style="max-width:40ch">Five people, so your search gets set up, not just watched. I read your work from my side as you build it. The kits do the slow parts.</p>
      <div class="me" style="margin-top:26px"><img src="jose.jpg" alt="Jose Platero" width="76" height="76"><p><b>Jose Platero.</b> I hire product, design and marketing people, and I read applications every week.</p></div>
    </div>
    <ol class="am-steps">
      <li>{pixel("target", 4)}<b>Aim</b><span>Pick the companies worth your time.</span></li>
      <li>{pixel("resume", 4)}<b>Get Answered</b><span>Your resume, read and rewritten against a real post.</span></li>
      <li>{pixel("people", 4)}<b>Connect</b><span>The people who could vouch for you, and a first note to each.</span></li>
      <li>{pixel("prep", 4)}<b>Interviews</b><span>A prep sheet for one real round.</span></li>
      <li class="qa">{pixel("qa", 4)}<b>Live Q&amp;A</b><span>Your questions, answered from the hiring seat.</span></li>
    </ol>
  </div>
</section>

<section class="rule ring-sec">
  <div class="wrap ring-grid">
    <div>
      <span class="eyebrow">After The Morning</span>
      <h2 style="font-size:clamp(30px,3.6vw,46px);line-height:1.05">It keeps running.</h2>
      <p class="s-sub" style="max-width:34ch">Every kit stays on your laptop. Each morning, one command tells you the next move.</p>
      <p style="margin-top:22px"><a class="arrow" href="system/">See every kit</a></p>
    </div>
    <div>{ring()}</div>
  </div>
</section>

<section class="rule" id="seats">
  <div class="wrap">
    <div class="offer">
      <div class="of-l">
        <span class="eyebrow">Two Mornings · Five Seats Each</span>
        <h2>What you get.</h2>
        <ul class="ticks">
          <li>See your search the way a hiring manager reads it</li>
          <li>Know which companies to go after, and why you</li>
          <li>A resume that reads as what you actually did</li>
          <li>People who could vouch for you, before you need them</li>
          <li>Walk into your next interview knowing what that person needs to hear</li>
          <li>A live Q&amp;A from the hiring seat</li>
          <li>Every kit, yours to keep, with updates</li>
        </ul>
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
    <details><summary>Who is it for?</summary><div class="ans">Anyone job hunting who is sending applications and hearing little back. Switching careers, coming back, a first job, or trained somewhere else.</div></details>
    <details><summary>What do I bring?</summary><div class="ans">A laptop, a job post you want, and your resume. You need a paid Claude plan, about US$20 a month. No code.</div></details>
    <details><summary>Will it get me a job?</summary><div class="ans">No one can promise that. You leave with the system built. The job comes from running it in the weeks after.</div></details>
    <p class="quiet-links" style="margin-top:28px"><a class="arrow" href="{POST_PRODUCT}" rel="noopener">The free idea ↗</a> <a class="arrow" href="{POST_NEVER}" rel="noopener">Why no one replies ↗</a></p>
  </div>
</section>

<script>
(() => {{
  const moved = {{"#price": "#seats", "#dates": "#seats", "#cta": "#seats", "#room": "#morning", "#outcomes": "#seats", "#founder": "#morning",
    "#agenda": "#morning", "#stack": "#familiar", "#reframes": "#familiar", "#kits": "system/#box", "#interviews": "system/#interviews", "#machine": "system/#answered"}};
  if (moved[location.hash]) location.replace(moved[location.hash]);
}})();
(() => {{
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const ib = document.querySelector('.inbox');
  const count = () => {{
    ib.classList.add('run');
    ib.querySelectorAll('.ib-num').forEach(n => {{
      const to = +n.dataset.to;
      if (still) {{ n.textContent = to; return; }}
      const t0 = performance.now(), dur = to > 10 ? 1400 : 900;
      const step = t => {{ const k = Math.min(1, (t - t0) / dur); n.textContent = Math.round(to * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(step); }};
      requestAnimationFrame(step);
    }});
  }};
  if (ib) setTimeout(count, still ? 0 : 400);

  const box = document.getElementById('skBox');
  if (box) {{
    const tabs = [...box.querySelectorAll('.sk-tab')], panels = [...box.querySelectorAll('.sk-panel')];
    let cur = 0, timer = null;
    const go = (n, user) => {{
      cur = (n + tabs.length) % tabs.length;
      tabs.forEach((t, k) => {{ const on = k === cur; t.classList.toggle('on', on); t.setAttribute('aria-selected', on); }});
      panels.forEach((p, k) => {{ p.hidden = k !== cur; p.classList.remove('go'); }});
      requestAnimationFrame(() => requestAnimationFrame(() => panels[cur].classList.add('go')));
      const bar = tabs[cur].querySelector('.sk-bar'); bar.style.animation = 'none'; bar.offsetWidth; bar.style.animation = '';
      if (user) {{ box.classList.add('paused'); clearTimeout(timer); timer = null; }}
    }};
    tabs.forEach((t, k) => t.addEventListener('click', () => go(k, true)));
    box.querySelector('.sk-list').addEventListener('keydown', e => {{
      if (e.key === 'ArrowDown' || e.key === 'ArrowRight') {{ e.preventDefault(); go(cur + 1, true); tabs[cur].focus(); }}
      if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') {{ e.preventDefault(); go(cur - 1, true); tabs[cur].focus(); }}
    }});
    const tick = () => {{ if (box.classList.contains('paused')) return; go(cur + 1); timer = setTimeout(tick, 9000); }};
    new IntersectionObserver((es, o) => es.forEach(e => {{ if (e.isIntersecting) {{ go(0); if (!still) timer = setTimeout(tick, 9000); else box.classList.add('paused'); o.disconnect(); }} }}), {{threshold: .3}}).observe(box);
  }}
}})();
</script>
"""
    return page("index.html", title="Job OS workshop: run your job search like a product",
                desc="Sending applications and hearing nothing back? One morning with Jose, from the hiring side. Sat Jan 16 in Toronto or Sun Jan 17 online, 10am to 2pm.",
                canonical="https://joseplatero.com/build/", current="home", body=body, depth=0)
