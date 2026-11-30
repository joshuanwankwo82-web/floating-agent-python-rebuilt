# Icons and logos

> **Step 9.3 (compulsory for: all project types)** · appearance / visual assets · Load: whenever the page names a tool, a file type, a store, or uses interface glyphs · Source: `source/icons.md` (taste-skill, MIT)

**Senior practice.** Icons are a system with one source of truth. Use one interface line set,
real brand marks for real brands, and licences tracked. A page that names a tool shows that
tool's **real logo in its own colours**. A file card that says Google Docs carries the Google
Docs icon. Never draw a look-alike, never use a letter in a circle, and never use a generic page
glyph where a real icon exists. A fictional client's own mark is designed, never borrowed.

## Where icons come from (pinned, licence-clean)

| Set | Source | Holds | Licence |
|---|---|---|---|
| `logos` | `gilbarbara/logos` at commit `d6960edc1b73` | about 1,500 brands in full colour (**first choice**) | CC0 |
| `si` | `simple-icons` 16.30.0 | one-colour marks in the brand hex; fallback only | CC0 |
| `file` | `@iconify-json/vscode-icons` 1.2.30 | file types in colour (pdf, md, zip, docx, xlsx, pptx) | MIT |
| `ui` | `@iconify-json/lucide` 1.2.100 | interface glyphs, **one line set** | ISC |

- Use `si` for Google Docs/Sheets/Slides/Forms, Calendly, Evernote, QuickBooks, Revolut and the
  game stores (PlayStation, Epic Games, Valve/Steam, GOG …).
- Xbox and Nintendo are in no permitted set, so name the console in type. A game's store row is
  Steam, PlayStation and Epic Games.
- The Microsoft Office marks exist in no permitted source, so a Word, Excel or PowerPoint card uses
  the file-type icon.
- Every mark is its owner's trademark, used nominatively only. Name only tools the product really
  works with, and never imply endorsement. The footer carries "Product names and logos are
  trademarks of their owners."

## Which one

- **Brand or file type**: the colour icon (`logos` first, `si` only where needed).
- **Interface glyphs** (search, arrow, check, a feature point): the `ui` set only, never a
  second line set. A glyph is inline SVG and takes the text colour (`currentColor`).
- **One colour (`mono`)** in a row of customer logos, footer social links, and where a brand
  has no colour version.
- **Black marks** (GitHub, Apple, X) turn white on a dark ground (`ic-ink`). Wordmark-only logos
  (Stripe, NVIDIA) get a wide tile (`ic-wide`).
- **The violet rule**: "never violet" applies to the page's own palette, never to a third-party
  logo. A tool the product really works with keeps its own colours. Use `mono` only for a row of
  customer logos.

## How they sit (`assets/icons/icon.css`, after system.css)

- `.ic-tile`: a soft light tile behind a logo, so every colour reads on any ground.
- `.ic-row` (list row), `.ic-chip` (name plus icon), `.ic-stack` (overlapping tiles),
  `.ic-grid--mosaic` + `.ic-cell` (integration grid), `.ic-file` / `.ic-file--tile` (file card),
  `.ic-point` (a glyph with a short text).
- Sizes are 16, 20, 24, 28, 32, 36, 40, 48 and 56. **Nothing animates.**
- Shape classes: `ic-wide` (over 1.8:1), `ic-land` (over 1.25:1), `ic-tall` (under 0.8:1). A tile
  sizes a landscape mark to 70% of its width and a portrait one to 68% of its height.
- File cards, integration grids and "reads from" lists use real icons at 20–40px, never a grey
  box. A logo keeps its own proportions and colours.

## The client's own mark

With no logo supplied, use the dealt mark: `<span class="mark" data-mark="arc|ring|stack|dots|petal|leaf">`,
or `mark--initial` with one letter, or a `wordmark`, plus the name at 20px in the display face.
Also use it as `favicon.svg`. Never borrow a real brand's shape.

## In Friday

Friday doesn't ship the 6 MB icon library. Fetch only the icons the page names, **at build
time**, into the workspace's `assets/icons/`, then reference them locally. No page calls a
CDN at runtime. Using `ide_run_terminal_command` (curl), from the pinned sources:
- colour logo: `https://cdn.jsdelivr.net/gh/gilbarbara/logos@d6960edc1b73/logos/<name>.svg`
- one-colour: `https://cdn.jsdelivr.net/npm/simple-icons@16.30.0/icons/<slug>.svg` (fill it with
  the brand hex)
- glyph: `https://cdn.jsdelivr.net/npm/lucide-static/icons/<name>.svg` (inline it, `stroke="currentColor"`)

Without network access, use the sample marks the kit ships in `assets/ui/icons/` where they match,
name the tool in type, and list the missing icons in the report. **Never draw a look-alike.**
Keep a small `icons-credits.json` (file, set, source, licence).

## Done when

- [ ] Every named tool shows its real mark (or its name in type, reported). No look-alikes or letter circles.
- [ ] One glyph set. One treatment per row (all colour or all mono).
- [ ] Icons are local files. The trademark line is in the footer when brand marks are shown.
