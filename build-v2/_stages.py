"""System page content, in the order of the system map.

Rule for every excerpt: copied from a run file in _run/ (or the kit's own
chat output, noted where so), trimmed, never reworded.
"""
import _system_content as A
import _system_content_late as B
import _stages_new as N

LINKS = {"kits": "/build/kits/", "start": "/build/start/"}

def intro():
    return """
<section class="hero sys-hero">
  <div class="wrap">
    <div class="hero-grid">
      <div>
        <span class="eyebrow">The System · Job OS</span>
        <h1>Run your job search like a product.</h1>
        <p class="lede">You are the product. The hiring team is the user. Job OS is the system that runs it: 25 kits in a folder you open in Claude Code, one shared memory, eight stages and a daily loop. Here is every stage at work on one real job post.</p>
        <p class="hero-cta"><a class="btn" href="#journey">Follow one post</a> <a class="arrow" href="#box">See all 25 kits</a></p>
      </div>
      <div class="out">
        <div class="out-bar"><span>The two inputs</span><span class="file">Ran Dec 18, 2026</span></div>
        <div class="out-body">
          <h4>A real job post</h4>
          <p><b>Product Manager, Assurance Platform</b> at <span class="x" aria-label="company hidden">XXXXXXXX</span>, an audit software company in Toronto. Hybrid. Public on job boards and on the company's own careers page.</p>
          <h4>A made-up candidate</h4>
          <p><b>Ana Ruiz, CPA.</b> Four years in external audit, five as a product manager at a close-management software company. Her resume, her people and her offer are invented. Nothing about the real company is.</p>
          <p class="note">Each kit ran as written, its questions answered as Ana. Excerpts are trimmed, never reworded. Company names are blacked out.</p>
        </div>
      </div>
    </div>
  </div>
</section>"""

def journey(quote):
    steps = N.JOURNEY
    cards = "".join(
        f'<a class="jstep" href="#{sid}"><span class="jn">{i:02d}</span><code>{cmd}</code><span class="jq">{quote(line)}</span></a>'
        for i, (cmd, sid, line) in enumerate(steps, 1))
    return f"""
<section class="journey" id="journey">
  <div class="wrap">
    <div class="head">
      <span class="eyebrow">One Post · Start To Finish</span>
      <h2>One job post, through the whole system.</h2>
      <p>Each step reads what the one before it saved. One real line from each kit's output. Tap a step to see the rest.</p>
    </div>
  </div>
  <div class="jtrack" role="list">{cards}</div>
</section>"""

# 25 kits + 2 helpers, from the system map. "dl" = in the 17-kit download, "new" = PR kits, "help" = helper.
BOX = [
    ("Set Up", [("/setup", "One interview, so no kit asks you twice", "dl"),
                ("/launch", "Your whole system on one page, and a week planned on real dates", "dl"),
                ("/guide", "Lost? Where you are and what to type next", "help"),
                ("/start", "The repo's router: reads memory, names the next move", "help")]),
    ("Aim", [("/aim", "5 to 10 ranked companies, each with a reason and job-board proof", "dl"),
             ("/scout", "Morning check on your targets: real news, matching roles", "dl"),
             ("/dossier quick", "Ten minutes on a company before it goes on the list", "new")]),
    ("Position", [("/position", "Alternatives first, title last: one-liner, headlines, About", "new")]),
    ("Get Found", [("/story-miner", "Mines your own record for true stories", "dl"),
                   ("/voice-and-tone", "Learns how you write, drafts posts in your voice", "dl"),
                   ("/brand", "Your colors, fonts, name and link, with a preview", "dl"),
                   ("/teaser-video", "One story into a carousel PDF or a short silent video", "dl")]),
    ("Get Answered", [("/decode", "One post and one resume on one page", "new"),
                      ("/match", "Ranks the pains in a post and maps your proof to each", "new"),
                      ("/audit", "Your resume read in ten seconds, then three fixes", "dl"),
                      ("/rewrite", "The fixes, worked with you one question at a time", "dl"),
                      ("/tailor", "One resume for one post, with the honest gap", "dl"),
                      ("/resume-formats", "Case study, memo and other formats for the reader", "dl"),
                      ("/pitch", "A page in the company's own style for one role", "dl")]),
    ("Connect", [("/circle", "Remembers people, flags who you have gone quiet with", "dl"),
                 ("/coffee", "Plans one real conversation: the give, one small ask", "new"),
                 ("/chemistry", "How someone works, read from public work, labeled inference", "new")]),
    ("Interviews", [("/dossier", "The company read eight rungs deep, pains triangulated", "new"),
                    ("/prep", "One sheet per round, and a debrief after", "dl"),
                    ("/case", "Think out loud, then decide: live practice, take-home plan", "new")]),
    ("Offer", [("/offer", "Reads the package, builds the counter, rehearses the call", "dl")]),
    ("The Loop", [("/today", "One move each morning, two more at most", "dl"),
                  ("/retro", "Friday: actions counted, one move for next week", "new")]),
]

def box():
    cols = []
    for name, rows in BOX:
        li = "".join(
            f'<li><code>{c}</code><span>{d}</span>'
            + ('<i class="tg new">New</i>' if t == "new" else '<i class="tg help">Helper</i>' if t == "help" else "")
            + "</li>" for c, d, t in rows)
        cols.append(f'<div class="bx"><h3>{name}</h3><ul>{li}</ul></div>')
    return f"""
<section class="box-sec" id="box">
  <div class="wrap">
    <div class="head">
      <span class="eyebrow">In The Box</span>
      <h2>25 kits and 2 helpers, one line each.</h2>
      <p>Seventeen are in the download today, tested on real searches. The eight marked New ran on this sample and are being tested. They are not in the download yet.</p>
    </div>
    <div class="bxgrid">{''.join(cols)}</div>
    <p class="more"><a class="arrow" href="{LINKS['kits']}">The download</a> <a class="arrow" href="{LINKS['start']}">How to install it</a></p>
  </div>
</section>"""

def wont():
    rows = [
        ("Nothing invented, ever.", "No made-up numbers, no phantom jobs, no guessed dates. When a kit does not know, it says so and asks."),
        ("It never sends anything.", "Every note, post and counter is a draft. You read it, change it, and send it yourself."),
        ("Quiet days are reported as quiet.", "A system that makes up urgency gets ignored by week two. Nothing new is a real answer."),
        ("Your files stay on your laptop.", "Plain text in one folder. No database, no account, nothing to log into."),
    ]
    li = "".join(f"<div class='wn'><h3>{h}</h3><p>{p}</p></div>" for h, p in rows)
    return f"""
<section class="dark" id="wont">
  <div class="wrap">
    <div class="head"><span class="eyebrow">What It Won't Do</span><h2>The rules every kit runs on.</h2></div>
    <div class="wgrid">{li}</div>
  </div>
</section>"""

def outro():
    return A.outro()

def _wrap(f):
    return lambda stage, out, full, read, first, quote, md, shot: f(stage, out, full, read, first, quote, md)

STAGE_FNS = [N.s_setup, N.s_aim, _wrap(A.s_found), N.s_pipeline, N.s_answered,
             N.s_connect, N.s_interviews, _wrap(A.s_offer), N.s_loop]
