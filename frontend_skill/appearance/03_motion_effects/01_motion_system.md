# Motion system

> **Step 8.1 (compulsory for: all project types)** · appearance / motion effects · Load: when wiring interaction · Source: `source/motion.md` (taste-skill, MIT)

**Senior practice.** Motion is a system with tokens and a purpose, not decoration. Seniors
define durations and easing once, animate only compositor-friendly properties (transform,
opacity), give every interactive element hover, focus and press states, honour
`prefers-reduced-motion`, and cut any motion whose purpose they can't state in a few words.
Content must be readable at rest, without script, and under reduced motion. Motion only ever
adds to a page that is already whole.

## The rule: every page moves in three places, and nothing else moves

1. **The hero's entrance**, once on load, taking about 1.1 s.
2. **One dealt moment** in a section of its own (two on a long page of 8+ sections). See
   `appearance/03_motion_effects/02_moments.md`.
3. **The hover and press layer** on every link, button, linked card and linked photograph, plus
   the swaps a click makes (a tab on software, a peek-list's photograph).

On tech, gaming and software pages there is also: loops inside a card's visual, one timed loop in
the hero or the `[data-visual]` frame, one count, and the effect or scene from steps 8.3–8.6. **Other
pages have none of those**: no ticker, marquee, slideshow, looping picture, pulsing dot or count.

**Scrolling moves nothing but the dealt moment.** No card, row or tile fades, rises or staggers in
as you scroll (stock reveals). No parallax on text. No scroll-jacking or smooth-scroll library.

**Why it moves.** The plan names each motion and its purpose in one line ("hero entrance: the name
arrives first, then what to do"; "hover: every link answers"). A motion with no purpose is cut.

## Tokens

| Token | Value | Use |
|---|---|---|
| `--m-in` / `--m-out` | 150 / 120ms | hover in / out |
| `--m-press` | 90ms | press |
| `--m-panel` / `--m-close` | 200 / 120ms | a menu opening / closing |
| `--m-slide` | 240ms | an indicator travelling |
| `--m-image` / `--m-image-out` | 600 / 400ms | photo zoom |
| `--m-cycle` | 3.2s | a loop (2.5–4s) |
| `--ease` | `cubic-bezier(.2,.8,.2,1)` | every UI step |
| `--m-ease-enter` | `cubic-bezier(.22,1,.36,1)` | entrances settling |
| `--m-ease-io` | `cubic-bezier(.65,0,.35,1)` | travel only |

No bounce, no overshoot. Animate **transform, scale and opacity only** (a hover may also change
colours). Never animate width, height, top, left, margin or padding.

**Distances**: card lift 2px, photo zoom 1.02–1.03, arrow 3px, menu drop 6px, button 1px up (2px on
`.btn--xl`), press 1px down with scale .985. No others.

## The hover layer

Hover moves only for a fine pointer, `(hover: hover) and (pointer: fine)`. Keyboard focus shows the
same state. Every hover control also works by tap and keyboard. Nothing resizes or pushes a
neighbour. No rotate, skew, glow or shine sweep.

| Part | Motion |
|---|---|
| Button | the fill steps 14% toward the ink and the box rises 1px; press sinks 1px and scales .985 |
| Arrow `svg.m-arrow` | 3px right, then settles back (150/120ms) |
| Link | one underline style: running text rests on a faint hairline and an ink line draws left to right. Nav and footer words rest bare and draw a 1px line 4px under the word |
| Nav panel | opens after 150ms of intent, fades in with a 6px drop, closes in 120ms |
| Current page | a 2px bar under its nav word (`aria-current="page"`) |
| Tabs (software, click only) | one indicator slides by transform |
| Linked card | lifts 2px, the border darkens a step, an optional soft shadow (blur 24, ≤10% ink, hover only); 180/120ms |
| Card without link | nothing (`.m-nolift`) |
| Photo in a linked card | scales 1.02–1.03 inside `overflow:hidden`; never dims or takes an overlay |
| Focus | a 2px ring in the action colour, 2px offset, **no transition** |
| Field | action border plus a 3px soft ring (140ms) |

FAQs show every answer open: no accordion, nothing animates height.

## The hero's entrance (every kind)

The h1 rises line by line out of word masks (700ms each, lines 80ms apart). Then the lead, buttons
and facts fade up 12px (520ms each, 60ms apart). The hero's picture is **never hidden**: a
photograph settles from 1.05 to 1 over 1.1 s, and a window or object settles from .98. It runs once
per visit, never again on scroll. With the kit, write only:

```html
<script>document.documentElement.classList.add('m-enter');setTimeout(()=>document.documentElement.classList.add('m-enter-done'),700)</script>
<section class="hero hero--split" data-enter aria-labelledby="hero-h">
```

Without script, under reduced motion and in print, the hero stands as written. Never a loader, a
gate, or a delay before reading.

## Tech only: loops and budget

- A loop's cycle is 2.5–4 s and it repeats. It's seeded on its finished picture (never an empty
  window), holds the finished state for the last 10–15%, and restarts when the pointer or focus
  enters its card. One subject per cycle, with one change every 1–2 s.
- **One fragment loop per card group.** Two loops never share a screen below the hero.
- **One timed loop per page** (hero or `[data-visual]`) plus the one effect at most. **One count**
  per page (on load in the hero, 1000ms), with its final figure in the HTML.
- **Pause**: anything still moving 5 s after it's seen gets a 32px round pause button 12px in from
  the bottom-right.
- Timed loops start on load and never start or stop on scroll. A hidden tab may pause everything.

## Reduced motion, no script, phones

Under `prefers-reduced-motion: reduce`:
- Colours still change and menus fade.
- A press shows as a deeper tone instead of a move.
- Indicators and knobs jump to their place.
- Every loop, effect, moment and scene shows its finished frame.
- Numbers show their final text and pause buttons hide.

On a phone, card loops and effects hold their finished picture, there are no hover states, the
hero still enters, and the light moments still run.

## Never

- A reveal, stagger or slide-in on scroll. Parallax on text. A scroll scrub outside the moment's section.
- A second hero entrance, an entrance over about 1.1 s, or an entrance that hides readable text.
- A card that tilts, flips, follows the pointer or glows at the cursor. **A magnetic button.**
- A carousel, an auto-advancing slider, timed tabs, a rotating notice, a logo marquee.
- Twinkling, glitter, flicker, hue cycling, scrambled text.
- A hover slower than its token, an overshooting ease, an animated focus ring, an animated width or height.

## In Friday

The kit's `assets/motion/motion.css` and `motion.js` implement all of this. Link them as the
deal's head block prints, put `<html data-motion>` on the page, and give the layer markup to act
on:
- a linked card is a `.card` holding its link;
- a photo link is `<a class="m-zoom">`;
- buttons are `.btn`;
- running-text links are `.link`.

Never override `.btn` transforms or transitions in page CSS. For a framework app (React, Vue),
carry the tokens into CSS variables, use CSS transitions or the framework's transition primitives
with the same durations and curves, and wrap any JS animation in a reduced-motion check.

## Done when

- [ ] Hero entrance present and about 1.1 s. A hovered card rises 2px and a hovered photo zooms 1.03.
- [ ] Nothing reveals on scroll. Transform and opacity only. Tokens used.
- [ ] Reduced motion shows finished states. Focus rings are visible and not animated.
