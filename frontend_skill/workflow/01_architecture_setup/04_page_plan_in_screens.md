# Page plan in screens

> **Step 3.4 (compulsory for: landing, marketing (SPA / web app: plan screens and flows in 03_state_and_data/03))** · workflow / architecture setup · Load: after the copy draft, before the deal · Source: `source/sections.md` §1–4 (taste-skill, MIT)

**Senior practice.** Plan before you build. Write the information architecture as a list
the client could approve: which sections, in what order, what each one proves, and which
picture carries it. On these pages, the unit of planning is **the screen**. At 1440x900
every screen tile shows exactly one section, and each section is 1 or 2 screens tall.

## 1. Write the plan

```
Line 1  kind: place (bakery)
Line 2  deal: palette warm-paper-walnut ("flour-white ground, walnut of the counter"), type fraunces,
        hero place, nav nav-split · footer footer-visit · rhythm space · buttons block · mark petal,
        moment photo-chapters
Then one line per section:
  hero     what, where, one fact; Order a cake           | photo: shopfront (client)    | 1 screen
  visit    street, hours, how to get there             | photo: counter               | 1
  bakes    goods with prices, rows                     | strip of 4 details           | 1
  process  photo-chapters: dough, oven, shelves (moment) | 3 photographs                | 3 live
  orders   one card per kind, the order form           | photo: a cake                | 1
  closing  close-photo + footer-visit                  | photo: shopfront 1:1         | 1
```

Write the deal and the plan in a comment at the top of `<body>` too, then build exactly
those parts.

## 2. Rules for every plan

- **Every section shows the real thing**: a photograph, a portrait, real icons, the
  client's UI, a diagram card, or (tech only) the effect. A section without a picture is
  allowed only for a price list, an FAQ, a specs table, a booking form or a statement
  moment, once each. Two picture-less sections are never neighbours. The picture takes a
  real share: half a tile or more, 50/50 in a split, or a whole screen as a layer.
- **One object never carries the page.** The product or hero object, shown whole, leads
  the hero and **at most two more sections**. Its use, its parts, the people with it,
  its world, a diagram or a type moment carry the rest. Write each plan line's picture
  kind; three object lines at most.
- **One idea per section**: one h2, and at most one action besides the main one. A
  2-screen section holds one list, table or form, or one idea in two groups.
- **The main action** is word for word the same in the nav, the hero, the close and the
  phone bar, and isn't a filled button anywhere else.
- **Merge short blocks**: a quote, logo row, stat row or FAQ that would be under 495px
  tall goes into the section above as its last element, with no heading or ground of its own.
- **Repeats**: a card layout (2x2, bento, three cards, split, open tiles) appears at most
  twice per page, and neighbours never share a layout. On software, product and service
  pages, put a calmer section (quote, prices, FAQ) after at most two visual ones, and
  keep the back third calm before the close.
- **Proof as small exact objects**, only from the brief: a named quote with a face, a
  footnoted figure, a rating line, real customer logos with permission. No big stat
  rows, check-icon lists or logo walls.
- **Two boxes deep at most**: a card and its picture panel, or a panel and its UI.
- **Real links**: every nav word, button and footer link goes to an `#id` on the page
  and the logo goes to `#top`. The main action goes where it is done (the form, the order
  section, `#visit`, or a `mailto:` on `.example`). Never `href="#"`, and never `/contact`
  for a page that doesn't exist.
- **Re-plan for tablet (768/820) and phone (390).** A section's stacked content must
  still fit its screens (about 832px per screen at 768x1024), or it becomes 2 screens
  there. The phone keeps the desktop's grounds, photographs and order, with each
  photograph after its text.

## 3. The plans by kind (section order)

- **Software** (AI, dev tools, fintech): nav, hero, [logo row docked in the hero],
  **app-frame** (the product big, the list beside the open item, as section 2 or 3), two
  or three feature sections in different layouts (features-2x2, bento, split-text-left,
  tabs-tour, chapter, steps), [integrations as a diagram card], [quote-stat or
  customer-proof-row from the brief], [pricing-three / pricing-two /
  comparison-table], faq, footer.closing. *Never* stock people at screens, or a product
  shown only as small fragments on coloured panels.
- **Gaming**: nav, hero (the game named, with a launch line), [trailer frame], the world
  (1–2 sections, full bleed), what you do (screenshot strip, one verb each), [a system of
  the game as a diagram], platforms and editions (real store icons, prices from), [press
  lines], [faq], footer.closing (Add to Steam wishlist / Pre-order). With no art files,
  the name is set large over a stand-in photograph of its setting. Never an abstract
  effect in place of key art.
- **Product**: nav, hero, the range within the first three sections, 2–3 feature
  sections (one benefit each, each its own composition), specs (rows or a comparison
  table), proof from the brief, [visit-map for a showroom], [faq, 5 max],
  footer.closing with the newsletter. The product is **big** wherever it is whole, with
  a different picture in every section and every headline promise pictured. Swatches
  swap the picture. No fact twice. "From" prices only.
- **Service** (clinic, firm, agency, trade): nav, hero, services-list (one line and a
  price each), work (3–6 project photographs), steps, people-row (real team only), proof
  from the brief, [pricing-two or a price list], [faq], booking-form with the address,
  footer.closing.
- **Place** (café, bakery, guesthouse, shop): hero (the place hero), **visit is always
  screen 2**, the offer (menu or goods as text with a photo composition), the place,
  orders or booking last, footer.closing. Length is set by the photographs: 12–20 gives
  the full page (6 screens max), 8–12 the compact page (4–5 screens), under 8 the
  **short page** (3 screens, `<html data-page-mode="short">`). Never an effect, gradient,
  glass, tabs, accordion, fact strips, words on a photograph, or a dark section other
  than the one brand band. The offer and the place each take a different photo
  composition (`bleed`, `pair`, `trio`, `strip`, `tall-small`, `wall`, `story`), and
  there's one display-type moment (the address or the name set large).
- **App / dashboard** (not a website): plan screens as views instead. List each view,
  its primary task, its states (empty, loading, error, success, partial) and its main
  action. FRONTEND_SKILL.md's state matrix applies. Skip the screen-height rules.

## In Friday

- `ide_progress_update` with the plan, in a short form ("Plan: 6 screens: hero, visit,
  bakes, process (moment), orders, close").
- For a section's numbers (spans, panel heights, copy lengths, mistakes), load
  `workflow/01_architecture_setup/05_section_recipes.md`. For the full recipe, load
  `source/sections-library`.
- For the full place rules (order by trade, compositions, short page), load `source/sections`.

## Done when

- [ ] Line 1 kind, line 2 deal, one line per section with its picture kind and screen count.
- [ ] No more than three object lines. No neighbouring picture-less sections. No layout used more than twice.
- [ ] Every link target exists. Tablet and phone screen counts are noted where they differ.
