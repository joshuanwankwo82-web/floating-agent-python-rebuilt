# Head, SEO and sharing

> **Step 15.1 (compulsory for: all project types (SPA / web app: title, description, icon, theme-color))** · workflow / delivery hygiene · Load: before the finish gate, on every page or route · Source: `source/system.md` (Head) (taste-skill, MIT), MDN `<head>` reference, Open Graph protocol

**Senior practice.** The `<head>` decides how the page appears in a search result, a browser
tab, a share card and a bookmark. Seniors write it for each page, not once for the site, and
never leave the framework defaults ("Vite + React", "Document") in production.

## Step 1: the essentials (every project type)

- `<html lang="…">` set to the content's language.
- `<meta charset="utf-8">`, plus `<meta name="viewport" content="width=device-width,
  initial-scale=1">`. Never `user-scalable=no` or `maximum-scale=1`.
- **`<title>`** in the form "Name: what it is, for whom or where". Every page or route gets
  its own. An SPA updates `document.title` on each route change
  (`workflow/03_state_and_data/03_routing_and_urls.md`).
- **`meta description`**: one sentence. It never repeats the title's words.
- **`link rel="icon"`**: the client's logo, or the dealt mark as `favicon.svg`.
- **`meta name="theme-color"`**: the page ground (`--p-bg`).

## Step 2: sharing (landing and marketing; web app public pages)

- `og:title`, `og:description`, `og:type` and `og:image`. The image is a still of the page's
  own hero, saved as `share.jpg` (1200x630).
- `twitter:card` set to `summary_large_image`.

## Step 3: canonical and indexing

- Add `link rel="canonical"` only once the client's real domain is known. Until then, leave
  it as a comment and list it in the report.
- Signed-in app screens get `<meta name="robots" content="noindex">`. Public marketing pages
  are left indexable.

## Step 4: page metadata the kit reads

- `<html data-type>`, `<meta name="page-type">` and `<meta name="site-kind">`, plus
  `page-kind` for a place (taste-skill's system.js reads these).

## In Friday

`assets/starter.html` has the full head block, and `ide_frontend_deal` returns the font link
and `:root` tokens to paste in after the viewport meta. `ide_frontend_check_page` FAILs a
missing `lang`, title, description or viewport, and a viewport that blocks zoom. It WARNs on
a missing icon, theme-color or share tags (share tags are skipped for SPA and web app), and
on a description that repeats the title.

## Done when

- [ ] `lang`, charset, viewport (zoom allowed), title, description, icon and theme-color are
      on every page or route.
- [ ] Landing and marketing pages also have the OG and Twitter tags with a real share image.
- [ ] Canonical is real or reported. App screens are `noindex`.
