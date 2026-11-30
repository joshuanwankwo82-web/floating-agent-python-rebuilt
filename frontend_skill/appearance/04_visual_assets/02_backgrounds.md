# Backgrounds (grounds)

> **Step 9.2 (compulsory for: landing, marketing)** · appearance / visual assets · Load: when choosing section backgrounds · Source: `source/backgrounds.md` (taste-skill, MIT)

**Senior practice.** Better backgrounds come from **fewer, better colours**. Seniors resist
gradient-and-blob decoration. They use the system's surface tokens, change grounds in big blocks at
section edges, and save texture or motion for the one place it earns its keep. Every kind uses the
three ground tokens. Only tech pages add CSS-drawn grounds.

## The three tokens (every kind)

Section and panel grounds use only `--g-main`, `--g-alt` and `--g-dark` (system.css: the base,
`.ground-surface`, `.ground-inverse`). Use one to three colours down the page, footer included, in
the same order at 390.

- **`--g-main`**: white, or a low-saturation tint (lightness 0.80–0.97) taken from the client: a
  place's walls or paper, a product's photo backdrop, warm greys for a service, cool greys for
  software. It covers at least 55% of the page height (60% on software and product). Never
  pure-white panels on a cream page.
- **`--g-alt`**: the same hue, 0.06–0.15 darker, never under 0.70. Use it for panels, tiles, cards
  and at most one full band.
- **`--g-dark`**: near-black or the deepest brand shade, never charcoal or violet. One dark body
  section at most, at the middle of the page or later, never right under the hero. The footer may be
  dark. **Dark pages and dark heroes are tech only.**
- **Brand band** (`.ground-brand`, product and place): one section in the brand's own colour, once,
  in the second half. On a place, lightness 0.03–0.60 and saturation ≥0.25. Every word on it passes 7:1.
- **Grounds change in big blocks at the section edge**: never on `.wrap`, no border-top between
  sections, no band inside a section, no inset coloured box standing in for a ground.

## Other kinds stay flat

On product, service and place pages every ground and panel is **a flat CSS colour**. No gradient
(hard-stop two-tones included), grain, paper, halo, texture, pattern, glass, contour, canvas,
`backdrop-filter`, gradient mask, or interface shadow or tint.

## Tech: the CSS grounds (`assets/backgrounds/`)

Sixteen grounds drawn in CSS, with no WebGL. Link `backgrounds.css` after `system.css` and
`cards.css`, load `backgrounds.js` at the end of `<head>`, and put one class on a section
(`<section class="section bg-halo">`).

| Group | Grounds |
|---|---|
| Soft | `mist` colour wash · `halo` light behind a heading · `ruled` fine grid on the edges · `dots` in the margins · `arcs` rings for the close · `liquid` slow colour mesh (the only moving ground) |
| Hard | `grain` · `dusk` · `band` (the lit ground's second tone) · `field` (grainy gradient) · `photo` layer · `horizon` (dark band, lit rim) · `deep` (near-black with a cool pool) |
| Wrappers | `paper` on `<body>`, `topglow` around nav and hero, `bg-stage` around one visual card |

- **At most two dealt grounds per page beyond the tokens**, each used once. Never on a card, never
  two strong ones as neighbours, one loud one at most.
- **The effect rule**: a ground with grain, dither or texture (`grain`, `field`, `stage`, `deep`) or
  motion (`liquid`) **is the page's one effect**. With another effect dealt, don't use them.
  `liquid` gets a pause disc and holds still under reduced motion.
- **The lit ground** (`<html data-ground="sand|sky|sage|painting">`) is tech only: behind UI, in a
  closing band, or in `footer-statement`.
- **Tune** with `--g-hue`, `--g-k`, `--tone`, `--halo-x/y`. Tints lean to the accent, never violet.
  A ground never changes a section's height.

## How a code-drawn ground should look (tech)

Calm and specific, like a studio photograph: one light, one palette, grain you notice only up close.
Mix in OKLCH with ground chroma under 0.12.
- **Build a gradient light first**: a radial with 4–6 stops in one hue, then 4–10% grain. Every
  dark gradient gets a static dither.
- **Never a two-stop linear gradient as decoration.**
- Recipes: lit studio sweep (behind a cut-out or window), corner glow (dark footer or pricing),
  painterly field (blurred ellipses under a UI window), spotlight floor (hardware stage),
  product-colour wash (cross-fades on a click, never on scroll).
- Grid marks only on one dark technical band, a data panel or the footer, never over text.

## In Friday

- The deal prints the `--g-*` tokens with the palette (`ide_frontend_deal`). The rhythm part
  (`dark-band`, `surface-pairs`, `space`, `brand-band`, `colour-band`, `media-band`) says which
  sections change ground.
- For tech, choose at most two grounds from the table that fit the plan's sections. Read
  `assets/backgrounds/backgrounds.css` after `ide_frontend_install_kit`. Don't add one where an
  effect (steps 8.3–8.6) is already dealt.

## Done when

- [ ] 1–3 token grounds with `--g-main` ≥55%. At most one dark or brand band, correctly placed.
- [ ] Flat colour only on product, service and place.
- [ ] Tech: at most two dealt grounds, and any textured or moving one counted as the page's one effect.
