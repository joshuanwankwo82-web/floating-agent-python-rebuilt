# The state model: what lives where

> **Step 5.1 (compulsory for: SPA, web app (landing / marketing: only for an interactive widget))** · workflow / state and data · Load: before writing the first component of an SPA or web app · Source: common senior practice (React/Vue/Svelte docs on state colocation and derived state; server-state vs client-state separation), FRONTEND_SKILL.md

**Senior practice.** Most frontend bugs are state bugs: two copies of the same fact drifting
apart, state stored that should have been derived, or server data treated like local data.
Seniors **classify every piece of state before coding**, keep each fact in exactly one place,
derive everything else, and put each piece as close as possible to where it's used.

## Step 1: list the state and classify it

| Kind | Examples | Where it lives |
|---|---|---|
| **UI state** | menu open, active tab, hover, a dialog | inside the component that owns it |
| **Form state** | field values, touched, errors, submitting | the form component (or a form helper) until submit |
| **URL state** | current route, filters, sort, search query, page, selected id | the URL (path + query string) (`03_routing_and_urls.md`) |
| **Server state** | records, lists, the user's profile | a data layer with cache, loading and error (`02_data_and_async.md`), never copied into global state |
| **Shared client state** | theme, the signed-in session, a cart before checkout | one small store or context, only for what several distant parts really need |
| **Persistent preferences** | theme, dismissed banners, drafts | `localStorage` behind one helper, read once at start, with a version key |

Write the table for this project in the plan. Anything without a row doesn't exist yet.

## Step 2: one source of truth, derive the rest

- Each fact is stored once. Totals, counts, "is valid", filtered lists and labels are
  **computed** from it, not stored next to it.
- Don't mirror props into local state. Don't copy server data into a store just to read it.
- Make impossible states impossible. Use one `status: 'idle'|'loading'|'success'|'error'`
  instead of separate `isLoading` and `isError` flags that can both be true.

## Step 3: colocate, then lift only when needed

- Start with state in the component that uses it.
- Lift it to the nearest common parent when two siblings need it.
- Use a global store only when distant parts of the app need it and passing it down becomes
  painful. A small app usually needs no state library at all.

## Step 4: change state predictably

- Change state through named actions (`addItem`, `setFilter`), not by mutating objects from
  anywhere.
- Treat state as immutable in frameworks that rely on it (React). Use the framework's own
  reactivity elsewhere.
- Side effects (fetch, storage, timers) live at the edges, in the data layer or effect hooks,
  not inside render or computed values. Clean them up on unmount or route change.

## Step 5: plan the states the user sees

Every view built on state has the state matrix's data rows: loading, empty, error, success
and partial (`interface/01_component_states/02_state_matrix.md`). Write them next to the
state table.

## Landing and marketing pages

A website usually has almost no state. Keep a widget's state (a price toggle, a calculator)
inside that widget's script. The kit's system.js handles the nav, hours and action bar.
Don't add a framework or a store to a website for one widget.

## In Friday

Write the state table in your plan or first `ide_progress_update` ("URL: ?q, ?sort; server:
invoices list; UI: filter panel open"). Use `ide_search_workspace` to find duplicated state
(the same field name stored in two places) during review.

## Done when

- [ ] Every piece of state is classified, with one home.
- [ ] Nothing derivable is stored. There are no mirrored props and no server data copied into
      a global store.
- [ ] Status is a single value per request (no contradictory flags), and side effects are
      cleaned up.
- [ ] The state table is in the plan, with the loading, empty and error states of every view.
