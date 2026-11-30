# Dynamic controls: menus, disclosures, tabs, dialogs, toggles

> **Step 13.1 (compulsory for: all project types)** · interface / dynamic controls · Load: before building any control that opens, switches, or changes something on the page · Source: WAI-ARIA Authoring Practices Guide (disclosure, menu button, tabs, dialog, switch, listbox/combobox, tooltip), taste-skill `source/system.md` (Nav, menu sheet) and `SKILL.md` §6 (never list)

**Senior practice.** Seniors don't invent interaction. Every control follows the matching
WAI-ARIA pattern for its keys, roles and focus handling, uses the native element when one
exists, and works with mouse, touch and keyboard alike. They also keep the website's "no
gimmicks" rules: what's important is never hidden behind a control.

## Step 1: native first

- `<button>` for actions and `<a href>` for navigation. Never a clickable `<div>`.
- `<details>/<summary>` for a simple disclosure.
- `<dialog>` for modals (`showModal()` gives you focus trapping and Escape).
- `<select>`, `<input type="checkbox|radio|range|date">` before a custom widget. Build a
  custom one only when the native one truly can't do the job, and then follow the APG
  pattern in full.

## Step 2: the patterns (keys, roles, focus)

| Control | Markup and state | Keyboard | Website rules |
|---|---|---|---|
| **Menu button / mobile sheet** | `button[aria-expanded][aria-controls]` | Enter/Space opens; Escape closes and returns focus to the button; Tab moves through the sheet | under 640px a full-screen sheet with 56px rows; closes on any link tap |
| **Nav panel (mega/cards)** | the nav word is a link; panel open state reflected in `aria-expanded` on a sibling button | panel reachable by keyboard; Escape closes | opens on hover after 150 ms; flat, 1px line |
| **Disclosure** | `<details>` or `button[aria-expanded]` + region | Enter/Space toggles | **FAQs open in full on a website** (no accordion); disclosures are for secondary detail |
| **Tabs** | `role=tablist/tab/tabpanel`, `aria-selected`, roving `tabindex` | ←/→ moves, Home/End jump; Tab enters the panel | **never timed or auto-rotating**; tabs only when the panels really are alternatives (apps, settings) |
| **Dialog** | `<dialog>` + `aria-labelledby` | focus to the first field or the dialog; Tab is trapped; Escape closes; focus returns to the opener | only for a blocking decision; never for success or marketing pop-ups |
| **Switch / toggle** | `button[aria-pressed]` or `role=switch[aria-checked]` | Space toggles | the label says what it controls; takes effect at once (no Save button needed) |
| **Listbox / combobox / search suggest** | APG combobox: `aria-expanded`, `aria-activedescendant` | ↑/↓ moves, Enter picks, Escape closes | results announced via a live count ("5 results") |
| **Tooltip** | `aria-describedby`; shows on hover **and** focus | Escape hides | never holds essential info, and never on touch-only actions |
| **Carousel / slider of content** | (none) | (none) | **not allowed on websites** (`ide_frontend_check_page` FAILs it); show the items in a grid or rows |

## Step 3: the app shell (SPA, web app)

- **Layout**: a top bar, or a sidebar plus a top bar. The sidebar collapses to a drawer
  under 1024px, behind a menu button with the same pattern as above.
- **Landmarks**: `<header>`, `<nav aria-label="Main">`, `<main id="main">`, plus a skip
  link as the first focusable element.
- **The current section**: `aria-current="page"`, shown by more than colour.
- **On route change**, move focus to the new view's `h1` (or `main`) and update the title.
  See `workflow/03_state_and_data/03_routing_and_urls.md`.
- **Keyboard shortcuts**, if any, must not steal typing keys while a field has focus. List
  them in a help dialog.

## Step 4: dynamic content updates

- Content that changes without a reload (filters, live search, a cart count) announces the
  result politely via a live region. It never moves focus by itself.
- Filters and sorts write into the URL (`?sort=price`) so results can be shared and the Back
  button works.
- Don't shift layout under the pointer. Reserve space for content that loads in.

## In Friday

The kit's system.js already wires the nav's menu button, sheet, panels and action bar on a
website. Don't rebuild them. For app controls, prefer native elements. Check them in the
browser with `browser_*` key presses: Tab order, Enter and Space, Escape back to the opener,
arrow keys in tabs and listboxes. `ide_frontend_check_page` FAILs carousels, `tabindex` above
0, `javascript:` links and unnamed buttons. Keyboard behaviour itself must be walked by hand.

## Done when

- [ ] Every control is a native element or follows its APG pattern (roles, states, keys,
      focus return).
- [ ] Escape closes anything that opened, and focus goes back to the opener.
- [ ] No carousels, timed tabs, website accordions, or marketing pop-ups.
- [ ] Dynamic updates are announced. Filters live in the URL. Route changes move focus and
      update the title.
