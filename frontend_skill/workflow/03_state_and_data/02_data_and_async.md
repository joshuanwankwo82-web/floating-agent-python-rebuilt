# Data and async: fetching, caching, failing well

> **Step 5.2 (compulsory for: SPA, web app (landing / marketing: the form send))** · workflow / state and data · Load: before the first request is written · Source: common senior practice (a single API client; request status as data; cancellation with AbortController; stale-while-revalidate caching), MDN Fetch API, BACKEND_SKILL.md (`ide_get_backend_skill`) for the server side

**Senior practice.** Network calls are slow, sometimes fail, and finish in any order. Seniors
put every request behind **one small data layer** that knows the base URL, auth, timeouts,
errors and cancellation, so components only ask for data and render its status. They decide
up front what happens on slow, empty, failed, offline and stale.

## Step 1: one API client

- One module (`lib/api/client.js`) wraps `fetch`. It handles:
  - the base URL from config (never hard-coded per call);
  - JSON in and out;
  - `credentials` and auth headers;
  - a timeout, through `AbortController`;
  - turning non-2xx responses into a typed error with status and message.
- Endpoints are named functions (`getInvoices(params)`, `sendInvoice(id)`). Components never
  build URLs.
- Until the backend exists, use a **stub** that returns realistic data and errors with a
  delay (`lib/api/stub.js`), switched by one flag. List the stub in the report.

## Step 2: request status as data

- Every request exposes `status` (`idle | loading | success | error`), `data` and `error`.
  The view renders all four, using the state matrix.
- Show cached data while refetching (stale-while-revalidate). Don't blank the screen on every
  refresh.
- Use skeletons for first loads and quiet in-place indicators for refreshes
  (`interface/02_user_feedback/01_feedback_patterns.md`).

## Step 3: races, cancellation and duplicates

- Cancel the previous request when inputs change (search-as-you-type, filter changes) and on
  unmount or route change, so a slow old response never overwrites a newer one.
- Debounce typed input (250–300ms) before searching.
- De-duplicate identical in-flight requests. Don't fire the same GET from three components.

## Step 4: mutations

- Disable double submission by ignoring repeats while one is in flight (keep the button
  focusable).
- After a successful change, update or invalidate the affected cached data so every view
  shows the new truth.
- Optimistic updates only for low-risk actions, with rollback and a message on failure (see
  the feedback patterns).

## Step 5: errors, retries and offline

- Map errors to words the user can act on:
  - 401: sign in again;
  - 403: you don't have access;
  - 404: this item no longer exists;
  - 409: someone else changed it, so reload;
  - 422: field errors, mapped onto the fields;
  - 5xx or network failure: couldn't reach the server, with a retry.
- Retry automatically only for safe, idempotent requests (GET), with backoff, at most about 3
  tries. Never auto-retry a payment or a non-idempotent POST.
- Detect offline (`navigator.onLine` plus failed requests), show a banner, and keep the user's
  unsent input.

## Step 6: security on the client

- Never put secrets or private API keys in frontend code. Anything shipped is public.
- Render user content as text. Use `innerHTML` only with sanitised content.
- Validate on the client for the user's sake, but the server is the real gate. Keep the
  client and server rules in agreement.

## Landing and marketing pages

The only request is usually the form send. Follow
`interface/02_user_feedback/02_forms_and_validation.md` (real endpoint or reported `mailto:`
stand-in, a status line, no fake success). Don't fetch content at runtime that could be in
the HTML. It hurts first paint and SEO.

## In Friday

For the server side, load `ide_get_backend_skill()` and `ide_get_storage_skill()` (the
layered build). Test failure paths in the browser by pointing the client at the stub's error
mode or a bad URL, and confirm the error state renders. Use `browser_get_console_logs` to
catch unhandled promise rejections.

## Done when

- [ ] All requests go through one client with timeout, error mapping and cancellation.
      Components never build URLs.
- [ ] Every request's loading, empty, error and success states render. Refreshes keep the
      cached data on screen.
- [ ] No race overwrites (cancellation or ignore-stale). Typed search is debounced.
      Mutations update the cache.
- [ ] Errors are in plain words with the right action. Retries are safe only. No secrets in
      the client.
