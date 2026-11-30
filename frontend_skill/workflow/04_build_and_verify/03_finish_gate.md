# The finish gate (Friday's version)

> **Step 14.3 (compulsory for: all project types)** · workflow / build and verify · Load: when the page is built, before saying it's done · Source: `source/gate.md`, `SKILL.md` §4 step 6 and §5 checklist (taste-skill, MIT)

**Senior practice.** A build isn't finished while a check still finds a fault you could fix.
Seniors review their own work like a reviewer would: at every breakpoint, against the spec, with
findings sorted by severity (**blocking**, **major**, **minor**). They fix in rounds, and they
report honestly what stays open rather than declaring victory. Iterate for real, but stop: **three
rounds at most**, then report.

## The loop

1. **Static check**: `ide_frontend_check_page(path, kind)`. Fix every FAIL. Fix a WARN too, or say
   why it stays.
2. **Copy pass**: the self-edit in `workflow/02_content_strategy/05_tells_and_self_edit.md` (the rival's-name
   test, the read-aloud as the client, the over-correction re-read).
3. **Look**: open the page (`ide_open_in_browser`, or `browser_navigate` + `browser_screenshot`
   when the browser tools are on) at **1440, 1024, 820, 768, 390 and 320**. Read each shot
   against the checklist below.
4. **Fix and repeat**. A round is one pass of 1–3 after a change. After round 3, stop fixing and put
   the open items in the report (`workflow/05_delivery_hygiene/03_report.md`).
5. If the user tells you to stop or to ship as is, stop at once and record their words in the report.

**Never** edit the kit's own files (`assets/system.css` and the rest) to make a check pass, and never
add code that detects or hides from a checker. If a finding is false, say why in the report (a
waiver with a reason of 12+ characters). More than 5 waivers means fix instead.

## The checklist (read every shot against it)

- **First screen**: it says what is sold, for whom or where, with one hard fact. The hero fills it
  alone at every width, with its main button inside it.
- **One section per screen**: every section is 1 or 2 screens, its h2 first and top-aligned. No
  neighbour's heading or picture in its tile. Nothing sparse or half empty.
- **Equal edges**: every block sits on the `.wrap` lines or grid columns. Nothing out to one side,
  no sideways scroll.
- **Every visual draws** at 1440, 1024, 768 and 390. A refused effect shows its still.
- **No caption** explains, apologises for or labels a picture. Credits are one footer line. No
  placeholder, sample note or printed `.example` address.
- **The right things for the kind**: outside tech, no effect ground, print or scene. The subject
  itself shows (the product big, whole in three sections at most, a new picture each). Software has
  its `app-frame`, a game its name and world. Real icons in their own colours. Flat grounds on kind
  other. A place has two different photo compositions and one type moment.
- **Motion**: every button, link, linked card and linked photo visibly answers the pointer. Nothing
  tilts. The hero enters once. 1–2 dealt moments. Nothing moves on scroll outside the moment's
  section. Anything moving for more than 5 s has a pause button. Under reduced motion everything
  rests and nothing stays hidden.
- **Contacts**: real ones only from the brief. "Get directions" only with a street. Assumed facts are
  marked and never drive an open-now line.
- **Keyboard and head**: see `interface/03_accessibility/01_accessibility_checklist.md`.
- **One system**: one button pair, one card style, one radius scale, one link look, two boxes deep at
  most, one heading scale with its faces loaded, contrast met.
- **Copy and links**: headings name things, buttons are verb + object, at most two hero actions, one
  action at most twice per screen, one fact one wording, every link lands, forms send, a confirmation
  only after a real send.
- **Fast**: see `workflow/04_build_and_verify/02_performance_budget.md`.
- **820, 768, 390 and 320**: sections on their screens, nothing overlapping or under a fixed bar,
  every control 44px tall, nothing past the screen at 320, splits stacked text first, buttons full
  width on a phone, a full-screen menu, the place action bar.
- **Your eyes**: beside figma.com and x.ai it reads as a professional company site. Nothing tilted,
  staggered, cut or overlapping. The hero is the work, not a mood.

## Severity (for the progress notes and the report)

| Severity | Examples |
|---|---|
| **Blocking** | broken link or form, inaccessible control, sideways scroll, hero taller than the screen, an effect on a place, a placeholder left in, an invented fact |
| **Major** | a section off its screens, edges off the grid, missing hover layer or entrance, weak contrast, a layout repeated three times, a slop word |
| **Minor** | a WARN kept with a reason, a tight line break, an image slightly over its byte cap |

## For SPA and web app (project type)

Replace the website checklist with these checks:
- the state matrix for every view (loading, empty, error, success, partial):
  `interface/01_component_states/02_state_matrix.md`;
- feedback for every action, with no fake success:
  `interface/02_user_feedback/01_feedback_patterns.md`;
- keyboard paths through every task, plus APG controls with focus return:
  `interface/04_dynamic_controls/01_interactive_controls.md`;
- every route deep-linked, reloaded and Back-tested, with title and focus updated on route
  change: `workflow/03_state_and_data/03_routing_and_urls.md`;
- the data layer's error paths forced and seen: `workflow/03_state_and_data/02_data_and_async.md`;
- responsive layout at 1440/1024/768/390 and the 320 walk;
- the design tokens used everywhere (no raw hex or px values), and one primary action per view;
- the project's own lint, test and build pass, and new logic has tests.

## In Friday

Post each round as a short `ide_progress_update`, for example "Gate round 1: 3 FAIL (img-size,
links, heading-order), fixing", then "Round 2: PASS on the static check; 768 shows the visit
section at 1.1 screens, fixing". The last line before the report is the verdict: `GATE: PASS`, or
`GATE: OPEN <n> (rounds used up)`, or `GATE: DONE (<the user's words>)`.

## Done when

- [ ] `ide_frontend_check_page` shows PASS (or every remaining FAIL is waived with a reason).
- [ ] All six widths were looked at against the checklist, in three rounds at most.
- [ ] The verdict line is written for the report.
