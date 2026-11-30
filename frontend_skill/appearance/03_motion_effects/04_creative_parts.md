# Creative parts (effects inside components)

> **Step 8.4 (compulsory for: only when 8.3 deals a part)** · appearance / motion effects · Load: when the page's one effect is a part rather than a ground · Source: `source/effects-creative.md` (taste-skill, MIT)

**Senior practice.** The best technical sites put the effect *inside* a real element (a button's
fill, the letters of a headline, a chart's area), so it serves content instead of decorating
empty space. Text, controls and data stay real HTML; the effect is only the picture or the light
on them.

**Tech pages only**, with two exceptions for every kind: `fx-photo` (as a plain photograph) and
`fx-map` (baked still, only for a street the brief gives). `fx-band` and `fx-logos` are out. A
drawn band between sections isn't a section, and real logos never move.

## Under the one-effect rule

- **Every part that holds a WebGL context is the page's one effect**:
  - the dither object;
  - a filled headline or stat;
  - the globe, the avatar ring, the progress light;
  - the prompt glow, the edge-glow plan;
  - `fx-spotlight`;
  - `fx-button`'s fill (on the one primary action).

  It sits in the hero or the `[data-visual]` frame, never beside a live hero ground.
- **One pointer effect per page**: `fx-button`, `fx-spotlight`, a turning object, or a hover or
  liquid moment. Never two.
- Everything else stays quiet:
  - a search glow only while focused;
  - one ring on the recommended plan;
  - **one lit border per page** (`fx-prompt` or `fx-pricing`).
- A glow appears only on a dark ground, once, behind the key object. Halftone and dither are used
  only as a still ground, **never on a photograph**.

## When to use each

| Part | Use it for | Not for |
|---|---|---|
| `fx-feature-card` | a 2x2 of product features with inset panels | features with nothing to show |
| `fx-dither-object` | the product as an object with no photograph | decoration that isn't the product |
| `fx-headline` | the hero or closing line, filling 2–3 words | body text; two filled lines on a page |
| `fx-stat` | 2–4 proof numbers from the brief at `--t-stat` | count-ups, invented figures |
| `fx-button` | the one primary call to action | every button |
| `fx-prompt` | the hero prompt box of an AI or dev product | ordinary forms |
| `fx-search` | docs or command search | a field that always glows |
| `fx-tabs` | a product tour | navigation |
| `fx-icon-tiles` | a feature grid with drawn glyphs | brand logos |
| `fx-spotlight` | a row of plain feature cards | a page with another pointer effect |
| `fx-globe` | products with global reach | local businesses |
| `fx-map` | visit or contact: the real streets, baked still (any kind with a door) | a product without a place |
| `fx-chart` / `fx-bars` | one metric over time / monthly figures (≤16 bars) | decoration without numbers |
| `fx-photo` | the client's own photograph in colour | mood stock, filters |
| `fx-avatar` | calls, presence, a team list | static team grids |
| `fx-pricing` | the recommended plan | all plans |
| `fx-progress` | only inside a product window as a setup step | a standalone progress card, page loaders |

## Picking the shader for a part

- **Feature card panels**: `painterly-landscape` or `grain-gradient`. Use `ruled-grounds` only for a
  panel with no UI.
- **Inside letters and digits**: `silk-folds` or `aurora-curtains` (dark and colour pages), still.
  On a light page, stat digits get a plain ink fade. Never `fluted-glass`, `caustics`,
  `halftone-screen` or `line-engraving` in type.
- **Small shapes** (chips, pills, bars): `grain-gradient`, low contrast, with still grain.
- **Data**: a plain accent fade under a line, or still `ruled-grounds`. Never an effect that draws its
  own grid over a chart.
- **A button's fill**: an even, low-contrast grain that moves only while pointed at.

## Cost (a laptop's integrated GPU)

- At most **4 live WebGL contexts per page**, and only for things that move.
- **Stills render once**: drawn as they near the screen, copied into a plain picture, their context
  freed (`still()` in `components/shared.js`).
- Per-pixel work runs at 1 sample per CSS px or less (0.75 when large), about 1.5 MP.
- Everything pauses off screen. A loop running over about 5 s gets a pause button.

## Colour

Every part reads the page tokens (`inkPalette`, `accentPalette`, `tone(p,k)`). No fixed hues, except
natural colour (a meadow sky, the map's water and parks). Never violet.

## Use

Link `system.css`, `components/base.css` and the part's `component.css`, paste its markup, then
`const part = init(root)` from its `component.js` (`part.destroy()` to remove it). Replace every
number, name and stand-in photograph with the client's own. A figure the brief doesn't give is left
out, never invented, and never tagged "sample".

## In Friday

After `ide_frontend_install_kit(include_effects=True)`, each part lives in
`assets/components/fx-<name>/` (`component.html`, `.css`, `.js`, `meta.json`). Read its
`component.html` with `ide_read_file` and its `meta.json` for the effects it accepts.
`components/index.html` shows them all.

## Done when

- [ ] At most one part holds a live context (the page's one effect), and it's in the hero or `[data-visual]`.
- [ ] One pointer effect and one lit border at most. Real HTML text and data.
- [ ] Numbers come from the brief only.
