# Project setup: stack, folders and the kit

> **Step 3.3 (compulsory for: all project types)** · workflow / architecture setup · Load: after the brief, before the first file is written · Source: taste-skill `SKILL.md` (assets, starter, kit rules), FRONTEND_SKILL.md (engineering standard), common senior practice (choose the smallest stack that fits; respect the existing one)

**Senior practice.** The stack follows the project, not the developer's habit. Seniors first
read what's already there (framework, build tool, lint and test setup) and work inside it. On
a new project they pick the **smallest stack that meets the project type**, set up the
folders and tooling once, and write it down, so every later step lands in a predictable
place.

## Step 1: read before you choose

- **Existing project**: open `package.json`, the framework config and the folder tree. Keep
  the same framework, router, styling approach, state library, linter and test runner.
  Never add a second one of anything.
- Note the commands that already exist (`dev`, `build`, `test`, `lint`) and use them in
  verification.

## Step 2: pick the stack by project type (new projects)

| Project type | Default stack | Why |
|---|---|---|
| **landing** | static HTML + the kit's CSS/JS (`assets/`), no build step | fastest load, nothing to break, easy hand-off |
| **marketing** | static HTML pages sharing one nav/footer, or a static-site generator if the project or user already uses one (Astro, Eleventy, Next static export) | many pages, one frame; still static output |
| **SPA** | vanilla ES modules for a small tool; Vite + the framework the user names (React/Vue/Svelte) for anything with several views and shared state | client-side routing and state without overkill |
| **web app** | the framework the project uses, or the one the user names; with a real router, a data layer and tests | accounts, server data, many screens |

Don't introduce a framework the user didn't ask for into a landing page or marketing site.
If the user names a stack, use it.

## Step 3: lay out the folders

**Landing / marketing (static):**
```
index.html            one per page (about.html, pricing.html …)
assets/               the kit, copied by ide_frontend_install_kit; never edited
css/site.css          the page's own CSS, linked after the kit
js/site.js            the page's own script (if any), type="module"
img/                  the client's photographs, sized (1200/800/480, WebP/AVIF)
favicon.svg  share.jpg
```

**SPA / web app:**
```
src/
  app/          shell, router, providers
  routes/       one folder per screen (view + its local state)
  components/   shared UI, each with its states (interface/01_component_states)
  lib/api/      the data layer (fetch wrapper, endpoints, stub)
  lib/state/    shared state (only what must be shared)
  styles/       tokens.css (the dealt :root tokens) + base
public/         favicon, share image, static files
tests/
```

## Step 4: tokens and the kit

- **Website**: run `ide_frontend_install_kit()` (with `include_effects=True` only for
  software, gaming or tech), then start from `assets/starter.html`.
- **SPA / web app**: put the dealt tokens (`ide_frontend_deal` → the `:root` block) in
  `styles/tokens.css`. The kit is optional. Copy only `system.css` and the parts you use, and
  never edit them.
- One source of truth for tokens. Components use `var(--…)`, never hard-coded hex, px radii
  or font names.

## Step 5: tooling and hygiene from the start

- A formatter and linter if the project has them, or the framework's defaults. Don't argue
  with the existing config.
- `.gitignore` covers `node_modules/`, build output and `.env*`. Secrets never go in frontend
  code.
- A one-command dev run (`npm run dev`, or open `index.html`) and a one-command build.
  Record both in the README (`workflow/05_delivery_hygiene/02_code_and_file_hygiene.md`).

## In Friday

- Inspect the project with `ide_workspace_tree` and `ide_read_file`.
- Install the kit with `ide_frontend_install_kit(folder, include_effects)`. It never
  overwrites existing files unless `overwrite=True`.
- Scaffold framework projects with `ide_run_terminal_command` (for example
  `npm create vite@latest`) only after telling the user in `ide_progress_update`. Say which
  stack you chose and why.

## Done when

- [ ] The stack is either the project's existing one, or the smallest that fits the project
      type (written in the plan with the reason).
- [ ] The folder layout matches this file. The kit is installed and untouched, or tokens are
      in one `tokens.css`.
- [ ] Dev and build commands are known and work. No secrets are in the frontend.
