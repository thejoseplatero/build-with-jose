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

## Later the same night: sales page pass (local only, not deployed yet)
Your note: "simplify it tho bro - more animations less words - still a sales page."
- `/build` is now the sales page: the workshop, both dates, price and "Get a seat" above the fold. A terminal plays real kit output line by line. Four "walk out with" tiles. Three real outputs that animate: the my-job-os page and the tailored resume scroll, and the carousel cycles. The morning in five steps, the seats again, three FAQs. About 460 words.
- `/build/workshop` redirects to `/build/#seats`. Old anchors (#price, #agenda, #kits) still land in the right place.
- `/build/system` is unchanged: it's the deep proof, linked as "See all 25 kits at work".
- Live is still the earlier version. This one goes live on your yes.
