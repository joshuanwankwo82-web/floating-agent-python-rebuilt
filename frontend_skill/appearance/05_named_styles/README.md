# Classic styles (opt-in)

> **Optional step (appearance / named styles)** · Load: only when the user names a style or one of these skills, after step 6 · Source: `Leonxlnx/taste-skill-classics` (MIT, (c) 2026 Leonxlnx; `LICENSE-classics.txt`), the companion repo the taste-skill README points to for its older and style-specific skills

**Senior practice.** A senior developer has a default process and a house standard, but can work
in a named visual language when the client asks for one: "make it brutalist", "Notion-calm",
"Awwwards-style", "give me a DESIGN.md". The style changes the **look**. It never changes the
**discipline**: discovery, copy from facts, a planned IA, tokens, accessibility, performance and
the gate still run.

## When to load one

| The user says… | Load |
|---|---|
| soft, premium, high-end, Awwwards, "luxury", spring motion | `appearance/05_named_styles/01_soft_high_end.md` |
| minimalist, editorial, Notion-like, warm monochrome | `appearance/05_named_styles/02_minimalist.md` |
| brutalist, Swiss, industrial, terminal, telemetry, CRT | `appearance/05_named_styles/03_brutalist.md` |
| "gpt-taste", AIDA, GSAP, award landing page | `appearance/05_named_styles/04_gpt_taste.md` |
| a DESIGN.md, a design-system doc, Google Stitch | `appearance/05_named_styles/05_stitch_design_md.md` |
| taste-skill v1, "the dials" (variance, motion, density) | `appearance/05_named_styles/06_taste_v1.md` |
| taste-skill v2-experimental, the single-file dial skill | `appearance/05_named_styles/07_taste_v2_experimental_1.md` (then `_2`, `_3` as needed) |

**Never load a style by default.** Without a named style, follow `INDEX.md` and the dealt system.

## Precedence when a style is active

1. **The user's explicit words** win on the look: colours, type, density, motion intensity.
2. **The style file** decides the remaining visual choices.
3. **Friday's phases** still decide process and quality:
   - the brief and fact sheet (phase 1);
   - copy rules: no invented facts, verb + object buttons (phase 2);
   - the page plan (phase 3);
   - tokens on `:root` (step 6, appearance/01_design_tokens);
   - accessibility (phase 10, never relaxed);
   - the performance budget (phase 11);
   - the gate and the report (phases 12–13).
4. Where a style conflicts with a house rule (magnetic buttons, scroll reveals, 700-weight
   headlines, effects on a non-tech page), the style's choice is allowed **only because the user
   asked for that style**. Say so in the report ("brutalist style requested: all-caps labels and
   700 headlines kept"), and keep the reduced-motion fallback for every motion.
5. **Never violet as a default accent** unless the user's brand is violet.

## In Friday

- `ide_get_frontend_skill_doc("appearance/05_named_styles/03_brutalist")`, or a short name such as `brutalist`,
  `minimalist`, `soft high end`, `stitch`, `taste v1`.
- You can still call `ide_frontend_deal` for the type pairing and palette, and then bend them toward
  the style. For a brutalist page, for example, take the dealt mono face and the darkest palette.
