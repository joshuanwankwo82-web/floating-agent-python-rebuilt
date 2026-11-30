# Handoff: the report

> **Step 15.3 (compulsory for: all project types)** · workflow / delivery hygiene · Load: at the end of every frontend build · Source: `SKILL.md` §4 step 7 (taste-skill, MIT)

**Senior practice.** Handoff is part of the work. Seniors document what was built, every decision
and why, what was assumed, what couldn't be verified, and what the client still owes, so the next
person (or the client) can act without re-discovering it. An honest list of open items is worth
more than a confident "done".

## The report, in this order

1. **The gate line first**: `GATE: PASS`, `GATE: OPEN <n> (rounds used up)` or `GATE: DONE (<the
   user's words>)`. Then every waiver with its reason and every open FAIL, by severity.
2. **What was built**: files created or changed, and how to run or open it.
3. **The kind and the deal**: the palette and **why it fits the trade** (one sentence from the brief),
   the type pairing, radius, button look, hero, nav, footer, close, rhythm and mark. For tech pages,
   also the grounds, the effect and the scene. The moments with their sections and purposes.
4. **The voice card** in one line, and every copy WARN kept, with why.
5. **Checks**: the static check result, the widths you looked at, and what you could **not** check
   (timing without Lighthouse, a real-device test, a screen reader).
6. **Assumed facts**: every price, hour, address or figure that didn't come from the brief, marked
   `data-assumed` on the page, plus any coined name.
7. **Stand-ins and what the client must supply**:
   - every stand-in photograph or art slot, its file, and the shot to take in its place;
   - the form's `.example` endpoint, until the client's real form service exists;
   - the canonical domain;
   - missing brand icons, with the tool named in type for now.

## Tone

- Plain and specific. No celebration and no hedging.
- Never put a stand-in, sample or example note on the page itself. They live here.

## In Friday

- Friday's IDE turn ends with the `### Summary of work` and the spoken `{{SPOKEN}}` read-out (see
  the IDE progress guidance). Use this report as the formal summary's content, and keep the spoken
  version conversational: what was built, the one or two things the client must supply, then ask
  whether they want any changes.
- `ide_frontend_deal(..., record=True)` already saved the deal to `<workspace>/.friday/design-history.json`,
  so the next page in this workspace is dealt something different.

## Done when

- [ ] The report starts with the gate line and lists waivers and open FAILs.
- [ ] The deal and its reason, the voice card, the checks and the not-checked items are all listed.
- [ ] Every assumed fact and every stand-in has a "client to supply" line.
