# Frontend Dev Skill — the build roadmap

Build the frontend in THIS order. Each step says what it is and what
it does. In a frontend-only build these steps are the whole job; in a
full-stack build they run inside the frontend phase against a MOCKED
API client (typed stubs behind ONE interface module — never fake
data inside components) that the backend, contracts and integrate
phases fill in later.

## Step 1 — Working of the internet
Branch — Networks: HTTP, DNS, Hosting, Browsers.
WHAT IT DOES: decides how the app reaches users, before any code.
- HTTPS everywhere; never call plain-HTTP endpoints.
- DNS resolves the domain to the host; API base URLs live in
  configuration, not hardcoded.
- Browsers are the runtime; localStorage for local state.
- Note the hosting target now (GitHub Pages serves static
  frontends).

## Step 2 — HTML
Branch — HTML Basics: Introduction, Forms, Semantic Tags,
Accessibility, Meta Tag.
WHAT IT DOES: structures the content — the page's skeleton.
- Semantic elements first (header, nav, main, footer); one h1.
- Headings/paragraphs, links/images, lists/tables, forms, audio and
  video — each in the element meant for it.
- Forms: a label for every input; a real button.
- Accessibility: alt text on images, descriptive link text.
- Meta tags: charset + viewport on every page.

## Step 3 — CSS
Branch — CSS: Introduction, Box Model, Layouts, CSS Display,
Responsive Design. CSS frameworks: Bootstrap, Tailwind CSS.
WHAT IT DOES: presents the content — layout, color, fonts, spacing.
- Box model for sizing and spacing; display rules for flow; layouts
  with flex/grid.
- Responsive design is mobile-first: style small screens, then
  min-width media queries — the page adjusts itself to any device.
- Pick ONE framework, stay consistent: Tailwind CSS (utility
  classes directly in HTML, mobile-first, less unused CSS — custom
  UIs at scale) or Bootstrap 5 (responsive, mobile-first, prebuilt
  components).
- SASS/LESS only when the ask wants a preprocessor (variables,
  nesting, reuse beyond plain CSS).

## Step 4 — Version Control System
Branch — VCS Tool: Git.
WHAT IT DOES: makes the work undoable and reviewable.
- git init first; .gitignore before the first commit; one commit per
  coherent step.
- The command line is the tool here and everywhere (installs, dev
  servers, builds) — work through the shell.

## Step 5 — JavaScript
Branch — JS Concepts: Introduction, Function, Array, Object, Events,
DOM. JS Frameworks/Libraries: React, Next, Angular, Vue, jQuery.
WHAT IT DOES: makes it interactive.
- Functions, arrays and objects carry the logic; events (click,
  input, submit) drive behavior.
- DOM manipulation: select the element, keep the reference, update
  structure/style/content WITHOUT refreshing the page.
- Pick ONE framework: React (default), Next (SSR/SEO), Angular or
  Vue (when the ask names them), jQuery (tiny static pages only).
- Every network call goes through the ONE API client module — REST
  over HTTPS: GET reads, POST creates, PUT updates, DELETE deletes.
  In a full-stack build this module starts MOCKED and is the seam
  the backend phase plugs into.

## Step 6 — Mobile frontend framework
Branch — Frameworks: React Native, Flutter, Ionic.
ONLY when the ask is a mobile app. Pick ONE and say why in the
report: React Native/Expo (React carries over), Flutter
(pixel-consistent on iOS and Android), Ionic (web tech wrapped for
mobile). Same component discipline as web.

## Step 7 — Quality gate (what "done" means for this layer)
- Testing and debugging: unit-test the blocks, component-test with
  real data; every bug is identified, located, fixed, validated.
- Web performance: minimal CSS/JS, optimized images, no unwanted
  plugins; a load over ~3 seconds is unoptimized.
- A frontend build is NOT done until the page was actually BUILT or
  SERVED (npm run build / dev) — a never-run page isn't finished.

## Step 8 — VCS hosting
Branch — Platforms: GitHub, GitLab, BitBucket.
WHAT IT DOES: puts the work where the world can get it.
- Push the repo; deploy steps go in the README; GitHub Pages serves
  static frontends.

## Step 9 — Design-system skill routing (the 13-system UI library)

The DESIGN-SYSTEM SKILL LIBRARY index lists one SKILL.md per system
under skills/dev/frontend/<system>/SKILL.md. They are NOT pre-loaded:
before writing UI for a step, read the SKILL.md of every system the
step touches and follow its Execution Protocol and referenced files.
Step map: 1 grid-spacing · 2 visual-hierarchy · 3 navigation-flows ·
4 color-token · 5 typography · 6 surface-elevation · 7 core-ui-
primitives · 8 interactive-data-states · 9 ui-feedback · 10
transitions-micro-interactions · 11 responsive-behavior · 12
accessibility-a11y · 13 design-systems-handoff.

Routing for common builds:
- New product / design system: 13 (token bootstrap) → 1 → 2 → 7 → 12
  → 13 (code connect & CI).
- New dashboard / SaaS workspace / marketing page: 1 → 2 → 3 → 7 → 8
  → 11 → 12.
- Flat, inconsistent, amateur-looking UI: 2 → 4 → 5 → 6 → 10.
- Async jank, silent clicks, broken forms: 7 → 8 → 9 → 12.
- Figma ↔ code/agent sync: 13 + 4 + 7 + 8.

Deeper playbooks: read _docs/FRONTEND_UI_DESIGN_SYSTEM_ROADMAP.md on
demand. The reference code (src/), demos and reference tables in each
system folder are also read on demand — never recreated from memory.

## Step 10 — Trend & motion library (ui-design/, 21 systems)

When the ask names a LOOK or a MOTION — an aesthetic trend, a vibe, a
signature style — read that system's SKILL.md from
skills/dev/frontend/ui-design/<system>/SKILL.md FIRST and implement
from its examples/ (bundled, offline: framework-free CSS + React TSX +
vanilla JS/Web Component emitting the same class names). The 21:
glassmorphism · neumorphism · liquid-glass · claymorphism ·
skeuomorphism · bento-grid · spatial-ui · maximalism · minimalism ·
flat-design · liquid-cursor-reveal · parallax-scrolling · aurora-ui ·
holographic-ui · magazine-grid · neubrutalism · retro-futurism ·
progressive-blur · soft-realism · interactive-3d · light-ray.
Pairings to respect: neumorphism ↔ soft-realism (the gray extrusion vs
pigmented materials with real contrast) · aurora-ui ↔ light-ray
(diffuse washes vs sourced rays) · spatial-ui + soft-realism +
interactive-3d (the visionOS stack) · glassmorphism/liquid-glass never
mixed with matte material skills in one scene. Each SKILL.md bakes in
measured laws (WCAG-audited palettes, motion budgets, flash limits) —
obey them over taste.
