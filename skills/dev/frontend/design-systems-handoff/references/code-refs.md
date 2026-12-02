# Codebase & Cross-Layer Architecture Reference Index (`design-systems-handoff`)

Exact workspace paths, exported functions, generated artifacts, and cross-layer links for **The 6th Layer — Design Systems & Handoff**.

## 1. Local Package Structure (`/home/user/design-systems-handoff/`)

| File Path | Lines | Key Symbols / Selectors & Line Ranges | Role |
| --- | ---: | --- | --- |
| `scripts/compile-tokens.mjs` | 152 | `toKebab` (`L25-L27`), `dotPathToCssVar` (`L29-L31`), `flattenDtcgTree` (`L36-L60`), `resolveTokenMap` (`L66-L97`), `buildFiles` (`L99-L147`) | Zero-dependency Node.js DTCG `2025.10` validator & compiler: validates inherited `$type`, catches circular/dangling `{alias}` paths and hardcoded semantic values, and emits CSS + TypeScript declarations |
| `src/tokens/primitives.tokens.json` | 46 | `color.neutral.*` (`L4-L14`), `color.brand.*` (`L15-L21`), `color.status.*` (`L22-L25`), `space.*` (`L27-L33`), `radius.*` (`L34-L39`), `duration.*` (`L40-L44`) | Tier 1 raw foundation values (`$type`: `color`, `dimension`, `duration`) |
| `src/tokens/semantic.light.tokens.json` | 68 | `color.brand.primary` (`L5-L8`), `color.surface.raised` (`L18-L21`), `color.text.*` (`L27-L40`), `color.border.control` (`L46-L49`), `color.border.focus` (`L50-L53`) | Tier 2 Light-mode intent tokens using `{group.token}` aliases exclusively |
| `src/tokens/semantic.dark.tokens.json` | 29 | `color.brand.*` (`L4-L7`), `color.surface.*` (`L8-L12`), `color.text.*` (`L13-L17`), `color.border.*` (`L18-L22`) | Tier 2 Dark-mode semantic overrides consumed by `[data-theme="dark"]` |
| `src/tokens/design-system.resolver.json` | 29 | `sets` (`L5-L15`), `modifiers.theme` (`L17-L24`), `resolutionOrder` (`L26-L28`) | W3C DTCG Resolver Module `2025.10` manifest mapping `light` and `dark` contexts |
| `src/generated/tokens.css` | 61 | `:root` (`L4-L43`), `[data-theme="dark"]` (`L45-L60`) | Deterministically compiled CSS custom properties preserving `var(--...)` semantic indirection |
| `src/generated/tokens.d.ts` | 42 | `DesignTokenCssVar` (`L2-L39`), `CssVarReference` (`L41`) | Auto-generated TypeScript union preventing misspelled `--*` variable names in JS/TS components |
| `src/components/ds-button.css` | 81 | `.ds-btn` (`L8-L33`), `[data-variant="secondary"]` (`L35-L40`), `[data-variant="danger"]` (`L42-L47`), `[data-size="sm"]` (`L49-L52`), `:focus-visible` (`L64-L68`), `prefers-reduced-motion` (`L76-L81`) | Tier 3 component stylesheet bound strictly to semantic CSS custom properties |
| `src/components/ds-button.figma.ts` | 36 | `default` Code Connect export (`L13-L35`) | Figma Code Connect contract mapping Figma `Variant`/`Size`/`Disabled`/`Loading` properties to `<Button>` |
| `demo/index.html` | 693 | Compiled tokens (`L7-L71`), Workbench & `.ds-btn` CSS (`L73-L312`), Section 1 Live DTCG Compiler (`L332-L390`), Section 2 Code Connect Inspector (`L392-L442`), Section 3 SemVer & Handoff Gate (`L444-L493`), Runtime JS (`L496-L691`) | Self-contained offline interactive token compiler, Figma-to-code prop mapper, and SemVer governance workbench |

## 2. Cross-Layer Spine — Sibling Skill Packages Governed by Layer 6

Master end-to-end execution order lives in [`../../FRONTEND_UI_DESIGN_SYSTEM_ROADMAP.md`](../../FRONTEND_UI_DESIGN_SYSTEM_ROADMAP.md). Layer 6 (`design-systems-handoff`) packages, versions, and syncs the decisions defined across the 5 UI layers in `/home/user/`:

| UI Layer Folder Concept | Sibling Skill Packages in `/home/user/` | How `design-systems-handoff` Connects |
| --- | --- | --- |
| **Layer 1 · `layout/`** | [`grid-spacing-system`](../../grid-spacing-system/SKILL.md), [`visual-hierarchy-system`](../../visual-hierarchy-system/SKILL.md), [`navigation-flows-system`](../../navigation-flows-system/SKILL.md) | Supplies `--space-*`, container max-widths, z-index scales, and landmark/shell layout contracts |
| **Layer 2 · `visual-and-brand/`** | [`color-token-system`](../../color-token-system/SKILL.md), [`typography-system`](../../typography-system/SKILL.md), [`surface-elevation-system`](../../surface-elevation-system/SKILL.md) | Compiles primitive + semantic color, fluid type, radius, border, and shadow DTCG JSON into CSS/TS |
| **Layer 3 · `components-and-states/`** | [`core-ui-primitives`](../../core-ui-primitives/SKILL.md), [`interactive-data-states`](../../interactive-data-states/SKILL.md), [`ui-feedback-system`](../../ui-feedback-system/SKILL.md) | Enforces 1:1 Figma-to-code prop/variant naming, Code Connect files, and mandatory 8-state handoff specs |
| **Layer 4 · `interaction-and-motion/`** | [`transitions-micro-interactions`](../../transitions-micro-interactions/SKILL.md) | Codifies `--duration-*` and easing tokens plus mandatory `prefers-reduced-motion` component fallbacks |
| **Layer 5 · `responsiveness-and-accessibility/`** | [`responsive-behavior-system`](../../responsive-behavior-system/SKILL.md), [`accessibility-a11y-system`](../../accessibility-a11y-system/SKILL.md) | Gates every release on WCAG 2.2 AA contrast (`4.5:1` / `3:1`), `>= 44px` tap targets, and keyboard/ARIA specs |
