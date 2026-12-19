"""Stages 01, 05 and 07. Same rule: quoted from the run files, trimmed, never reworded."""

def s_aim(stage, out, full, read, first, quote, md):
    rows = [
        ("1", "Caseware", "anchor", "Caseware wants a product manager who can talk to auditors as a peer and shape AI in audit, and you are a former audit supervisor who built an auditor evidence portal and an AI draft with human review.", "5 · 5 · 5"),
        ("2", "Blue J", "grower", "Blue J builds AI tax research for accountants, and you have shipped AI drafts that accountants must review before they rely on them.", "3 · 5 · 4"),
        ("3", "MindBridge", "wildcard", "MindBridge builds AI that flags unusual journal entries for audit teams, and you wrote your old firm's guidance for testing journal entries before you moved into product.", "5 · 1 · 5"),
        ("4", "Prophix", "grower", "Prophix builds close management and account reconciliation software, the same area you own at Northfold today.", "4 · 3 · 4"),
    ]
    tr = "".join(f"<tr><td>{r}</td><td>{quote(c)}</td><td>{b}</td><td>{quote(w)}</td><td>{s}</td></tr>" for r, c, b, w, s in rows)
    body = (
        "<h4>Market read</h4>"
        "<p>" + quote("You have three roles open today at your level in Toronto, at two companies: Caseware (Product Manager, Assurance Platform, and Senior Product Manager, North American Financial Reporting) and Blue J (Product Manager). The other audit software roles at your level are live in Amsterdam, Vancouver or the US only.") + "</p>"
        "<h4>Ranked · 4 of 7 shown</h4>"
        "<table><thead><tr><th>#</th><th>Company</th><th>Bucket</th><th>Why</th><th>Skill · Market · Pull</th></tr></thead><tbody>" + tr + "</tbody></table>"
        "<h4>The gap · rank 1</h4>"
        "<p>The Assurance role says you would be the main product contact for global partners. You told /setup you have never been the main contact for an outside partner building on your product.</p>"
        "<h4>First move</h4>"
        "<p>Apply to Product Manager, Assurance Platform on " + quote("Caseware") + "'s own board by Tuesday, December 22. Lead with the evidence portal you built with 5 audit firms. Apply privately, nothing public.</p>"
        "<h4>Cut · never re-propose</h4>"
        "<p>" + quote("DataSnipper, cut 2026-12-18: you will not move to Amsterdam. Seen live: Senior Product Manager, Client Communication (audit evidence requests), Amsterdam") + "</p><p class='note'>Right work, wrong city.</p>"
        "<p class='note'>Company names are hidden here too. Every role, range and date in the full file was checked on a live careers page and linked.</p>"
    )
    return stage("aim", "01", "Aim", "Aim at problems you already solved.",
        "Fit, not eligibility. A short list of companies with a problem you have already solved somewhere else, each with a written reason, a gap and a first move.",
        [("/setup", "Ten minutes, once. An interview about you, written to memory", set()),
         ("/aim", "5 to 10 targets from live research, scored on skill, market and your own pull", {"ran"}),
         ("/scout", "Every morning: what changed at your targets, and roles that match", set()),
         ("/dossier quick", "Ten minutes on a company before it goes on the list", {"new"})],
        ["Her profile and resume", "Her own pull scores and her hard nos", "Live careers pages: 12 postings read on Dec 18"],
        out("/aim", "memory/target-list.md", body) + full("target-list.md", "the target list"))

def s_interviews(stage, out, full, read, first, quote, md):
    tri = [
        ("Auditors will not rely on AI output they cannot defend", "STRONG", "S2 AI variance draft"),
        ("Client requests live outside the audit file; data gets re-keyed", "STRONG", "S1 Evidence request portal"),
        ("Platform must keep up with moving standards", "STRONG", "S6 Journal entry guidance. No work against ISA, GAAS or PCAOB on record"),
        ("Requests from partners and markets outrun the team's ability to judge them", "MEDIUM", "This is the gap"),
        ("Cloud reliability in busy season", "WEAK (one source)", "none on record"),
    ]
    tr = "".join(f"<tr><td>{quote(a)}</td><td><b>{b}</b></td><td>{quote(c)}</td></tr>" for a, b, c in tri)
    dossier = (
        "<p class='note'>The company is private, so there are no filings and no earnings calls. The dossier says so instead of guessing.</p>"
        "<h4>Pain triangulation</h4>"
        "<table><thead><tr><th>Pain</th><th>Strength</th><th>Her closest proof</th></tr></thead><tbody>" + tr + "</tbody></table>"
        "<p class='note'>Strong means two independent sources from different rungs: a standards change, a vendor release, a competitor's own words, the posting.</p>"
        "<h4>Hypothesis 1 of 3</h4>"
        "<blockquote>" + quote("Caseware says every agent suggestion is a draft that needs an explicit decision by the practitioner. Is recording and defending that decision something this team owns day to day?") + "</blockquote>"
        "<p>If yes: tell the AI variance draft story, and the choice to require a named reviewer. If no: ask which team owns the review trail, and what the " + quote("Domain Platform") + " team owns instead.</p>"
        "<p class='inf' style='display:inline-block;margin-top:10px'>Inference</p> <span>All three vendors now ship risk agents and all three say the auditor keeps the decision. The difference will be in how the review is recorded and defended, not in whether an agent exists.</span>"
        "<p class='note'>The full dossier is 222 lines and 30 sources. It is not on this page because nearly every line names the company.</p>"
    )
    prep = (
        "<h4>The real goal</h4>"
        "<p class='big'>Show you can tell an auditor's request from an auditor's need, and turn it into platform work other teams build on.</p>"
        "<h4>This interviewer</h4>"
        "<p>No name yet. This read comes from the role only. <span class='inf'>Inference</span> The manager is most likely the Group Product Manager, " + quote("Domain Platform") + ", or the Director of Product above it. If the Group PM is not hired yet, you may be meeting the Director.</p>"
        "<h4>The honest gap</h4>"
        "<blockquote>No. I have not been the main contact for a partner building on our platform. The closest thing I have done: for about six months I ran a monthly design call with a manager or senior from each of five audit firms, and they shaped the evidence portal.</blockquote>"
        "<h4>Likely questions</h4>"
        "<table><thead><tr><th>Their question</th><th>What you use</th></tr></thead><tbody>"
        "<tr><td>How do you tell what an auditor asks for from what they need?</td><td>S1: account and assertion instead of free text</td></tr>"
        "<tr><td>Where should AI help in an audit, and where should it stop?</td><td>S2: the required review step</td></tr>"
        "<tr><td>How do you use AI tools in your own work?</td><td>Not on record. Answer only with what you really do, or say so. Homework</td></tr>"
        "</tbody></table>"
        "<h4>Honest concern · ask it</h4>"
        "<p>“I saw the role listed earlier this year and posted again in August. What changed in the role between the two?”</p>"
    )
    extra = '<div style="margin-top:28px">' + out("/prep · hiring manager", "memory/prep/2026-12-18-…", prep) + "</div>"
    return stage("interviews", "05", "Interviews", "Each interviewer is a different user.",
        "Do the research the other candidates skip, then do user research on the person in the room: what they are judged on, and what would make them look bad if they hired wrong.",
        [("/dossier", "The company read eight rungs deep: market, money, product, org, team. Pains triangulated", {"new", "ran"}),
         ("/prep", "One sheet per round: the goal, your stories, likely questions, the honest gap", {"ran"}),
         ("/chemistry", "How this person works, read from public work. Labeled inference. Practice drills", {"new", "ran"}),
         ("/case", "Think out loud in case and take-home rounds: restate, assume, decide, say why", {"new", "ran"})],
        ["Hiring manager round booked, name not known", "26 public pages read for the dossier", "Every earlier kit's output, from memory"],
        out("/dossier full", "memory/dossiers/…", dossier), extra)

def s_daily(stage, out, full, read, first, quote, md):
    files = [
        ("profile.md", "/setup"), ("resume/original.md", "/setup"), ("facts.md", "every kit"),
        ("target-list.md", "/aim"), ("positioning.md", "/position"), ("audits/2026-12-18-audit.md", "/audit"),
        ("matches/…-assurance-platform.md", "/match"), ("warm-circle.md", "/circle"), ("coffee/2026-12-18-priya.md", "/coffee"),
        ("dossiers/…md", "/dossier"), ("stories.md", "/prep"), ("prep/…-hiring-manager.md", "/prep"),
        ("offers/2026-12-18-….md", "/offer"), ("briefs/", "empty"),
    ]
    tree = "".join(f"<tr><td><code>memory/{f}</code></td><td>{k}</td></tr>" for f, k in files)
    body = (
        "<h4>What /start said</h4>"
        "<p class='big'>The move is /scout. There is no brief in memory/briefs/ yet, so nothing has checked your seven targets today.</p>"
        "<p class='note'>One move, not a menu. /start checks memory in a fixed order and stops at the first hit: setup, targets, today's brief, a new role with no pitch, an interview with no prep, the Friday retro. Here it stopped at step 3.</p>"
        "<h4>The memory it read</h4>"
        "<table><thead><tr><th>File</th><th>Written by</th></tr></thead><tbody>" + tree + "</tbody></table>"
        "<p class='note'>Plain markdown on your own laptop. No database, no account. Every kit reads what the others wrote, so you never answer the same question twice.</p>"
    )
    return stage("daily", "07", "Every Day", "One next move. Never a menu.",
        "Open the folder, type one word, get the next move. Quiet days are reported as quiet. On Fridays, ten minutes to count what you did, not who replied.",
        [("/start", "Reads memory and says the single next move", {"ran"}),
         ("/scout", "The morning check: what changed at your targets, and new roles", set()),
         ("/retro", "Friday: actions counted, the seven fallacies, one move for next week", {"new"})],
        ["Everything the other kits wrote, in <code>memory/</code>", "Today's date", "Nothing typed by her"],
        out("/start", "the router, run on her memory", body))
