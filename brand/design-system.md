---
name: build-with-jose
type: brand
media: [site, social, decks]
tokens: brand/tokens.css
specimen: brand/specimen.html
voice: ~/jose-cerebro/notes/jose-tone-voice.md
last-synced: 2026-09-05
---

# Build with Jose

One accent, square corners, hard borders, solid offset shadows. A serif that does the talking, a grotesk that does the reading, and a mono that does the labelling.

Source of truth for values is `brand/tokens.css`. This file is the reasoning: what each thing is for, and when not to use it.

## How values reach a page

Pages stay **self-contained**. They do not `<link>` to `tokens.css`, on purpose: the live `/build` page is FTP'd from `sites/story`, a different repo with no `brand/` folder, so a linked stylesheet would deploy with no colors at all.

Instead the block is generated into each page:

```bash
python3 brand/sync-tokens.py          # push tokens.css into every page
python3 brand/sync-tokens.py --check  # report drift, exits 1 if stale
```

Each page carries a generated block between `@tokens:start` and `@tokens:end`, which is overwritten on every sync, followed by a small hand-edited override block for genuinely page-specific values (`--max`, and `--red` on the campaign page). Edit values in `tokens.css` and re-run. Never hand-edit inside the markers.

## The identity is not the colors

If someone copied the palette and got everything else wrong, it would not look like this. The identity is four rules:

1. **Square corners.** Confirmed across every page: the only radii in the entire codebase are `50%` on circles and `1px` on a focus ring. No `border-radius` on cards, buttons, or inputs. Ever.
2. **Hard borders.** `1.5px solid var(--ink)`. Dark, full-strength, on anything that matters. Hairlines (`--ink-10`) are for dividers only.
3. **Solid offset shadows.** `4px 4px 0`, no blur, no alpha. It reads as printed, not floating. A blurred shadow is off-brand.
4. **Mono eyebrows.** Uppercase, `letter-spacing: 0.16em`, orange, above the heading. This is the most recognisable single element.


## The mark

The logo is the **square full stop**: a lowercase serif letter with the orange square after it, on an ink tile. **b.** is Build with Jose, **j.** is Jose Platero. The full spec, the build geometry and the SVG files are in `brand/identity.md` and `brand/marks/`. The old 4x4 pixel mark is retired.

## Type

| Role | Face | Where |
|---|---|---|
| Display | Literata (serif) | h1, h2, h3, pull quotes |
| Body | Hanken Grotesk | paragraphs, UI, buttons |
| Label | JetBrains Mono | eyebrows, data, captions, code, timings |

Headings get `text-wrap: balance`. Long-form text caps at `--max-read` (68ch).

### The mono label rule

Mono, uppercase, `0.16em` tracking is the signature label treatment. It has one hard constraint, and the constraint is **length, not the typeface**.

**Labels are 32 characters maximum per chunk.** Past that, use sentence-case Hanken Grotesk.

Character count, not word count. The cost of this treatment is the tracking, and tracking is charged per character, so `The trap under the trap` (23 chars, five words) reads fine while `The cost nobody puts in the business case` (41 chars, eight words) does not. A word-count rule gets this wrong in both directions.

The reason is mechanical. Monospace forces uniform advance widths, which flattens the word-shape outline readers use for whole-word recognition. Uppercase removes ascenders and descenders, the strongest word-shape cues. Wide tracking separates the letters further. Stack all three and you have the worst available configuration **for reading prose**.

None of that matters for a two-word label. A label is not read, it is recognised: fixed position, known category, strong surrounding context. Word-shape recognition contributes almost nothing at that length, and the tracking actively helps, because uppercase letterforms are uniform and crowd without it.

It matters enormously at nine words.

A "chunk" is the text between `·` separators. `Part 3 · 10 minutes · your last artifact` is three chunks of 6, 10 and 18 characters, and reads as three labels rather than one long phrase. This is why the separator is load-bearing: it is what lets a label carry a number and a date without becoming a sentence.

**Measured across this codebase (170 eyebrows, 33 buttons):**

- 161 eyebrows were already inside the limit.
- 9 were over, the worst two at 41 characters (`The cost nobody puts in the business case`). All 9 are now rewritten; the longest chunk anywhere is 32.
- Buttons are fine. The long-looking ones are all two short chunks joined by `·` (`Save Your Seat · Nov 7`).

So when this treatment gets criticised as hard to read, the critique is usually pointing at a real thing and naming the wrong cause. The fix is the length rule above. Changing the typeface would not fix a nine-word eyebrow, and would cost the identity.

The `·` separator is load-bearing. It is what lets a button carry a label and a date without becoming a phrase. Use it rather than writing longer.

## Color, and the rule that keeps it honest

**There is one accent.** `--orange` is it. If a design needs a second accent, the design is wrong, not the palette. The only exception is `--good`, which is semantic (a pass, a correct answer, a positive verdict), never decorative.

**On dark grounds, switch the whole ink ramp.** This was the system's biggest gap: `#f6f3ee`, `#b9b3ac`, and `#8b857e` appear ~35 times across the site as raw hex, with no token names, which is exactly why dark sections drift. They are now `--ink-inverse`, `--ink-inverse-soft`, `--ink-inverse-mute`. Use them.

**The accent changes on dark.** `--orange` at full strength on `--char` is harsh and slightly illegible at small sizes. On dark grounds use `--orange-on-dark` (`#ff9c7a`).

### When not to use the accent

- Not for large fills. It is a 4px rule, a button, an eyebrow, a shadow. A full orange panel reads as an alert.
- Not on top of `--char` at full strength. Use `--orange-on-dark`.
- Not to signal meaning. Success and failure are `--good` and the accent respectively only when that *is* the meaning, otherwise semantic color is a separate job.
- Not twice in the same eyeline. One orange thing per screenful is the rhythm.

## The three media

Shared: every token, all four identity rules, all three faces. What changes:

### Site
Light ground, scrolls, has hover and focus states, may offer dark mode. Add `.allows-dark` to `<html>` to opt a page into the dark-mode block. Hover on buttons lifts by 2px and deepens the shadow.

### Decks
**Committed single-theme. Never add a dark-mode block to a deck.** A projection deck must look identical on the presenter's laptop, the room's projector, and a screenshot, regardless of anyone's OS setting. Every color is painted explicitly.

Type scales up hard (`--deck-h1` is up to 78px). Slides alternate light and `--char` for rhythm; roughly every third slide is dark, and the dark ones carry the single-sentence statements. No hover states, nobody hovers a projector.

### Social
Fixed canvas, no interaction, and the text has to survive being seen at thumbnail size in a feed.

- **4:5 (1080×1350)** is the native format for both LinkedIn and IG feed. Build here first.
- **9:16 (1080×1920)** for IG Reels, built natively. Do not derive it by cropping the 4:5, IG will pillarbox or crop it.
- **Keep all text inside a 96px safe margin.** For video, scale the frame to ~65% and pad back with the sampled background.
- **Type floor is 28px** on a 1080-wide canvas. Below that it dies in the feed.
- Video exports use `--char-video` (`#1a1b19`), not `--char`. This is a real, separate value because it was sampled from rendered exports for ffmpeg padding, and padding that does not match the source frame shows a seam.

Carousels ship as slide PNGs **and** a stitched PDF, because LinkedIn carousels upload as PDFs. Output goes to `~/Desktop/bwj-linkedin/<name>/`.

## Accessibility

Measured, not asserted. Ratios below are WCAG 2.1 relative luminance, computed against the real token values.

### Contrast

| Pair | Ratio | AA normal (4.5) |
|---|---|---|
| `--ink` on `--surface` | 17.09 | pass |
| `--ink-soft` on `--surface` | 10.78 | pass |
| `--ink-mute` on `--surface` | 5.47 | pass |
| **`--orange` on `--surface`** | **3.20** | **fail** |
| `--orange-deep` on `--surface` | 4.65 | pass |
| **white on `--orange`** | **3.36** | **fail** |
| white on `--orange-deep` | 4.88 | pass |
| `--ink` on `--orange` | 5.33 | pass |
| `--ink-inverse` on `--char` | 15.42 | pass |
| `--ink-inverse-soft` on `--char` | 10.39 | pass |
| `--ink-inverse-mute` on `--char` | 5.56 | pass |
| `--orange-on-dark` on `--char` | 8.36 | pass |
| `--orange-deep` on `--char` | 3.50 | fail |

Two failures existed on every page and are now fixed:

1. **The eyebrow was `--orange` on cream at 11px: 3.20:1.** Failing on the brand's single most recognisable element. Now uses `--accent-text`.
2. **The primary button was white on `--orange`: 3.36:1.** Now `--orange-deep`, which is 4.88:1. `--ink` on `--orange` scores higher (5.33) and is arguably more on-brand, kept as the documented alternative.

### The rule that follows

**`--orange` is for fills, rules, borders and shadows. It is never text.**

Any orange text uses `--accent-text`, which resolves to `--orange-deep` on light and flips to `--orange-on-dark` inside a dark container. The flip matters: `--orange-deep` on `--char` is 3.50:1 and fails. The scope block in `tokens.css` lists every dark container, so **a new dark container class must be added to that list**, or accent text inside it silently drops below AA.

### Motion

Every page that animates carries a `prefers-reduced-motion: reduce` block that collapses animation and transition durations. `toolkit.html` and `loop.html` were missing it and now have it. Any new page with a `transition` needs it.

### Focus

`outline: 3px solid var(--orange); outline-offset: 3px`. Orange against cream is 3.20:1, which passes the 3:1 threshold for non-text UI indicators (the text threshold does not apply to a focus ring). Never remove the outline without replacing it with something equally visible.

### Touch targets

The primary button lands around 42px tall (14px padding, 12px type). The guideline is 44px. Close enough not to be urgent, worth a padding bump to 15px when the buttons are next touched. **`.btn.sm` is roughly 33px and is genuinely too small for touch**, so keep it off primary mobile actions.

### Known to be untested

Screen reader flow, heading order across the long pages, and colour-blind simulation have not been checked. Listed here rather than quietly omitted.

## Naming: roles vs values

The tokens are value-named (`--orange`, `--ink`) rather than role-named (`--action-primary`, `--text-body`). By the standard argument this is a smell, and for a multi-brand or multi-theme system it would be.

It stays, deliberately. There is one brand, one accent, and no theming contract to protect. Renaming ten files' worth of `--orange` to `--action-primary` would be churn with no payoff. The rule that actually matters here is the one above: **one accent, and it does not acquire a sibling.**

The exception is the semantic pair (`--good`), which is role-named because it genuinely encodes meaning rather than appearance.

## Known gaps

An honest backlog, not a wish list.

- ~~Every page carries its own copy of `:root`.~~ **Done 2026-09-05.** All six pages now generate their block from `tokens.css` via `sync-tokens.py`. Verified: no token lost a value, no unresolved `var()`, brace balance unchanged.
- ~~`#ff5f36`, a second orange.~~ **Done.** It lived only inside the old `:root` blocks and died with the migration.
- ~~`#1a1a18`, a stray near-black.~~ **Done.** Nine instances across three files, now `var(--ink)`.
- **Touch targets.** `.btn` is ~42px against a 44px guideline; `.btn.sm` is ~33px. Bump when next editing buttons.
- **Untested:** screen reader flow, heading order, colour-blind simulation.
- **The campaign page's `--ink` moved from `#111` to `#15171c`** during the migration. Intended, it was an off-brand near-black, but it is the only rendered value that changed. Revert it into that page's override block if the old one was deliberate.
- **`--brandc` is intentional, leave it.** The `var(--brandc, #2743d0)` pattern in the mockup components is a per-client brand slot for the Target Employer demos. That blue is a fallback, not brand drift.
- **No spacing scale.** Padding is currently eyeballed per component and mostly lands on a 4px grid by accident. Worth formalising only if a third person starts building pages.
- **No form controls.** Inputs, selects, and checkboxes have never been designed because no page has needed one. Design them when a page does, not before.

## When not to use this system

If you are building a page that is meant to look like **someone else's brand**, this system is the wrong starting point. The Target Employer kit deliberately renders in the target company's colors. Use `brand-scan` to measure the real site, and let this system govern only the parts of the page that are visibly yours.
