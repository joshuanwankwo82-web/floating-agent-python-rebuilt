# PROJECT_TYPE: pick the project type first

> **Step 1 (compulsory for: every frontend task)** · the quick selector · Load: before anything else; the answer decides which steps in INDEX.md are compulsory

**Senior practice.** Before any design or code, a senior names *what kind of thing* is being
built. A landing page, a marketing site, an SPA and a web app differ in stack, structure,
state, testing and what "done" means. Getting the type wrong is the most expensive mistake
there is, because every later step inherits it.

## The quick prompt (answer these in order and stop at the first yes)

1. **Do users sign in, keep data on a server, or manage records (create, edit, delete) across
   several areas?** → **web app**
2. **Is it one interactive tool or view whose content changes without page loads** (a
   calculator, configurator, editor, booking flow, game UI, small dashboard)? → **SPA**
3. **Does it present a business across several pages** (home, about, services, pricing,
   contact, blog)? → **marketing**
4. **Is it one page with one offer and one main action** (sign up, book, buy, download,
   join the waitlist)? → **landing**

**Hybrid** (a marketing site plus a signed-in app): treat each part separately. The public
pages follow **marketing** and the app area follows **web app**. They share tokens.
**Unsure?** Ask the user one question with these four options. Never guess between SPA and
web app when sign-in or saved data is unclear.

Then also name the **business kind** for the look (software, gaming, tech, product, service
or place; `workflow/01_architecture_setup/01_brief_and_kind.md`). The project type decides
*structure*. The kind decides *look* (effects, dark pages and loops are for software, gaming
and tech only).

## The selector

| | **landing** | **marketing** | **SPA** | **web app** |
|---|---|---|---|---|
| **What it is** | one page, one offer, one action | a multi-page site for a business | one client-side app, views swap without reload | full application: accounts, server data, many screens |
| **Signals in the request** | "landing page", "launch page", "waitlist", "one page for…" | "website for my…", "company site", "pages: about, services…" | "tool", "calculator", "to-do", "configurator", "single page app" | "dashboard", "admin", "login", "users", "CRUD", "SaaS app", "portal" |
| **Default stack** | static HTML + kit, no build | static pages sharing one frame (or the project's SSG) | vanilla modules (small) or Vite + named framework | the project's framework, router, data layer, tests |
| **Structure** | sections planned in screens, hero, 1 moment (2 on 8+ sections) | each page planned in screens, shared nav/footer, home gets the hero and moment | app shell + views, route map | app shell + route map + guarded routes |
| **State and data** | none (form send only) | none (form send, page links) | state model + URL state; data if any | full: state model, data layer, routing, auth states |
| **Hero / moments / one-section-per-screen** | yes | yes (home and key pages) | **no** | **no** |
| **Effects** | tech kinds only | tech kinds only | no | no |
| **`ide_frontend_deal`** | `project_type="landing"` | `project_type="marketing"` (once for the site) | `project_type="spa"` (palette, type, radius, buttons) | `project_type="web app"` (palette, type, radius, buttons) |
| **`ide_frontend_install_kit`** | yes (`include_effects` for tech) | yes | optional (`system.css` only) | optional |
| **`ide_frontend_check_page`** | `project_type="landing"` | each page, `"marketing"` | `"spa"` | `"web app"` |
| **Extra verification** | 6 widths + 320 walk | every page + every link | every route deep-linked, state matrix, keyboard | as SPA + auth/permission states, project tests and build |

## Compulsory steps by type

✔ compulsory · ○ only when it applies (written in each file's header) · — skip

| Step | Skill | landing | marketing | SPA | web app |
|---|---|---|---|---|---|
| 1 | `PROJECT_TYPE.md` (this file) | ✔ | ✔ | ✔ | ✔ |
| 2 | `OPERATING_RULES.md` | ✔ | ✔ | ✔ | ✔ |
| 3.1 | workflow/01 brief and kind | ✔ | ✔ | ✔ | ✔ |
| 3.2 | workflow/01 redesign audit | ○ | ○ | ○ | ○ |
| 3.3 | workflow/01 project setup | ✔ | ✔ | ✔ | ✔ |
| 3.4–3.5 | workflow/01 page plan, section recipes | ✔ | ✔ | — | — |
| 4.1, 4.5 | workflow/02 copy rules, self-edit | ✔ | ✔ | ✔ | ✔ |
| 4.2–4.4 | workflow/02 voice, registers, moves | ✔ | ✔ | ○ microcopy | ○ microcopy |
| 5.1–5.2 | workflow/03 state model, data and async | ○ | ○ | ✔ | ✔ |
| 5.3 | workflow/03 routing and URLs | ○ anchors | ✔ | ✔ | ✔ |
| 6.1–6.3 | appearance/01 design tokens | ✔ | ✔ | ✔ | ✔ |
| 7.1 | appearance/02 grid and edges | ✔ | ✔ | ✔ | ✔ |
| 7.2–7.3 | appearance/02 hero, nav and footer | ✔ | ✔ | — | — |
| 8.1 | appearance/03 motion system | ✔ | ✔ | ✔ hover/press | ✔ hover/press |
| 8.2 | appearance/03 moments | ✔ | ✔ | — | — |
| 8.3–8.6 | appearance/03 effects | ○ tech | ○ tech | — | — |
| 9.1–9.4 | appearance/04 visual assets | ✔ | ✔ | ○ | ○ |
| — | appearance/05 named styles | ○ named | ○ named | ○ named | ○ named |
| 10.1–10.2 | interface/01 component states | ✔ | ✔ | ✔ | ✔ |
| 11.1 | interface/02 feedback patterns | ✔ | ✔ | ✔ | ✔ |
| 11.2 | interface/02 forms and validation | ○ form | ○ form | ✔ | ✔ |
| 12.1 | interface/03 accessibility | ✔ | ✔ | ✔ | ✔ |
| 13.1–13.2 | interface/04 controls, responsive and touch | ✔ | ✔ | ✔ | ✔ |
| 14.1–14.3 | workflow/04 build sequence, performance, finish gate | ✔ | ✔ | ✔ | ✔ |
| 15.1–15.3 | workflow/05 head, hygiene, report | ✔ | ✔ | ✔ | ✔ |

## Write the project card (your first progress update)

```
PROJECT: <landing | marketing | SPA | web app>   KIND: <software|gaming|tech|product|service|place>
TRADE: <plain words>   HAS: <photo, ui, film, object, setting>   STACK: <chosen + why>
PAGES / SCREENS: <list or route map>   STEPS SKIPPED: <numbers + reason>
```

## In Friday

Write the project card in your first `ide_progress_update`, then pass the type to the tools:
`ide_frontend_deal(kind, trade, has, long_page, project_type=…)` and
`ide_frontend_check_page(path, kind, project_type=…)`. For SPA and web app, the deal leaves
out the hero, moments and section parts, and the check skips the website-only rules (hero
entrance, moments, share tags, form endpoint). For the server side of a web app, also load
`ide_get_backend_skill()` and `ide_get_storage_skill()`.

## Done when

- [ ] The project type is named (or asked), and the business kind with it.
- [ ] The project card is written, including the steps skipped and why.
- [ ] Every compulsory step for this type, as listed above, is planned.
