# Grid, equal edges and section heights

> **Step 7.1 (compulsory for: all project types (SPA / web app skip one-section-per-screen))** · appearance / layout geometry · Load: before laying out sections · Source: `source/layout-v4.md` §1, §2, §4 (taste-skill, MIT)

**Senior practice.** Composition is built on a grid and on rhythm, not on eyeballing.
Seniors pick the edge lines and the split once and then hold them everywhere, check every
breakpoint they ship, and size sections so that each shot of the page reads as one deliberate frame.
A study of 327 sites at 1440x900 found that a section stands alone on screen more often
the taller it is and the wider the gaps around it. So the polished look comes from heights
and padding, and **every section is exactly one or two screens**.

## One section per screen

- **The judge tile** is the screen at `scrollY = k × H` (k × 900 at 1440x900, k × 844 at
  390x844). Every tile shows exactly one section, hero included.
  `html { scroll-padding-top: 0; scroll-behavior: auto }`.
- **The shell**: `body` renders only `header.nav`, `main`, `footer.closing` and, on a phone,
  `nav.actionbar`. No popups, newsletter modals, chat bubbles, back-to-top squares, badges
  or award strips. Nothing else is fixed.
- **The section box**: `main > section` and `footer.closing` get
  `height: calc(var(--h,1) * 100svh)`, padded `--padt` above and `--padb + --bar` below,
  with `--h` 1 or 2. Under 640, non-hero sections use `100lvh` and `--hm`. `.wrap` is the
  only in-flow child, and a layer sits beside it. Never `min-height` alone, never `dvh`,
  never a third screen, never a height set by script.

```html
<section class="section" id="features" style="--h: 2"><div class="wrap"> h2 first, then content </div></section>
```

**Content windows.** Content height c is measured from the h2's top to the last content's
bottom. One screen holds 708px at 1440x900.

| c at 1440x900 | Screens |
|---|---|
| under 360 | merge into the section above, or add the picture it lacks |
| 360–495 | one screen, with a warning: give it its picture |
| 495–708 | one screen |
| 708–1320 | no height fits: cut to 708, split into two sections (each 495+ with its own h2), or `.g2` |
| 1320–1608 | two screens |
| over 1608 | split |

At 390: one screen holds 464 to 700 − bar, two hold 1268 to 1544 − bar. In between, use
`.g2m` or cut the phone copy. **Split or cut a long grid. Never shrink it.**

**Tablet (640–1023, checked at 768x1024 and 820x1180).** Stacked content up to 832px fits one
screen. From 832 to 1130, cut it to one screen: a lower `--p-h`, the split's frame as `.fill`,
or one card out. From 1130 to 1856, make it two screens there:
`@media (min-width:640px) and (max-width:1023px){ #id{ --h:2 } }`. That's the one page-CSS
rule allowed on a section.

- **`.g2`**: two screens as two groups. Row 1 holds the h2 and the first group (360–708),
  row 2 the rest (420–708) with no second h2.
- **Top-aligned**: the one h2 is the first content, `--padt` under the section top. Never
  centre content vertically.
- **Fill** is 0.55 or more. A short block is merged or given its picture, never centred
  alone. No strip sections.
- **Separation** comes only from a full-width ground change or space. No rules, shadows or
  inner hairlines between sections.
- **No scroll tricks**: no scroll-snap, scroll-jacking or smooth-scroll library. Only a
  dealt moment or the tech big scene pins, with `position: sticky`, inside its own section.

## Equal edges and the grid

- **One `.wrap`** for header, sections and footer: `width: min(100% - 2*var(--gut), 1280px)`.
  The lines sit at x 80 and 1360 at 1440 (on a place, 1200 wide at x 120–1320) and at
  x 24 and 366 at 390.
- **12 columns, 24px gutter** (12 on a phone). Spans at 1440: 3 = 302, 4 = 410, 5 = 519,
  6 = 628, 7 = 737. Column starts: 80, 189, 297, 406, 515, 623, 732, 841, 949, 1058, 1167,
  1275. On a phone, use one 342 column or two 165 tiles. Nothing is narrower than 165.
- **Every block starts on the left line or a column start**, and ends on a column end.
  Anything wider than half the `.wrap` runs the full `.wrap`. In card rows (6+6, 4+4+4,
  3+3+3+3) every row is full and every card the same height.
- **Two text lines**: the left line and the page's split line (column 5, 6 or 7: x 623,
  732 or 841; a place always uses 6/6 at 732). Pick the split once and use it on every
  split. Section heads, the h1, the close and pricing heads start on the left line.
  No centred or right-aligned block wider than half the `.wrap`, except the `centred` hero.
- **Splits**: text left, visual right, top-aligned on every split. Never mirrored, never
  alternating. A filled column is a card and may pad its text 48px. On a phone the text
  comes first.
- **Pictures** span the viewport as a layer, or start and end on column lines with one ratio
  per row (4:5, 4:3, 3:2, 1:1). No photograph is taller than 708px outside the hero.
- **Bleed**: full width only for layers (`img.layer`, `aria-hidden`, covering at least 90% of the
  section). Never out to one side only. A picture wall is `.wall` (gap 0–2px).
- **Nothing** crosses a section edge, gets cut off, staggers or peeks out from behind another
  element. No dead space beside short text.
- **1024–1279**: span-4 panel cards go two-up. **640–1023**: splits stack text first,
  panel cards take the full row, no row is half empty. **Nothing scrolls sideways at any
  width.** No swipe rows.

## In Friday

Upstream checks this with a headless-Chrome script. Friday checks it like this:
- Open the page with `ide_open_in_browser`, or with `browser_navigate` + `browser_screenshot`
  when the browser tools are on, at 1440, 1024, 820, 768, 390 and 320. Scroll by exactly one screen height and confirm each
  tile shows one section.
- Run `ide_search_workspace` for `min-height:` on sections, `dvh`, `scroll-snap`,
  `position: sticky` and `text-align: center` to find violations.
- For an **app or dashboard**, skip the one-section-per-screen rules. Keep the grid, the
  equal edges, the single wrap or shell width, the no-sideways-scroll rule and the
  breakpoints.

## Done when

- [ ] Every section is 1H or 2H with the h2 first and top-aligned, and the shell holds only nav/main/footer/actionbar.
- [ ] One wrap and one split line. Blocks sit on column lines. Card rows are full and equal.
- [ ] Tablet and phone heights are re-planned. No sideways scroll at 320.
