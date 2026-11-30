# Performance budget

> **Step 14.2 (compulsory for: all project types)** · workflow / build and verify · Load: when adding images, fonts, scripts or effects, and before the gate · Source: `source/perf.md` (taste-skill, MIT)

**Senior practice.** Performance is a budget agreed before the build and checked on every change,
not a tuning pass at the end. Seniors set limits for bytes, requests, fonts, images and main-thread
time. They reserve space for everything that loads late, so nothing shifts, and they measure the
real page, not their intentions. A beautiful page that janks or shifts reads as amateur.

## The budget (WARN / FAIL)

| Check | WARN above | FAIL above |
|---|---|---|
| Transfer (text gzipped) | 1500 KiB | 3000 KiB |
| Images total / largest single image | 1200 / 350 KiB | 2400 / 700 KiB |
| JS parsed / CSS | 450 / 120 KiB | 900 / 250 KiB |
| Requests | 60 | 110 |
| Font families / files / bytes | 2 / 4 / 160 KiB | 3 / 6 / 320 KiB |
| `<img>` without width and height (or aspect-ratio) | 1–3 | 4 or more |
| `<img>` below the fold and not lazy | 1–3 | 4 or more |
| Oversized images (natural over 2.2x the shown width) | 1–3 | 4 or more |
| Photos as CSS backgrounds below the fold (can't be lazy) | 1–3 | 4 or more |
| WebGL contexts live | | 4 (hard cap) |
| WebGL contexts made over the whole scroll | 12 | 24 |
| Long tasks / blocking time | 8 / 1.5 s | 20 / 4 s |
| FCP / LCP | 2.5 / 4.5 s | 4.5 / 8 s |
| Layout shift (CLS) | 0.1 | 0.25 |
| Effect or component module loaded but never mounted | 1–2 | 3 or more |
| Broken request, sideways overflow | | any |

**Every visual renders.** A visual that shows only its ground (a blank canvas, a photograph that
never loaded, a reveal that never fired) is a fault at every width.

## Usual fixes

- **WebGL (tech only; 0 contexts on kind other)**: at most 4 live contexts, each with a poster first,
  mounted lazily. **Draw still grounds once**, keep them as a picture, and release the context.
- **Fonts**: at most four files. Preload the regular and display weights, use
  `font-display: swap`, and request only the weights you use (the deal's font link does this).
- **Images**: AVIF or WebP through `srcset` at 2x the shown width, never more. Keep the hero under
  400 KiB and other photographs under 250 KiB. The hero is eager with `fetchpriority="high"`; every
  other image is `loading="lazy" decoding="async"` with width and height.
- **No shift (CLS under 0.1)**: reserve space for images, the nav and counters. Animate transform
  and opacity (and colours) only, never height, padding or layout.
- **Scripts**: deferred modules, no scroll listeners (except a moment's passive read), and no layout
  reads in move handlers. No entry gate or loader. Kind other loads no animation library and no WebGL.
  Import only the modules the page uses.
- A page may set `document.documentElement.dataset.ready = '1'` when its first screen is built.

## For framework apps

The same budget applies to the initial route. On top of that:
- code-split by route;
- lazy-load heavy widgets (charts, editors, maps);
- don't ship a second CSS framework or icon font;
- tree-shake icon imports;
- virtualise long lists;
- memoise expensive renders;
- debounce input-driven fetches;
- keep the main bundle under the JS row above.

## In Friday

- `ide_frontend_check_page(path, kind)` flags `img-size`, `img-lazy`, `photo-weight` (local images
  over 400 KiB), banned font families and animation libraries on kind other.
- Weigh the build with `ide_run_terminal_command`, for example `du -ch assets/photos/*` for images,
  the size of your own JS and CSS, and the number of font files in the head.
- When the user's machine has Node and Chrome, a Lighthouse run gives LCP, CLS and TBT:
  `npx lighthouse <url> --only-categories=performance --form-factor=desktop`. Otherwise list the
  timing as not measured in the report.

## Done when

- [ ] No `img-size`, `img-lazy` or `photo-weight` FAIL. Fonts at 4 files or fewer. Kit files not duplicated.
- [ ] Bytes within the WARN column, or the overage explained in the report.
- [ ] No layout shift from images, fonts or late UI. WebGL within the cap (tech).
