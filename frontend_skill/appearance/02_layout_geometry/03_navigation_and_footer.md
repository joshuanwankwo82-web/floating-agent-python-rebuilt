# Navigation bar and footer: the page's frame

> **Step 7.3 (compulsory for: landing, marketing (SPA / web app: app shell in interface/04_dynamic_controls))** · appearance / layout geometry · Load: when building the shell, right after the grid · Source: `source/system.md` (Nav, Footer) (taste-skill, MIT)

**Senior practice.** The nav and footer are the frame every section sits inside, so their
geometry is settled before any section is built. They sit on the same `.wrap` as the page,
they're built once, from one dealt recipe, and they look the same on every page of the site.
How they *behave* (menu toggle, sheet, keyboard) is in
`interface/04_dynamic_controls/01_interactive_controls.md`.

## Step 1: the nav bar (geometry and look)

- `header.nav` is `position: fixed`, full width and `--nav` tall, with an opaque ground,
  a 1px hairline under it from first paint, and `z-index: 10`.
- **It looks the same at every scroll depth.** No blur, transparency, shrink, hide,
  shadow, colour flip or floating pill. Nothing else on the page is sticky.
- Its `.wrap` is the page's own: the logo starts on the left line, and the main button
  ends on the right line.
- **Dealt type** (from `ide_frontend_deal`, "nav" part): `nav` (mega or cards panel),
  `nav nav--centre` or `nav nav--split`. `nav--tone` puts the bar on the inverse ground,
  for tech only.
- **Logo**: use the client's SVG. Otherwise, use the dealt mark plus the name at 20px in
  the display face. The mark is one of:
  - `<span class="mark" data-mark="arc|ring|stack|dots|petal|leaf">`;
  - `mark--initial` with a letter;
  - `wordmark`.

  The footer repeats it.
- **Links: 4–6 plain one-word nouns** at 15px/500 that never wrap, each with its own
  anchor.
  - A second action appears as a plain word only if the client has one (Sign in, Gift
    cards).
  - The main action is the one button.
  - The current page gets `aria-current="page"` and a 2px bar.
- **640–1023px**: the primary button stays beside the 44x44 menu button.
- **Under 640px**: the menu button opens a full-screen sheet with 56px rows.
  - `nav.actionbar` sits fixed at the foot. It's required on a place and optional
    elsewhere.
  - It holds one 342x48 action or two 165x48 buttons.
  - The kit's system.js shows it only after the hero's button has scrolled away, and
    never shows the same action twice on one screen.
- Panels (mega or cards) are flat, with a 1px line and no shadow. They open on hover
  after 150ms.

## Step 2: the footer (the closing section)

- `footer.closing` is the last section.
  - **Row 1** is the dealt close (the final call to action).
  - **Row 2** is the directory: the link columns plus the legal row.
- **Dealt types**:
  - `footer-columns`;
  - `footer--dark`;
  - `footer--statement`, for tech only;
  - `footer--visit`: the address set large, with the way there and the hours.
- **The legal row**: the brand, the current year, Privacy and Terms. Add Imprint only with
  real company details. One credits line, as `<details class="credits">`.
- `.socials` stays empty unless the brief gives the accounts. Never invent a handle.
- Footer column heads are `h3` (heading order, `interface/03_accessibility`).

## Step 3: one frame for every page

- A marketing site reuses the same nav and footer markup on every page. Only
  `aria-current` moves.
- Keep it in one place: one partial or component, or one copied block kept identical.
  Never fork per page.

## In Friday

`assets/starter.html` (copied by `ide_frontend_install_kit`) holds the nav, the sheet, the
action bar and the footer, wired to system.js. Start from it and replace every bracketed
placeholder. `ide_frontend_check_page` FAILs links whose `#target` doesn't exist and
headings that skip a level.

## Done when

- [ ] The nav is fixed and opaque, sits on the page's `.wrap`, and has 4–6 nouns and one
      button. It's the dealt type.
- [ ] Under 640 there's a sheet and, on a place, the action bar.
- [ ] The footer is the closing section, with the dealt close, a real legal row and one
      credits line.
- [ ] Every page of a multi-page site uses the identical frame.
