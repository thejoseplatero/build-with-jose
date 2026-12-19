"""Stages that grew in the overnight pass: Set Up, Get Found (the content
pipeline), Get Answered (plus rewrite, tailor, formats), Connect, Interviews
(plus chemistry, case), and the daily loop. Same quoting rule."""
import _system_content as A
import _system_content_late as B

# One real line per kit for the journey strip: (kit, stage anchor, line copied from its output)
JOURNEY = [
    ("/aim", "aim", "Rank: 1 of 7. Skill 5, Market 5, Pull 5"),
    ("/dossier", "interviews", "Auditors will not rely on AI output they cannot defend. STRONG"),
    ("/decode", "answered", "The job in one sentence: be the auditor inside the product team, so the AI that audit firms build on this platform holds up in an audit file."),
    ("/match", "answered", "Verdict: worth it, because the record shows a direct fit on two of the top three pains …"),
    ("/tailor", "answered", "Worth tailoring. The top three signals are strong matches, and the biggest gap, partners, is one you can name first."),
    ("/coffee", "connect", "From a partner's seat, what makes you trust an audit software company?"),
    ("/chemistry", "interviews", "The one habit to fix: Say the result first, in the record's exact words, before any context."),
    ("/prep", "interviews", "The real goal of this round: show you can tell an auditor's request from an auditor's need …"),
    ("/case", "interviews", "She named that second number herself in step 4. It was the guardrail all along."),
    ("/offer", "offer", "… I am asking for a base salary of CAD 128,000."),
]

def add(html, extra):
    """Append a block at the end of a stage section's wrap."""
    i = html.rstrip().rfind("  </div>\n</section>")
    return html[:i] + extra + "\n" + html[i:] if i > 0 else html + extra

def shots(*figs):
    return '<div class="shots">' + "".join(figs) + "</div>"

def s_aim(stage, out, full, read, first, quote, md, shot):
    h = B.s_aim(stage, out, full, read, first, quote, md)
    return add(h, shots(shot("img/target-list.png", "The target list page the kit wrote, company names blacked out",
                             "The page /aim writes next to the markdown. Top of it, names hidden.")))

def pending(stage, sid, name, job):
    return stage(sid, "", name, job, "Run in progress.", [], [], "")

def s_setup(stage, out, full, read, first, quote, md, shot):
    guide = (
        "<p class='note'>/guide, the first time it runs. Chat output, shown in full.</p>"
        "<blockquote>Welcome to your Job OS, Ana.<br><br>"
        "Everything here is a conversation. Type a command, answer in your own words, and it saves what it learns in memory/ so no kit asks twice.<br><br>"
        "Five things to know:<br>1. Type / to see every kit. Type /guide when you are lost.<br>"
        "2. Answers can be short. \"skip\" and \"not sure\" always work.<br>"
        "3. Nothing is sent anywhere. You copy, you send, you post.<br>"
        "4. Start a new task with /clear. Your files stay; the chat gets light again.<br>"
        "5. Use Sonnet to make your plan last: /model sonnet. More: /guide limits. Slow typist? /guide typing.<br><br>"
        "Next: /launch &nbsp; Your first week planned, and your own page.</blockquote>"
    )
    week = (
        "<p class='note'>/launch asked two questions: which company first, and what time each morning. Then it planned the week on real dates.</p>"
        "<table><tbody>"
        "<tr><td>Sat Dec 19</td><td>" + quote("/tailor for Blue J: paste the posting link") + "</td></tr>"
        "<tr><td>Sun Dec 20</td><td>" + quote("Send your Blue J application. You send it yourself.") + "</td></tr>"
        "<tr><td>Mon Dec 21</td><td>/story-miner: one voice note</td></tr>"
        "<tr><td>Tue Dec 22</td><td>/circle: add 4 people, then /circle draft one</td></tr>"
        "<tr><td>Wed Dec 23</td><td>" + quote("/pitch for Blue J: start the page") + "</td></tr>"
        "<tr><td>Thu Dec 24</td><td>Quiet search: nothing public. No post today.</td></tr>"
        "</tbody></table>"
        "<p class='note'>Every day also starts with /today and ends with scout.</p>"
    )
    extra = ('<div class="two" style="margin-top:28px"><div>'
             + shot("img/my-job-os.png", "Ana's my-job-os page", "/launch: her whole system on one page, in the colors she picked with /brand.")
             + "</div><div>" + out("/launch", "memory/week-one.md", week) + "</div></div>")
    return stage("setup", "", "Set Up", "One folder, one memory, a week planned.",
        "Ten minutes of questions, once. After that no kit asks you twice. At the end of day one, the whole system sits on one page with a week planned on real dates.",
        [("/setup", "One interview about you, written to memory: profile, resume copy, facts", set()),
         ("/launch", "Your whole system on one page, and week one on real dates", {"ran"}),
         ("/guide", "Lost? Where you are, and the one thing to type next", {"ran"}),
         ("/start", "The repo's router: reads memory, names the next move", set())],
        ["Her resume", "Ten minutes of answers: background, target roles, where, when", "For /launch: first company, and a time each morning"],
        out("/guide", "chat answer", guide), extra)

def s_pipeline(stage, out, full, read, first, quote, md, shot):
    ledger = (
        "<p class='note'>8 entries, from her resume, her own words on file, and one voice note about her hardest project.</p>"
        "<h4>One entry</h4>"
        "<p><b>I kept the review step required</b> · type: decision</p>"
        "<blockquote>“In the beta a few customers asked me to turn it off. Their point was fair. If I have to review every draft, where is the time saving?”</blockquote>"
        "<blockquote>“When I read an explanation on a file, the first thing I asked was who wrote this and who approved it. An auditor will ask that. And the software is not an answer. Not for an auditor.”</blockquote>"
        "<p>lane: The clearest case of building for what the auditor will ask, not what the customer asked for.</p>"
        "<h4>Private · checked first</h4>"
        "<p>Never name Northfold customers or the five audit firms. Nothing that says you are looking.</p>"
    )
    post = (
        "<p class='note'>Her voice profile is marked THIN: no past posts, so it learned from the voice note and three chat answers, and wrote one draft only.</p>"
        "<blockquote>In the beta, a few customers asked me to turn off the review step.<br><br>"
        "At work, our product has an AI that writes the first draft of a variance explanation. Why an account moved from last year. A person has to review it.<br><br>"
        "Their point was fair. If I have to review every draft, where is the time saving?<br><br>"
        "But I was an auditor for four years. On a file, the first thing I asked was who wrote this and who approved it. An auditor will ask that. And the software is not an answer.<br><br>"
        "So I kept the review step required. Reviewers kept about 6 in 10 drafts with small edits. I think that is ok? I am honestly not sure.<br><br>"
        "It went to everyone in 2025, review step still required. I do not have a before and after number for time. I still think it was right. But I would like the number.</blockquote>"
        "<h4>Thrown away</h4>"
        "<p>“So the review step stayed required.” : passive. In every sample she says what she did.</p>"
        "<p>Her reason: “It did not stay. I kept it. It was my call, and people should know who made it.”</p>"
    )
    slides = "".join(shot(f"img/carousel-{i}.png", f"Carousel slide {i} of 6", f"Slide {i}") for i in range(1, 7))
    extra = (
        '<div class="two" style="margin-top:28px"><div>'
        + out("/voice-and-tone", "memory/voice/drafts/…-review-step.md", post)
        + "</div><div>"
        + shot("img/brand-preview.png", "The brand preview page the kit wrote", "/brand: her colors, font and sign-off, with a preview. She chose dark green and wrote “Never: bright orange”.")
        + "</div></div>"
        + '<div class="head" style="margin:56px 0 0"><span class="eyebrow">/teaser-video · Carousel</span>'
        + "<p>Six slides, rendered as a PDF she can upload. Her search is quiet, so the kit stopped. She said: “Make the carousel anyway. It stays on my computer. I will not post it until my search can be public.” "
        + "<a href='samples/review-step-carousel.pdf'>Open the PDF</a>.</p></div>"
        + '<div class="shots car">' + slides + "</div>"
    )
    return stage("found", "", "Get Found", "Post the true stories you already have.",
        "The best thing you will ever post already happened to you. Mine it once, write it in your own voice, give it your own look, and post one or two a week.",
        [("/story-miner", "Mines your own record for true stories, into a ledger you draft from for months", {"ran"}),
         ("/voice-and-tone", "Learns how you write, drafts posts in that voice, throws out what is not you", {"ran"}),
         ("/brand", "Your colors, fonts, name and link, with a preview of a post, a slide and a video frame", {"ran"}),
         ("/teaser-video", "One story into a carousel PDF or a 20 to 25 second silent video", {"ran"})],
        ["Her resume and her own words already on file", "One voice note: her hardest project", "No past posts. Her search is quiet"],
        out("/story-miner", "memory/story-ledger.md", ledger), extra)

def s_answered(stage, out, full, read, first, quote, md, shot):
    h = A.s_answered(stage, out, full, read, first, quote, md)
    rewrite = (
        "<h4>Before</h4><p>Launched an AI draft of variance explanations as a beta to 40 customers, with a required human review step.</p>"
        "<h4>After</h4><p>Launched an AI draft of variance explanations as a beta to 40 customers. Made human review a required step, because an auditor will ask who approved the explanation. Reviewers kept about 6 in 10 drafts with small edits. Released to all customers in 2025 with review still required.</p>"
        "<h4>Before</h4><p>Work with engineering, design, sales and support across Toronto and Lisbon.</p>"
        "<h4>After</h4><p>Handle the tickets support and sales send when an auditor is pushing back on a customer, and work out what the auditor actually needs. Team across Toronto and Lisbon.</p>"
        "<p class='note'>Six more questions, one at a time, to get there. Every answer is in her own words, on file.</p>"
    )
    gaps = (
        "<p><b>Worth tailoring.</b> The top three signals are strong matches, and the biggest gap, partners, is one you can name first.</p>"
        "<h4>Gap report</h4><ul>"
        "<li><b>Primary product contact for global partners.</b> No real evidence. Move: name it in the interview before they do, then the 5 design partners.</li>"
        "<li><b>Platform thinking.</b> Nothing on record. Move: say it plainly.</li>"
        "<li><b>Global or multi-market product.</b> Toronto and Lisbon is two sites, one market. Move: do not stretch it.</li></ul>"
        "<h4>What to build next</h4><ol><li>Own one outside partner end to end at Northfold.</li><li>Ship one capability another team builds on.</li><li>Read the PCAOB QC 1000 materials.</li></ol>"
    )
    memo = (
        "<p class='note'>For a hiring manager, the formats skill picked a one-page memo as a leave-behind, next to the plain resume.</p>"
        "<blockquote>Re: What AI-assisted audit should look like</blockquote>"
        "<p>“A plan built from my own past work above. It is not based on any inside knowledge of the team.”</p>"
        "<p>“I have no adoption number for the portal and no time-saved number for the AI draft. I will not estimate either.”</p>"
    )
    return add(h, shots(
        shot("img/decode.png", "The one-page decode the kit wrote", "/decode: the printable page, as written.", "samples/decode.html"),
        shot("img/audit.png", "The resume audit report the kit wrote", "/audit: the report page, top of it."),
        shot("img/tailor.png", "The tailored resume with a note under every changed line", "/tailor: every changed line says why, in the posting's own words."))
      + '<div class="three" style="margin-top:28px">'
      + "<div>" + out("/rewrite", "memory/resume/…-rewrite.md", rewrite) + "</div>"
      + "<div>" + out("/tailor", "the gap report", gaps) + "</div>"
      + "<div>" + out("/resume-formats", "a memo, 2 pages", memo) + "</div></div>")

def s_connect(stage, out, full, read, first, quote, md, shot):
    return A.s_connect(stage, out, full, read, first, quote, md)

def s_interviews(stage, out, full, read, first, quote, md, shot):
    h = B.s_interviews(stage, out, full, read, first, quote, md)
    drill = (
        "<p class='note'>Claude plays one work style as the interviewer. Both sides are written out, then scored. This one is a Driver, Commander type: give me your call fast.</p>"
        "<blockquote><b>INTERVIEWER:</b> I can hire a Big Four audit manager with PCAOB files who wants to move into product. Why you?<br><br>"
        "<b>ANA:</b> Honestly, I'm not strong on PCAOB, so that's fair. But I have shipped. The portal cut year end prep by about 70 percent for our customers […]<br><br>"
        "<b>INTERVIEWER:</b> Seventy percent for all your customers?</blockquote>"
        "<h4>Score · answer 3</h4>"
        "<p><b>0 on every column.</b> Bent fact, so the whole answer scores 0. The fact: “cut year end prep by about 70 percent for our customers”. The record says “Year end prep at 4 pilot customers went from about 3 weeks to 6 days.” The percentage is new and “our customers” is not “4 pilot customers”.</p>"
        "<h4>The habit to fix</h4>"
        "<p class='big'>Say the result first, in the record's exact words, before any context.</p>"
        "<p>For answer 3, the honest version of the same point: “A Big Four manager knows PCAOB files better than I do. I have five years of shipping with engineering and design. At four pilot customers, the portal took year end prep from about three weeks to six days.”</p>"
    )
    case = (
        "<p class='note'>A practice product case built on the company's real early-access feature. Numbers in it are labeled practice numbers.</p>"
        "<table><thead><tr><th>Step</th><th>Score</th><th>Why</th></tr></thead><tbody>"
        "<tr><td>6. Decide, and what I gave up</td><td>2</td><td>Under challenge: “it changes the order, not the decision”, with a reason.</td></tr>"
        "<tr><td>7. How I would know it worked</td><td>1</td><td>Started with a vanity number, “adoption”. Moved to “fewer second requests per engagement” only after a push. No guardrail.</td></tr>"
        "</tbody></table>"
        "<p><b>Total: 14/16.</b> Time: over by about 3 minutes.</p>"
        "<blockquote>One number: second requests per engagement. One I would watch so we do not break something: how often an item marked complete is later sent back by a reviewer.</blockquote>"
        "<p>She named that second number herself in step 4. It was the guardrail all along.</p>"
    )
    return add(h, '<div class="two" style="margin-top:28px">'
               + "<div>" + out("/chemistry practice", "memory/practice/…-commander.md", drill) + "</div>"
               + "<div>" + out("/case practice", "memory/cases/…-practice-product.md", case) + "</div></div>")

def s_loop(stage, out, full, read, first, quote, md, shot):
    today = (
        "<p class='note'>The full answer, on the morning after everything above ran.</p>"
        "<blockquote>Today, 2026-12-18<br><br>Do this first: /circle draft Priya<br>"
        "You owe her a short write-up on the human review step, promised in 2026-10 (memory/warm-circle.md). Her Next date is 2026-12-23.</blockquote>"
        "<p class='note'>Nothing else qualified, so nothing else is listed. Posts are left out because her search is quiet.</p>"
    )
    brief = (
        "<p><b>This run is the baseline.</b> There is no earlier brief, so nothing is flagged NEW. The next run compares against this one.</p>"
        "<p>" + quote("Biggest news: Blue J raised US$176 million on 2026-11-10 and plans to grow from 80 to nearly 200 people by the end of 2026, many of them in Toronto") + " (The Logic, 2026-11-10).</p>"
        "<p>" + quote("The one move today: apply to Blue J's Product Manager role (link below), by Wednesday, December 23 at the latest.") + "</p>"
        "<p class='note'>Two of her seven companies had no news in sixty days. The brief says so instead of padding.</p>"
    )
    retro = (
        "<p><b>Total actions: 22</b> (1 application, 1 match, 1 tailored resume, 3 people added, 1 coffee plan, 1 kept draft, 2 company reads, 1 prep sheet, 2 case files, 1 drill, 1 brief, 7 other pieces). Last week: no retro.</p>"
        "<h4>The seven fallacies · 3</h4>"
        "<p>Networking as asking: Seen: you owe Priya the review step write-up, promised in 2026-10, about two months ago, and no conversation happened this week with anyone</p>"
        "<h4>Next week · one move</h4>"
        "<p>Monday morning, write the short review step write-up for Priya. Your kept draft has most of it. Then type /circle draft Priya to write the note that sends it. It is the oldest promise you have, and her Next date is 2026-12-23.</p>"
    )
    extra = ('<div class="two" style="margin-top:28px"><div>' + out("/scout", "memory/briefs/2026-12-18-target-brief.md", brief)
             + "</div><div>" + out("/retro", "memory/retros/2026-12-18.md", retro) + "</div></div>")
    return stage("loop", "", "The Loop", "One move each morning. Ten minutes on Friday.",
        "This is what runs the system after day one. /today reads everything the kits saved and names one move. /scout checks your companies. /retro counts what you did, not who replied.",
        [("/today", "Every morning: the one move that matters, with the exact thing to type", {"ran"}),
         ("/scout", "Your companies, checked for real news and matching roles. Quiet days are reported as quiet", {"ran"}),
         ("/retro", "Friday: actions counted, the seven fallacies, one move for next week", {"new", "ran"}),
         ("/launch refresh", "Once a week: the page and the plan, brought up to date", set())],
        ["Everything the other kits saved in <code>memory/</code>", "Today's date", "Nothing typed by her"],
        out("/today", "chat answer", today), extra)
