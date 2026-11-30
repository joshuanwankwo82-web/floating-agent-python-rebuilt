# Copy tells and the self-edit

> **Step 4.5 (compulsory for: all project types)** · workflow / content strategy · Load: after the first draft · Source: `source/copy-tells.md` (taste-skill, MIT)

**Senior practice.** Model copy gives itself away. The old tells (filler words, em-dash
drama) are easy to catch. The new ones look like good copy, which is why they survive
review. Edit for them, then edit for what the editing produced.

## First generation (still checked)

Slop words (seamless, effortless, cutting-edge, unlock, elevate, supercharge, reimagine,
next-generation, game-changing, robust, powerful). "Where X meets Y". Greetings and boasts
in the hero. Exclamation marks. "Learn more". Residue such as `[NEED]`, template tokens,
markdown, or chatbot lines ("Certainly! Here's…").

## Second generation (the tells now)

| Tell | Fix |
|---|---|
| **The house voice**: warm, wry, modest, literary, for every client | a register chosen per client (`03_registers.md`) |
| **Invented specifics**: "6:12 a.m., from Room 9", "Batch No. 047", "38% fewer re-runs" | the brief's details only, or a plainer line |
| **The strip of figures**: 3–4 numbers over one-word labels under the hero | each number in the sentence it proves; strips only of plain brief facts |
| **Two-fragment headings** "X. Y." (cap 1) | name plus claim under it, verb plus thing, a plain sentence |
| **Number-pair headings** "Four projects, four problems" (cap 0–1) | say what the section holds |
| **Contrast frames** and their substitutes (cap 2 in total) | state the positive fact alone |
| **Negation runs** "No forms, no back-and-forth" (cap 1) | keep only checkable refusals |
| **Virtue words** about ourselves: honest, calm, quiet, actually, genuinely, simply, thoughtful, carefully, intentional | show it with an admission or a fact |
| **The dry closer** on most paragraphs | end on information; humour moves to the microcopy |
| **Footer sign-off** "Made in Rotterdam, fired at 1,260 degrees." | the legal row only |
| **The name's metaphor** run through every section | once, or never |
| **The origin template**: "In [year], [two first names] found [an old store]…" | the brief's real story, or no story section |
| **Polished testimonials**: always three, each with a number and a punchline | none unless the brief gives them, word for word |
| **The default cast**: Priya, Daniel or Amara Okafor, Marcus, Dana, Aisha, Lena M., Theo, Maya; companies Kestrel, Halcyon, Lumen, Nimbus, Acme, Northwind, Fieldnote, Vertex | names from the brief only; mock names fit their town and generation |
| **The section template**: eyebrow, claim heading, lede, 3–4 cards, every section; "Most popular" on the middle plan | shape from the reader's questions |
| **Response-time promises** on every site | one, from the brief, worded the same everywhere |
| **Proof figures** "3x faster", "10,000+ teams", "98% satisfied" | only brief figures, with unit, in a sentence |
| **Perfect evenness**: every card the same length | spend words where the brief knows most |
| **Microcopy left unwritten**: stock errors under a tuned hero | write them in the register |
| **Process talk**: "This section shows", "Below, you'll find", "Here are 3 reasons" | the page never talks about itself |
| **The stale year** | the copyright line shows the current year |

## Over-correction: what the rules breed

| Rule applied | Habit it breeds | Counter |
|---|---|---|
| No em dashes | comma splices, full stops only | colons, brackets, semicolons where natural |
| No "not X but Y" | "rather than", "instead of", "without the" | count them together; state the positive |
| No hype words | quietly, steady, honest, practical | a fact in place of any adjective |
| Avoid threes | everything in pairs | list as many items as there are |
| Be specific | invented numbers and anecdotes | the fact sheet, or a plainer line |
| Short, punchy sentences | a drumbeat of fragments | one sentence per section may run long |
| End strong | a moral or quip on every paragraph | end on information |
| Add personality | a joke in every section | a humour budget, spent in the microcopy |

## Not tells (leave them alone)

Perfect grammar. Plain "is" and "has". "In order to". Title case when it's the client's
house style. One true "no card needed". A narrow superlative the brief can prove. A list of
three when there are three things. Copy the client wrote themselves. Selling on a sales
page: persuasion is the genre, and the test is whether it stands on facts.

## In Friday: the self-edit pass

1. `ide_frontend_check_page(path, kind)` first (slop, stock phrases, virtue words, residue),
   then `ide_search_workspace` on the page for the slop words, the virtue words, `!`, `[`,
   `lorem`, `Learn more`, the default cast names, and "This section".
2. Count two-fragment headings, contrast frames, negation runs and eyebrows against the budget.
3. Rival's-name test on the h1, the sub-line and every heading.
4. Read it aloud as the client.
5. Re-read for over-correction.

## Done when

- [ ] `ide_frontend_check_page` shows no copy FAILs. Every kept copy WARN has a reason in the report.
- [ ] The slop search turns up nothing, and the counts are within budget.
- [ ] The page passes the rival's-name test and reads naturally aloud as the client.
- [ ] Nothing reads over-corrected (choppy fragments, no rhythm, no voice).
