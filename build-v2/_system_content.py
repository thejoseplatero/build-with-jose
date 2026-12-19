"""Stage content for the System page. Every quoted line is copied from the
run files in system/run/ (the kit output), trimmed, never reworded."""

SAMPLE_NOTE = "Real job post · made-up candidate · company hidden"

def intro():
    return """
<section class="hero">
  <div class="wrap">
    <div class="hero-grid">
      <div>
        <span class="eyebrow">The System · Job OS</span>
        <h1>Every kit, at work on one real job post.</h1>
        <p class="lede">Job OS is a folder you open in Claude Code. Twenty kits, one per job in the search, and a shared memory so you never answer the same question twice. Below, each stage ran on the same two inputs. What you see is what came out.</p>
        <p class="hero-cta"><a class="btn" href="#aim">Start at stage 01</a></p>
      </div>
      <div class="out">
        <div class="out-bar"><span>The two inputs</span><span class="file">Ran Dec 18, 2026</span></div>
        <div class="out-body">
          <h4>A real job post</h4>
          <p><b>Product Manager, Assurance Platform</b> at <span class="x" aria-label="company hidden">XXXXXXXX</span>, an audit software company in Toronto. Hybrid. Public on job boards and on the company's own careers page.</p>
          <h4>A made-up candidate</h4>
          <p><b>Ana Ruiz, CPA.</b> Four years in external audit, five as a product manager at a close-management software company. Her resume, her people and her offer are invented. Nothing about the real company is.</p>
          <p class="note">Each kit ran as written. Its questions were answered as Ana. Excerpts are trimmed, never reworded. The full file is under each stage.</p>
        </div>
      </div>
    </div>
  </div>
</section>"""

def outro():
    return """
<section class="dark">
  <div class="wrap">
    <div class="head">
      <span class="eyebrow">Build It With Me</span>
      <h2>One morning to set this up on your own search.</h2>
      <p>Your post, your resume, your people. Five seats in Toronto on Jan 16, five online on Jan 17. Or start free with the ideas.</p>
    </div>
    <p class="more"><a class="btn" href="../#seats">Get a seat</a> <a class="btn ghost" href="https://loopsandletters.substack.com/">Read the free ideas</a></p>
  </div>
</section>"""

# ------------------------------------------------------------------ 02 get found
def s_found(stage, out, full, read, first, quote, md):
    body = (
        "<h4>One-liner</h4>"
        "<p class='big'>Four years auditing, five building audit readiness software: I know the difference between what an auditor asks for and what they need.</p>"
        "<h4>Alternatives · first</h4>"
        "<p class='note'>What a hiring manager does if they do not hire her:</p><ol>"
        "<li>A Big Four audit manager with PCAOB files who wants to move into product.</li>"
        "<li>Promote a senior auditor or consultant already inside " + quote("Caseware") + ".</li>"
        "<li>A general SaaS product manager with no audit background.</li>"
        "<li>Leave the seat empty and stretch the other platform PMs.</li></ol>"
        "<h4>Positioning statement · private</h4>"
        "<blockquote>Unlike a Big Four audit manager who wants to try product, I have five years of shipping software with engineering and design. Unlike a general SaaS PM, I did the fieldwork.</blockquote>"
        "<h4>Headline she picked</h4>"
        "<p>Built an evidence portal with 5 audit firms. Year end prep at 4 pilot customers went from about 3 weeks to 6 days. CPA. Product Manager, audit readiness.</p>"
        "<h4>Not this</h4>"
        "<p>Not a partner or channel manager. She has never been the main contact for an outside partner building on a product.</p>"
    )
    return stage("position", "03", "Position", "You are the product. Position it like one.",
        "Alternatives first, title last. Most people start with the title. Then the one-liner, the headline and the About all come from the same proof.",
        [("/position", "Alternatives, what only you bring, the one-liner, headlines, About", {"new", "ran"}),
         ],
        ["Her resume and profile from <code>/setup</code>", "The target post", "Five questions, one at a time, answered in her own words"],
        out("/position", "memory/positioning.md", body) + full("positioning.md", "positioning.md"))

# ------------------------------------------------------------------ 03 get answered
def s_answered(stage, out, full, read, first, quote, md):
    decode = (
        "<h4>The job · one line</h4>"
        "<p class='big'>Be the auditor inside the product team, so the AI that audit firms build on this platform holds up in an audit file.</p>"
        "<h4>Lead with · word for word</h4><ol>"
        "<li>“Launched an AI draft of variance explanations as a beta to 40 customers, with a required human review step.”</li>"
        "<li>“Built an evidence request portal for external auditors, designed with 5 audit firms. Year end prep at 4 pilot customers went from about 3 weeks to 6 days.”</li>"
        "<li>“Wrote the firm's guidance for testing journal entries, used on every engagement.” <span class='inf'>Buried at the bottom of an older role</span></li></ol>"
        "<h4>Stop worrying about</h4><p>Familiarity with ISA, GAAS, PCAOB / Experience with " + quote("Caseware") + "'s audit or engagement software / Global or multi-market product environment</p>"
        "<p class='note'>The whole decode is one printable page. <a href='samples/decode.html'>Open it</a>.</p>"
    )
    match = (
        "<p><b>Verdict: worth it</b>, because the record shows a direct fit on two of the top three pains: AI in audit work that a reviewer signs off, and audit practice brought into product decisions.</p>"
        "<table><thead><tr><th>Pain, ranked</th><th>Rung</th><th>Her proof</th></tr></thead><tbody>"
        "<tr><td>They have to define AI for audit that holds up methodologically</td><td>Budget</td><td>Direct fit. One difference to say out loud: it was built for the finance team being audited, not for the auditor.</td></tr>"
        "<tr><td>The product team builds what auditors ask for, not what they need</td><td>Real</td><td>Direct fit: four years of external audit at Brennan Kay LLP; “Wrote the firm's guidance for testing journal entries, used on every engagement”</td></tr>"
        "<tr><td>Global partners need one product contact who turns their needs into platform work</td><td>Real</td><td><b>Gap.</b> Nearest: the 5 audit firms as design partners on the portal.</td></tr>"
        "</tbody></table>"
        "<h4>Find out first</h4><p>When an AI output lands in an engagement file today, what does the reviewer see, and who signs it off?</p>"
    )
    audit = (
        "<p><b>The call: READ.</b> A CPA who did external audit and now runs the audit readiness area of a finance software product is exactly who an audit software team wants to talk to, and the page says that in its first two lines.</p>"
        "<h4>Fix 1 of 3</h4><p>Your best result is in bullet 2. Bullet 1 is a task. That's the job description. The hiring manager already has it.</p>"
        "<h4>Fix 3 of 3</h4><p>The journal entry guidance is the proof that you shaped how a whole firm audits, not just that you did audits. Right now it sits at the very bottom of the page.</p>"
    )
    pitch = (
        "<div class='more'><a class='arrow' href='/pointclickcare' target='_blank' rel='noopener'>/pointclickcare ↗</a>"
        "<a class='arrow' href='/affirm' target='_blank' rel='noopener'>/affirm ↗</a>"
        "<a class='arrow' href='/thomsonreuters' target='_blank' rel='noopener'>/thomsonreuters ↗</a></div>"
        "<p class='note'>Pitch pages built with <code>/pitch</code> for Jose's own search, live on this site. Not part of Ana's run.</p>"
    )
    m = first("matches/*.md"); a = first("audits/*.md")
    extra = (
        '<div class="two" style="margin-top:28px">'
        + "<div>" + out("/match", "memory/matches/…", match) + (full(m, "the match") if m else "") + "</div>"
        + "<div>" + out("/audit", "memory/audits/…", audit) + (full(a, "the audit") if a else "") + "</div>"
        + "</div>"
        + '<div style="margin-top:28px">' + out("/pitch · live pages", "Jose's own search", pitch) + "</div>"
    )
    return stage("answered", "03", "Get Answered", "A job post is the team telling you what they are losing.",
        "Read the post for the problem behind it. Rank the pains. Lead with your strongest real proof, quoted word for word. Name the gap before they find it.",
        [("/decode", "One post and one resume on one page: the real asks, the problem, 3 lines to lead with, the gap", {"new", "ran"}),
         ("/match", "Every pain in a posting, ranked, matched to your proof or marked as a gap", {"new", "ran"}),
         ("/audit", "Your resume read the way a hiring manager reads it: ten seconds, then deep", {"ran"}),
         ("/rewrite", "The audit's fixes, worked with you one question at a time. Nothing invented", {"ran"}),
         ("/tailor", "One resume shaped for one posting, with the honest gap report", {"ran"}),
         ("/resume-formats", "Case study, memo and other formats, matched to the reader", {"ran"}),
         ("/pitch", "A page in the company's own brand that pitches you for the role", set())],
        ["The job post, saved because posts close", "Her resume, untouched", "For /audit: five probe questions about what the page does not say"],
        out("/decode", "decode-sample.html", decode), extra)

# ------------------------------------------------------------------ 04 connect
def s_connect(stage, out, full, read, first, quote, md):
    circle = (
        "<h4>Review</h4><ul>"
        "<li>Priya: the write-up on the human review step, promised 2026-10 (about 9 weeks ago). Send it, even late.</li>"
        "<li>Wait on Tom. There is nothing in his entry he would want from you right now, and you owe him nothing.</li>"
        "<li>Wen. When did you last talk? A month is enough.</li></ul>"
        "<h4>Draft · for Priya</h4>"
        "<blockquote>Hi Priya, here is the short write-up on the human review step that I promised you at lunch in October. Sorry it took two months.<br>"
        "Would you have 30 minutes for a video call in January? I would like to hear where your AI policy group landed.</blockquote>"
        "<p class='note'>Before you send: add the write-up. The beta was Northfold's work: keep it to your own lessons, with no customer names, numbers or internal screens.</p>"
    )
    coffee = (
        "<h4>For them</h4><p>The review step write-up she asked for in October, plus a partner-level read she can use in her AI policy group.</p><p>Give: the write-up, sent before the call, because it is owed</p>"
        "<h4>Opener · real source</h4><p>“CPAB says firms should test and certify every AI tool before it is used in an audit. Is your group doing that testing, or do you lean on the vendor?”</p>"
        "<h4>The one ask</h4><p>“From a partner's seat, what makes you trust an audit software company?”</p><p>No referral ask. If she offers one, thank her and say “only if you feel you know my work well enough”.</p>"
        "<h4>Avoid</h4><p>Audit as a broken job. Say instead: “I kept fixing the same software problems by hand, so I went to work on the software.”</p>"
    )
    extra = '<div style="margin-top:28px">' + out("/coffee", "memory/coffee/2026-12-18-priya.md", coffee) + full("coffee/2026-12-18-priya.md", "the coffee plan") + "</div>"
    return stage("connect", "04", "Connect", "A few people you keep up with. Not a blast.",
        "Most people only reach out when they need something. That is exactly why it does not work. Remember people properly, give first, and the ask stays small.",
        [("/circle", "Remembers people properly: what they care about, what you owe, when to be useful again", {"ran"}),
         ("/coffee", "Plans one conversation: the give, the openers, one small ask. Never sends", {"new", "ran"}),
         ("/chemistry", "Reads how someone works from their public work, labeled as inference", {"new"})],
        ["Three people she already knows: her old audit manager, a pilot customer, a former teammate", "What each one cares about, in her words", "Nothing scraped. People in the sample are invented"],
        out("/circle", "memory/warm-circle.md", circle) + full("warm-circle.md", "warm-circle.md"), extra)

# ------------------------------------------------------------------ 06 offer
def s_offer(stage, out, full, read, first, quote, md):
    body = (
        "<h4>The read</h4>"
        "<p>The base is real but sits near the bottom of the posted range of CAD 115,000 to 130,000 (posting), and the role asks for both audit and product experience, which you have. The bonus is discretionary, so CAD 9,280 is a target, not a promise. <b>The equity has no number at all, so it cannot be counted and needs a question before anything else.</b></p>"
        "<h4>Research · sources</h4><p>Posted range for this exact role and city. One source.</p><p>This kit has no market pay data of its own and adds none.</p>"
        "<h4>The counter email</h4>"
        "<blockquote>Thank you for the offer, and for the answers on the package. I want this role.<br><br>"
        "The role asks for two things together: hands-on audit experience and product management. I bring both. […]<br><br>"
        "Based on that and the posted range for this role, I am asking for a base salary of CAD 128,000. I would also like a fourth week of vacation.</blockquote>"
        "<h4>Rehearsal · what leaked</h4>"
        "<p>Turn 3: gave a lower number, 120,000, out loud. It is now on the record. The recruiter's next move, 121,000, sat just above it.</p>"
        "<blockquote>“I would rather not name a lower number. I am asking for 128,000, because the role needs audit and product experience, and I have both.”<br>Then stop talking.</blockquote>"
        "<p class='note'>The offer is invented for the sample. Her walk-away number stays in a private box and never reaches a draft.</p>"
    )
    return stage("offer", "06", "Offer", "The first number is a starting point.",
        "Read the whole package, ask what is missing before you counter, anchor with a reason, and rehearse the call where people quietly lose money.",
        [("/offer", "Reads the package, finds what is missing, builds the counter, drafts the reply, rehearses the call", {"ran"})],
        ["A written offer: base CAD 116,000, 8% discretionary bonus, equity with no number, 3 weeks vacation, 4 business days to reply", "The posted range from the job post", "Her target and walk-away, kept private"],
        out("/offer", "memory/offers/2026-12-18-…", body) + full(first("offers/*.md"), "the offer sheet"))

def s_placeholder(sid, n, name, job):
    def f(stage, out, full, read, first, quote, md):
        return stage(sid, n, name, job, "Run still in progress.", [], [], "")
    return f

import importlib, sys
try:
    from _system_content_late import s_aim, s_interviews, s_daily
except ImportError:
    s_aim = s_placeholder("aim", "01", "Aim", "Aim at problems you already solved.")
    s_interviews = s_placeholder("interviews", "05", "Interviews", "Each interviewer is a different user.")
    s_daily = s_placeholder("daily", "07", "Every Day", "One next move. Never a menu.")

STAGE_FNS = [s_aim, s_found, s_answered, s_connect, s_interviews, s_offer, s_daily]
