# Typography

> **Step 6.3 (compulsory for: all project types)** · appearance / design tokens · Load: with the deal · Source: `source/layout-v4.md` §5, `source/system.md` (Type), `library/type.json` (39 pairings) (taste-skill, MIT)

**Senior practice.** Type carries most of a page's quality. Professionals use one family
(or a display face plus a text face with fixed jobs), a strict scale where each level is
clearly bigger than the next, tight tracking on large sizes, and weight restraint: size
makes hierarchy, not bold. The pairing is **dealt** by kind from a curated Google Fonts
library, so it isn't the same default font every time.

## Faces

- One family, or a display face plus a text face with fixed jobs. Never three. At most
  four font files. Load from Google Fonts with `display=swap`, and never let a fallback
  face show.
- **Never** Inter, Roboto, Open Sans, Lato, Montserrat, Poppins, Space Grotesk, Plus
  Jakarta Sans or the system look.
- A `word` or `editorial` hero needs a face with a weight or width axis. The deal
  re-deals with an axis automatically when it gives one of those heroes.
- On a place, the trade's group comes first: a serif head with a plain sans for a
  bakery, restaurant, guesthouse or wedding; one plain sans in two weights for a shop,
  workshop, studio, clinic, law firm or agency; a soft sans for a café or yoga studio.
- Tech pages (software, gaming, tech) also get a mono face (`--font-mono`) for UI fragments.

## Weights

- Headlines use `--display-weight`: **400** on product, service and place, **500** on
  tech. Size and tight tracking carry them (−0.5% to −4.5% at 40px and up). Never
  bold-and-big.
- Body text uses 400 and 500 only (500 for labels, buttons, today's row, `strong`). 600
  is loaded for one thing only, the nav mark's initial tile. **Never 700 or 800.** No
  light weight under 20px.

## Scale (1440 / 390)

| Role | Size | Notes |
|---|---|---|
| h1 (hero) | 72 / 38 | each hero has its own token; at most 3 lines at every width; never smaller than an h2 |
| h2 | 48 / 30 | a place uses 32/40 and 24/30 |
| h3, quotes | 28 / 24 | |
| lead, card titles | 20 / 18 | card titles at 500 |
| body | 16 / 26 line | all running text a person reads is 16px or more, line height 1.5–1.8 |
| small | 14 | |
| labels | 13 / 500 | sentence case |
| stat | 38 / 28 | under the h2; a figure never outgrows the h2 or h1 |

Each level is at least **1.3×** the next from 1024 up (1.2× below). Nothing is under 13px.
Lines are at most **62 characters** (`.measure`). Display text of 40px or more outside a
grid item counts as a heading.

## Rules

- **Sentence case everywhere.** Labels are 13px at 500. Never tracked capitals or small
  caps. Italic only for quotes, attributions and contact lines. Use curly quotes.
- **Highlight by contrast, never by colour**: no marker highlights or coloured bars
  behind words. Colour inside a word at most once per page, never on a place.
- The hero has one quieter level of small text at most (a grey fact line, or a pill
  above the h1).
- **One size per kind of element** across the page (every card title, address, figure).
- Every word is live text, never baked into a picture. Text never shrinks to fit. No
  sliced headings and no ellipsis.
- Long words hyphenate by `lang` (`hyphens: auto` on headings for words of 10+ letters).
- Never 14px paragraphs or 15px grey card text. Card text is 16px in the ink.

## In Friday

- `ide_frontend_deal` prints three pairings for the kind (weighted toward the faces that
  suit it, away from the last ones used). **Take the first.** Its `<head>` block already
  holds the exact Google Fonts link and the `--font-display / --font-text / --font-mono /
  --display-weight / --display-tracking[-xl] / --ly-scale` tokens. Keep them exactly as
  printed.
- To see every pairing and what it suits, load `type.json`.
- For an app or dashboard: the dealt pairing still applies. Use the body scale (16 base,
  14 small, 13 labels), headings 20–32, `font-variant-numeric: tabular-nums` for tables
  and figures, and the mono face for code and IDs.

## Done when

- [ ] Dealt pairing loaded with `display=swap`. At most 4 font files. No banned faces.
- [ ] The scale ratios hold. Body 16px+. Lines ≤62ch. Nothing under 13px.
- [ ] Headline weight 400 (500 on tech). No 700/800. Sentence case. No tracked capitals.
