# workflow/: how the work is done

> Pillar · steps 3–5 (before design) and 14–15 (build, verify, deliver) · Load: this README at step 3 and again at step 14

**What this pillar covers.** The process a senior follows around the design. Before it:
understand the brief, set up the project, plan the pages, write the content first, and model
the state and data. After it: build in layers, verify against budgets and the gate, and hand
over something clean with an honest report.

## Compulsory steps, in order

| Step | Folder | Files | Done when (short) |
|---|---|---|---|
| 3 | `01_architecture_setup/` | `01_brief_and_kind.md` → `02_redesign_audit.md` (existing projects) → `03_project_setup.md` → `04_page_plan_in_screens.md` → `05_section_recipes.md` (landing, marketing) | fact sheet, stack and folders, the plan in screens with section ids |
| 4 | `02_content_strategy/` | `01_copy_rules.md` → `02_voice_and_page_shape.md` → `03_registers.md` → `04_moves_by_section.md` → `05_tells_and_self_edit.md` | voice card; all copy drafted from facts and self-edited |
| 5 | `03_state_and_data/` | `01_state_model.md` → `02_data_and_async.md` → `03_routing_and_urls.md` | state table, one API client, route map (SPA, web app; marketing for routes) |
| — | *(appearance steps 6–9, interface steps 10–13)* | | |
| 14 | `04_build_and_verify/` | `01_build_sequence.md` → `02_performance_budget.md` → `03_finish_gate.md` | built layer by layer; budget met; `GATE: PASS`, `OPEN n` or `DONE` |
| 15 | `05_delivery_hygiene/` | `01_head_seo_and_sharing.md` → `02_code_and_file_hygiene.md` → `03_report.md` | head complete; nothing dead or placeholder; the report in order |

## Rules that hold across this pillar

- Work inside the project's existing stack. On a new project, pick the smallest stack that
  fits the project type.
- Content comes before layout. Facts come before adjectives. Nothing is invented.
- Verify each layer as you build it. Run the project's own lint, test and build. Never claim
  a check you didn't run.
- The report lists what was dealt, assumed, stubbed, not checked, and still owed by the client.
