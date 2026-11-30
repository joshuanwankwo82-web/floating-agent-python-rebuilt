# Code and file hygiene: hand over something clean

> **Step 15.2 (compulsory for: all project types)** · workflow / delivery hygiene · Load: after the gate passes, before the report · Source: taste-skill `SKILL.md` §6 (never edit kit files; no placeholders) and `source/gate.md` (kit-edited check), common senior practice (code review readiness, conventional commits, licence notices)

**Senior practice.** The handover is part of the work. Seniors leave a project the next
developer can open, run and change in five minutes: no dead files, no debug output, no
placeholders, every borrowed asset licensed and credited, and one clear way to run and build
it.

## Step 1: remove what shouldn't ship

- Remove:
  - unused files, components, CSS rules and images;
  - the kit parts the page doesn't link (website), only if they were copied separately, never
    by editing kit files;
  - `console.log`, `debugger`, commented-out code blocks and TODOs that aren't tracked;
  - test pages, demo pages and the starter's unused sections.
- Search for placeholder text one last time: `[`, `lorem`, `TODO`, `example.com` (should be
  `.example`), and `href="#"`.

## Step 2: keep the kit and vendored code untouched

- Files copied by `ide_frontend_install_kit` stay byte-for-byte as installed. Overrides go in
  the page CSS, linked after the kit.
- Third-party code keeps its licence header. The taste-skill kit is MIT, so keep its notice
  if you ship it.

## Step 3: consistent, readable code

- Use one naming convention per language: BEM-style or kit classes for CSS, camelCase for JS,
  and kebab-case for files and URLs.
- Run the project's formatter and linter with no warnings left that you introduced.
- Name things by what they are (`invoice-list`, `formatPrice`), not how they look (`blue-box`).
- Keep the CSS cascade order: kit → tokens → base → components → page. No `!important` except
  for utility classes and reduced motion.

## Step 4: assets and credits

- Optimise images (WebP or AVIF, sized). SVGs are minified, with no editor metadata.
- Every photo, font and icon set is licensed for this use, with credits in the footer's credits
  line (website) or an `ASSETS.md` file (app). Fonts come from the deal (Google Fonts, OFL).

## Step 5: README and commits

- `README.md` has:
  - what it is;
  - how to run it (one command, or "open `index.html`");
  - how to build it;
  - where the tokens live;
  - what's stubbed (endpoint, domain, photos);
  - how to deploy (SPA history fallback note).
- If the project uses git, make small, focused commits with plain messages ("Add pricing
  section", "Fix form error focus"). Don't commit build output, `node_modules` or secrets.

## In Friday

- Use `ide_search_workspace` for the placeholder and debug sweeps.
- Confirm the project's own `lint` and `build` pass with `ide_run_terminal_command`.
- Use `ide_git_status`, `ide_git_add` and `ide_git_commit` only when the user wants commits.
  Ask if unsure.
- To prove the kit is untouched, re-run `ide_frontend_install_kit()` without `overwrite`.
  It reports every file as "already there, kept" and changes nothing. Compare a few files if
  you suspect edits.

## Done when

- [ ] No dead files, debug output, placeholders or untracked TODOs.
- [ ] Kit and vendored files are unedited, with licences kept.
- [ ] Formatter and linter are clean. Names are consistent. The cascade order is respected.
- [ ] Assets are optimised and credited. The README covers run, build, stubs and deploy.
