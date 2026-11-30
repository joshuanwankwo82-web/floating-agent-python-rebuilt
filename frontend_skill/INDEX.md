# Friday frontend skill: index and the compulsory sequence

Friday's frontend skill library, extracted from **taste-skill**
(https://github.com/Leonxlnx/taste-skill, v2.5.1, MIT, (c) 2026 Leonxlnx) and extended with
senior frontend practice (WAI-ARIA APG, WCAG 2.2, and state, data and routing discipline).
It's organised into three pillars:

- **`appearance/`**: how it looks. Design tokens, layout geometry, motion effects, visual
  assets and named styles.
- **`interface/`**: how it behaves for the user. Component states, user feedback,
  accessibility and dynamic controls.
- **`workflow/`**: how the work is done. Architecture setup, content strategy, state and
  data, build and verify, and delivery hygiene.

Read this file first, then `PROJECT_TYPE.md`. Load **one skill at a time, when you reach its
step**. Never load the whole folder up front.

`FRONTEND_SKILL.md` (from `ide_get_frontend_skill()`) is the engineering standard. This
folder is the step-by-step design, interface and workflow standard. Follow both. On a
website's visual question this folder wins. On app behaviour, both agree: the state matrix,
feedback, data and routing files here are the detailed version.

## The compulsory sequence

The steps run **in this order**. A step is compulsory unless the project type skips it (the
table in `PROJECT_TYPE.md`, and the line under each file's title). Each step's file ends in
**Done when**, and the next step doesn't start until that list is true. Skipped steps are
named in the project card with a reason.

| Step | Pillar / folder | Skill files | Output you write down |
|---|---|---|---|
| **1** | top | `PROJECT_TYPE.md` | the project card: type (landing, marketing, SPA, web app), kind, stack |
| **2** | top | `OPERATING_RULES.md` | the house rules, never list and definition of done you'll be held to |
| **3** | workflow / architecture setup | `workflow/01_architecture_setup/01_brief_and_kind.md`, `02_redesign_audit.md` (existing projects), `03_project_setup.md`, `04_page_plan_in_screens.md`, `05_section_recipes.md` | fact sheet, audit, stack and folders, the plan in screens, section ids |
| **4** | workflow / content strategy | `workflow/02_content_strategy/01_copy_rules.md`, `02_voice_and_page_shape.md`, `03_registers.md`, `04_moves_by_section.md`, `05_tells_and_self_edit.md` | the voice card, then every heading, line, button and message |
| **5** | workflow / state and data | `workflow/03_state_and_data/01_state_model.md`, `02_data_and_async.md`, `03_routing_and_urls.md` | the state table, data layer plan, route map |
| **6** | appearance / design tokens | `appearance/01_design_tokens/01_tokens_and_base.md`, `02_colour_and_palettes.md`, `03_typography.md` | the **dealt** palette, type, radius and buttons on `:root` |
| **7** | appearance / layout geometry | `appearance/02_layout_geometry/01_grid_edges_and_sections.md`, `02_heroes.md`, `03_navigation_and_footer.md` | the grid, edges, section heights, hero, the frame |
| **8** | appearance / motion effects | `appearance/03_motion_effects/01_motion_system.md`, `02_moments.md`, `03_effects_gate_and_budget.md`, `04_creative_parts.md`, `05_objects.md`, `06_big_scenes.md` (tech only, when dealt) | the motion tokens, the dealt moment, the one effect (if allowed) |
| **9** | appearance / visual assets | `appearance/04_visual_assets/01_photographs.md`, `02_backgrounds.md`, `03_icons_and_logos.md`, `04_diagrams.md` | which pictures go where, the grounds, icons and diagrams |
| (opt) | appearance / named styles | `appearance/05_named_styles/README.md` + one style | only when the user names a style |
| **10** | interface / component states | `interface/01_component_states/01_cards_and_panels.md`, `02_state_matrix.md` | one card recipe; the state matrix per component |
| **11** | interface / user feedback | `interface/02_user_feedback/01_feedback_patterns.md`, `02_forms_and_validation.md` | feedback for every action; the form recipe |
| **12** | interface / accessibility | `interface/03_accessibility/01_accessibility_checklist.md` | names, keyboard, contrast, focus, headings |
| **13** | interface / dynamic controls | `interface/04_dynamic_controls/01_interactive_controls.md`, `02_responsive_and_touch.md` | APG-correct controls, app shell, widths and touch |
| **14** | workflow / build and verify | `workflow/04_build_and_verify/01_build_sequence.md`, `02_performance_budget.md`, `03_finish_gate.md` | built in layers, budget met, `GATE:` line |
| **15** | workflow / delivery hygiene | `workflow/05_delivery_hygiene/01_head_seo_and_sharing.md`, `02_code_and_file_hygiene.md`, `03_report.md` | clean head, clean code, the report |

Steps 3–13 are mostly *decisions and plans*. Step 14 is where the page is built, layer by
layer, against those decisions, and checked. In practice you load a step's skill again while
building the part it governs.

## Rules that hold across every step

- **Project type decides structure** (step 1). **Kind decides look** (step 3.1). Effects,
  dark pages, loops and counters are for software, gaming and tech only.
- **Design choices are dealt, never picked by taste.** Use `ide_frontend_deal` and take the
  first palette and pairing.
- **Copy comes from facts.** Nothing is invented: no reviews, figures, logos or contacts.
- **The kit's files are never edited.** Page CSS goes after the kit.
- **A small change to an existing project**: load only the skills for the part you touch,
  plus `workflow/01_architecture_setup/02_redesign_audit.md`. Match the system that's there.
- **A named style** ("brutalist", "minimalist", "soft and premium", "a DESIGN.md", "taste-skill
  v1"): run the same steps and add the style from `appearance/05_named_styles/`. The style
  changes the look, never the discipline.
- **Never claim a check you didn't run.** Name the method you actually used.

## Your tools

| Tool | Use |
|---|---|
| `ide_get_frontend_skill()` | FRONTEND_SKILL.md (engineering standard), with this index and PROJECT_TYPE appended. Call it once at the start. |
| `ide_list_frontend_skills()` | this index plus the full file list in step order |
| `ide_get_frontend_skill_doc(name)` | load one skill: a path (`appearance/02_layout_geometry/02_heroes`), a short name (`heroes`, `state matrix`, `forms`, `routing`, `finish gate`), a style (`brutalist`), an upstream original (`source/motion`, `source/sections-library`) or a library (`palettes.json`) |
| `ide_frontend_deal(kind, trade, has, long_page, project_type)` | step 6: deals palettes, type pairings, radius and button look, plus (landing and marketing) the hero, section parts, mark and motion moment(s), away from this project's history (`.friday/design-history.json`). Returns the ready `<head>` block. |
| `ide_frontend_install_kit(folder, include_effects)` | step 3.3: copies the taste-skill CSS/JS system (`system.css`, `system.js`, `starter.html`, ui cards and fragments, motion, layout, icons, backgrounds, moments, diagrams; with `include_effects=True` on tech pages also effects, `fx-*` components and scenes) |
| `ide_frontend_check_page(path, kind, project_type)` | steps 14.1 and 14.3: static check of a built page (head, alt, labels, heading order, links, copy slop, fonts, violet, effects on non-tech kinds, scroll reveals, carousels, image sizing). Returns `CHECK: PASS` or the FAILs and WARNs with fixes, plus what still needs your eyes. |

Narrate as you go (`ide_progress_update`): name the step you're in and what you decided. For
example: "Step 6: dealt a warm-paper palette and Fraunces for the bakery. Step 7, the place
hero, next."

## Folder map

```
frontend_skill/
  INDEX.md                         this file: the compulsory sequence
  PROJECT_TYPE.md                  step 1: landing | marketing | SPA | web app selector
  OPERATING_RULES.md               step 2: house rules, never list, definition of done
  appearance/
    README.md
    01_design_tokens/              tokens and base; colour and palettes; typography
    02_layout_geometry/            grid, edges, sections; heroes; navigation and footer
    03_motion_effects/             motion system; moments; effects gate, parts, objects, scenes
    04_visual_assets/              photographs; backgrounds; icons and logos; diagrams
    05_named_styles/               opt-in classic styles (soft, minimalist, brutalist,
                                   gpt-taste, stitch DESIGN.md, taste v1, v2-experimental)
  interface/
    README.md
    01_component_states/           cards, panels and lists; the state matrix
    02_user_feedback/              feedback patterns; forms and validation
    03_accessibility/              the accessibility checklist
    04_dynamic_controls/           interactive controls and the app shell; responsive and touch
  workflow/
    README.md
    01_architecture_setup/         brief and kind; redesign audit; project setup;
                                   page plan in screens; section recipes
    02_content_strategy/           copy rules; voice; registers; moves; tells and self-edit
    03_state_and_data/             state model; data and async; routing and URLs
    04_build_and_verify/           build sequence; performance budget; finish gate
    05_delivery_hygiene/           head, SEO and sharing; code and file hygiene; the report
  _source/taste-skill/             upstream originals, verbatim (SKILL.md, 26 references,
                                   palettes/type/heroes/moments libraries, hero demos, LICENSE)
  _kit/assets/                     the CSS/JS system ide_frontend_install_kit copies
```

`_source/taste-skill/` names load as `source/<name>`: `source/motion`,
`source/sections-library`, `source/hero-split` (hero demos), `source/in-page` and
`source/in-page-service` (moment page models), and `source/SKILL`. The libraries load by
file name: `palettes.json`, `type.json`, `heroes.json` and `moments.json`.

Not shipped, because they're too large or need Node and Chrome: the photo library (12 MB),
the brand-icon library (6 MB), `assets/objects/` (6.3 MB) and the upstream checker scripts
(`start.mjs`, `gate.mjs`, `photos.mjs`). `ide_frontend_deal` is a Python port of the deal,
and `ide_frontend_check_page` is a static stand-in for the checkers. Each skill's **In
Friday** section says what to do instead.
