# Accessibility checklist (WCAG 2.2 AA, built in)

> **Step 12.1 (compulsory for: all project types)** · interface / accessibility · Load: while building components and again before the gate · Source: `source/system.md` (Access, Forms, Head), `source/motion.md` (reduced motion) (taste-skill, MIT)

**Senior practice.** Accessibility is a build requirement, not a final audit. Seniors use
semantic HTML first, give every control a name, keep tab order equal to reading order, keep focus
visible, test with the keyboard on every component as they build it, and treat contrast numbers
as tokens set once in the design system. The page works by keyboard and screen reader **as it ships**.

## Structure

- `<html lang>` is the page's language. Landmarks are `header.nav`, `main#top`, `footer.closing`
  and `nav` elements with labels when there are several.
- **The skip link is the first focusable element**: `<a class="skip-link" href="#top">Skip to content</a>`.
- **One h1** (the hero headline). **Headings step down one level at a time** (h1 → h2 → h3). Footer
  column heads are `h3`.
- Lists are `ul`/`ol`, hours are a `dl`, tables are real `<table>` elements with `<th scope>`, and an
  FAQ is headings plus paragraphs (all open).

## Names and pictures

- **Every control has a name**: links, buttons, fields, tabs and toggles. An icon-only button gets
  `aria-label` in the page's language.
- A content photograph has `alt` saying what it shows, using the place's name where it fits. A
  decorative layer has `alt=""` and `aria-hidden="true"`. A drawn mock or diagram has `role="img"`
  with an `aria-label` (or the diagram spec's `alt`).
- Link text says where it goes: "See the rooms", never "Click here" or "Learn more".

## Keyboard and focus

- **Tab order is the reading order**: no `tabindex` above 0. Everything that works by hover also works
  by tap and keyboard.
- **Focus shows at once**: a `:focus-visible` ring, 2px in the action colour, offset 2px, at 3:1
  against the ground, **never animated**. A page that removes the outline puts a change of the same
  strength in its place.
- A focused control is **never hidden under the fixed header** (`scroll-padding-top` on focus
  targets, or `scroll-margin-top` on sections when needed).
- The menu button says its state with `aria-expanded`, which flips. The full-screen sheet traps focus
  while open and returns it to the button on close. Escape closes it.
- A hidden phone action bar is `inert`, and never hides while focus is inside it.
- Tabs (software): `role="tablist"/"tab"/"tabpanel"` with arrow keys, `aria-selected`, `aria-controls`.

## Forms

- A **visible `<label for>`** above every field. A placeholder is never the label.
- Correct `type`, `autocomplete` and `inputmode` values. 16px input text, so the phone never zooms.
- Errors are checked on submit, never while typing. Each failing field gets `aria-invalid="true"` and
  its reason in `.field__error` linked by `aria-describedby`. The first failing field takes focus, and
  the status line (`role="status"`) says how many errors there are.
- The submit button stays enabled until pressed. Pasting always works.

## Colour, size, motion

- Text people read is **7:1** (`--ink`), muted labels are 4.5:1, large text 3:1, the accent button's
  label 4.5:1 on it, and the accent itself 3:1 on the ground. Colour is never the only signal (errors
  have text, links in running text have underlines).
- Body text is 16px or more, line height 1.5–1.8, lines at most 62ch, nothing under 13px. Text
  zooms to 200% without loss (no fixed-height text boxes, and no text in images).
- **Tap targets are at least 44px** tall outside running text, with 8px or more between targets
  (WCAG 2.2 target size).
- **`prefers-reduced-motion: reduce`**: every loop, moment and scene shows its finished state.
  Nothing stays hidden. Pause buttons exist for anything moving for more than 5 s.
- Nothing flashes more than 3 times a second.

## In Friday

1. Run `ide_frontend_check_page(path, kind)`. It reports `lang`, `viewport`, `img-alt`,
   `heading-order`, `tabindex`, `a11y-name`, `field-label`, `focus-ring`, `links` and `skip-link`
   as FAIL or WARN with line numbers. Fix every FAIL.
2. Then the manual pass, which no static check replaces:
   - Tab through the whole page in a browser (`ide_open_in_browser`). The skip link comes first,
     the ring is always visible and never under the header, the menu opens and closes by keyboard,
     and the form shows errors under fields.
   - Emulate reduced motion in devtools and confirm everything rests in a finished state.
   - Zoom to 200% and check at 320px wide that nothing overlaps or scrolls sideways.
3. For an app, also check: live regions for async results, focus management on route or view changes
   and dialogs (focus in, trap, return), and an accessible name for every icon button in toolbars.

## Done when

- [ ] `ide_frontend_check_page` shows no access FAIL.
- [ ] Keyboard walk passed: skip link first, visible focus, menu state, form errors.
- [ ] Contrast tokens meet the table. Tap targets are 44px. Reduced motion is still and complete.
