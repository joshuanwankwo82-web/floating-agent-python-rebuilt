# Diagrams

> **Step 9.4 (compulsory for: only when a section explains how things connect)** · appearance / visual assets · Load: when a section explains how things connect · Source: `source/diagrams.md` (taste-skill, MIT)

**Senior practice.** Choose the visual that matches the point. Use a diagram when the point is
**how things connect**: the tools a product reads from, one input split into parallel jobs, many
sources into one place, two systems in sync, steps in order. Use a UI fragment when the point is
**what the user sees or does**. Never draw a diagram of a screen.

## Budget

- One diagram per section and **two per page at most** (tech).
- A product or service page gets one, held still, with no pattern, glow or pulse.
- **A place page has none.**
- On a gaming page, a diagram shows a system of the game (matchmaking, saves, stores), never in
  place of the game's own pictures.

## Layouts (`presets.json` holds 27 ready specs tagged by page kind)

| Layout | Shows | Presets |
|---|---|---|
| `hub` | a centre and its tools (with `children`, a mind map) | hub-tools, hub-branches, hub-web, hub-stack, hub-stores |
| `ring` | logos or regions on an orbit | ring-apps, ring-regions, ring-edge, ring-servers |
| `tree` | one thing branching out | tree-orders, tree-release |
| `lanes` | one input, a core, parallel lanes | lanes-agent, lanes-media, lanes-deploy, lanes-render, lanes-matchmaking |
| `fanin`, `bowtie` | many into one, and out to many | fanin-warehouse, fanin-telemetry, bowtie-events, bowtie-model |
| `sync` | two systems, records crossing | sync-crm, sync-saves |
| `timeline` | steps done in turn | timeline-onboarding, timeline-season |
| `grid` | files into a pipeline | grid-documents, grid-assets |
| `free` | your own nodes and edges | free-approval |

```html
<link rel="stylesheet" href="assets/diagrams/diagram.css">
<div class="panel"><div class="dg" data-diagram="lanes-agent"></div></div>
<script type="module" src="assets/diagrams/mount.js"></script>
```

Copy a preset into `data-diagram='{…}'` and rename every label, icon and number to the client's
own. If a label has an apostrophe, put the JSON in
`<script type="application/json">` inside the element.

## Labels

- A tool by its name (Gmail, Zendesk), a step by its result ("Reply drafted", "Label printed"), a
  place by its city. One to three words.
- Use real-looking numbers in `meta` (2,481; 14 ms).
- **No jargon nodes** ("Orchestration layer", "AI engine"). The core is called what the product
  calls it.
- Up to 8 spokes and up to 12 nodes in a card. If it's crowded, it should be a list.
- No caption under the diagram. The card title says what it shows, and `alt` in the spec says it
  for screen readers.
- Tool marks in their own colours, never a letter in a circle.

## Motion (tech only)

- One cycle of 2.5–4 s, a ripple with a 0.24–0.5 s stagger, repeating.
- It restarts when the pointer or keyboard focus enters the card, runs only on screen, and holds
  its busiest still on a phone and under reduced motion. A running loop gets the pause disc.
- The accent is only the light and what it reaches. Lines are hairlines and the core is an ink
  tile. The card never moves, and nothing starts on scroll.
- On kind other, use `"ground": "none"` and `"motion": {"pulse": "none"}`.

## In Friday

`ide_frontend_install_kit()` installs `assets/diagrams/` (`diagram.js`, `diagram.css`, `mount.js`,
`presets.json`). Read `assets/diagrams/presets.json` in the workspace to pick a preset. Missing
icons fall back to a first letter and log a console line. Fetch them as in
`appearance/04_visual_assets/03_icons_and_logos.md`, so that a finished page has no such line. If the project can't use the
module, draw the same layout as a static inline SVG under the same rules.

## Done when

- [ ] The diagram explains a connection, not a screen. It's within budget for the kind.
- [ ] Labels are plain and the client's own. Real icons. No caption.
- [ ] It's still on non-tech kinds, and still under reduced motion.
