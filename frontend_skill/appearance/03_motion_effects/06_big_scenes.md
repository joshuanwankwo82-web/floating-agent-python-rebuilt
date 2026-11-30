# Big scenes

> **Step 8.6 (compulsory for: only when 8.3 deals a scene)** · appearance / motion effects · Load: when a tech page's one effect is a scroll scene · Source: `source/scenes.md`, `assets/scenes/index.json` (taste-skill, MIT)

**Senior practice.** A scroll-driven set piece is the most expensive thing on a page to build,
test and maintain. Seniors use at most one, only when the client's material can carry it, keep it
on native scroll, and make sure the finished composition says everything without the animation.

## Who gets one

- **Tech pages only** (software, tech and hardware, gaming). A place, service or plain product
  never gets a scene. It gets photographs.
- **At most one per page**, and only when the brief has what the scene `needs`. If no need is met,
  there's no scene: never a stand-in for the client's pictures.
- A big scene **is the page's one effect**: no shader ground or WebGL part beside it.
- A scene whose rest height is 2 goes below the hero, as a two-screen section with an h2.
- The object scenes render an object of the client's own trade (a deck of cards for a card-game
  engine), never an object of another trade.
- The rest of the page stays calm. One or two section moments are allowed, never in the scene's
  section or the one beside it.

## The catalogue

| id | Fits | Types | Needs | WebGL | Rest height |
|---|---|---|---|---|---|
| `descend-through-weather` | below hero | tech, gaming | two photographs of the client's world, high and low | – | 2 |
| `shaped-window-over-fixed-world` | below hero | tech, gaming | one wide photograph of the client's world | – | 2 |
| `fixed-hero-object` | below hero | tech, gaming | an object render or cut-out, 1–4 chapters | 1 | 2 |
| `powers-of-ten-pullback` | product | software, tech | the product's UI at true size (never the hero) | – | 1 |
| `product-assembles-into-its-action` | product | software, tech | the screen as HTML, 4–6 steps | – | 1 |
| `parts-lock-into-the-whole` | product | software, tech | the screen cut along its panels | – | 1 |
| `fly-into-the-shape` | between, product | software, tech, gaming | the mark as one path, one dark photograph | – | 1 |
| `letter-physics` | statement | software, tech, gaming | a claim and its answer | – | 1 (light on phone) |
| `object-through-giant-type` | statement | software, tech, gaming | a quote of 3–5 short lines, an object | 1 | 1 |
| `dot-becomes-the-full-stop` | statement | software, tech, gaming | one claim of 4–6 words | – | 1 (light on phone) |
| `letter-bar-floods-the-ground` | between, statement | software, tech, gaming | two statements, an inverse section after | – | 1 |

## Put one on the page

```html
<head>
  <script>document.documentElement.classList.add('sc-js');setTimeout(()=>document.documentElement.classList.add('sc-safe'),2500)</script>
  <link rel="stylesheet" href="assets/scenes/scenes.css">
  <link rel="stylesheet" href="assets/scenes/<id>/scene.css">
</head>
<section class="sc" data-big-scene="<id>" data-big-scene-opts='{"hold": 1}' style="--h: <restH>" aria-labelledby="…">
  <div class="sc__stage">…</div>
</section>
<script type="module" src="assets/scenes/scenes.js"></script>
```

The section is a direct child of `main`. Live, it is (hold + 1) screens tall. At rest (phone, reduced
motion, no script) it's `--h` = restH. Write no page CSS for its height. The markup and options are
in the header comment of `scene.js`.

## Rules

- **The demo is a placeholder.** Every picture, word and object is the client's.
- **Readable without it**: the scene's words are real text in reading order, and the finished
  composition says everything.
- **Native scroll only**: the stage sticks for `hold` screens, and nothing captures the wheel.
- **Phones** get the still or the light version, never the full scene, under 768px.
- **Reduced motion, no script, a failed module**: the finished composition.
- **WebGL**: one context at most per scene, from the page's shared budget of 4, mounted only while
  live and near the viewport, with a still picture under it.
- Nothing moving crosses words being read. Text over a photograph stands on a flat band or the calm
  dark part, at 4.5:1. Never a scrim.
- Animate transform, opacity and clip-path on fixed-size layers only. No captions.

## In Friday

`ide_frontend_install_kit(include_effects=True)` copies `assets/scenes/` (the runtime, `lib.js`,
`scenes.css`, `index.json` and every scene folder). Read
`assets/scenes/<id>/scene.js` (header comment) and `meta.json` (`look`, `needs`, `never`,
`avoidWith`) before writing the markup. The two object scenes also need `assets/objects/` (see
`03_objects.md`). Check the scene manually: scroll down and back up, the finished state at both ends,
the 390 still, and reduced motion.

## Done when

- [ ] Tech kind, the need is met by the client's material, and it's the page's only effect.
- [ ] The section is 1H/2H at rest and (hold+1)H live, with no page CSS height.
- [ ] Phone, reduced-motion and failure stills all read as finished.
