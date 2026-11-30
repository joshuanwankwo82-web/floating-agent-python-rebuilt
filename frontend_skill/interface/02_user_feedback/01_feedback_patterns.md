# User feedback: the interface always answers

> **Step 11.1 (compulsory for: all project types)** · interface / user feedback · Load: when wiring any action that takes time, can fail, or changes data · Source: Nielsen Norman Group (visibility of system status; response-time limits 0.1 s / 1 s / 10 s), WCAG 2.2 (4.1.3 status messages), taste-skill `source/system.md` (Forms status line) and `source/motion.md`

**Senior practice.** Every action gets an answer the user can see (and a screen reader can
hear): it was received, it's working, it worked, or it failed and here's what to do. Seniors
pick the feedback by how long the wait is and how much the action matters, and they never fake
it. A success message that isn't true is worse than none.

## Step 1: match feedback to the wait

| Wait | Feedback |
|---|---|
| under 0.1 s | the control's own press state is enough (`--t-press`) |
| 0.1–1 s | nothing new before 300 ms, then a quiet "Sending" or "Loading" in place, to avoid a flash |
| 1–10 s | a skeleton the shape of the content, or an in-place spinner with text on the control or status line |
| over 10 s | determinate progress (a percent or steps), a way to cancel, and the user free to keep working |

Never use a full-page loader or a "gate" in front of a website. Content paints first. A loader
gate also FAILs the performance budget.

## Step 2: choose where the message lives

- **Inline, next to the cause** (default). Field errors go under the field. A save state
  goes beside the save button. A list's error goes in the list.
- **The status line** (`role="status"`) for a form's overall result
  (`interface/02_user_feedback/02_forms_and_validation.md`).
- **A toast** for SPA and web app actions done elsewhere on the screen ("Invoice sent",
  "Moved to Archive · Undo"). Toasts follow these rules:
  - one at a time, bottom or top centre, out of the way of the main action;
  - 4–6 s, longer if they hold an action, and paused on hover or focus;
  - never the only place an error is shown;
  - announced via `aria-live="polite"` (`role="alert"` only for urgent failures).
- **A banner** for conditions that persist: offline, read-only, trial ending, a failed sync.
- **A modal** only for a decision that blocks the work (confirming an irreversible delete).
  Never use one for a success message.

## Step 3: prefer undo to "Are you sure?"

- For reversible actions (archive, move, remove from a list), act immediately and offer
  **Undo** in the toast.
- For destructive, irreversible actions (delete account, cancel order), use a confirmation
  that names the thing and the consequence. The button repeats the verb ("Delete 3 files"),
  not "OK".

## Step 4: optimistic updates (SPA, web app)

- For low-risk, usually successful actions (like, reorder, toggle), update the UI at once,
  send in the background, and on failure **roll back and say so**.
- Never be optimistic about payments, permissions or anything another person will see before
  it's confirmed.

## Step 5: write the words

- Say what happened, in the action's own words: "Your table request is in", "Invoice INV-104
  sent to Ada".
- An error says what failed, why if you know, and what to do: "Couldn't save: you're offline.
  Your changes are kept; we'll retry when you're back."
- No blame ("You entered an invalid…"), no codes alone ("Error 500"), no exclamation marks,
  and no "Oops!" (`workflow/02_content_strategy/01_copy_rules.md`).

## Step 6: make it accessible

- Status messages are announced without moving focus (`role="status"` / `aria-live="polite"`,
  WCAG 4.1.3). The live region exists in the DOM before the message is inserted.
- Errors after a submit move focus to the first failing field. Async errors elsewhere don't
  steal focus.
- Feedback motion uses `transform` and `opacity` only, and appears instantly under reduced
  motion.

## In Friday

On a website the kit's system.js drives the form status line. In an SPA or web app, build one
small feedback module (one toast region and one banner slot, each with a live region) and route
every message through it. Test the failure path in the browser: block the request URL, go
offline, or point the stub at an error, and see that the message appears and the input is kept.
Report which paths you forced and which you couldn't.

## Done when

- [ ] Every action that takes over 300 ms shows progress, and every action that can fail
      shows a real, plain-words failure with a next step.
- [ ] No fake success. No modal success. No loader gate.
- [ ] Reversible actions offer Undo. Irreversible ones confirm with the named verb.
- [ ] Messages are announced via live regions, and focus moves only after a form submit fails.
