# Build with Jose

Personal brand site, course material, and social assets. Hand-written HTML, no build step, no framework.

## Design

**Read `brand/design-system.md` before building or editing anything visual.** Values live in `brand/tokens.css`. `brand/specimen.html` renders every component if you need to see it.

The four rules that define the look, in short:

1. **Square corners.** No `border-radius` anywhere except circles and focus rings.
2. **Hard borders.** `1.5px solid var(--ink)`.
3. **Solid offset shadows.** `4px 4px 0`, never blurred.
4. **Mono eyebrow** above headings: uppercase, `0.16em` tracking, orange.

Type: Literata (display), Hanken Grotesk (body), JetBrains Mono (labels). One accent, `--orange`. It never gets a sibling.

**Two hard accessibility rules:**

- **`--orange` is never text.** It is 3.20:1 on cream and fails AA. Use `--accent-text`, which flips to a legible value inside dark containers automatically. Buttons use `--orange-deep` as their ground, not `--orange`.
- **Mono labels are four words maximum.** Eyebrows and buttons past four words read badly at 11px uppercase. Use the `·` separator to join two short chunks rather than writing a phrase.

Any new dark-ground container class must be added to the `--accent-text` scope block in `tokens.css`, or accent text inside it silently drops below AA. Any new page with a `transition` needs a `prefers-reduced-motion` block.

**Do not hand-write a `:root` block, and do not `<link>` to `tokens.css`.** Pages are self-contained because the live `/build` page is FTP'd from a repo with no `brand/` folder. Edit `brand/tokens.css`, then run:

```bash
python3 brand/sync-tokens.py
```

Every page carries a generated block between `@tokens:start` / `@tokens:end`. Never edit inside those markers. Page-specific values go in the small override block right after `@tokens:end`.

**Decks are single-theme on purpose.** Never add a dark-mode block to a deck, projection has to look identical everywhere.

## Voice

Canonical: `~/jose-cerebro/notes/jose-tone-voice.md`. Non-negotiables:

- **No em dashes.** A period does the same job.
- **Never use "surfaces" as a verb.** Use shows, reveals, points to.
- **Never name Air Canada, Aeroplan, or BrainStation** in anything public facing.
- Short sentences. First person. Honest about uncertainty. No "dive in", no "game-changer", no "excited to share".

## Structure

| Path | What |
|---|---|
| `index.html` | The live site |
| `brand/` | Design system: tokens, rules, specimen |
| `agents-course/` | The five session course, decks + guides + handouts |
| `agents-course/demo/` | Live demo folder with `/reset-demo` |
| `toolkit.html`, `loop.html` | Product pages |

## Deploys

The live `/build` page ships via the story repo's `build/` folder plus an FTP action, not this repo's workflow.
