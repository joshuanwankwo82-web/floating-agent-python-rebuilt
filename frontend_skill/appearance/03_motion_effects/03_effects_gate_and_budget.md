# Effects: the gate and the budget

> **Step 8.3 (compulsory for: landing, marketing, only when the kind is software, gaming or tech)** · appearance / motion effects · Load: only when the kind is software, gaming or tech (hardware) · Source: `source/effects-usage.md` (taste-skill, MIT)

**Senior practice.** Effects are a cost: GPU, battery, accessibility, attention. Seniors spend
them deliberately, where the subject is technical and the effect shows something true about it.
They never use an effect to stand in for the product, and they budget contexts and frame time like
any other performance resource. An **effect** is anything a shader, canvas, WebGL, a print pass or
a scroll drive makes: effect grounds, the WebGL creative parts, objects and prints, big scenes, the
tech moments, a film or 3D hero, and timed loops.

## The gate (house rule 8)

Effects are for **site-kind tech**: software (AI and developer tools count), gaming, and a product
with a technical subject (hardware, devices). **Never** on a place, an ordinary product brand or
shop, a service firm, an agency or a studio.

**Banned on kind other**:
- canvas and WebGL, autoplay video;
- **any CSS gradient** (grounds, panels, glows, scrims), SVG pattern or texture grounds;
- `backdrop-filter` (the nav too), `filter`, `mix-blend-mode`, `mask-image`, glass, grain, halftone,
  dither, duotone, print;
- `[data-fx]`, `[data-scene]`, `[data-big-scene]`, `[data-ui-loop]`, `[data-m-loop]`, `[data-m-count]`;
- SVG animation, GIFs, Lottie, a custom cursor, and any scroll or animation library.

**Allowed on kind other**:
- the hero's entrance;
- the 1–2 dealt photo- or type-led moments;
- `fx-map` baked still (for a street the brief gives);
- `fx-photo` as a plain photograph;
- real icons;
- one still diagram (not on a place);
- a product render only when the brief asks for 3D.

## What each kind gets

| | Tech | Product, service | Place |
|---|---|---|---|
| Lead picture | the client's UI (hardware: photos or CAD; a game: its name and art) | photographs | photographs |
| The one effect | a live ground, a WebGL part, an object or a big scene | none | none |
| Card panel grounds | one card group, still, from the effect's family | client photographs | none |
| Moments | 1–2 (one may sit in the hero) | 1–2, photo- or type-led | 1–2, photo- or type-led |
| Big scene | 0 or 1 (it is the effect) | none | none |
| Diagram cards | 0–2, pulsing | 0–1, still | none |
| Loops | one timed loop, plus one per card group | none | none |
| CSS grounds | 0–2 | flat tokens | flat tokens |

**The subject before the effect.** In testing, a robot arm shown as a silk shader and an unnamed
game shown as an abstract effect both lost to pages that showed the thing. An effect never stands
where the product, device or game world should be. **A photograph is never filtered, printed,
dithered or graded, on any page.**

## The tech budget

- **One effect**: one live ground (hero, or inside the one framed `[data-visual]` window under an
  h2), *or* one WebGL part, *or* one object, *or* one big scene. A grain, dither or texture CSS ground
  counts as the effect. Never in a fixed layer, never behind body copy, never a page-long canvas.
- **Card grounds**: one card group may hold quiet grounds from the effect's family, drawn once and
  held as pictures.
- **Moments**: up to two section moments, plus at most one non-scroll moment in the hero.
- **Beats**: the effect, the scene and the moments are the page's beats, **three at most on tech**.
  Never two in one section or in neighbouring sections. Put a calm section between them, and keep
  the back third calm.
- **One pointer effect** per page. Never a replaced cursor or a magnetic button.
- **At most 4 live WebGL contexts per page.**

## Where things sit

- The effect lives in the hero, in the one `[data-visual]` frame (up to 1280x540 at 1440, 342x256 at
  390), or in the scene's own section. **One `[data-visual]` per page.**
- Text over an effect only on its quiet part, at 4.5:1 or more.
- **Video** (tech, hero or `[data-visual]` only): muted, inline, poster first, a 6–12 s loop or a
  story that holds its last frame, a pause button, and separate phone and desktop files.

## Motion and cost

- The effect reacts to the pointer or to time. After assembling it holds, with no constant churn.
  Ambient cycles are 4 s or longer. It shows a poster first, and a still fallback under reduced
  motion, on a phone and when WebGL fails. Never sound on entry.
- Draw it 20–25px larger than its box and clip. One sample per CSS px or less, about 1.5 MP, pixel
  ratio ≤1.5. Noise, particles and ray marching run at half resolution and ≤30fps.
- Everything pauses off screen and in a hidden tab. Anything moving for more than 5 s gets a pause button.
- Never use a GLSL ES reserved word (`flat`, `smooth`, `sample`, `filter`, `input`, `output`) as a
  name. Every WebGL piece shows its still when its shader fails.

## Never

- An effect, print, grain, gradient or WebGL on a page of kind other, or an effect where a photograph belongs.
- A filter over a photograph. A live effect inside a card. A card that animates on scroll.
- A caption explaining a visual. Blinking or random effects. Violet.
- Another site's code, assets or signature device copied. Take only the generic idea.

## In Friday

- `ide_frontend_deal` already knows the gate: it deals no effect for product, service or place.
  For tech kinds it prints the moments that fit. Choose the one effect yourself from the tables in
  `appearance/03_motion_effects/04_creative_parts.md` and `appearance/03_motion_effects/06_big_scenes.md`, write it on plan line 2, and keep to the budget.
- Install with `ide_frontend_install_kit(include_effects=True)` for tech pages only. That copies
  `assets/effects/` (`fx.js` plus 27 shader grounds), `assets/components/` (the `fx-*` parts) and
  `assets/scenes/`. Use `include_effects=False` for product, service and place.
- With the kit, `system.js` mounts grounds from `data-fx` attributes. Never call `fx.mountAll` from
  a page script.

## Done when

- [ ] The kind passes the gate, or the page carries none of the banned items (search for
      `gradient(`, `backdrop-filter`, `<canvas`, `data-fx` on kind other).
- [ ] One effect, three beats at most, one pointer effect, four WebGL contexts at most.
- [ ] Every effect has a poster, a reduced-motion still and a pause button where needed.
