# Section recipes (catalogue)

> **Step 3.5 (compulsory for: landing, marketing)** · workflow / architecture setup · Load: once the plan names its section ids · Source: `source/sections-library.md` (exact numbers, fragments and copy examples for every id) (taste-skill, MIT)

**Senior practice.** A senior developer reuses a small, proven set of section patterns and
tunes them to the content, instead of inventing a layout per section. Each recipe below
gives the job, the shape at 1440 and 390, and the mistakes reviewers catch.

**Every recipe assumes** one `.wrap` (1280 at x 80; a place 1200 at x 120), a 24px
gutter, h1 72, h2 48, and 342 wide at x 24 on a phone. Each section is 1 or 2 screens with
its h2 first. Splits put text left and the visual right, top-aligned, never mirrored, and
text first on a phone. Cards are two boxes deep at most. Only the system's classes are
used. Numbers the system lacks become tokens.

## Navigation (dealt)

| id | Shape | Notes |
|---|---|---|
| `nav-mega` | words; one opens a full-width flat panel (link columns plus one picture card) after 150ms | software, product, service |
| `nav-cards` | the panel holds 3–4 picture cards | needs photographs |
| `nav-centre` | the words centred, logo left, button right | |
| `nav-split` | the words left, the name in the middle, button right | place default |

Every nav is fixed, opaque, `--nav` tall with a 1px hairline, and the same at every scroll
depth (no blur, shrink, hide or colour flip). It has 4–6 one-word nouns, the main action
as the one button, and a 44x44 menu button on tablet and phone.

## Proof

| id | Job | Mistakes |
|---|---|---|
| `logo-row` | real customer logos with permission, docked or merged, mono | invented clients, a logo wall, moving logos |
| `quote-stat` | one quote from the brief with a face, plus one footnoted figure | polished invented quotes |
| `customer-proof-row` | named customers the brief gives | stock portraits |

## Features (software, product)

| id | Job | Shape at 1440 | Mistakes |
|---|---|---|---|
| `product-statement` | one statement about the product, its picture big | h2 left, product at anchor scale | product mid-size in a grey panel |
| `features-2x2` | four features of equal weight | four `card--row span-6`; title, two lines (16–20 words), panel `--p-h` 336 with one fragment cut by the bottom | a fragment floating centred; three box levels |
| `bento` | one lead feature plus four small | row `span-8 + span-4`, then three `span-4`; one `--p-h` per group | different panel heights in a row |
| `split-text-left` | one thing it does, beside a picture of exactly that | text `span-5` (h2, 2–3 sentences at 20px, up to 3 facts, one `.link`), frame `span-6 start-7` (5:4) | mirrored splits; a piece floating with ground on all sides |
| `tabs-tour` | 3–4 views of one product (software only, click only) | one indicator slides; one fixed panel height | timed or auto-rotating tabs |
| `chapter` | one feature told as a short chapter | text plus a large visual | |
| `app-frame` | **the product itself, big**: one app window across the `.wrap`, list pane plus open pane, the app's own chrome | in the hero or within the first 3 sections; every software page has one | one small diff card on a panel; on non-software pages |
| `steps` | three real steps, each result shown | three `span-4` cards with step numbers | arrows or lines between cards; steps for features with no real order |

## Photographs, rooms, services, people

| id | Job | Shape |
|---|---|---|
| `photo-band` | one full-width photograph layer section | the h2 above; nothing on the photograph (place) |
| `photo-pair` | two views, one ratio, tops level | two `span-6` |
| `line-up` | the range (product) | 4–8 items on one backdrop, name and price inside the card |
| `rooms-list` | rooms with facts and prices (place) | one detail photograph per room beside its facts |
| `services-list` | what a clinic or firm does | `ul.rows` on `span-5` (name, one line, "from €95"), photograph `span-6 start-7`. Never a grid of icon cards |
| `peek-list` | services, each with its own photograph | the hovered row swaps the photograph |
| `people-row` | the real team (service, maker) | four `tile--portrait span-3` (4:5), name `h3`, role, one line. No stock or invented portraits; at most 8 people |

## Sections for a kind of content

| id | Job |
|---|---|
| `integrations-grid` | only for 9+ tools the brief lists; real icons (fewer tools: a hub diagram card) |
| `calendar-frame` | a booking calendar shown as real UI (software) |
| `timeline-rail` | a dated history (never on a place) |
| `menu-in-type` | a menu as ruled text rows, prices visible (place) |
| `visit-map` | the visit block: street and district, hours, way there; a map only for a street the brief gives, baked still, never an iframe |
| `booking-form` | the one task of a place or service: the split, text left, the form right on `--g-alt` (48px padding), at most 6 fields, labels you can see, a status line; posts to `data-endpoint` or a `.example` mailto |
| `client-slots` | finished-looking frames for the client's trailer, screenshots, CAD or exploded views, holding stand-ins and named in a comment |
| `pricing-three` | software: three plans, the middle recommended, optional monthly/yearly switch; each card a subgrid so buttons align |
| `pricing-two` | two plans, or a service's two packages |
| `comparison-table` | specs or plans as a real `<table>` |
| `faq` | the page's split: h2 "Questions" left, 5–8 open answers right (question in `h3`, answer under 50 words, 1px rule). **No accordion.** Merge into the section above if under 495px |

## Closes and footers (dealt; the close and footer are one section, `footer.closing`)

| id | Shape |
|---|---|
| `close-type` | h2 (≤8 words) on the left line, an optional small line, then `.btn--xl` across the `.wrap` (88px tall on software; 640x72 on product and service) |
| `close-photo` | the head row (h2, line, button), then the client's photograph down to the links |
| `close-word` | the h2 and button, then the name set across the `.wrap` |
| `footer-columns` | link columns plus the legal row |
| `footer-dark` | the name large, columns right; one step darker on a dark page |
| `footer-visit` | the address set large with the way there and the hours (place, service with a door) |
| `footer-statement` | the lit ground (tech only) |

**Legal row**: the brand, the current year, Privacy, Terms (Imprint only with real
company details), and the one credits line.

## In Friday

Load the exact recipe with `ide_get_frontend_skill_doc("source/sections-library")`, then
find the id. The kit's `assets/starter.html` (after `ide_frontend_install_kit`) holds
working markup for the nav, footer, booking form and section shells. Copy from it and
rewrite every word for the client.

## Done when

- [ ] Every section comes from a named recipe that suits the kind. The nav and footer are the dealt ones.
- [ ] Proof uses only what the brief really has. Nothing invented.
- [ ] The close and footer form one `footer.closing` section with real contacts (rule 9).
- [ ] Every word copied from the starter or a recipe has been rewritten for the client.
