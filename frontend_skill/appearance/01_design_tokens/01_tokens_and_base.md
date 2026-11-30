# Design tokens, base and the one-system rule

> **Step 6.1 (compulsory for: all project types)** · appearance / design tokens · Load: before writing any CSS · Source: `source/system.md` (Base, Rhythm tokens, Radius and buttons) (taste-skill, MIT)

**Senior practice.** Lock the tokens before building screens. A design system is a small
set of named values (spacing, colour, type, radius, motion) that every component reads,
so a change happens in one place and nothing drifts. The most visible difference between
a template and a professional page is **one strict system**: one button shape, one radius
family, one card recipe, one hairline, one link look, and one section scaffold repeated.

## The one-system rule

Use the system's classes and tokens (`assets/system.css` after `ide_frontend_install_kit`).
Never add a second grid, spacing scale, type scale, radius, button, card, hairline, fade
or link style. A value the system lacks becomes a **token**, never a one-off number in a rule.

## Base

```css
*{box-sizing:border-box} html,body{margin:0}
```
```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
```
- **Spacing scale** 4, 8, 12, 16, 24, 32, 48, 64, 96, 128 (`--s-1` … `--s-10`) for every
  margin, gap and padding. Heading to content is 48px (32 on a phone); cards sit 24px
  apart (12 on a phone).
- One height per card row and per tile kind across the page. Sections are H or 2H tall.
- **Skip link** is the first child of the header's `.wrap`:
  `<a class="skip-link" href="#top">Skip to content</a>` with `<main id="top">`, in the
  page's language.
- `<html lang>` is the page's language (from the brief, or its market).

## Rhythm tokens (on `:root`, desktop / under 640px)

| Token | Value | Use |
|---|---|---|
| `--nav` | 72 / 56 | the fixed header |
| `--padt` | 120 / 96 | a section's top padding (the h2 sits here) |
| `--padb` | 72 / 48 | a section's bottom padding (plus `--bar`) |
| `--gut` | 80 / 24 (place 120 from 1024) | the `.wrap`'s side margin: 1280 wide, 1200 on a place |
| `--hgap` | 48 / 40 | header to the hero's words |
| `--hpadb` | 64 / 24 | the hero's bottom padding |
| `--bar` | 0, or `calc(64px + env(safe-area-inset-bottom))` with the phone action bar | added to every bottom padding |

**Grid**: `.grid` is 12 columns with a 24px gap (12 under 640). A picture wall is its own
grid (`.wall`, gap 0 or 2px).

## Radius

`<html data-radius="sharp|soft|round">` sets `--r-lg` (cards, frames), `--r-md` (panels),
`--r-sm` (controls) and `--r-btn` (buttons):

| Family | Values | Dealt for |
|---|---|---|
| `sharp` | 4 / 6 / 8 | fintech, developer tools, gaming |
| `soft` | 8 / 12 / 20 | the default |
| `round` | 10 / 16 / 24 | consumer apps and products |
| place | `--r-lg:0; --r-md:0; --r-sm:2px; --r-btn:2px` | square photographs and cards, 2px buttons |

Software windows take one radius (12–20) with a 1px line. Nested radii follow: inner = outer − gap.

## Buttons

- Two classes only: `.btn.btn--primary` and `.btn.btn--secondary`. They're 44px high
  (48 on a place, in `data-buttons="block"` and in the phone bar), with a 16px label,
  24px side padding, at most two in a `.btn-row`, and full width on a phone. The nav's
  button is the same height.
- The look is **dealt once** on `<html data-buttons="solid|pill|tonal|arrow|block">`, and
  the markup never changes.
- **Exactly one filled button marks the main action in any view.** Every secondary takes
  one style. Text links use `.link`. `.btn--xl` appears once, in the type close.
- Never a slanted, gradient, ghost or shadowed button, and never a third style. Hover
  and press come from the motion layer (`appearance/03_motion_effects/01_motion_system.md`). Never set a
  `.btn`'s transform or transition in page CSS.
- The primary may carry the drawn arrow `svg.m-arrow` as its last child, where the look
  shows one. Use one arrow style per page.

## Tokens for a framework project

When the project uses Tailwind, CSS Modules or CSS-in-JS, carry the same tokens into its
config instead of linking `system.css`:
- Tailwind: `theme.extend.spacing` (the 10-step scale), `colors` from the palette tokens
  (`p-bg`, `p-ink`, `p-muted`, `p-accent`, `p-action`…), `borderRadius` (`lg/md/sm/btn`),
  `fontFamily.display/text/mono`, and `transitionTimingFunction.ease` = `cubic-bezier(.2,.8,.2,1)`.
- Define the CSS custom properties once (global stylesheet) and reference them in
  components, so that theming works.
- Name tokens by role, not appearance (`--p-action`, not `--blue`).

## In Friday

1. `ide_frontend_deal(kind, trade)` gives the palette, type pairing, radius, button look
   and the ready `<head>` block. Paste it after the viewport meta.
2. `ide_frontend_install_kit()` copies `assets/system.css` and the rest. Link them in the
   order the head block prints. Keep the `:root` `<style>` after the links.
3. Set `<html lang="…" data-radius="…" data-buttons="…" data-type="…" data-motion>`.

## Done when

- [ ] Tokens on `:root`, from the deal or the client's brand. No raw hex or px values
      outside tokens in page CSS.
- [ ] One radius family, one button pair, one link look, one card recipe.
- [ ] Spacing values are all on the scale. Skip link and `lang` are present.
