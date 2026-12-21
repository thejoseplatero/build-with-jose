---
name: square-full-stop
type: identity
marks: brand/marks/
last-synced: 2026-12-21
---

# The square full stop

The orange square is the brand. Every name in the family ends in the same orange square, set after one lowercase serif letter.

| Mark | Stands for | Where |
|---|---|---|
| **j.** | Jose Platero, the umbrella | joseplatero.com, avatars, the home favicon |
| **b.** | Build with Jose | joseplatero.com/build, Job OS, the Build with Jose LinkedIn page |
| **l.** | Loops & Letters | the Substack (its own loop letterform, already in use) |
| **p.** | The Platero Brief | the daily brief |

This replaces the old pixel mark (the 4x4 grid that read as an R). Do not use the pixel mark anywhere new.

## How the mark is built

All values are fractions of the tile size `N`, so the mark rebuilds at any size.

- **Tile:** ink `#15171C`, a rounded square with radius `0.14 N` (`0.12 N` for the umbrella j.). A circle crop is allowed for avatars.
- **Inset:** the drawing area is the tile minus `0.10 N` on every side (`0.16 N` in the circle). Call its size `s`.
- **Letter:** Fraunces, lowercase, axes `opsz 40`, `wght 760`, `SOFT 0`, `WONK 0`, set at `0.9 s`, colour paper `#FBF6EF` on ink (ink on paper for the light version).
- **Baseline:** `0.70 s` from the top of the drawing area for b and l, `0.60 s` for j and p (descenders).
- **The square:** orange `#FF4A1C`, `0.17 s` on each side, sitting on the baseline, `0.06 s` after the letter's right edge.
- **Centring:** letter plus gap plus square are centred as one group.

The orange square is a fill, so the rule that orange is never text does not apply to it. It is always `--orange`, never `--orange-deep`.

## Files

`brand/marks/` holds each mark as SVG, drawn from the font outlines, so no font is needed to show it:

- `b-dot-ink.svg`, `j-dot-ink.svg`, `p-dot-ink.svg`: the tile, the default.
- `*-circle.svg`: the circle crop for avatars.
- `*-paper.svg`: ink letter, no tile, for light grounds.
- `*-on-dark.svg`: paper letter, no tile, for dark grounds and video.

`brand/fonts/fraunces-mark.woff2` is a 4 KB lowercase subset of Fraunces at the mark axes, for typing the wordmark live on a page.

## The wordmark

The name in lowercase Fraunces (same axes), followed by the orange square at x-height: **build with jose.** The square replaces the full stop; never add a second dot. In a site header, the tile sits left of the wordmark, gap `0.3` of the tile.

## The one exception to square corners

The four identity rules in `design-system.md` still hold for everything on the page: square corners, hard borders, solid offset shadows. The mark's tile is the only rounded thing, because it is an app icon, not a card. Never round anything else to match it.

## In motion

When the mark signs off a piece of video or a page intro, the tile appears first, then the wordmark types out after it, then the whole sign-off softens into the background. The square never animates on its own: it lands with the letter.
