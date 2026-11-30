# Forms and validation: one recipe for every form

> **Step 11.2 (compulsory for: all project types with a form)** · interface / user feedback · Load: before building any form, field or search box · Source: `source/system.md` (Forms) (taste-skill, MIT), WCAG 2.2 (3.3.1, 3.3.2, 3.3.3, 3.3.7, 3.3.8), WAI forms tutorial

**Senior practice.** A form is the one place a visitor gives something back. Seniors build
every form from one recipe: visible labels, the right input types, errors explained in
plain words next to the field, and a send that tells the truth. Whatever was typed is never
lost. A booking form on a landing page and a settings screen in a web app follow the same
rules. Only the endpoint differs.

## Step 1: decide where it sends

- **Website (landing, marketing)**: `data-endpoint` is the client's form service when the
  brief gives one. Otherwise `action` is a `mailto:` address on `.example`, listed in the
  report. Never `action="#"`, and never a submit that a page script swallows.
- **SPA / web app**: the submit calls the real API through the data layer
  (`workflow/03_state_and_data/02_data_and_async.md`). Until the API exists, use a clearly
  named stub (`api/stub.js`) and list it in the report.

## Step 2: size and layout

- 48px fields, labels at 14px, and 16px input text, also on a phone, so the browser never
  zooms.
- 44px tap targets.
- On a website, at most six fields. Use one column under 640px.
- Group related fields in a `<fieldset>` with a `<legend>` (an address, a date range).

## Step 3: labels and the right field

- **Every field has a visible `<label for>`** above it, saying what goes in ("Arrival",
  "Guests"). A placeholder is never the label, and an `aria-label` alone doesn't count.
- Mark optional fields "(optional)" rather than starring the required ones. If most fields
  are optional, mark the required ones instead.
- **Use the right type and autocomplete**:
  - `type="email"` with `autocomplete="email"`;
  - `autocomplete="name"`;
  - `type="tel"`, only for a phone number the brief asks for;
  - `inputmode="numeric"` for counts;
  - `autocomplete="one-time-code"` for codes;
  - `new-password` / `current-password` for passwords.
- Pasting always works, including into password and code fields (WCAG 3.3.8). Don't ask
  again for data the user has already entered in this flow (3.3.7).
- Hints go under the label, linked with `aria-describedby`.

## Step 4: validation timing and errors

- **Validate on submit, never while the user types into a field for the first time.**
  After a failed submit, re-check a field as the user fixes it, so the error clears as
  soon as it's right.
- **The button stays enabled.** It's never disabled to hide why a form can't be sent.
- **Errors sit under their own fields.** Each failing field gets:
  - `aria-invalid="true"`;
  - its reason in `.field__error`, linked by `aria-describedby`.
- **The reason names the field and says what to type**: "Write an email address with an
  @", not "Invalid input".
- **Focus moves to the first failing field.** The status line says how many errors there
  are. On a long form, add an error summary at the top that links to each field.
- Server errors map back onto their fields when the server names the field. Otherwise they
  go in the status line.

## Step 5: sending, success and failure

- **One status line** sits under the button: `<p class="form__status" role="status">`.
  - After 300ms it reads "Sending".
  - Then it shows the confirmation or the failure.
- **A failure keeps everything the user typed** and says what to do next ("Couldn't send.
  Check your connection and try again.").
- **Success only after a real send.** A mailto stand-in shows no success line. Never show
  success in a modal.
- **The button names the action** word for word ("Request a table"). The sent line uses
  the button's words ("Your table request is in. We reply within a day.").
- **Guard against double submits.** Ignore repeat presses while a send is in flight, but
  keep the button enabled and focusable.
- **SPA / web app**: after a successful save, show a toast or an inline "Saved" message
  (`01_feedback_patterns.md`). Warn before leaving a screen with unsaved changes.

## In Friday

`assets/starter.html` holds the booking form wired to system.js: the status line, field
errors and focus on the first error. Copy it for any website form.
`ide_frontend_check_page` FAILs a field with no visible label (a placeholder or
`aria-label` alone counts as none) and WARNs on a website form with no endpoint
(`action="#"` or empty) and on an email field without autocomplete. Test the error path yourself in the browser: submit empty, then fix one field
at a time.

## Done when

- [ ] Every field has a visible label, the right type and autocomplete, and 16px text.
- [ ] Empty submit: errors appear under the fields, focus moves to the first one, and the
      status line gives the count.
- [ ] Fixing a field clears its error. Pasting works.
- [ ] Sending, success and failure are each real. A failure keeps the input. No fake
      success.
- [ ] The endpoint is real, or a reported stand-in.
