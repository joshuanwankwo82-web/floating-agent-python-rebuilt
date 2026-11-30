# interface/: how it behaves for the user

> Pillar · steps 10–13 · Load: this README when you reach step 10, then one file at a time

**What this pillar covers.** Everything the user *does* and *gets back*: every state each
component can be in, the feedback for every action, accessibility for every user, and the
controls that open, switch and change things on any device. Seniors design the unhappy paths
(loading, empty, error, keyboard-only, touch, slow network) with the same care as the happy
one.

## Compulsory steps, in order

| Step | Folder | Files | Done when (short) |
|---|---|---|---|
| 10 | `01_component_states/` | `01_cards_and_panels.md` → `02_state_matrix.md` | one card recipe; every component's matrix written, built and seen |
| 11 | `02_user_feedback/` | `01_feedback_patterns.md` → `02_forms_and_validation.md` (any form) | every action answers; no fake success; forms labelled, validated and honest |
| 12 | `03_accessibility/` | `01_accessibility_checklist.md` | names, keyboard, focus, contrast, headings, alt text, reduced motion |
| 13 | `04_dynamic_controls/` | `01_interactive_controls.md` → `02_responsive_and_touch.md` | native or APG-correct controls; app shell; 5 widths and the 320 walk; 44px targets |

## Rules that hold across this pillar

- Native elements first: `<button>`, `<a href>`, `<details>`, `<dialog>`, form inputs.
- Focus is always visible (2px `--action`, 3:1) and never hidden under the nav.
- State is never shown by colour alone. Messages are announced via live regions.
- No carousels, timed tabs, website accordions, hover-only actions, or modals for success.
