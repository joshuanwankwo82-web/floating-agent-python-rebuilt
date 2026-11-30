# Photographs

> **Step 9.1 (compulsory for: landing, marketing; SPA / web app when they show pictures)** · appearance / visual assets · Load: as soon as the page needs a picture · Source: `source/photos.md` (taste-skill, MIT)

**Senior practice.** Art direction is part of front-end work. Seniors get real assets early,
write a shot list when there are none, keep one visual world across the set (one light, one
grade), ship responsive and performant images, and never let a stock photo pass as the client's
own. A place (café, bakery, guesthouse, shop, studio) **is** its photographs, two or three on
every screen. Software leads with its real interface. A game leads with its own art.

## Where pictures come from, in order

1. **The client's own**, each file named in the brief. Every `<img>` carries `data-source`
   (`client`, `commissioned`, `phone`, `supplier`, `illustration`, `stand-in`) and `data-subject`.
2. **Stand-ins**, licensed photographs (Wikimedia Commons, Unsplash) of the same kind of thing,
   **for detail slots only**: hands, tools, materials, a process (an oven, dough, a roasting drum,
   stems). Never the hero, a room, a shopfront, the product or a person passed off as the
   client's. At most 1 in 3 of the page's pictures, unless it's a draft with no client photos. Each
   is looked at full size and listed in the report as a stand-in to replace. Nothing on the page
   says so.
3. **Nothing**: the real UI, or type. Never a near fit, never mood in place of the subject.

With no client photographs, say so plainly in the report and give the **shot list**:
- shopfront straight on;
- the room from the door;
- the counter or bench;
- three products on one surface;
- hands at work;
- one detail;
- each room of a guesthouse.

Shoot with a 1x lens in window light, with no flash and no filter, in landscape and portrait. **The
count decides the place page's length**: 12–20 photographs give the full page, 8–12 the compact
page, and under 8 the short page.

**A product with no photographs** still shows the product. Use pictures from the brief first (a
cut-out, CAD, its own render), else stand-ins of the same kind of thing whole and in use (a cargo
bicycle for a cargo-bike brand, never a wheel). No maker's name readable, no face passed off as a
customer, one grade across the set. List the shots to take: the product on one plain backdrop,
three angles, each named part, the product in use.

## Place them

- A place uses 4:5, 4:3 and 1:1 only; other kinds add 3:2. One ratio per row, equal sizes in a
  row, one dominant picture per screen or a row of three or four. Frames sit on the container
  lines. Full-bleed only as a hero or a section layer.
- **One visual world**: one light, one grade, one register. Never the same frame twice (a crop or
  mirror counts), and never three near-identical frames. On a product page, show the product
  whole in three sections at most.
- **Rooms**: one detail per room beside its facts. **Menu or goods**: the list as text beside the
  composition, never one photograph per line, never a tab. **Photo bands**: one or two on a
  product page, one on a place (never next to the hero). A place closes on a 1:1 shopfront with no
  words.
- **Text on a photograph**: never on a place. Elsewhere only in the hero and one closing band, on a
  calm empty part at both the desktop and phone crops, or in a solid box. **No scrim, gradient,
  fade or blur.** Every full-bleed photograph that carries words has a 390 crop (`<picture>`).
- Cut-outs only of the client's own subject (transparent WebP), with no fake shadow.

## Show them (markup and performance)

- **Hero**: `fetchpriority="high"`, eager, `sizes="100vw"` (never a vh term), and a 4:5 phone crop
  in `<picture><source media="(max-width: 639px)">`.
- **Every other picture**: `loading="lazy"`, `decoding="async"`, `width` and `height` set, a
  `srcset` with `sizes` set to the displayed width, WebP. Caps are about 400 KB for the hero and
  250 KB for others. Set `object-position` to the subject so phone crops keep it.
- **Visible from the first paint**: never in an element that starts at opacity 0 or is moved for a
  scroll reveal, and never a video in its place.
- **No effect on any photograph**: no halftone, dither, duotone, grain, filter or blend mode.
- **Hover**: a photograph in a linked card zooms to 1.02–1.03 over 600ms inside its own mask
  (`overflow: hidden`) while the card lifts 2px. A photograph outside a linked card does nothing.
  No tilt and no Ken Burns. On a place, every photograph that leads somewhere is a link.
- Place photographs are square-cornered, with no border, shadow or overlay. Product and service
  pages use one radius for every photograph.

## Credits and words

- No caption, label or description under or on any picture, and no "sample" note. A sold item's
  name and price sit inside its card.
- The place's name goes in the alt text. Alt describes the subject ("Sourdough loaves cooling on
  the bakery's oak shelves"). Decorative layers get `alt=""` + `aria-hidden`.
- **Credits are ONE footer line** ("Photographs via Unsplash and Wikimedia Commons") that opens the
  list (photographer, licence, source), never a link per photograph.

## Never

- Another business's identifiable room, sign, cup or product shown as the client's, or a face
  shown as staff or a customer.
- The trade's stock shot: latte art from above, a croissant-and-cappuccino still life, a made bed,
  flour thrown on black.
- Mood stock (sky, fog, forest, plant shadows), **AI images**, composites, or a gradient or shader
  standing in for a photograph.

## In Friday

Friday doesn't ship the 12 MB photo library or the `photos.mjs` search.
- Use the client's files first. Ask for them, or for the shot list, in the brief step.
- When stand-ins are needed and the network is available, download licensed frames from
  Wikimedia Commons (check the licence on the file page) into `assets/photos/` with
  `ide_run_terminal_command`, resize them to 1200/800/480 WebP when a converter (`cwebp`,
  `ffmpeg`, Pillow) is present, mark `data-source="stand-in"`, and list them in the report.
- Without network access, leave correctly sized, ratio-locked frames with `data-subject` and a
  comment naming the shot needed. Never fill them with gradients. Report every one.

## Done when

- [ ] Every picture is the client's, or a reported stand-in in a detail slot. No stock shots, mood or AI images.
- [ ] One ratio per row and one grade. No words on photographs on a place. No captions.
- [ ] Hero eager with fetchpriority. Others lazy with width, height, srcset and sizes.
- [ ] One credits line. Alt text written.
