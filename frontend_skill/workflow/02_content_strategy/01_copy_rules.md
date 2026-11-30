# Copy rules

> **Step 4.1 (compulsory for: all project types (SPA / web app: labels, buttons, empty states and errors))** · workflow / content strategy · Load: before writing the first heading · Source: `source/copy.md` (taste-skill, MIT)

**Senior practice.** Copy comes before layout. The section sizes, the hero composition
and the card count all depend on what the words say. Lorem ipsum hides the real layout
problems until the end. Say what it is and what it does, in words a stranger understands
in five seconds. Every sentence should be one you'd say out loud to a customer.

## Five rules

1. **The h1 names the category**, plus the buyer or the place for a brand nobody knows,
   in 2 to 8 words: "Payroll app for restaurant teams", "Bakery on Mill Street, Leith"
   (a place uses 40 characters at most). A game gives its name and genre ("Kelpmoor, a
   co-op sailing game"). Never a riddle, a command, a mood, or a brand line over a plain
   sub-line.
2. **The first screen holds one hard fact**: a number, a place, a price or a date.
3. **Every heading has a noun that names a thing**: the product, a part of it, the
   place, or a section noun (prices, rooms, menu, opening hours, questions, getting
   here). One brand line per page at most, never the h1, with a fact in the line under it.
4. **Buttons are a verb plus what the visitor gets**, 1 to 5 words: book, buy, order,
   reserve, try, start, get, download, compare, see, watch, read, find, join, subscribe,
   contact, request… Never "Learn more", "Read more", "Discover", "Explore", "More" or
   "Click here".
5. **Few actions, each with one wording**: at most 2 in the hero (1 on a place), and at
   most 10 different labels on the page. The main action reads the same in the nav, the
   hero, the close and the phone bar, and nowhere else. One screen never shows it more
   than twice.

## Plain versions

When a line is vague, put the category noun first, then one count, place or price
from the brief. No figure of speech.

| Vague | Plain |
|---|---|
| "Every shift, sorted" | Shift planning for restaurant teams |
| "Where the city climbs" | Climbing gym with 180 routes in Leipzig-Plagwitz |
| "Come climb" | Day pass 14 €, shoes included |
| "A second read of every word" | AI proofreader for book publishers |

## Lengths and shapes

- **Hero sub-line**: for software, product and service, how it works plus the main
  benefit in 15 to 30 words. For a place, the fact with today's hours in 80 characters
  at most.
- **Section headings**: 1 to 6 words, two lines at most. Use a noun phrase ("Rooms and
  prices"), a verb plus a thing ("Send invoices from the van"), or a plain claim ("Pays
  staff on the same day"). Never a bare command, a question (FAQ entries aside), a colon
  heading, or a line that only makes sense after reading the page. A grey second half
  is a second sentence: `Rooms and prices. <span class="muted">Breakfast included.</span>`
- **Card titles**: a verb plus an object, one line ("Warns about double shifts").
  Never a coy label.
- **Under a heading**: one line to two sentences (10–40 words). A card body is 1–2
  sentences of at most 25 words with one concrete detail. No paragraph runs over five
  lines at 1440.
- **Words per screen**: product 47, place 44, service 34, about 900 per page (footer
  aside). Tech pages: 60–80 words per screen at 1440, counted outside UI mocks. Over
  80, cut in this order: a second sentence under a heading, card bodies to one sentence
  of 12–18 words, a fourth card, a list a fragment already shows.
- **Numbers** sit in sentences with their unit ("4.5 hours a week") and stay uneven
  where real (212, 38%). A number never breaks from its unit.

## What may be assumed

- Prices, address, hours and dates come from the brief. Only two things may be
  assumed: a **coined brand name**, and on a **place**, plausible hours and prices for
  the trade, uneven and in local currency (3.60, not 4.00). Each assumption carries
  `data-assumed` on its own element (`<dl class="hours" data-assumed>`). A product with
  no price says "Price on request" or shows none.
- **No invented proof**: no reviews, ratings, quotes, testimonials, statistics,
  customer counts or names, clients, awards, press lines or logos. Without proof, use a
  strip of plain facts from the brief, or nothing.
- **No placeholders or sample notes**: no brackets, lorem ipsum, "sample",
  "illustrative", TODO, or `href="#"`. Write the real words or leave the element out.
- **No caption, label or description under or on any visual.**
- **Credits**: one short line at the end of the footer naming only the sources
  ("Photographs via Unsplash and Wikimedia Commons"), never the photographers. The full
  list goes on `credits.html`.

## Contacts the brief doesn't give

- **Address**: street and district only ("Elmgatan, Malmö-Möllevången"). Never a house
  number, postcode or coordinates. With no street, give the district only. One street
  address per page.
- **Maps**: no map loads with the page. "Get directions" opens
  `https://www.openstreetmap.org/search?query=<street>+<district>`. With no street, use
  "See the area" with the district. With only a town, no map link. Never an iframe.
- **Phone**: none unless the brief gives one. No `tel:` link and no Call button.
  "Request a call" may stand in.
- **No imprint, register, VAT or company numbers** unless the brief gives them.
- **Email**: use a form, or an "Email us" button with `mailto:hello@brand.example`.
  Never print an address, domain or handle. `.socials` stays empty unless given.
- **Names are coined**, not real businesses, and never ones models keep coining
  (Kestrel, Halcyon, Lumen, Nimbus, Fieldnote, Acme, Northwind). Person names come from
  the brief only.
- **Newsletter**: ask once, near the footer, with an email field only. Never in a modal.

## Banned

Metaphors and "where X meets Y". Slogans, greetings or boasts in the hero. Questions as
headlines. Exclamation marks. All-caps labels. Invented capitalised concepts ("the Proof
Layer"). Mood paragraphs. Filler: seamless, effortless, cutting-edge, unlock, elevate,
supercharge, reimagine, next-generation, game-changing, powerful, robust. Virtue words
about the client: honest, calm, quiet, actually, simply. A sign-off or pun in the footer.

## In Friday

taste-skill's `copy-lint.mjs` isn't shipped. `ide_frontend_check_page(path, kind)` covers the
slop words, stock phrases ("Learn more"), placeholders and dead links. Then check by hand:
- `ide_search_workspace` for `Learn more|Read more|Discover|Explore|Click here|lorem|\[|TODO|href="#"|!`
  and for the filler and virtue words above.
- Count the different button labels (10 max) and check that the main action is
  identical everywhere it appears.
- Then run the checks in `05_tells_and_self_edit.md`.

## Done when

- [ ] The h1 names the category (and buyer or place). The first screen has a hard fact.
- [ ] Every heading has a noun. Every button is a verb plus an object. The main action
      is worded identically everywhere.
- [ ] Nothing invented. Assumptions are marked `data-assumed`. No placeholders, no captions.
- [ ] Contacts follow the rules. The word budget per screen is kept.
