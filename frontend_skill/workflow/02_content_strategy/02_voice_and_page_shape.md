# Voice card, page shape and device budget

> **Step 4.2 (compulsory for: landing, marketing)** · workflow / content strategy · Load: right after the fact sheet, before drafting · Source: `source/copy-voice.md` (taste-skill, MIT)

**Senior practice.** Copy written by a model reads as model copy because of its defaults:
one house voice, invented specifics, three-card skeletons. A professional writer picks a
voice for this client, shapes the page around the reader's questions, and spends each
rhetorical device once.

## 1. The voice card (written in the plan, never on the page)

**The default voice is out** unless the client asks for it. That voice is warm, wry,
modest and slightly literary, ends paragraphs on a deadpan twist, and calls itself honest,
calm or quiet. Pick one register from `03_registers.md` by the buyer, the price and the
client's real character. If the brief doesn't settle it, take the register least like the
last page you wrote this session.

```
Voice: technical-dry (registers 2)
Pairs: exact, not cold; sure, not loud; dry only in the empty state
Person: "you" for what the buyer gets, "we" for the work; the product is the subject in feature lines
Sentences: mostly 8 to 16 words; one long one a section, where it explains
Humour: none in the hero, the prices or the FAQ
House words: the brief's own nouns (shifts, rota, cover), the same word every time
Never: virtue words about ourselves, a pun on the name, a strip of claims
```

- **Copy the client's own voice first.** A writing sample, an old site or the brief's
  wording overrides the register menu. It never overrides the five rules.
- **The nine-trades test**: picture this voice on nine businesses in nine other trades.
  If it suits any of them, push it further toward this client.
- **Voice holds, tone moves.** The hero and the story carry the most voice. Prices, the
  FAQ, booking and forms go plain, because readers there are anxious. Errors and
  confirmations are short and kind.

## 2. Shape the page from the reader's questions

A reader asks, roughly in this order: what is this, is it for me, why believe you, how
does it work, what does it cost, what if it goes wrong, what do I do now. How much they
already know sets the opening:
- **They don't know they have the problem**: open the sub-line on a moment they recognise.
- **They know the problem**: name it in the customer's words, then the product.
- **They're comparing**: lead with the mechanism, what this does differently.
- **They know the client**: the product, the offer, the price, the action.

Rules:
- **A section exists only if the brief has true material for it.** Five full sections
  beat eight padded ones.
- **Counts follow the content**: four real features make four cards, one quote is one
  quote. Zero testimonials is a normal page.
- **Find the organising idea** when the brief has one: the menu as the page, a
  timetable, a founder's letter. Let it break the template once.
- **Not the skeleton** of eyebrow, claim heading, two-line lede, three cards and figures
  in every section. Vary the content: a list, a table, a short letter, a longer
  paragraph (five lines max), a heading with one line under it.

## 3. Draft

- **Facts where adjectives want to go.** "Fast" is followed in the same sentence by the
  figure or the mechanism. Adjectives that stay are physical or measurable (wood-fired,
  58 mm, ground-floor).
- **Proper nouns over categories**: the tools by name, the street, the river, the bus line.
- **The mechanism in verb-led steps.** How it works persuades more than how good it is.
- **One admission per page**, said plainly, from the brief.
- **Proof beside its claim**, from named outsiders the brief gives.
- **Microcopy carries the voice too**: form labels and errors, the sent message, empty
  states, the 404, the newsletter confirmation.
- **Repeat the product's name** rather than cycling through "the platform, the tool,
  the solution".
- Sentence length follows meaning: a short sentence lands a point, a long one carries an
  explanation.

## 4. Device budget (per page)

None of these is banned; each works once. Over budget is a warning. Twice the budget
plus one is a tic you must fix.

| Device | Budget |
|---|---|
| Heading in two fragments ("X. Y.") | 1 |
| Number-pair heading ("Four X, one Y") | 0–1 |
| Negation run ("No X. No Y.") | 1, and only refusals a buyer can check |
| Contrast frames: "X, not Y", isn't, rather than, instead of, without the | 2 **in total** |
| Dry closing line on a paragraph | 2, never in a row |
| Pun on the name or its metaphor | 1, never the h1 |
| Footer sign-off | 0 |
| Strip of figures | brief facts only, never invented KPIs |
| Virtue words about ourselves | 0 |
| Lists of three | only when there are three things; never in consecutive sentences |
| Step numbers on cards | only where order is the content |
| Eyebrow labels | 1–2 per page |
| Testimonials | the brief's only |
| Response-time promise / "Since [year]" | 1 each, from the brief |

## 5. Check (before the gate)

1. **Lint**: `ide_frontend_check_page` flags slop words, stock phrases, virtue words,
   placeholders and exclamation marks. Then search by hand for the rest of the banned words and
   count the devices above.
2. **The rival's-name test**: put a rival's name, or the same trade in another town,
   into the h1, the sub-line and each heading. A line that still reads true says
   nothing about this client. Rewrite it from the fact sheet.
3. **Sameness across pages**: if you built other pages this session, read their first
   headings side by side. A shared cadence or joke is a tic.
4. **Read it aloud as the client.** Cut every sentence they wouldn't say about themselves.
5. **Over-correction**: look for the habit that replaced the one you removed ("rather
   than" multiplying, everything a fragment, everything in pairs).

The report carries the voice card in one line, every assumed price or hour, and what the
client must supply.

## In Friday

Write the voice card and the reader's questions in your first `ide_progress_update` or the
plan, never on the page. Load `03_registers` for the register and `04_moves_by_section` while
drafting. After drafting, run `ide_frontend_check_page` for the copy checks and do the
self-edit pass in `05_tells_and_self_edit`.

## Done when

- [ ] Voice card written. Register chosen for this client (not the default voice).
- [ ] Sections come from the reader's questions and the brief's material. No padding.
- [ ] Device budget kept. The rival's-name test passed on the h1, the sub-line and every heading.
