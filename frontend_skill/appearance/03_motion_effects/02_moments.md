# Moments (the memorable part)

> **Step 8.2 (compulsory for: landing, marketing)** · appearance / motion effects · Load: after the plan, when placing the dealt moment · Source: `source/moments.md`, `assets/moments/index.json`, `_source/taste-skill/page-models/` (taste-skill, MIT)

**Senior practice.** Award-level sites usually have **one** signature interaction, not twenty. The
senior move is to place one memorable, purposeful moment in a section of its own, make it degrade
gracefully, and keep the rest of the page calm. Moments are **dealt** by page kind, away from the
history, so pages don't all get the same trick.

## How many

One on a short page, **two on a long one** (8+ sections, in two different sections), never three,
on every kind. A place's short page (under 8 photographs) gets `picture-develops` on a photograph,
or `word-highlight` in a one-screen statement section.

## The catalogue (13 dealt; 5 retired)

| Moment | Trigger and what it does | Kinds |
|---|---|---|
| `photo-chapters` | scroll: 3–5 chapters, each a full-width photograph uncovered over the last, with the chapter text on a panel at its lower left. (hold+1) screens live | place, product, service |
| `picture-develops` | enter, once, 1.6 s: a large photograph develops from a faint grey print, darks first, then colour (the `film` look) | place, product, service |
| `pinned-chapters` | scroll: one feature section of 2–4 steps, pinned for two screens | product, service, tech kinds |
| `word-highlight` | scroll: a statement lights up word by word | all kinds |
| `counter-rolls` | the one count, rolling digits | tech kinds |
| `cursor-spotlight` | hover: a light over the hero frame | tech (product, collage, film, centred heroes) |
| `giant-type-pass` | scroll: a photograph passes through giant type | tech |
| `iris-opens` | transition: an inset panel in the old ground opens a disc onto the new ground | tech |
| `line-carries-colour` | transition: a climbing line clears an inset panel to the new ground | tech |
| `letters-assemble` | scroll: 2–5 words set very large, letters fly into the line | tech |
| `liquid-type` | pointer: a headline ripples (an SVG filter, no WebGL) | tech (statement hero) |
| `marquee-row` | scroll: a row of real words (never logos), with a pause button | tech |
| `liquid-hover` | pointer: one photograph ripples (1 WebGL context) | tech (split and photo heroes) |

Retired, never used: `headline-arrives`, `closing-lift`, `lines-rise`, `window-parallax`, `word-rotate`.

## The still rule (every moment, no exception)

- Every moment has a static variant for **phones** and **reduced motion**, and a finished state
  without script or when its module fails.
- Phones still get the light ones (`word-highlight`, `picture-develops`, `photo-chapters`), which
  use transform, clip, filter or colour only.
- **Nothing on a card moves on scroll.** A moment sits on a hero, a statement, one section, a
  transition or the close, never in a card, plan or bento cell.

## Rules

- Each id appears once. The kind's count is respected.
- **Scroll moments** are scrubbed to the scrollbar inside their own section (1–2 screens, or 3–4
  for `photo-chapters`), show a finished state at both ends, and pin only with `position: sticky`.
- **Content readable without motion**: the words are in the HTML in their finished place, and a
  moment never hides a headline on load.
- **Photo-led on place, product and service**: the moment carries the client's own photographs,
  each used once, and the page's real copy. Never a stand-in just to give it something to move.
- **Nothing blinks, bounces or overshoots.** 600–1000ms for a reveal, 1.6–1.8 s for a photo developing.
- **Cost**: no WebGL except `liquid-hover` (tech). At most 4 live WebGL contexts per page.
  **One pointer effect per page.** One count per page.
- No captions. Never violet.
- Write each moment's id, its section and its purpose in the plan.

## Put one on the page

In `<head>`:
```html
<script>document.documentElement.classList.add('mo-js');setTimeout(()=>document.documentElement.classList.add('mo-safe'),2500)</script>
<link rel="modulepreload" href="assets/moments/moments.js"><link rel="modulepreload" href="assets/moments/lib.js"><link rel="modulepreload" href="assets/moments/<id>/moment.js">
```
Mark the host section `data-moment="<id>"` (options go in `data-moment-opts`). With `system.js` the
loader is imported automatically. Without it, add
`<script type="module" src="assets/moments/moments.js"></script>`. Every moment reads the page's
tokens.

**Copy a moment's section from a page model**, never from the moment's own demo:
- `source/in-page` (a place: `photo-chapters`, `word-highlight`);
- `source/in-page-service` (a service: `pinned-chapters`, `picture-develops`).

## In Friday

1. `ide_frontend_deal` prints the dealt moment(s) for the kind and length (pass
   `long_page=True` for 8+ sections). Take them in order, and redeal if one has nothing to carry.
2. `ide_frontend_install_kit()` copies `assets/moments/` (the loader, lib and all 12 moment
   folders). Read `assets/moments/<id>/` in the workspace for its markup header comment and
   `meta.json`.
3. Check manually that it runs back on scroll up, shows finished at both ends, and is still under
   reduced motion (emulate it in the browser devtools).

## Done when

- [ ] 1 moment (short page) or 2 (long page), dealt, each in its own section, with a purpose line in the plan.
- [ ] A finished still under reduced motion and without script. Nothing moves inside cards.
- [ ] Within the WebGL and pointer-effect budgets.
