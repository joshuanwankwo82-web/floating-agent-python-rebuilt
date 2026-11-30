# Routing and URLs: every view has an address

> **Step 5.3 (compulsory for: SPA, web app, marketing (landing: in-page anchors only))** · workflow / state and data · Load: when the project has more than one view or page · Source: common senior practice (URL as state; focus management on route change, per WAI guidance on single-page apps), MDN History API, WCAG 2.2 (2.4.2 page titled, 2.4.3 focus order)

**Senior practice.** If the user can see it, they should be able to bookmark it, share it,
reload it and press Back to leave it. Seniors design the URL map along with the screens, keep
shareable state in the URL, and make client-side navigation behave like real page loads for
keyboard and screen-reader users.

## Step 1: write the route map (in the plan)

- List every screen with its path: `/`, `/invoices`, `/invoices/:id`, `/settings/billing`.
- Paths are nouns, lower-case and hyphenated, with no file extensions in apps.
- Decide which state goes in the URL: the selected item (`/:id`), filters, sort, search,
  page and tab (`?status=paid&sort=-date`).
- **Marketing**: one real HTML page per main section (`/about/`, `/pricing/`), with real
  `<a href>` links between them. The nav and footer link to pages, and in-page links go to
  real `#ids`.
- **Landing**: one page. Its nav links are `#section` anchors to sections that exist.

## Step 2: links and navigation (SPA, web app)

- Navigation uses `<a href="/path">` intercepted by the router, so middle-click, copy-link and
  new-tab work. Never put `onclick` on a `div` or a button to navigate.
- Back and Forward restore the previous view and its scroll position. Filters restore from
  the URL.
- Unknown paths render a real **404 view** with a way home. Deleted items render "This item no
  longer exists".
- Guard private routes. A signed-out user goes to sign-in and returns to the original URL
  afterwards.

## Step 3: on every route change

1. Update `document.title` ("Invoices · Brand").
2. Move focus to the new view's `h1` (give it `tabindex="-1"`) or to `main`, so screen-reader
   and keyboard users start at the new content.
3. Announce the change if the framework doesn't (a polite live region with the title).
4. Scroll to the top for a new view, or restore the saved position on Back.
5. Cancel the old view's requests and timers (`02_data_and_async.md`).

## Step 4: hosting and deep links

- An SPA needs the server to serve `index.html` for unknown paths (history fallback).
  Otherwise reloading `/invoices/42` returns a 404. Note this in the report.
- If the host can't be configured, hash routing (`/#/invoices`) is the fallback. Say so in the
  report.
- Marketing pages get their own title and description each
  (`workflow/05_delivery_hygiene/01_head_seo_and_sharing.md`).

## In Friday

Test every route in the browser:
- open it directly with `browser_navigate` (deep link), reload, press Back
  (`browser_go_back`), and check that the title and focus changed (`browser_evaluate`:
  `document.title`, `document.activeElement`);
- for a static marketing site, check every page link with `browser_get_links`;
- run `ide_frontend_check_page` on each page, which FAILs `#targets` that don't exist and
  `href="#"`.

## Done when

- [ ] The route map is written, and every screen and every shareable state has a URL.
- [ ] Navigation uses real links. Back, Forward, reload and deep links all work. There's a
      404 view.
- [ ] Each route change updates the title, moves focus to the new heading, and restores or
      resets scroll.
- [ ] History fallback (or hash routing) is set up or noted in the report.
