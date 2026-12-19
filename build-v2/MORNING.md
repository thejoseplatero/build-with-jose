# /build, overnight: Dec 18 to 19, 2026

**It's live** at joseplatero.com/build, in three pages. You said "publish": live, after the last kit run.

- `/build`: "Run your job search like a product". The five-line frame, three ways in (ideas, system, workshop), the two live Substack posts, the journey strip, About.
- `/build/system`: built on your system map. Eight stages (Set Up, Aim, Position, Get Found, Get Answered, Connect, Interviews, Offer) plus the loop (/today, /scout, /retro). Then all 25 kits and 2 helpers, and "what it won't do".
- `/build/workshop`: Jan 16 and Jan 17, prices, the five-step morning, the FAQ, and "Not sure it fits? Message me and we'll do 15 minutes first."

## Real output only
- Every stage ran as written on one real public post, with a made-up candidate, Ana Ruiz, CPA.
- That's 25 kits in all, including the content pipeline from the 17-kit download: story miner, voice and tone, brand, teaser video. Ana got a carousel PDF in her own green.
- Company names, products, investors and job-board links are blacked out in the text and in the stills. A script refuses to save a still if any name is left.
- Excerpts are copied from the run files, never reworded.

## Decide these
1. **The 8 PR kits are labeled "New".** The page says they "are not in the download yet". Change that line once the PR merges.
2. **These URLs replaced the Dec 11 `/build/system` and `/build/workshop` pages.** Old `/build/#price` and similar anchors now redirect to the new pages.
3. **One candidate on the page, Ana Ruiz.** The promo stills and video in `Downloads/job-os-promo-kit` use "Ana Reyes", a different invented candidate on the same post. They're not on the page, because their source files aren't on this Mac.
4. **The offer sample is a separate, later scenario.** Today's state on the page is "hiring manager round on Jan 12". The offer uses the older posted range (115 to 130K); the company's own board now shows 113 to 127K.
5. **No employer names, no headcount.** The old page named the employer and BrainStation, which CLAUDE.md rules out.

## Where things are
- Source: `build-v2/`. Rebuild with `python3 build-v2/_build.py`. Stills come from `python3 build-v2/_shots.py`.
- `build-v2/_run/` holds the raw, unredacted run. It is gitignored. Never deploy it.
- Commits: story `2fea8f1`, which deployed. build-with-jose `379dd77` on `brand-system-and-course`, which is pushed.
- Kit gaps the runs found: I left these to the cloud thread, as you asked.

## Later the same night: the sales page is live
You said: "Put it live when you think I'll be amazed like jaw drop on substance and style." I judged it there, so it's live (story `056c72e`, source `ed608e3`).
- **Above the fold:** what's for sale, then two tickets (Sat Jan 16 Toronto $299 then $349, Sun Jan 17 online $199 then $249), each with a stub and a "Get a seat" button to Luma. Next to them, a terminal types a kit command and plays its real output line by line.
- **Then:** four "walk out with" items with pixel icons that assemble; a ring of the eight stages around /today, with a dot that lights each stage as it passes; three real outputs in motion; the morning in five steps; the tickets again, with "Message me and we'll do 15 minutes first"; three FAQs. About 460 words.
- **Checked:** prices and seat tiers against both Luma pages (2 early bird and 3 regular each), desktop and mobile, reduced motion (still frames, no movement), no company or employer names, nothing from `_run/` deployed. Story QA passed, 102 of 102.
- `/build/workshop` redirects to `/build/#seats`. `/build/system` is unchanged, except its buttons now point to the seats.
- **One mismatch:** Luma doesn't show "sales close Jan 14". The page keeps it from your earlier copy. Cut it if it's no longer true.

## Dec 19, 3:40pm: v3 live (story `42902b7`, source `245130c`)
- What changed: the hero leads with the hiring-side read, and the stack shows the real files you walk out with. A new reframes section crosses out five beliefs and shows each reframe on a real kit line. The offer box leads with the reframes and the live Q&A. Every link out opens in a new tab.
- Checked live: Luma prices and links match ($299/$349 and $199/$249), all 11 outside links open in a new tab, no employer or company names, desktop and mobile with no overflow, no script errors.
