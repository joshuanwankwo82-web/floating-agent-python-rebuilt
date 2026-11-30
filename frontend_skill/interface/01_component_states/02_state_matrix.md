# The state matrix: every component, every state

> **Step 10.2 (compulsory for: all project types)** · interface / component states · Load: before building any interactive component, and again in the finish gate · Source: taste-skill `source/system.md` (buttons, focus) and `source/motion.md` (hover/press), FRONTEND_SKILL.md (state matrix), WCAG 2.2 (1.4.11, 2.4.7, 2.4.11), WAI-ARIA APG

**Senior practice.** Juniors design the happy path. Seniors list every state a component can
be in before building it, and design each one, because users spend much of their time in the
other states: waiting, empty, wrong, offline, without permission. A component isn't done
until every row of its matrix exists in the code and has been seen in the browser.

## Step 1: list the component's states

| State | Applies to | What it must show |
|---|---|---|
| **default** | everything | the resting look, from the tokens |
| **hover** | pointer devices, linked or clickable things | a linked card lifts 2px; a linked photo zooms 1.02–1.03; a button steps up (`--t-in` 150ms) |
| **focus-visible** | everything focusable | the 2px `--action` ring at 3:1 contrast, never animated, never hidden under the fixed nav (`scroll-margin-top`) |
| **active / pressed** | buttons, toggles, cards | press down (`--t-press` 90ms); toggles also set `aria-pressed` |
| **selected / current** | tabs, nav links, list rows, options | `aria-selected` / `aria-current`, shown by more than colour (a bar, weight or a check) |
| **disabled** | controls that really can't act | 0.5 opacity, `cursor: not-allowed`, `disabled` or `aria-disabled`, plus a reason nearby. Never disable a form submit to hide errors |
| **loading** | anything waiting on data or a send | a skeleton the shape of the content (lists, cards), or the status line (forms); see `interface/02_user_feedback/01_feedback_patterns.md` |
| **empty** | lists, tables, search, inboxes, carts | what this area is for, plus the one action that fills it ("No invoices yet. Create invoice") |
| **error** | anything that loads or sends | what failed in plain words, plus a retry, and the user's input kept |
| **success** | sends and saves | a confirmation in the action's own words, only after a real success |
| **partial / overflow** | text, lists, numbers | long names wrap or truncate with the full text available (`title`, tooltip or detail view); 0, 1 and 1,000+ items all lay out |
| **offline / no permission** (web app) | data views, actions | a banner or inline note saying what's unavailable and why; the action is hidden or explained, never silently broken |

## Step 2: write the matrix for this page or screen

In the plan, write one line per component in this form:

`card.product: default, hover, focus, active, loading(skeleton), empty(n/a), error(n/a)`

Mark a state "n/a" only when it really can't happen. For example, a static card with no
data can't be loading.

## Step 3: build states from tokens, not one-offs

- Every state uses the system's tokens: `--action`, `--ink`, `--line`, the motion
  durations and the radius scale. No new colours appear for a state.
- **Don't rely on colour alone.** Error, selected and success each need an icon, text or
  shape as well (WCAG 1.4.1).
- Non-text contrast for borders, focus rings and control edges is at least 3:1 (WCAG 1.4.11).
- State changes animate only `transform` and `opacity`, within the motion tokens, and stay
  instant under `prefers-reduced-motion`.

## Step 4: see every state

Force each state in the browser before calling the component done:
- keyboard Tab for focus;
- an empty array for empty;
- a failing URL or throttled network for error and loading;
- a 60-character name for overflow.

## In Friday

The kit's `system.css` and `ui/cards.css` already carry hover, press and focus for `.btn`,
`.card` and links. Don't redefine them. For app screens, keep the matrix in your plan and
test each row with `ide_open_in_browser` and the `browser_*` tools (a failing fetch, an empty
list, keyboard Tab). `ide_frontend_check_page` FAILs a removed focus ring with no
replacement, but it can't see the other states. Check them yourself and say so in the report.

## Done when

- [ ] Every interactive component has a written matrix. No state is skipped without "n/a"
      and a reason.
- [ ] Focus is visible everywhere and never covered by the nav. Selected, error and success
      states don't rely on colour alone.
- [ ] Loading, empty and error states exist in the code and were seen in the browser.
- [ ] Long text, 0 items and many items all lay out without breaking.
