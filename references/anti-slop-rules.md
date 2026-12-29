# Anti-Slop & Anti-Timid-Skinning Rules (v2)

Read this file before writing CSS/HTML and whenever resolving findings from
`scripts/audit_slop.py` and `scripts/audit_contrast.py`.

Painting-inspired web UI fails in **two opposite ways**:
1. **Classic AI Slop**: Generic SaaS boilerplate (`#FFFFFF` + purple-blue gradient + pure black
   drop shadow + centered hero + 3 rounded icon cards + `Inter`).
2. **Timid Color-Only Skinning (The v1 Failure Mode)**: Stripping out all artwork, scale drama,
   texture, motifs, and interactivity until the page is just a bland beige or pale-green resume
   with thin `1px` rules and one colored button.

Both failure modes are banned and audited statically by `scripts/audit_slop.py`.

---

## 1. Failure Mode A — Timid Color-Only Skinning (CRITICAL in `editorial` Mode)

| Rule ID | Timid Anti-Pattern | Why It Fails Users | Required Fix |
| :--- | :--- | :--- | :--- |
| `SLOP-TIMID-DISPLAY` | Small/timid `<h1>` (`< 2.75rem` / `< 44px`, no responsive `clamp()`) with weak typographic contrast against body copy | Feels like a plain Word document or boilerplate resume instead of an art-directed editorial page | Use bold expressive display scale (`clamp(3rem, 7vw, 6.25rem)`) with tight line-height (`0.96–1.12`) and curated serif/Mincho/Songti pairing |
| `SLOP-TIMID-CRAFT` | Zero visual/artistic craft in `editorial` HTML (no artwork `<img>`, no inline `<svg>` motifs/seals, no `feTurbulence` materiality, and no atmospheric gradient layers) | Swapping 4 CSS color variables on plain horizontal rules does NOT capture a painting's visual language | Integrate the acquired painting via a hero plate + macro-cropped secondary detail plates (`overflow: hidden` + `scale(2.2–3.5)` / pre-cropped slices) + readability scrim, add subtle inline SVG `feTurbulence` surface grain, and craft 1–2 painting-derived inline `<svg>` motifs |
| `SLOP-TIMID-MOTION` | Completely static page with zero CSS `transition` / `@keyframes` and zero interactive affordances | Feels lifeless and flat compared to tactile editorial sites | Add scroll-linked reveals (`IntersectionObserver`), hover plate/light shifts, click-to-expand exhibition cards/drawers, and tactile press/copy feedback (respecting `prefers-reduced-motion`) |

### Concrete Before / After: Upgrading a Timid Color-Swapped Resume -> Art-Directed Editorial Page

- **BEFORE (Timid v1 Failure)**:
  - Plain pale gray-green background, centered/stacked single-column list, `28px` heading, thin `1px`
    horizontal borders, one solid green button (`复制邮箱`), zero artwork, zero texture, zero motifs,
    zero expandable depth. Could have been generated from *any* random hex palette.
- **AFTER (v2 Museum-Grade Editorial Composition)**:
  - **Hero**: Asymmetric `1.15fr / 1fr` editorial opening pairing oversized `clamp(3.2rem, 6.5vw, 5.8rem)`
    display typography + vertical CJK colophon cartouche + vermilion seal stamp on the left with a
    crisp woodblock-framed **cropped plate of the real downloaded painting** (`./assets/painting.jpg`)
    on the right, backed by a subtle bokashi atmospheric sky gradient and museum exhibition plaque.
  - **Materiality**: Subtle inline SVG `feTurbulence` washi/xuan paper texture (`opacity: 0.045`)
    and custom inline SVG wave-crest / mountain-ridge section dividers.
  - **Projects & Details**: Asymmetric exhibition layout with a secondary macro-cropped detail plate
    (`overflow: hidden` + `transform: scale(2.6)` focused on Mount Fuji or a mineral peak, or a
    pre-cropped detail slice—never repeating the full painting silhouette) and **click-to-expand
    project drawers** revealing architecture details, plus tactile hover plate shifts and
    copy-with-toast.
  - **Same WCAG AA Discipline**: Every body string still hits `>= 4.5:1`, accent fills stay `<= 5%`,
    and `@media print` collapses gracefully into a clean executive PDF.

---

## 2. Failure Mode B — Classic AI Slop (Checked in Both `editorial` & `app` Modes)

| Rule ID | Banned Pattern | Why It Screams "AI Slop" | Required Fix |
| :--- | :--- | :--- | :--- |
| `SLOP-GRADIENT` | Purple-blue / indigo-violet-cyan gradients (`#6366f1`, `#8b5cf6`, `#a855f7`, `#7c3aed` to blue/pink) | The #1 visual fingerprint of unedited AI-generated UIs | Replace with solid tinted `--color-canvas` / `--color-surface`, a subtle painting-harmonized bokashi wash, or Hopper's `<= 12%` warm amber focal glow |
| `SLOP-BLACK-SHADOW` | Pure black shadows (`rgba(0, 0, 0, ...)`, `rgb(0 0 0 / ...)`, `#000` in `box-shadow`) | Looks muddy on tinted light paper and disappears on dark petrol surfaces | Flat schools (Mondrian, Hokusai): `0px` blur hard offset in `--color-border` or none. Diffuse schools (Morandi, Song): inherit background hue in `oklch(... / 0.08–0.12)`. Hopper: stepped lightness + warm amber glow |
| `SLOP-DEFAULT-FONT` | `Inter`, `Roboto`, or `Arial` as primary `--font-body` or `--font-display` | Signals zero typographic intent | Use curated painting-aligned pairings (`Shippori Mincho` + `IBM Plex Sans`, `Noto Serif SC` + `Noto Sans SC`, `Fraunces` + `IBM Plex Sans`, `Space Grotesk` + `Plus Jakarta Sans`, `Instrument Serif` + `DM Sans`) |
| `SLOP-PURE-WHITE` | Pure `#FFFFFF` / `#fff` / `rgb(255,255,255)` as `body`/`html` or `--color-canvas` background | Blinding clinical glare; breaks paper/gesso warmth | Use tinted low-chroma neutral canvas (`oklch(0.945–0.960 0.010–0.020 H)`) or dark midnight canvas (`oklch(0.205 0.022 215)`) |
| `SLOP-PURE-BLACK-TEXT` | Pure `#000000` / `#000` for body text | Harsh halation against warm paper | Use tinted charcoal/indigo/umber/pine-soot ink (`oklch(0.19–0.29 0.006–0.062 H)`) |
| `SLOP-MISSING-FOCUS` | Interactive elements with `outline: none` and no `:focus-visible`, or stylesheet missing `:focus-visible` | Fails keyboard accessibility and looks unfinished | Define explicit `:focus-visible { outline: 2px solid var(--color-accent); outline-offset: 2px; }` |
| `SLOP-ACCENT-OVERUSE` | Applying `--color-accent` as solid background on `>= 6` structural selectors or `> 5%` viewport area | Turns a disciplined accent into a noisy banner wall | Limit solid `--color-accent` fills to the primary CTA, active indicators, and tiny seal/status stamps |
| `SLOP-HERO-3CARDS` | Centered hero (`text-align: center`) immediately followed by 3 equal rounded (`>= 12px`) icon cards | Most overused AI landing-page template | Use asymmetric 2-column hero + movement-true layout (Section 4) |

---

## 3. Curated Artwork & Materiality Craft (Ban Kitsch, Not Art!)

- **ENCOURAGED (Museum-Grade Craft)**:
  - Art-directed hero plates and genuinely distinct macro-cropped secondary detail plates
    (`overflow: hidden` + `transform: scale(2.2–3.5)` with distinct `transform-origin`, or
    pre-cropped detail slices) inside structured frames with accurate exhibition plaques.
  - Atmospheric hero backdrops with a **tinted readability scrim** guaranteeing `>= 4.5:1` contrast
    for every overlapping character.
  - Subtle inline SVG `feTurbulence` paper/washi/linen grain (`opacity: 0.03–0.06`, `pointer-events: none`).
  - 1–2 restrained inline SVG motifs extracted directly from the painting's geometry.
- **STILL BANNED (Kitsch & Legibility Killers)**:
  - Raw, unmasked busy painting JPEGs stretched behind unstyled body paragraphs.
  - Fake 3D gilded museum picture frames, heavy parchment-burn edge PNGs, or noisy clipart borders.
  - Illegible calligraphic/script fonts for body copy, navigation, or form labels.
  - Leaking prompt directives or preset names into product headings (no *"Hokusai Portfolio"*).

---

## 4. Fixed Pattern Replacements ("Instead of X -> Build Y")

| When the Page Needs... | NEVER Build (Slop or Timid Default) | BUILD INSTEAD (Atelier v2 Grammar) |
| :--- | :--- | :--- |
| **Hero section** | Centered `<h1>` + glowing pill + purple blob **OR** plain flat 28px name above a thin gray line | Asymmetric `7fr / 5fr` editorial opening: oversized display title + vertical colophon/seal + crisp CTA paired with an art-directed cropped painting plate & exhibition plaque |
| **3+ item project/feature list** | 3 equal rounded cards (`16px` radius) with icon circles **OR** flat unstyled bullet list | Interactive expandable exhibition ledger (`01 / 02 / 03`), Mondrian `2fr 1fr 1fr` shared-border grid, or dominant artwork plate (`55%`) paired with stacked interactive drawers (`45%`) |
| **Philosophy / quote band** | Plain gray blockquote box | Asymmetric editorial interlude pairing a secondary zoomed detail crop of the painting with oversized serif pull-quote and museum margin notes |
| **Dashboard KPIs (`app` mode)** | 4 identical rounded cards with huge pastel icons and black shadows | Single horizontal metric strip with `1px` vertical hairlines, `tabular-nums` figures, and temperature-harmonized semantic deltas |

---

## 5. Real Pitfalls (`Problem -> Cause -> Fix`)

1. **Muted Text Fails on Secondary Surfaces**: `--color-ink-muted` passes on `--color-canvas` but
   drops below `4.5:1` on `--color-surface`. **Fix**: Always annotate `/* audit: --color-ink-muted on --color-surface */`
   and darken `L <= 0.48` (light) or lighten `L >= 0.74` (dark).
2. **Text Over Artwork Drops Contrast**: White or dark text placed directly on a detailed painting
   becomes unreadable over foam/clouds/highlights. **Fix**: Always place overlapping text inside a
   tinted glass/paper scrim or opaque exhibition plaque verified at `>= 4.5:1`.
3. **Flat-Color Outlines + Blur Shadows**: Leaving `shadow-lg` on Hokusai or Mondrian plates makes
   them look muddy. **Fix**: Use crisp hard-offset `3px 3px 0 var(--color-border)` (Hokusai) or
   `none` (Mondrian).
4. **Heavy Display Serifs in `app` Tables**: Restrict high-contrast serifs to headings `>= 22px`;
   follow `references/app-adaptation.md` for dense UI controls.
