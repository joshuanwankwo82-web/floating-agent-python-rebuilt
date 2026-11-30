# Colour and palettes

> **Step 6.2 (compulsory for: all project types)** · appearance / design tokens · Load: with the deal · Source: `source/system.md` (Colour), `source/backgrounds.md` (the three tokens), `library/palettes.json` (64 palettes), `scripts/start.mjs` tokens() (taste-skill, MIT)

**Senior practice.** Colour is a system, not a mood. Professional sites keep the interface
almost neutral. The colour comes from the photographs, the product and real logos, and
one accent marks action. Palettes are **dealt** from a curated library, filtered by the
business kind and the trade, so the result fits the client and differs from the last
build. A model left to pick colours keeps choosing the same violet gradient.

## Rules

- **The interface stays 90–95% neutral.** Use one near-black ink, often warm, never
  `#000`, for text, hairlines (12–15% of the ink), button borders, interface glyphs and a
  designed mark.
- **One accent at most**, taken from the client (product, shopfront paint, tiles, a bag
  label). It goes on the primary button (the only filled accent), the focus ring, links,
  state in visuals, small marks and the one brand band, and covers under 3% of a screen
  elsewhere. Its label is 4.5:1 on it, and it is 3:1 on the ground. `--p-action` drives
  buttons, links and focus.
- **Three grounds**: `--g-main`, `--g-alt` and `--g-dark` (from the palette's bg, surface
  and inverse). Use one to three colours down the page, footer included.
  - `--g-main` is white or a tint (lightness 0.80–0.97, low saturation) from the client
    (walls, paper, the product's photo backdrop). It covers at least 55% of the page
    height (60% on software and product).
  - `--g-alt` is the same hue (within 20°), 0.06–0.15 darker, never under 0.70. It's for
    panels, tiles, cards and at most one full band.
  - `--g-dark` is near-black or the deepest brand shade, never charcoal or violet. Use
    one dark section at most, mid-page or later, never right under the hero. **Dark pages
    and dark heroes are for tech only.**
  - **Brand band** (`.ground-brand`, product and place only): one section in the brand's
    own colour, once, in the second half. Every word on it must pass 7:1. Darken the
    colour until it does.
- **Grounds change in big blocks at the section edge.** No rules between sections, no
  inset coloured box posing as a ground.
- **Real logos keep their own full colours.** Never redraw or tint them.
- **The grade** (light or evening) is chosen once on load or by a click, never by
  scrolling. The dark evening grade is tech only.
- **Words on a photograph** appear only in the hero and one closing band, on tech,
  product and service pages, on a calm part that is dark and empty at the phone crop too,
  or on a solid box. Never a scrim or gradient over a photograph, and never on a place.
- **Never violet or lavender.** A token whose OKLCH hue is about 270–330° turns to 255
  (blue) or 345 (rose), whichever is nearer. The deal already filters violet accents and
  loud saturated grounds.
- **Kind other** (product, service, place): grounds and panels are flat CSS colour. No
  gradients (hard-stop two-tones included), grain, texture, glass, `backdrop-filter`, or
  shadow tints on the interface.

## Contrast (WCAG, the numbers taste-skill enforces)

| Text | Minimum |
|---|---|
| Text people read (sub-lines, card lines, lists, answers) in `--ink` | **7:1** |
| `--muted` (labels, dates, meta, a heading's grey run-on only) | 4.5:1 |
| Large text (24px+) in a muted half or inactive row | 3:1 |
| Accent button label on the accent | 4.5:1 |
| Accent (button, focus ring) against the ground | 3:1 |
| Every word on a place's brand band | 7:1 |

The deal's token block already corrects `--p-muted` to 4.5:1 on both grounds and picks a
readable accent ink. If you change any colour, recheck.

## The token block (what the deal prints)

```css
:root {
  --p-bg; --p-surface; --p-ink; --p-muted;                 /* ground, alt ground, ink, muted */
  --p-accent; --p-accent-ink; --p-action; --p-action-ink;  /* action = accent if it reads on bg, else ink */
  --p-inv-bg; --p-inv-surface; --p-inv-ink; --p-inv-muted; /* the one inverse band */
  --p-inv-accent; --p-inv-accent-ink; --p-inv-action; --p-inv-action-ink;
}
```

## Using the client's own colours

When the brief gives brand colours (a painted shopfront, a logo, a bag label), they
**replace the dealt palette**. Build `bg`, `ink` and `accent` from them, taking the
ground from walls, paper or shopfront and lightening it into the `--g-main` range. Keep
the deal's type, hero and parts. Darken the accent in steps until its label passes 4.5:1
and it passes 3:1 on both grounds. Write the reason on plan line 2.

## In Friday

- `ide_frontend_deal(kind, trade)` prints three palettes made for the trade, filtered by
  kind (dark grounds only for tech, light quiet grounds for a place), away from this
  project's last 12. **Take the first.** Take the next only when the first clashes with
  the client's own logo or photographs. Plan line 2 gets one sentence on why it fits the
  trade, from what the ground and accent answer in it ("flour-white ground and the
  terracotta of the oven tiles"). Never cite a fact the brief doesn't give.
- To browse every palette with its trades and notes, load `palettes.json`
  (`ide_get_frontend_skill_doc("palettes.json")`).
- For an app or dashboard: same rules. A neutral UI, one accent for action, semantic
  colours for state (error, success, warning) tested at 4.5:1, and a dark theme only
  through the inverse tokens.

## Done when

- [ ] Palette dealt (or brand colours used), and the reason is written on plan line 2.
- [ ] 1–3 grounds, flat on non-tech kinds. At most one dark or brand band, placed correctly.
- [ ] Contrast table met. No violet. No `#000`. One accent.
