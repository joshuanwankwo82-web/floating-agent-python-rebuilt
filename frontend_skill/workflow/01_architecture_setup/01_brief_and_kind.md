# Brief, kind and fact sheet

> **Step 3.1 (compulsory for: all project types)** · workflow / architecture setup · Load: at the start of every new page or site · Source: `source/SKILL.md` §1–2, `source/copy-voice.md` §1 (taste-skill, MIT)

**Senior practice.** Requirements come before code. A senior developer stress-tests the
brief and writes down what is known and what is missing, so every later decision has a
reason. On these pages the business kind decides the palette list, the type list, the
hero, the motion and whether effects are allowed at all.

## 1. Read the brief and write six lines (the project type first)

```
Project:     landing          (landing | marketing | SPA | web app; from PROJECT_TYPE.md)
Kind:        place            (software | gaming | tech | product | service | place)
Sold:        sourdough bread and pastries, eat-in coffee
Buyer:       neighbours and commuters on Mill Street, Leith
Main action: Order a cake     (the transaction; a place with none: Get directions)
Material:    logo.svg, 6 phone photographs, price list, hours Tue–Sun 7:30–16:00
```

**Kind table** (declare it on the page: `<html data-type="…">`, `<meta name="page-type">`,
`<meta name="site-kind">`; a place also adds `<meta name="page-kind" content="place">`):

| Brief | page type | site-kind | kind |
|---|---|---|---|
| App, SaaS, AI, developer tool, fintech/banking app | software | software | software |
| A game, or a studio launching its game | software | gaming | gaming |
| Hardware or a tech device (drone, robot arm, keyboard) | product | tech | tech |
| Any other physical product or brand | product | other | product |
| People are hired: clinic, law firm, agency, creative studio, trade | service | other | service |
| People come to it: café, bar, bakery, restaurant, guesthouse, shop, florist, gym, local studio | place | other | place |

A maker that also opens its door or teaches (a ceramics studio, a bakery with a web shop)
is a **place**, and its web shop becomes the goods section. It's a product only when
nothing happens at the door. "Tech" means software, gaming or tech; everything else is
"other". Effects, scenes, loops, counters, CSS grounds, dark pages and dark heroes are
for tech only.

**The main action** names the transaction: Book a room, Order a cake, Start a free
trial, Request a quote. It reads word for word the same in the nav, the hero, the
close and the phone bar.

## 2. The fact sheet (before any sentence is written)

Copy what the brief, the client's files or an existing site give, word for word where
you can. Each field feeds a part of the page:

| Field | What it holds | Goes to |
|---|---|---|
| What it is | one plain sentence, no adjective | h1, sub-line |
| For whom, and not for whom | best-fit buyer; who should look elsewhere | h1/sub-line, one FAQ line |
| What they do today instead | a spreadsheet, the big rival, nothing | pain line, comparison |
| The true difference | what is true here and not elsewhere, with proof | headings |
| Customer words | phrases from reviews, emails, the brief | pain line, headings |
| Numbers | each with its source | sentences, facts strip |
| People | names and roles the brief gives | about block, a quote |
| Odd true details | history, an object, a ritual, a house word | texture you'd otherwise invent |
| A limit | what it doesn't do, who it's wrong for, when it's closed | one admission a page |
| An enemy | a habit or category ("re-typing invoices"), never the reader | pain line |
| The offer | price, trial, booking terms, the one action | buttons, the close |

- **Nothing is invented** except a coined brand name and, on a place, plausible hours
  and prices (uneven, in local currency, marked `data-assumed`). An empty field stays
  empty. Its section shrinks or goes, and the report lists what the client must supply.
- **A thin brief is no reason to stop.** Write the best page the facts allow. Ask
  questions only when the user asked for copy rather than a build, and only when a
  missing fact would change the whole page. Ask at most six, the most useful first:
  who switched to you and why, the one number you'd bet on, the objection you hear
  most, what you're not for, a strange true detail, three real customer messages.

## 3. Stack

- **Empty folder:** a static page (`index.html` + `assets/`). Run
  `ide_frontend_install_kit()` and start from `assets/starter.html`.
- **Existing project** (React, Next.js, Vue, Svelte, Astro, Tailwind): build in its own
  stack. Components take the starter's markup and classes. The kit goes in the public
  folder (`public/assets`) and loads as plain files. A Next.js brief builds a static
  export (`output: 'export'`) and is checked on the built page.
- **An SPA or web app:** the project type (`PROJECT_TYPE.md`) lists the compulsory steps.
  Tokens, type, colour, buttons, components, the hover layer, accessibility and performance
  still apply; heroes, moments and one-section-per-screen don't. The full stack choice and
  folder layout are in `workflow/01_architecture_setup/03_project_setup.md`.

## In Friday

- Post the six lines (the project card) with `ide_progress_update` so the user can correct the kind or
  the main action early. A wrong kind wastes the whole build.
- Keep the fact sheet in your own working notes, or in `BRIEF.md` in the project if
  the user wants it. Never put it on the page.
- If the user gives no brief at all ("make me a landing page"), infer the most
  plausible kind and trade from the project folder and the request. Say what you
  assumed, and continue.

## Done when

- [ ] Kind, what's sold, buyer, main action and material are written down.
- [ ] The fact sheet is filled from real sources; the gaps are listed for the report.
- [ ] Stack decided (static page or the project's own).
