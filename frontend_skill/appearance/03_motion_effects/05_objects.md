# Objects, prints and product renders

> **Step 8.5 (compulsory for: only when 8.3 deals an object or the brief asks for 3D)** · appearance / motion effects · Load: when the brief asks for 3D or a render, or a tech page's effect is an object · Source: `source/effects-objects.md` (taste-skill, MIT)

**Senior practice.** Show the real thing. A product page that never shows the product fails, no
matter how clever its 3D is. In testing, a cargo bike's page that never showed the bike scored 3
out of 10, and pages carried by renders of random props read as random 3D objects. A render is used
only when the client asks for one or the product exists only as a model.

## The families

| Family | Objects | What it is |
|---|---|---|
| Print objects | `print-cup`, `print-wheel`, `print-lamp`, `print-globe`, `print-cards` | a thing modelled in code: a studio render, or a print of it (halftone, engraving, dither) |
| Photo prints | `photo-halftone`, `photo-engraving`, `photo-dither` | **gallery only, never on a page** (no page prints a photograph) |
| Scenes | `split-reveal`, `dither-sequence`, `dot-object`, `exploded-layers`, `product-turntable` | photographs through a print, alive under the pointer |
| Product render | `product-render` (a builder) | any physical product composed from a JSON spec of its parts, in real materials, as a studio still |

## When to use one

- **One strong object moment per page**, never beside a second effect or over a moving ground.
- **Place, service and kind other**: no object, print or scene. Plain photographs lead.
- **A product with photographs**: the photograph leads.
- **Any physical product without photographs**: **photographs first, never a render by default.**
  Use the client's photos, a cut-out or a CAD view, else stand-in photographs of the same kind of
  thing (see `appearance/04_visual_assets/01_photographs.md`).
- **A render only when the brief asks for 3D** (a configurator, "show it in 3D", a product that
  exists only as a model):
  - it leads the hero (the `product` hero, `has=["object"]`), then appears whole in at most two more
    sections, each a different view;
  - it's big in its frame, never in a grey panel;
  - it's the product's picture, not an effect, so stills by default, live only when asked, and at
    most one live context;
  - never an object of another kind (a wheel isn't a bicycle), and never a drawn SVG standing in.
- **A game without art files**: its name set large over a stand-in photograph of its setting. An
  effect never replaces the key art.

## Limits of a product render

- Stills by default. Phones and reduced motion get one sharp still frame. A turning product has a
  pause button.
- Keep a spec under about 90 parts.
- It can't do text or logos on the product, transparent glass, draped cloth, or freeform organic
  shells (a shoe, a car body, a face). Those need the client's photos or renders.
- Craft: include the details that name the thing (a bike's spokes, chain and saddle springs). Put
  the accent on the part a maker would paint.
- **Never** on a place page, never captioned, and never called a "render", "model" or
  "illustration" on the page.

## GPU cost

| Family | Contexts |
|---|---|
| Print objects | share 2, only while moving near the screen |
| Photo prints | 1 each (gallery only) |
| Scenes | at most 2 |
| Product render | 0 for stills; live uses 1 |

**At most 4 live WebGL contexts in total** with the page's grounds and effects.

## Never

- Captioned ("made in code", "a stand-in").
- Animated on scroll, outside the dealt big scene.
- Over the hero photograph, or in place of the client's photographs.
- Empty: a failed shader leaves its poster.

## In Friday

Friday's kit **doesn't ship `assets/objects/`** (6.3 MB of raymarched print objects and the product
render builder). When a brief really needs a 3D product:
1. Ask for the client's renders, CAD views or cut-outs first.
2. If a code render is still wanted, fetch the upstream folder at build time into the workspace
   (`git clone https://github.com/Leonxlnx/taste-skill.git`, then copy
   `skills/taste-skill/assets/objects/`). Follow its `product-render/README.md` contract, and copy a
   spec's format, never a sample product.
3. Otherwise use a still, high-quality poster image, or a framework 3D library (three.js) under the
   same budget: still by default, a poster first, one context, and a pause button.

The object scenes in `assets/scenes/` (`fixed-hero-object`, `object-through-giant-type`) import
`objects/_print-core/auto.js`, so they also need that folder.

## Done when

- [ ] The product is shown as a photograph (client or stand-in), or as a render only because the brief asked.
- [ ] One object moment at most. Stills by default with a poster. No caption.
