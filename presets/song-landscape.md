# Preset: Northern Song Landscape — Fan Kuan / Ink-Wash Aesthetics (宋代山水)

## Design Thesis
Northern Song monumental landscapes (such as Fan Kuan's *Travelers Among Mountains and Streams*,
《溪山行旅图》) achieve clarity through *liúbái* (留白, purposeful void), layered ink washes from
deep pine-soot black to misty gray, and a single tiny cinnabar collector's seal. Compiled into UI,
this creates the gold-standard reading and knowledge workspace for Chinese and bilingual products:
`40%+` negative space, xuan-paper celadon-ivory warmth, hairline divisions, and zero card clutter.

---

## OKLCH Color System & Verified Contrast

All tokens sit inside the sRGB gamut and pass WCAG 2.1 AA (APCA guidance: body `Lc >= 94`, muted
`Lc >= 64`, accent button `Lc >= 72`).

| Token | OKLCH Value | Hex Fallback | Role | Verified Contrast |
| :--- | :--- | :--- | :--- | :--- |
| `--color-canvas` | `oklch(0.955 0.012 102)` | `#F1F1E8` | Aged xuan-paper (宣纸) pale celadon-ivory canvas | Base |
| `--color-surface` | `oklch(0.922 0.014 105)` | `#E6E6DB` | Silk-scroll mist secondary pane / TOC rail | Base surface |
| `--color-surface-alt` | `oklch(0.972 0.009 100)` | `#F7F6EF` | Bright paper popover / search input well | Elevated surface |
| `--color-ink` | `oklch(0.250 0.012 115)` | `#21221C` | Pine-soot sumi ink (松烟墨) primary text | `14.02:1` on canvas / `12.70:1` on surface |
| `--color-ink-muted` | `oklch(0.470 0.014 110)` | `#5B5C53` | Diluted ink wash (淡墨) marginalia & captions | `5.98:1` on canvas / `5.41:1` on surface |
| `--color-border` | `oklch(0.810 0.016 104)` | `#C2C2B6` | Faint ink-wash hairline rule | Quiet structural rule |
| `--color-accent` | `oklch(0.490 0.145 29)` | `#A3362C` | Cinnabar seal paste (朱砂印泥) primary CTA & active mark | `5.92:1` on canvas |
| `--color-accent-ink` | `oklch(0.965 0.010 100)` | `#F5F4EC` | Xuan-paper ivory ink on cinnabar seal | `6.09:1` on accent |
| `--color-accent-celadon` | `oklch(0.460 0.058 168)` | `#356352` | Ru-ware celadon (青瓷) secondary calm link/tag | `6.43:1` on canvas |
| `--color-success` | `oklch(0.450 0.072 158)` | `#2E6146` | Mineral malachite-pine success | `6.30:1` on canvas |
| `--color-warning` | `oklch(0.490 0.095 76)` | `#7F5813` | Gamboge mineral ochre (藤黄) warning | `5.59:1` on canvas |
| `--color-danger` | `oklch(0.480 0.145 29)` | `#9F3329` | Deep cinnabar error | `6.18:1` on canvas |
| `--color-info` | `oklch(0.440 0.065 232)` | `#285970` | Mineral azurite (石青) informational state | `6.72:1` on canvas |

### Concrete Area Budget
- **76–82%** `--color-canvas` + `--color-surface` (generous xuan-paper *liúbái* negative space)
- **14–18%** `--color-ink` + `--color-ink-muted` (layered ink typography and quiet marginalia)
- **2–4%** `--color-border` (single hairline rules—avoid boxed grids)
- **<= 3%** `--color-accent` (cinnabar seal CTA, current-section vertical tick, small stamp badge)

---

## Ready-to-Copy Tokens

### CSS Custom Properties (`tokens.css`)
```css
:root {
  /* Palette — Northern Song Landscape / Ink-Wash (宋代山水) */
  /* audit: --color-ink on --color-canvas */
  /* audit: --color-ink on --color-surface */
  /* audit: --color-ink-muted on --color-canvas */
  /* audit: --color-ink-muted on --color-surface */
  /* audit: --color-accent-ink on --color-accent */
  /* audit: --color-accent-celadon on --color-canvas */
  /* audit: --color-success on --color-canvas */
  /* audit: --color-danger on --color-canvas */
  --color-canvas: #F1F1E8;
  --color-canvas: oklch(0.955 0.012 102);
  --color-surface: #E6E6DB;
  --color-surface: oklch(0.922 0.014 105);
  --color-surface-alt: #F7F6EF;
  --color-surface-alt: oklch(0.972 0.009 100);
  --color-ink: #21221C;
  --color-ink: oklch(0.250 0.012 115);
  --color-ink-muted: #5B5C53;
  --color-ink-muted: oklch(0.470 0.014 110);
  --color-border: #C2C2B6;
  --color-border: oklch(0.810 0.016 104);
  --color-accent: #A3362C;
  --color-accent: oklch(0.490 0.145 29);
  --color-accent-ink: #F5F4EC;
  --color-accent-ink: oklch(0.965 0.010 100);
  --color-accent-celadon: #356352;
  --color-accent-celadon: oklch(0.460 0.058 168);
  --color-success: #2E6146;
  --color-success: oklch(0.450 0.072 158);
  --color-warning: #7F5813;
  --color-warning: oklch(0.490 0.095 76);
  --color-danger: #9F3329;
  --color-danger: oklch(0.480 0.145 29);
  --color-info: #285970;
  --color-info: oklch(0.440 0.065 232);

  /* Ink-Wash Geometry & Whisper Elevation */
  --radius-sm: 2px;
  --radius-md: 4px;
  --radius-lg: 6px;
  --shadow-mist: 0 8px 24px -10px oklch(0.25 0.012 115 / 0.10);

  /* Typography — Optimized for CJK + Latin Harmony */
  --font-display: "Noto Serif SC", "Source Han Serif SC", "Songti SC", "Newsreader", Georgia, serif;
  --font-body: "Noto Sans SC", "PingFang SC", "Hiragino Sans GB", "Source Sans 3", system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, SFMono-Regular, Menlo, monospace;

  /* Motion — Slow Ink Diffusion */
  --ease-atelier: cubic-bezier(0.22, 1, 0.36, 1);
  --dur-fast: 160ms;
  --dur-base: 280ms;
}
```

### Tailwind v4 `@theme`
```css
@import "tailwindcss";

@theme {
  --color-canvas: oklch(0.955 0.012 102);
  --color-surface: oklch(0.922 0.014 105);
  --color-surface-alt: oklch(0.972 0.009 100);
  --color-ink: oklch(0.250 0.012 115);
  --color-ink-muted: oklch(0.470 0.014 110);
  --color-border: oklch(0.810 0.016 104);
  --color-accent: oklch(0.490 0.145 29);
  --color-accent-ink: oklch(0.965 0.010 100);
  --color-accent-celadon: oklch(0.460 0.058 168);
  --color-success: oklch(0.450 0.072 158);
  --color-warning: oklch(0.490 0.095 76);
  --color-danger: oklch(0.480 0.145 29);
  --color-info: oklch(0.440 0.065 232);

  --font-display: "Noto Serif SC", "Songti SC", "Newsreader", Georgia, serif;
  --font-sans: "Noto Sans SC", "PingFang SC", "Source Sans 3", system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, monospace;
  --radius-sm: 2px;
  --radius-md: 4px;
  --radius-lg: 6px;
}
```

---

## Layout Primitives
- **40%+ Negative Space (*Liúbái* / 留白) Asymmetric Scroll**: Place a focused `62–68ch` reading column offset slightly from center, flanked by a quiet `200–240px` marginalia/TOC column (`--color-ink-muted`) and generous open margin on the opposite side.
- **Ruled Catalog Instead of Cards**: Replace 3 rounded feature cards with a clean horizontal-rule index (`border-top: 1px solid var(--color-border)`) where each entry has a small index numeral, title, and concise summary separated by airy vertical padding (`20–28px`).
- **Cinnabar Seal Punctuation**: Use a `2px` vertical cinnabar bar for the active TOC item or a crisp `2px`-radius cinnabar stamp for the primary CTA—never loud banner blocks.

## Radius, Border, Shadow & Motion Grammar
- **Radius**: Subtle scroll-edge softness (`2px–4px`, max `6px` for popovers).
- **Borders**: Hairline `1px solid var(--color-border)` horizontal rules only; avoid enclosing every element in 4-sided boxes.
- **Shadows (Diffuse School)**: Almost none on the page surface—use `--shadow-mist` (ink-tinted `oklch(0.25 0.012 115 / 0.10)`, never pure black) strictly for floating command palettes or dropdowns.
- **Motion**: Quiet, water-calm fade/opacity shifts (`240–280ms`). No bounce or aggressive hover scaling.

## Typography Pairing
- **Display**: `Noto Serif SC` / `Songti SC` paired with `Newsreader` for Latin (`400–600`, generous `1.28` line-height for CJK titles, `0.02em` letter-spacing on Chinese headings).
- **Body**: `Noto Sans SC` / `PingFang SC` paired with `Source Sans 3` (`16px`, `1.75–1.85` line-height for Chinese long-form reading, `1.65` for English).
- **Metadata / Dates**: `IBM Plex Mono` (`0.8125rem`, `tabular-nums`).

## Editorial vs. App Adjustments
- **Editorial**: Preserve `40%+` open canvas margins, Songti/Noto Serif display titles, generous `72–96px` section breaks, optional vertical-tag metadata accent (sparingly, never forcing vertical body text).
- **App (`references/app-adaptation.md`)**: Compress outer margins to `24–32px` while keeping open reading whitespace inside notes/documents; use `Noto Sans SC` / `Source Sans 3` `500–600` for navigation and toolbar controls; use `--color-surface` for the collapsible sidebar and `--color-surface-alt` with a clearer border (`oklch(0.68 0.016 104)`) for inputs; enforce `2px solid var(--color-accent)` `:focus-visible`.

## Art-Directed Artwork Cropping
- **Reference Artwork**: Acquire a high-resolution (`>= 800px` wide preferred), watermark-free public-domain image of *A Thousand Li of Rivers and Mountains* (《千里江山图》, Wang Ximeng) or *Travelers Among Mountains and Streams* (《溪山行旅图》, Fan Kuan — e.g. National Palace Museum Open Data or Wikimedia Commons) using your native web/download tools, save locally to `./assets/painting.<ext>`, record attribution, and visually inspect it.
- **Panoramic Scroll Band**: Handscroll paintings have wide aspect ratios (`3:1` to `5:1`). Showcase `./assets/painting.jpg` as a matted horizontal scroll plate (`aspect-ratio: 16 / 5` or `21 / 6`, `border: 1px solid var(--color-border)`, `padding: 10px`, `background: var(--color-surface-alt)`) with `object-fit: cover; object-position: 18% 45%;` framing the towering mineral peak and misty river valley, paired with a museum colophon plaque (`SCROLL DETAIL · MINERAL ON SILK`).
- **Secondary Macro Detail / Hero Atmospheric Mist Crop**: Never repeat the full scroll silhouette across multiple plates via timid `object-position` tweaks alone. For any secondary detail plate or upper-right hero mist accent, use high-magnification zoom inside `overflow: hidden` (`transform: scale(2.5)` to `scale(3.4)` with a distinct `transform-origin`, isolating a distant misty peak, mineral brushwork strip, or quiet river horizon)—or a pre-cropped detail slice—behind a generous xuan-paper fade mask (`mask-image: linear-gradient(to left, black 35%, transparent 100%)` + tinted scrim) while preserving `40%+` quiet *liúbái* around typography.

## Surface & Materiality SVG
- **Aged Xuan-Paper / Silk Grain**: Apply an inline SVG `feTurbulence` (`baseFrequency="0.62"`, `numOctaves="3"`, `opacity: 0.045`, `mix-blend-mode: multiply`, `pointer-events: none`) so wide negative space feels warm and fibrous like museum paper, never sterile beige.
- **Ink-Wash Mist Edge**: Soften section transitions with a whisper-faint `linear-gradient(180deg, oklch(0.922 0.014 105 / 0.45), transparent)` horizon wash.

## Signature SVG Motifs
1. **Layered Mountain-Ridge Horizon Divider**: Minimal `viewBox="0 0 240 24"` inline `<svg>` tracing two delicate overlapping ink/celadon ridge curves separating major chapters.
2. **Carved Cinnabar Collector's Seal (`朱文印`)**: A `26x26` inline `<svg>` square stamp in `--color-accent` (`#A3362C`) with crisp inner seal border next to the author's name or colophon.

## Kinetic Choreography
- **Slow Ink Diffusion**: `IntersectionObserver` gently unveils chapters (`translateY(14px) -> 0`, `680ms var(--ease-atelier)`); hovering the panoramic scroll plate softly pans `object-position` horizontally (`18% -> 28%`, `900ms ease`) as if unrolling a handscroll; links draw a hairline celadon/cinnabar brush underline (`scaleX(0 -> 1)`).

## Do / Don't
- **Do** let empty xuan-paper canvas (`40%+` *liúbái*) and matted scroll plates carry the visual calm—remove unnecessary card boxes.
- **Do** tune CJK line-height (`1.75+`) and measure (`32–38` Chinese characters per line) for effortless reading.
- **Don't** plaster raw unmasked landscape JPEGs behind dense text paragraphs, use bamboo clipart, or set body copy in illegible calligraphic brush fonts.
- **Don't** overuse cinnabar red (`<= 3%` area)—a Song scroll has one or two collector seals, not red headings everywhere.

## Provenance Card Text
> **Inspired by Northern Song Landscape Painting (宋代山水)** — xuan-paper warmth, `40%+` *liúbái* negative space, pine-soot ink hierarchy, and a single cinnabar seal.
