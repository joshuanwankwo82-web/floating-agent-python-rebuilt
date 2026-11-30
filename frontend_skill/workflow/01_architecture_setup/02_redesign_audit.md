# Redesign and existing-project audit

> **Step 3.2 (compulsory for: all project types, when the page or app already exists)** · workflow / architecture setup · Load: when the task restyles, polishes, reviews or extends a page that already exists · Source: `source/SKILL.md` (redesign is part of the main skill), plus standard design-system audit practice

**Senior practice.** Before changing an existing interface, a senior developer audits
what is there. They take an inventory of colours, type sizes, spacing values, buttons,
cards and states, then find the duplicates and the drift ("eleven shades of blue",
"five input styles"). The redesign then removes drift instead of adding a sixth style.
Done well, a redesign makes the page look like one system, not a new layer of styles
on top of the old ones.

## 1. Inventory (read before you write)

Read the project's stylesheets and main templates (`ide_workspace_tree`,
`ide_search_workspace`, `ide_read_file`) and write down:

| Area | Count | Look for |
|---|---|---|
| Colours | every distinct hex/rgb/hsl | near-duplicates, pure `#000` text, violet accents, grey text under 4.5:1 |
| Type | families, sizes, weights | more than 2 families, 700/800 headlines, 14px body, tracked capitals |
| Spacing | margin/padding/gap values | values off a 4/8 scale (13px, 27px) |
| Radius | every border-radius | more than one family |
| Buttons | styles and sizes | ghost, gradient or shadowed buttons; more than two styles; under 44px tall |
| Cards | recipes | boxes in boxes in boxes, shadows at rest, tilt |
| Layout | containers and edges | several max-widths, centred blocks wider than half the page, uneven edges |
| Motion | animations | scroll fade-ins, parallax, carousels, animating height |
| Copy | headings, buttons | "Learn more", slogans as h1, invented stats or testimonials |
| Access | semantics | missing alt/labels, no focus ring, skipped heading levels, no skip link |
| Head | meta | missing title/description/OG, wrong `lang` |

## 2. Decide: keep, map or replace

- **Keep** what the client owns: logo, brand colour, photographs, real copy, URLs and
  anchors other pages link to, and any component the user didn't ask you to change.
- **Map** existing values onto one token system (`appearance/01_design_tokens/01_tokens_and_base.md`).
  The brand colour becomes `--p-accent`, the body colour becomes `--p-ink`, and stray
  spacing snaps to the scale. Name tokens semantically (`--p-action`, not `--blue-2`).
- **Replace** what breaks the operating rules: banned fonts, violet, gradient or glass
  buttons, scroll reveals, captions under images, fake proof.
- **Client colours override the deal.** When the brand has its own colours (logo,
  shopfront, product), build tokens from them instead of a dealt palette. Use
  `ide_frontend_deal` for type, hero and parts only, and keep the client's
  `--p-bg/--p-ink/--p-accent`. Check the contrasts in
  `appearance/01_design_tokens/02_colour_and_palettes.md`.

## 3. Scope the change

- A "polish" or "make it look professional" request means: one system, the type
  scale, colour discipline, spacing rhythm, equal edges, the hover layer and the copy
  rules. It doesn't mean new sections or a new IA unless they're needed.
- A "redesign" means the full workflow, with the existing content as the brief.
- A review means: report findings, ranked blocking / major / minor, each with the rule
  it breaks and the fix. Change nothing until asked.

## 4. Don't break what works

- Keep routes, ids, form field `name`s and any JS hooks (`data-*`, ids that scripts
  query). Search before renaming.
- Make the change in the project's own stack and conventions (CSS modules, Tailwind
  config, styled-components). In Tailwind, put the tokens in the theme config instead
  of scattering hex values through class names.
- Run whatever the project already has (build, tests, linter) before and after.

## In Friday

Take the inventory with `ide_workspace_tree`, `ide_read_file` and `ide_search_workspace`
(search for hex colours, `font-family`, `px` radii and `!important` to find one-off values).
Run `ide_frontend_check_page` on the current page before you change anything, so the report
can show what the redesign fixed. Run the project's own build and tests with
`ide_run_terminal_command` before and after.

## Done when

- [ ] The inventory is written. Duplicates and rule breaks are listed.
- [ ] Every value maps to one token set. No new one-off values were added.
- [ ] Client-owned assets, routes and hooks are intact. The project's build and tests pass.
- [ ] The report lists what changed, what was kept and why.
