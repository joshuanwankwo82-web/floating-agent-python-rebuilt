# Responsive behaviour and touch

> **Step 13.2 (compulsory for: all project types)** · interface / dynamic controls · Load: while building each section or screen, and again in the finish gate · Source: taste-skill `SKILL.md` §4 step 6 (widths 1440/1024/820/768/390 and the 320 walk), `source/layout-v4.md` §4, WCAG 2.2 (1.4.10 reflow, 2.5.8 target size), MDN media features (`hover`, `pointer`)

**Senior practice.** Seniors don't "make it responsive" at the end. Each width gets a planned
layout, and the interface adapts to the input as well as the size: touch has no hover,
fingers need room, and phones get keyboards that cover half the screen. Each screen is
**re-planned** for tablet and phone, not just squeezed.

## Step 1: the widths you design and check

Design and check at **1440, 1024, 820, 768 and 390**, then walk **320**.
- At every width:
  - nothing scrolls sideways;
  - nothing overlaps;
  - every visual draws.
- At 320 the content reflows into one column without loss (WCAG 1.4.10). Long words and URLs
  wrap (`overflow-wrap: anywhere` on user content).
- Breakpoints come from the content, but the kit's are 640 / 1024. Use container queries for
  components that sit in different-width slots.

## Step 2: touch targets and spacing

- **Tap targets are at least 44x44px**, with 8px between neighbours. WCAG 2.5.8's minimum
  is 24px; the house rule is 44.
- Inline text links in body copy are exempt, but use a generous line height.
- Primary actions stay within thumb reach on phones. On a place, that means the action bar.

## Step 3: input-aware interaction

- Hover effects only where hover exists: `@media (hover: hover) and (pointer: fine)`.
- Nothing is hover-only. A nav panel or tooltip must also open by tap and by focus.
- No gestures without a button alternative. Swipe-to-delete needs a visible delete. Drag and
  drop needs a keyboard or button path (WCAG 2.5.7).
- Form fields use 16px text so iOS doesn't zoom. Use the right `inputmode` or `type` so the
  right keyboard appears.
- Keep the focused field visible above the on-screen keyboard (`scroll-margin`, no fixed
  footer covering it).

## Step 4: tables, media and dense views

- Data tables either scroll inside their own container with a sticky first column, or turn
  into stacked cards under 640px. The page itself never scrolls sideways.
- Images use `srcset` and `sizes` at about 2x the shown width
  (`workflow/04_build_and_verify/02_performance_budget.md`).
- Dense app views (dashboards) reflow by priority: the key number first, secondary panels
  below or behind a tab.

## Step 5: orientation and safe areas

- Don't lock orientation.
- Respect `env(safe-area-inset-*)` for fixed bars on notched phones (`viewport-fit=cover`).

## In Friday

Friday's browser tools have no viewport-resize call, so check widths this way:
1. Open the page with `ide_open_in_browser` or `browser_navigate`, then take
   `browser_screenshot` at the default size.
2. For each other width, use `browser_evaluate` to load the same page into a same-origin
   `<iframe>` of that width (1024, 820, 768, 390, 320). Read
   `iframe.contentDocument.documentElement.scrollWidth > iframe.clientWidth` to catch
   sideways overflow.
3. Find any element wider than the frame with a quick `querySelectorAll('*')` scan.
4. Use `browser_press_key` for the keyboard path.

`ide_frontend_check_page` can't measure layout. In the report, name the widths you actually
measured and how, and say which you couldn't view.

## Done when

- [ ] All five widths were viewed and the 320 walk done, with no sideways scroll, overlap or
      missing visual.
- [ ] Tap targets are 44px with 8px spacing. Hover effects are scoped to hover devices, and
      nothing is hover-only.
- [ ] Gestures and drags have button or keyboard alternatives. Fields aren't covered by the
      keyboard.
- [ ] Tables and dense views reflow without page-level sideways scroll.
