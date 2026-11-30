# The hero

> **Step 7.2 (compulsory for: landing, marketing)** · appearance / layout geometry · Load: when building the first screen · Source: `source/layout-v4.md` §3, `library/heroes.json`, `_source/taste-skill/hero-demos/hero-*.html` (taste-skill, MIT)

**Senior practice.** The first screen gets the most scrutiny and the most rework. Seniors
choose a hero composition from a proven set to fit the material the client actually has,
rather than defaulting to a centred headline over a gradient. The hero is dealt by page
kind and by what the brief really holds (photo, UI, film, object, setting), and never
repeats within three pages.

## Rules for every hero

- **Exactly the first screen**: `100svh`, `--h:1; --hm:1`, with the fixed header over its
  top. Content ends by y 836 at 1440x900. Nothing of the next section shows at 1440, 1280,
  1024, 820, 768 or 390.
- **Content**: `.wrap > .hero-text` holds an optional notice line, the h1, `p.hero__lead`,
  at most two buttons (one on a place), and the picture. One plain claim, never a slogan.
  No caption under the picture, no second float card. The buttons sit above the fold at
  every width.
- **The h1** comes first, top at y 120 (96 on a phone), at most three lines at every width,
  within the hero's `maxChars`, and never smaller than an h2. An optional notice line (14px,
  with a number: changed hours, a delivery cut-off) sits 16px above it. Never put a bar
  above the header.
- **The picture ends inside the hero**: a layer behind the words, beside them in a split,
  or above or below them only if the whole hero ends by H − 24. Never let the fold cut a
  visual.
- **At 768/820** the split stacks words, then picture. The bottom ends on a whole element
  (24px above the foot) or clearly bleeds a photograph that fills its frame. Never let the
  fold slice 1–95px of a card.
- **Docked strip** (software and product only): one row under the content of at most 96px
  (real logos with permission, a rating the brief gives, or three facts).
- **Phone**: text first. Buttons stack unless both fit on one line.
- **Allowed types**: a full-bleed still photograph, a product whole on a stage, an inset
  frame, or a statement followed by the work. Tech only: a film (muted, inline, poster
  first, with a pause button) or a 3D hero (poster first). **Never** a slider or carousel,
  an entry gate, a loader, or an entrance that hides words.
- **Pictures in the hero are the work** (the client's product, place or work), never a colour
  field or a mood. At most one motion of its own, which rests under reduced motion and on a
  phone.

## The heroes (dealt)

| id | Dealt for (weight) | Needs | Composition at 1440 | At 390 |
|---|---|---|---|---|
| `split` | service 3, software 2 | photo, UI or object | text span-5; picture span-6 start-7, top-aligned, one opaque float card lower left | text, then picture (≥240 tall) |
| `photo` | gaming 3, product 2, service 2 | photo | full-bleed photograph layer, words on its calm dark side over six columns (h1 80, two lines), four facts at the foot | photo cut to the top, words below on the ground |
| `product` | product 3, software 1, gaming 1 | object or photo | head row (h1 cols 1–7, lead and buttons cols 9–12), then the product big: a photograph edge to edge to the fold, or a render or cut-out on the page ground across the wrap (about 82% width), no box | stacked; render at 86% of the column |
| `collage` | software 3 | UI | text span-5; a lit frame span-6 start-7 with the product window cut by its bottom and one looping result card | the window alone |
| `centred` | software 3 | UI | pill, centred h1 72, lead, two pill buttons, then a lit frame across the wrap with the product window fading over its last 18% | the window minus its list |
| `triptych` | software 2 | UI or photo | h1 52 on span-3, a collage of 3–5 pieces on span-6 start-4 crossfading every 2.8 s, one large button | collage 342, full-width button |
| `film` | gaming 3, product 2, service 2, software 1 | film or photo | a rounded cinema frame on the lines holding the poster, white h1 on a calm part, play disc | frame, then words |
| `word` | service 2, software 2 (only without a strong photograph) | ground | oversized h1 (144, two lines), one live word last; lead and buttons span-6, four facts | 54 on three lines |
| `statement` | service 3, software 2 (only without a strong photograph) | ground | one calm sentence at 56 over the ground, lead, buttons, four facts under a hairline | 34 on three lines |
| `editorial` | retired, never dealt | | | |

**Constraints the deal applies**
- A **product** page gets only the `product`, `photo` and `film` heroes.
- A **game** never gets `statement`, `word` or `ui`. With no art files it passes
  `has=["setting"]` and gets `photo`: the game's name set large over a stand-in photograph
  of its setting.
- `word` and `editorial` need a type face with an axis, which the deal handles.

## The place hero (every place page, never dealt)

- One still, full-bleed photograph of the place under the header with **nothing on it** (no
  text, scrim, gradient or box). The words sit on the ground below.
- **1440**: `.hero.hero--photo`, `--photo: 480px` (photo at y 72–552), `--hgap: 40px`. The h1
  is 48/53 on columns 1–6 (at most three lines). From x 732 come the sub-line (20/30: the kind
  of place, where, today's hours) and one filled 48px button. The row ends by about y 760.
- **640–1023**: photograph at most 56vw tall, with the words stacked under it.
- **390**: photograph at least 390x292, growing with `data-phone-fill` up to 390x488. h1 32/37,
  one 342x48 button, and the stack ends at H − 24.
- The photograph is real and of this place in daylight: the room from the door, the counter,
  bread on shelves, the shopfront with customers. Never a mood shot, scenery or a cut-out.
- **The visit block is screen two**, never inside the first.

## A hero fails with

A picture out to one viewport edge, a hero taller than the screen, the visual above the text
on a phone, words over the busy part of a picture, a second float card, a slogan, or a
caption under the picture.

## In Friday

1. `ide_frontend_deal(kind, trade, has=[…])` prints the hero id, its job, its h1 token and
   size, its 1440 and 390 composition, and its mistakes. Pass `has` honestly: `photo` only
   with real or stand-in photographs, `ui` only with the client's real UI, `film` only with
   a real film.
2. Load the demo markup with `ide_get_frontend_skill_doc("source/hero-<id>")` (the demos
   live in `_source/taste-skill/hero-demos/`). **Copy only its `<section class="hero …">`.**
   Its nav, other sections, footer and credit line never come with it, and the demo's photos
   and words are placeholders.
3. For the full numbers of every hero, load `heroes.json`.

## Done when

- [ ] The hero was dealt (or is the place hero), with its id on plan line 2.
- [ ] It's exactly one screen at all six widths, the h1 is within maxChars and three lines,
      and the buttons sit above the fold.
- [ ] The picture is the client's work, ends inside the hero, and has nothing on it on a place.
