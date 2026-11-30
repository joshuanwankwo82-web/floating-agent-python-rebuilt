# appearance/: how it looks

> Pillar · steps 6–9 (plus the optional named styles) · Load: this README when you reach step 6, then one file at a time

**What this pillar covers.** Everything the visitor *sees*: the design tokens the whole page
is built from, the geometry that places every block, the motion that brings it to life, and
the pictures, grounds, icons and diagrams that fill it. Seniors settle appearance as a
**system** (tokens first, then geometry, then motion and assets), never screen by screen.

## Compulsory steps, in order

| Step | Folder | Files | Done when (short) |
|---|---|---|---|
| 6 | `01_design_tokens/` | `01_tokens_and_base.md` → `02_colour_and_palettes.md` → `03_typography.md` | the dealt palette, type, radius and buttons are on `:root`; no one-off values |
| 7 | `02_layout_geometry/` | `01_grid_edges_and_sections.md` → `02_heroes.md` (landing, marketing) → `03_navigation_and_footer.md` (landing, marketing) | equal edges, the 12-column grid, section heights, the dealt hero and the frame |
| 8 | `03_motion_effects/` | `01_motion_system.md` → `02_moments.md` (landing, marketing) → `03_effects_gate_and_budget.md` → `04`–`06` (tech kinds only, when dealt) | motion tokens, hover and press, the hero entrance, the dealt moment; one effect at most, within budget |
| 9 | `04_visual_assets/` | `01_photographs.md` → `02_backgrounds.md` → `03_icons_and_logos.md` → `04_diagrams.md` (when needed) | the client's own photos sized; 1 to 3 grounds; real brand icons; diagrams that draw |
| opt | `05_named_styles/` | `README.md`, then the one named style | only when the user names a style; it changes the look, not the discipline |

## Rules that hold across this pillar

- Values come from tokens, and tokens come from the deal (`ide_frontend_deal`). Never pick
  by taste.
- Animate only transform and opacity. No scroll reveals, parallax text or scroll-jacking.
  Respect reduced motion.
- Effects, dark pages and loops are for software, gaming and tech only.
- No violet. No banned fonts. No stock photos passed off as the client's. No drawn
  look-alike logos.
