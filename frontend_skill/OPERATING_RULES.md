# Operating rules: house rules, the never list, definition of done

> **Step 2 (compulsory for: all project types)** · read once per frontend build, right after PROJECT_TYPE.md · Source: `source/SKILL.md` (taste-skill, MIT)

**Senior practice.** A senior developer knows the bar before starting and holds every
screen to it. These rules come from taste-skill's tests against professional company
sites. Each one exists because pages that broke it scored lower.

## House rules (every page, every kind)

1. **No captions under pictures.** Image credits go in one line in the footer's legal row.
   A heading names the set. A sold item's name and price sit inside its card.
2. **Every visual renders at every width.** It must draw at 1440, 1024, 768 and 390,
   with no blank canvas, half-loaded frame or grey box.
3. **One section per screen.** At 1440x900 each screen tile shows exactly one section,
   hero included. Sections are 1 or 2 screens tall, never in between.
4. **Equal left and right edges.** One `.wrap` for header, sections and footer. Every
   block starts on the left line or a column start, and ends on a column end or the right line.
5. **Micro-animations everywhere, and nothing more.** A linked card lifts 2px, a linked
   photograph zooms 1.02 to 1.03, buttons step up and press down, and loops (tech only)
   run 2.5 to 4 s. The hero enters once on load. Each page gets 1 or 2 dealt moments.
   No tilt, carousel or timed tabs.
6. **Real photographs, nicer grounds.** Use the client's own photographs. Grounds are
   1 to 3 flat colours from the client. No mood stock.
7. **Real brand icons in full colour** for any tool the page names. Never a drawn
   look-alike, and never a letter in a circle.
8. **Effects and scenes are for tech only.** Software, AI, dev tools, fintech, gaming
   and hardware may have them. A café, law firm, shop or studio never gets a shader,
   grain, gradient or loop.
9. **Contacts the brief doesn't give** are never invented. Addresses go without house
   numbers, no phone numbers, and email uses `.example` (`hello@brand.example`).
   The report lists each one as something the client must supply.

## Business kind decides everything

| Kind | Examples | Leads with | May have |
|---|---|---|---|
| software | SaaS, AI, dev tools, fintech | the real product UI | one effect, dark pages, loops, one count |
| gaming | a game, a studio's launch | the game's own art; its name in the h1 | as software, no UI kit |
| tech | hardware, devices | the product, photographed | as software |
| product | consumer goods, brands | the product, big, and its use | photographs, flat colour, type, a calm moment |
| service | clinics, firms, agencies, trades | the work and the people | photographs, flat colour, type, a calm moment |
| place | café, bakery, guesthouse, shop, studio with a door | its own photographs | photographs, flat colour, type, a calm moment |

## Never

- Scroll fade-ins, staggered reveals, parallax text or scroll-jacking. Scrolling moves
  nothing except the dealt moment.
- Stock photographs passed off as the client's. Invented reviews, ratings, quotes,
  customer counts, logos, awards or figures.
- Drawn logo look-alikes.
- **Violet or lavender** in the page's own palette (OKLCH hue about 270 to 330°).
  Turn it to blue (255) or rose (345).
- Copying a reference site's words, code, pictures or signature effect. Take the
  generic idea only.
- Placeholders on the page: `[brackets]`, lorem ipsum, "sample", "coming soon"
  (unless the brief says it is coming), `href="#"`.
- Inter, Roboto, Open Sans, Lato, Montserrat, Poppins, Space Grotesk, Plus Jakarta
  Sans or the system font look. Type is dealt (step 6, appearance/01_design_tokens).
- Picking a palette, font or hero "by taste". It is dealt from the library, away
  from this project's history.
- Glass, frosted panels, gradient buttons, ghost buttons, glowing shadows, or a
  third button style.
- Editing the kit's files to make a check pass. Fix the page.

## Definition of done (Done when)

- [ ] The first screen names the category and buyer and holds one hard fact. Its main
      action is visible at every width.
- [ ] One section per screen at 1440x900. The tablet (768/820) and phone (390) screens
      were re-planned, not just squeezed.
- [ ] Equal edges all the way down. Nothing scrolls sideways at any width, down to 320.
- [ ] Every visual renders. No captions. The content is right for the kind.
- [ ] Motion: hero entrance, hover and press layer, the dealt moment. All of it still
      under reduced motion.
- [ ] Contacts follow rule 9. Every assumed price and hour is marked `data-assumed`.
- [ ] Keyboard and head: skip link, visible focus ring, alt text, labels, heading
      order, title, meta description, Open Graph tags.
- [ ] One system: one button pair, one card recipe, one radius scale, one link look,
      at most two boxes deep.
- [ ] Copy self-edited (step 4.5 checks). Every link goes to a real `#id` or page.
- [ ] Within the performance budget. Checked at phone widths with 44px tap targets.
- [ ] Report written (step 15.3, the report). Checks you couldn't run are named as not run.

## In Friday

Friday doesn't ship taste-skill's Node scripts. `ide_frontend_check_page` is a static
stand-in for the parts a parser can decide. Where a skill says "the checker FAILs X" and
the static check doesn't cover it, treat it as a rule you check yourself in the finish gate (step 14.3). Never claim a check
passed if you didn't run it. Name the method you actually used, for example
"read every screen at 390 in the browser" or "grep for `href=\"#\"`".
