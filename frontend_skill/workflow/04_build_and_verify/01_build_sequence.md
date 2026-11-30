# The build sequence: build in layers, verify each layer

> **Step 14.1 (compulsory for: all project types)** · workflow / build and verify · Load: when the plan, deal and setup are done and coding starts · Source: taste-skill `SKILL.md` §4 (steps 3–6), FRONTEND_SKILL.md (validation protocol), common senior practice (mobile-aware structure first, then style, then behaviour; test as you go, not at the end)

**Senior practice.** Seniors build in a fixed order: structure, then system, then layout, then
content, then behaviour and states, then polish. They check each layer before starting the
next, because an error found in the layer where it was made costs minutes, and one found at
the end costs hours. "It works on my screen" isn't a verification.

## Step 1: structure (semantic HTML)

- Write the landmarks (`header`, `nav`, `main`, `footer`), one `h1`, a heading order that
  steps down one level at a time, and the section ids from the plan.
- **Check**: the page reads in order with CSS off. `ide_frontend_check_page` shows no
  heading-order, link or landmark FAILs.

## Step 2: system (tokens and base)

- Paste the deal's head block (fonts and `:root` tokens). Link the kit CSS, with the page CSS
  last. Set `data-radius` and `data-buttons`.
- **Check**: no hard-coded colours, fonts or radii in the page CSS
  (`ide_search_workspace` for `#[0-9a-f]{3,6}` and `font-family` outside the tokens).

## Step 3: layout (grid and geometry)

- Use the `.wrap`, the 12 columns, the section heights, the hero, and the nav and footer frame
  (`appearance/02_layout_geometry/`).
- **Check**: the edges are equal. At 1440x900 there's one section per screen (websites). There's
  no sideways scroll at 390 or 320 (`interface/04_dynamic_controls/02_responsive_and_touch.md`).

## Step 4: content and assets

- Put the final copy in from the draft (no placeholders), plus the photographs at the right
  sizes, the icons and the diagrams.
- **Check**: `ide_frontend_check_page` shows no copy, alt, image-size or residue FAILs.

## Step 5: behaviour and states

- Wire the controls, forms, data, routing and feedback (interface steps 10–13, workflow
  step 5).
- **Check**: walk the state matrix (loading, empty, error, success) and the keyboard path.
  The console has no errors (`browser_get_console_logs`).

## Step 6: motion and polish

- Add the hero entrance, the hover and press layer, the dealt moment and the effect
  (tech only). Respect reduced motion.
- **Check**: animations use only transform and opacity. The `prefers-reduced-motion` block
  exists. There are no scroll reveals.

## Step 7: automated checks the project already has

- Run the project's own `lint`, `typecheck`, `test` and `build` commands
  (`ide_run_terminal_command`) and fix every failure. A production build must succeed.
- For SPA and web app work, add or update tests for the logic you wrote (state transitions,
  the data layer's error mapping, form validation), using the project's runner.

## Step 8: then the gate

Go to `workflow/04_build_and_verify/02_performance_budget.md`, then
`workflow/04_build_and_verify/03_finish_gate.md`.

## In Friday

Narrate each layer with `ide_progress_update` ("Structure done; check_page shows 0 heading
FAILs. Now the tokens."). Run `ide_frontend_check_page` after steps 1, 4 and 6, not only at
the end. View the page with `ide_open_in_browser` after each layer.

## Done when

- [ ] All six layers were built in order, and each layer's check ran and passed (or the
      failure was fixed before moving on).
- [ ] The project's own lint, test and build commands pass. New logic has tests (SPA and web
      app).
- [ ] The console has no errors, and the page is ready for the performance budget and the
      gate.
