# Preset: Piet Mondrian — *Composition with Red, Yellow, and Blue* (1930)

## Design Thesis
Mondrian's Neoplasticism proves that visual authority comes from asymmetric proportion and razor-sharp
black structural lines—not rounded cards or blurry shadows. Compiled into UI, it directly cures
"rounded-card disease": zero border-radius, visible `1px–2px` charcoal gridlines framing warm gesso
planes, and disciplined primary-color accents strictly capped at `<= 5%` of the viewport.

---

## OKLCH Color System & Verified Contrast

All tokens sit inside the sRGB gamut and pass WCAG 2.1 AA (APCA guidance: body `Lc >= 98`, muted
`Lc >= 75`, accent button `Lc >= 68`).

| Token | OKLCH Value | Hex Fallback | Role | Verified Contrast |
| :--- | :--- | :--- | :--- | :--- |
| `--color-canvas` | `oklch(0.955 0.010 88)` | `#F3F0E9` | Warm off-white oil-gesso canvas (never `#FFFFFF`) | Base |
| `--color-surface` | `oklch(0.915 0.012 85)` | `#E7E2DA` | Architectural stone-putty secondary grid cell | Base surface |
| `--color-surface-alt` | `oklch(0.975 0.008 90)` | `#F9F7F1` | Bright gesso input & highlighted reading cell | Elevated surface |
| `--color-ink` | `oklch(0.190 0.006 85)` | `#151411` | Warm lampblack charcoal primary ink (never `#000000`) | `16.20:1` on canvas / `14.35:1` on surface |
| `--color-ink-muted` | `oklch(0.420 0.008 85)` | `#4F4D48` | Architectural graphite metadata & captions | `7.42:1` on canvas / `6.58:1` on surface |
| `--color-border` | `oklch(0.210 0.006 85)` | `#1A1815` | Structural De Stijl gridlines (`1px` app / `2px` editorial) | `15.42:1` on canvas |
| `--color-accent` | `oklch(0.510 0.190 28)` | `#BA1F1C` | Cadmium red primary CTA & active marker | `5.56:1` on canvas |
| `--color-accent-ink` | `oklch(0.970 0.008 88)` | `#F7F5EF` | Gesso white ink on red/blue primary blocks | `5.81:1` on accent |
| `--color-accent-blue` | `oklch(0.420 0.132 258)` | `#164A93` | Cobalt blue secondary accent (links, active tab) | `7.54:1` on canvas |
| `--color-accent-yellow` | `oklch(0.840 0.158 92)` | `#EFC634` | Cadmium yellow highlight tag (MUST use `--color-ink` text) | `11.55:1` with `--color-ink` |
| `--color-success` | `oklch(0.450 0.100 152)` | `#1F6538` | Architectural viridian green | `6.22:1` on canvas |
| `--color-warning` | `oklch(0.500 0.102 76)` | `#845A08` | Deep ochre text-safe warning | `5.36:1` on canvas |
| `--color-danger` | `oklch(0.500 0.185 28)` | `#B51F1C` | Crimson error state | `5.79:1` on canvas |
| `--color-info` | `oklch(0.420 0.132 258)` | `#164A93` | De Stijl cobalt informational state | `7.54:1` on canvas |

### Concrete Area Budget
- **72–78%** `--color-canvas` + `--color-surface-alt` (bright and warm gesso planes)
- **12–16%** `--color-surface` + `--color-ink` + `--color-border` (stone cells, crisp text, structural black lines)
- **<= 5%** `--color-accent` + `--color-accent-blue` + `--color-accent-yellow` combined (never let primary colors turn into a toy-block checkerboard)

---

## Ready-to-Copy Tokens

### CSS Custom Properties (`tokens.css`)
```css
:root {
  /* Palette — Piet Mondrian, Composition with Red, Yellow, and Blue (1930) */
  /* audit: --color-ink on --color-canvas */
  /* audit: --color-ink on --color-surface */
  /* audit: --color-ink-muted on --color-canvas */
  /* audit: --color-ink-muted on --color-surface */
  /* audit: --color-accent-ink on --color-accent */
  /* audit: --color-accent-ink on --color-accent-blue */
  /* audit: --color-ink on --color-accent-yellow */
  /* audit: --color-success on --color-canvas */
  /* audit: --color-danger on --color-canvas */
  --color-canvas: #F3F0E9;
  --color-canvas: oklch(0.955 0.010 88);
  --color-surface: #E7E2DA;
  --color-surface: oklch(0.915 0.012 85);
  --color-surface-alt: #F9F7F1;
  --color-surface-alt: oklch(0.975 0.008 90);
  --color-ink: #151411;
  --color-ink: oklch(0.190 0.006 85);
  --color-ink-muted: #4F4D48;
  --color-ink-muted: oklch(0.420 0.008 85);
  --color-border: #1A1815;
  --color-border: oklch(0.210 0.006 85);
  --color-accent: #BA1F1C;
  --color-accent: oklch(0.510 0.190 28);
  --color-accent-ink: #F7F5EF;
  --color-accent-ink: oklch(0.970 0.008 88);
  --color-accent-blue: #164A93;
  --color-accent-blue: oklch(0.420 0.132 258);
  --color-accent-yellow: #EFC634;
  --color-accent-yellow: oklch(0.840 0.158 92);
  --color-success: #1F6538;
  --color-success: oklch(0.450 0.100 152);
  --color-warning: #845A08;
  --color-warning: oklch(0.500 0.102 76);
  --color-danger: #B51F1C;
  --color-danger: oklch(0.500 0.185 28);
  --color-info: #164A93;
  --color-info: oklch(0.420 0.132 258);

  /* De Stijl Geometry — Zero Radius, Zero Blur Shadow */
  --radius-sm: 0px;
  --radius-md: 0px;
  --radius-lg: 0px;
  --grid-rule: 2px solid var(--color-border);
  --grid-rule-app: 1px solid var(--color-border);
  --shadow-press: 2px 2px 0 var(--color-border);

  /* Typography */
  --font-display: "Space Grotesk", "Helvetica Neue", Helvetica, sans-serif;
  --font-body: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;

  /* Motion — Crisp Mechanical Snap */
  --ease-atelier: cubic-bezier(0.2, 0, 0, 1);
  --dur-fast: 90ms;
  --dur-base: 150ms;
}
```

### Tailwind v4 `@theme`
```css
@import "tailwindcss";

@theme {
  --color-canvas: oklch(0.955 0.010 88);
  --color-surface: oklch(0.915 0.012 85);
  --color-surface-alt: oklch(0.975 0.008 90);
  --color-ink: oklch(0.190 0.006 85);
  --color-ink-muted: oklch(0.420 0.008 85);
  --color-border: oklch(0.210 0.006 85);
  --color-accent: oklch(0.510 0.190 28);
  --color-accent-ink: oklch(0.970 0.008 88);
  --color-accent-blue: oklch(0.420 0.132 258);
  --color-accent-yellow: oklch(0.840 0.158 92);
  --color-success: oklch(0.450 0.100 152);
  --color-warning: oklch(0.500 0.102 76);
  --color-danger: oklch(0.500 0.185 28);
  --color-info: oklch(0.420 0.132 258);

  --font-display: "Space Grotesk", sans-serif;
  --font-sans: "Plus Jakarta Sans", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;
  --radius-sm: 0px;
  --radius-md: 0px;
  --radius-lg: 0px;
}
```

---

## Layout Primitives
- **Asymmetric Structural Grid (`7fr / 5fr` or `3fr / 7fr / 2fr`)**: Every major region shares continuous outer and inner `1px–2px` solid gridlines (use `gap: 0` with collapsing `border-right`/`border-bottom`, or `background: var(--color-border); gap: 1px` CSS Grid!).
- **No Floating Cards**: Replace 3 equal floating rounded cards with an asymmetric split band (`2fr 1fr 1fr` or `5fr 3fr`) where each cell sits flush inside the structural frame.
- **Anchored Primary Corner**: Place the single red primary CTA or a slim `6px` cobalt indicator bar at a grid intersection, echoing Mondrian's asymmetric color anchors.

## Radius, Border, Shadow & Motion Grammar
- **Radius**: Strictly `0px` everywhere (buttons, inputs, panels, tags, modals).
- **Borders**: `2px solid var(--color-border)` on outer editorial frames; `1px solid var(--color-border)` on internal rules and all `app` views.
- **Shadows**: **Ban all blur shadows** (`box-shadow` blur radius must be `0`). Interactive buttons may use a crisp `2px 2px 0 var(--color-border)` offset that collapses to `0 0` on `:active`.
- **Motion**: Fast, mechanical planar shifts (`90–150ms`, zero bounce, zero fade-blur).

## Typography Pairing
- **Display**: `Space Grotesk` (`600–700`, tight `-0.03em` tracking, uppercase micro-labels in `0.75rem` with `0.08em` tracking).
- **Body**: `Plus Jakarta Sans` (`400–500`, `15–16px`, `1.55` line-height).
- **Code / Index Numbers**: `JetBrains Mono` (`tabular-nums`, used for cell indices like `01 / 02 / 03` and docs endpoints).

## Editorial vs. App Adjustments
- **Editorial**: `2px` structural black gridlines, bold asymmetric 2:1 hero cells, subtle yellow or blue corner index squares (`24px`).
- **App (`references/app-adaptation.md`)**: Thin gridlines down to `1px` and soften secondary inner table hairlines to `oklch(0.76 0.010 85)` so dense tables remain calm; keep `0px` radius; restrict cadmium red strictly to primary action or danger, using cobalt blue for active navigation state; enforce crisp `2px solid var(--color-accent-blue)` `:focus-visible` outline.

## Art-Directed Artwork Cropping
- **Reference Artwork**: Acquire a high-resolution (`>= 800px` wide preferred), watermark-free public-domain image of *Composition with Red, Yellow, and Blue* (Piet Mondrian, 1930 — e.g. Wikimedia Commons or open museum archive) using your native web/download tools, save locally to `./assets/painting.<ext>`, record attribution, and visually inspect it.
- **Flush Grid Plate**: Embed `./assets/painting.jpg` flush inside one dedicated asymmetric grid cell (`border-radius: 0; border-left: 2px solid var(--color-border)`) with `object-fit: cover; object-position: 50% 50%;` and a stark typographic index plaque (`FIG. 01 · NEOPLASTIC STUDY`) in a crisp `1px` bottom bar.
- **Secondary Detail Strip**: Never repeat the full recognizable grid composition via timid `object-position` alone. Wrap the image in `overflow: hidden` (`height: 120px`) with high-magnification zoom (`transform: scale(2.8); transform-origin: 28% 72%;`) or use a pre-cropped detail slice to isolate a single charcoal-line intersection and oil-gesso brushwork texture as a graphic architectural band separating major editorial sections.

## Surface & Materiality SVG
- **Matte Oil-Gesso Grain**: Apply an ultra-fine inline SVG `feTurbulence` (`baseFrequency="0.90 0.45"`, `numOctaves="2"`, `opacity: 0.032`, `mix-blend-mode: multiply`, `pointer-events: none`) so gesso cells carry subtle canvas tooth without softening Mondrian's razor-sharp lines.

## Signature SVG Motifs
1. **De Stijl Intersection Anchor**: A `28x28` inline `<svg>` crosshair dividing four asymmetric rectangles with one tiny cadmium-red (`--color-accent`) corner square for section headers.
2. **Orthogonal Index Ruler**: Minimal horizontal `<svg>` tick bar (`0px` caps) marking catalog sections (`01`, `02`, `03`).

## Kinetic Choreography
- **Mechanical Planar Snap**: Zero bounce or float—buttons depress `(2px, 2px)` collapsing `--shadow-press` in `90ms`; expandable grid drawers open with crisp hairline reveal (`150ms cubic-bezier(0.2, 0, 0, 1)`); hovered links swap crisp `2px` underline rules instantaneously.

## Do / Don't
- **Do** use shared-border CSS Grids (`gap: 1px` on `--color-border` background) for razor-clean architectural alignment.
- **Do** keep `80%+` of grid cells neutral (`--color-canvas` or `--color-surface`) so the single red CTA and artwork plate command instant attention.
- **Don't** color-fill half the layout with red, yellow, and blue blocks—that creates kindergarten kitsch, not De Stijl.
- **Don't** add `border-radius: 12px` or soft blur drop shadows to Mondrian cells.

## Provenance Card Text
> **Inspired by Piet Mondrian's *Composition with Red, Yellow, and Blue* (1930)** — asymmetric hairline grids, zero-radius geometry, and disciplined primary accents.
