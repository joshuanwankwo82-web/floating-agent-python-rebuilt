# Cards, panels and UI fragments

> **Step 10.1 (compulsory for: all project types)** · interface / component states · Load: when a section holds cards or shows product UI · Source: `source/cards.md` (taste-skill, MIT)

**Senior practice.** Build components once, as a small set of variants, and give each one
its full state matrix (default, hover, focus, active, disabled, loading, empty, error)
before it goes on a page. The reference sites (x.ai, Figma, Linear) look expensive because
**the card is barely there** and the picture inside it is real. Template sites put a box
in a box in a box.

## Why the good ones look expensive

1. The card sits one step off the page, with a hairline and generous padding. The colour is
   inside the panel.
2. The panel holds a real, lit picture (a photograph, a painted or grain field, a mesh),
   never a flat two-stop gradient and never a pattern of lines or dots.
3. The UI on it is a real product at true size, **cut by the panel's edge**: a glimpse of
   something bigger, not a toy floating in the middle.
4. On tech pages, one thing moves per card group. The card never moves by itself. A card
   with a link lifts 2px on hover.
5. Everything lines up: the panel edge with the text edge, radii nested, titles level across a row.

## The card

- Fill `--card`, one clear step off the page (white on `#f3f3f1`; dark: `#151517` on
  `#070708`), or no border when the photograph is the card.
- Border 1px at 8–14% ink. No blurred shadow at rest. A linked card may show a soft shadow
  on hover only and lifts 2px. A card without a link carries `.m-nolift`. **Never tilted,
  never a carousel.**
- Rows on the grid: 6+6, 4+4+4 or 3+3+3+3, one height per row, every row full.
- Radius `--r-lg`. Padding 32 (28 below 1024, 24 on a phone, never under 24). A filled
  split panel pads 48.
- Title on one line at 20/18, weight 500. Then 8px and at most two lines at **16/24 in the
  ink** (84% ink, at most 46ch). **Never small grey card text.** Muted small text is for
  labels only.
- 32px from the last line to the panel. Use one `--p-h` per card group, plus a phone value
  when the group stacks.

## Two levels, never three

**card > panel (a lit picture) > fragment.** That's the limit. The panel reads as a picture,
not a box: no border lines, grid, ruling or dots of its own. Never card > patterned panel >
white UI card. Never a card inside a card for text. Never glass.

## The panel

- **Default**: side edges on the text column, running off the card's bottom edge, top radius
  12, covering the lower 60–65% of the card (`--p-h` 264–340).
- `.panel--inset`: an even 8px margin. Its radius is the card radius minus the margin (never
  under 6). Every panel in a row has one ratio and one inset.
- `.panel--flush`: runs to the card's side and bottom edges. `.panel--top`: on top for tall
  cards. `.panel--device`: a status row, then the ground as a screen.

## The fragment (tech and software pages)

- **The product's own subject**: a code-review tool shows a real diff with its Apply action;
  an invoicing app shows an invoice; a CI product shows its pipeline. Never a generic
  dashboard or stat card standing in for it. **Cards show parts. The product is shown whole
  once, big, in an `app-frame`.**
- A gaming page takes no fragments. Its cards show the game, one verb each.
- Real UI as live HTML at true size: 13px text, 12px meta, never under 11px, weights 400/500.
  Use real-looking data (names, amounts, times) and real app marks. Each fragment keeps its
  minimum width (chat 140, search 240, calendar 280, diff-review 280, code 365, window 456 …).
- Surface white on light and `#1c1d20` on dark, with a 1px border at 12% and radius 12.
- **The accent appears once per fragment**: the row being worked on, the marked date.
  Everything else is ink and ink tints. Never a row of green dots.
- **Placement** classes in `.stage`: `.at-corner` (28–40px in, cut by right and bottom),
  `.at-rise` (leaves through the bottom), `.at-right`, `.at-over` (a second fragment over the
  first's lower right), `.at-center` (only a small control of about 250x130 or less), `.fit` +
  `--fit-max`, `.wide`, `.to-edge`.

## Edges and fades

- Every edge keeps 24px of ground, or is cut by 24px or more (16 a side on a phone). Never a
  1–23px sliver.
- A cut never slices text: `.stage--fade-b / --fade-r / --fade-br` dissolve the last
  `--fade-h` (64px).
- **A fade never crops the point.** It covers only context. Fade only where an edge cuts.

## Grounds in panels

- **Tech pages**: one card group per page may take a still shader ground (painterly-landscape,
  grain-gradient, gradient-mesh, silk-folds). Use a new seed per panel, never the hero's
  effect id, and give it a light palette of its own (sand, sky, sage) so page, card, panel and
  UI never become four near-black layers. Never a pattern (grid, ruling, contours, dots) behind
  UI. Hold every ground still.
- **Product and service**: a panel holds the client's photograph (zooming 1.02–1.03 inside it
  when the card links), real icons, or a still diagram on a flat `--g-alt` / `--g-main`.
- **A place has no feature cards.**

## Motion in cards (tech)

Put `data-ui-loop` on the group's one loop. Every other fragment holds its finished picture.
Two loops never share a screen below the hero. A loop over 5s gets a pause disc.

## Never

- A big fragment dead centre with even ground all round, or a dialog alone on a ground.
- Three levels of boxes. A pattern behind a window or list. A fade over the point.
- The accent on every chip. Brand colours mixed with ink marks. Glossy 3D blobs.
- A card or panel that moves with scroll or lights up when it scrolls into view.
- A "sample", "example" or "to follow" note anywhere, or a caption that explains or
  apologises. Placeholders (`[Name]`, lorem ipsum).

## Lists, hours and FAQ

- `.card` rows hold one height per row and never put text in a box in a box.
- Use open tiles (`.tile`) for rooms, models and people.
- Use `.rows` for menus, prices and specs, with a 1px rule closing each row.
- **FAQs open in full** (`.faq`, no accordion) on a website.
- **Opening hours**: `<dl class="hours" data-tz="Africa/Lagos">` with `dt data-days="tue-sun"`
  / `dd` pairs.
  - system.js marks today's row and fills `[data-open-now]` ("Open now, until 16:00").
    Never set `.is-today` by hand.
  - Assumed hours carry `data-assumed` and get no open-now line.

## Components in an app or dashboard

The same visual rules apply: hairline cards, no triple nesting, one accent per view, and
16px text in the ink. Every component also gets the full state matrix in
`interface/01_component_states/02_state_matrix.md`: loading, empty, error, disabled,
focus-visible and selected. Design them before calling the component done.

## In Friday

`ide_frontend_install_kit()` installs `assets/ui/` (`cards.css`, `base.css`, `ui.js` and the
fragment folders: window, diff-review, terminal-run, pipeline-board, calendar, chat, doc, files,
search, stat, notify, slider, toggles, checklist, code, cursor, voice, integrations). For the
markup of a fragment, read `assets/ui/<name>/` in the workspace after installing, then rewrite
every name and number for the client. The sample brand marks in `assets/ui/icons/` stand in for
the client's real tools (see `appearance/04_visual_assets/03_icons_and_logos.md`).

## Done when

- [ ] Card rows are full and equal in height. Hairline cards. Two box levels at most.
- [ ] Card text is 16px in the ink. Titles at 20/500. One `--p-h` per group.
- [ ] Fragments show the product's own subject, are cut cleanly, and the point stays above the fade.
- [ ] Every component state is designed (apps).
