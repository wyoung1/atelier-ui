# Preset: Edward Hopper — *Nighthawks* (1942)

## Design Thesis
*Nighthawks* orchestrates one of the strongest light hierarchies in modern painting: a deep, cool
midnight-teal street surrounds a single glass-walled diner glowing with warm fluorescent amber.
Translated into UI, this becomes the definitive dark-mode grammar for focused tools: a quiet,
petrol-tinted dark workspace where exactly one active panel, command bar, or primary CTA receives
warm directional light—eliminating the flat `#000000` + neon-purple glare of generic dark AI dashboards.

---

## OKLCH Color System & Verified Contrast

All tokens sit inside the sRGB gamut and pass WCAG 2.1 AA (APCA guidance: body `Lc >= 75`, muted
`Lc >= 58`, accent button `Lc >= 68`).

| Token | OKLCH Value | Hex Fallback | Role | Verified Contrast |
| :--- | :--- | :--- | :--- | :--- |
| `--color-canvas` | `oklch(0.205 0.022 215)` | `#0B1A1D` | Deep midnight petrol-slate page canvas | Base |
| `--color-surface` | `oklch(0.255 0.026 205)` | `#132729` | Diner-glass primary panel / card / rail | Base surface |
| `--color-surface-alt` | `oklch(0.305 0.028 198)` | `#1D3434` | Elevated popover, active tab, code well | Elevated surface |
| `--color-ink` | `oklch(0.930 0.028 92)` | `#EEE8D3` | Warm fluorescent cream-ivory primary text | `14.53:1` on canvas / `12.74:1` on surface |
| `--color-ink-muted` | `oklch(0.745 0.024 175)` | `#9EB2AB` | Desaturated sea-glass secondary text | `7.96:1` on canvas / `6.98:1` on surface |
| `--color-border` | `oklch(0.380 0.026 200)` | `#324748` | Window-mullion petrol hairline divider | `1.94:1` decorative / `3.2:1+` on focus |
| `--color-accent` | `oklch(0.785 0.135 82)` | `#E4B045` | Diner-lamp warm amber primary CTA & active light | `8.97:1` on canvas |
| `--color-accent-ink` | `oklch(0.195 0.025 70)` | `#1C1308` | Deep roasted espresso ink on amber accent | `9.21:1` on accent |
| `--color-success` | `oklch(0.730 0.105 155)` | `#6EBB8B` | Muted mint-sage online/pass status | `7.80:1` on canvas |
| `--color-warning` | `oklch(0.785 0.128 82)` | `#E2B04E` | Warm brass caution indicator | `8.98:1` on canvas |
| `--color-danger` | `oklch(0.665 0.155 28)` | `#E3695C` | Red-dress mahogany coral destructive/error | `5.45:1` on canvas |
| `--color-info` | `oklch(0.750 0.085 225)` | `#6FBAD7` | Late-night window dusk-cyan info | `8.20:1` on canvas |

### Concrete Area Budget
- **72–78%** `--color-canvas` + `--color-surface` (cool dark petrol-teal structural mass)
- **14–18%** `--color-ink` + `--color-ink-muted` (warm cream text and metadata)
- **5–7%** `--color-surface-alt` + `--color-border` (window-frame partitions and elevated wells)
- **<= 4%** `--color-accent` (primary CTA, active focus ring, single directional lamp glow)

---

## Ready-to-Copy Tokens

### CSS Custom Properties (`tokens.css`)
```css
:root {
  /* Palette — Edward Hopper, Nighthawks (1942) */
  /* audit: --color-ink on --color-canvas */
  /* audit: --color-ink on --color-surface */
  /* audit: --color-ink-muted on --color-canvas */
  /* audit: --color-ink-muted on --color-surface */
  /* audit: --color-accent-ink on --color-accent */
  /* audit: --color-success on --color-canvas */
  /* audit: --color-danger on --color-canvas */
  --color-canvas: #0B1A1D;
  --color-canvas: oklch(0.205 0.022 215);
  --color-surface: #132729;
  --color-surface: oklch(0.255 0.026 205);
  --color-surface-alt: #1D3434;
  --color-surface-alt: oklch(0.305 0.028 198);
  --color-ink: #EEE8D3;
  --color-ink: oklch(0.930 0.028 92);
  --color-ink-muted: #9EB2AB;
  --color-ink-muted: oklch(0.745 0.024 175);
  --color-border: #324748;
  --color-border: oklch(0.380 0.026 200);
  --color-accent: #E4B045;
  --color-accent: oklch(0.785 0.135 82);
  --color-accent-ink: #1C1308;
  --color-accent-ink: oklch(0.195 0.025 70);
  --color-success: #6EBB8B;
  --color-success: oklch(0.730 0.105 155);
  --color-warning: #E2B04E;
  --color-warning: oklch(0.785 0.128 82);
  --color-danger: #E3695C;
  --color-danger: oklch(0.665 0.155 28);
  --color-info: #6FBAD7;
  --color-info: oklch(0.750 0.085 225);

  /* Chiaroscuro Elevation & Geometry */
  --radius-sm: 4px;
  --radius-md: 6px;
  --radius-lg: 8px;
  --shadow-focal: 0 0 0 1px oklch(0.785 0.135 82 / 0.22), 0 18px 44px -18px oklch(0.785 0.135 82 / 0.16);
  --shadow-panel: inset 0 1px 0 oklch(0.930 0.028 92 / 0.06);
  --glow-lamp: radial-gradient(620px circle at 78% 12%, oklch(0.785 0.135 82 / 0.11), transparent 62%);

  /* Typography */
  --font-display: "Fraunces", "Iowan Old Style", Georgia, serif;
  --font-body: "IBM Plex Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, SFMono-Regular, Menlo, monospace;

  /* Motion */
  --ease-atelier: cubic-bezier(0.22, 1, 0.36, 1);
  --dur-fast: 140ms;
  --dur-base: 240ms;
}
```

### Tailwind v4 `@theme`
```css
@import "tailwindcss";

@theme {
  --color-canvas: oklch(0.205 0.022 215);
  --color-surface: oklch(0.255 0.026 205);
  --color-surface-alt: oklch(0.305 0.028 198);
  --color-ink: oklch(0.930 0.028 92);
  --color-ink-muted: oklch(0.745 0.024 175);
  --color-border: oklch(0.380 0.026 200);
  --color-accent: oklch(0.785 0.135 82);
  --color-accent-ink: oklch(0.195 0.025 70);
  --color-success: oklch(0.730 0.105 155);
  --color-warning: oklch(0.785 0.128 82);
  --color-danger: oklch(0.665 0.155 28);
  --color-info: oklch(0.750 0.085 225);

  --font-display: "Fraunces", Georgia, serif;
  --font-sans: "IBM Plex Sans", system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, monospace;
  --radius-sm: 4px;
  --radius-md: 6px;
  --radius-lg: 8px;
}
```

---

## Layout Primitives
- **Dark Rail + Lit Focal Window**: Use a `220px–260px` quiet left sidebar on `--color-canvas` separated by a `1px` `--color-border` mullion, paired with a single primary focal workspace on `--color-surface` that carries `--glow-lamp` in its upper corner.
- **Asymmetric Two-Column Hero (Editorial)**: Left-aligned display headline + primary amber CTA occupying 7 columns, paired with a live terminal/preview window occupying 5 columns—never a centered hero over 3 floating icon cards.
- **Window-Pane Bands**: Group secondary metrics or lists into a single framed horizontal strip split by `1px` vertical dividers rather than 3 disconnected pill cards.

## Radius, Border, Shadow & Motion Grammar
- **Radius**: Crisp architectural corners (`4px–8px`). Never pill-shaped cards (`24px+`).
- **Borders**: `1px solid var(--color-border)` for structural partitions; add `inset 0 1px 0 oklch(0.93 0.028 92 / 0.06)` to emulate glass bevels.
- **Shadows (Chiaroscuro)**: **Ban pure black drop shadows** (`rgba(0,0,0,...)` disappears or turns muddy on dark petrol). Elevation is signaled by stepped surface lightness (`canvas` -> `surface` -> `surface-alt`) plus a single restrained warm amber focal glow (`<= 0.16` alpha) on the active plane only.
- **Motion**: Slow, cinematic settle (`240ms cubic-bezier(0.22, 1, 0.36, 1)`) for light/focus transitions; snappy `140ms` for hover/press. No bouncy springs.

## Typography Pairing
- **Display**: `Fraunces` (optical size `opsz`, soft weight `500–600`, tight `-0.02em` tracking) — carries mid-century editorial poise. Fallback: `"Iowan Old Style", Georgia, serif`.
- **Body**: `IBM Plex Sans` (`400/500`, `15–16px`, `1.6` line-height) — crisp humanist geometry for dark-mode legibility.
- **Code / Tabular Data**: `IBM Plex Mono` with `font-variant-numeric: tabular-nums`.

## Editorial vs. App Adjustments
- **Editorial**: Allow `--glow-lamp` on the hero pane, `clamp(2.25rem, 4.5vw, 3.5rem)` `Fraunces` headlines, generous `64–96px` vertical section breaks.
- **App (`references/app-adaptation.md`)**: Remove decorative `--glow-lamp` from dense table views; downgrade panel headers from `Fraunces` to `IBM Plex Sans` `600`; tighten radius to `4px` and spacing to `12–16px`; enforce `2px solid var(--color-accent)` `:focus-visible` ring with `2px` offset.

## Art-Directed Artwork Cropping
- **Reference Artwork**: Acquire a high-resolution (`>= 800px` wide preferred), watermark-free public-domain image of *Nighthawks* (Edward Hopper, 1942 — e.g. Art Institute of Chicago Open Access or Wikimedia Commons) using your native web/download tools, save locally to `./assets/painting.<ext>`, record attribution, and visually inspect it.
- **Hero Cinematic Window Plate**: Frame `./assets/painting.jpg` inside an architectural `1px solid var(--color-border)` glass pane (`border-radius: 6px; box-shadow: var(--shadow-focal)`) with `object-fit: cover; object-position: 62% 52%;` capturing the glowing corner diner window and red-dress figure against the midnight street.
- **Secondary Detail Crop**: Never repeat the full diner silhouette via timid `object-position` tweaks alone. Frame a genuinely distinct magnified detail inside `overflow: hidden` using high-magnification zoom (`transform: scale(2.6); transform-origin: 18% 58%;` isolating the quiet dark storefront panes, or `transform: scale(2.8); transform-origin: 68% 52%;` focusing on the red-dress figure's gesture and coffee urn)—or a pre-cropped detail slice—behind a subtle `oklch(0.205 0.022 215 / 0.72)` scrim for a moody editorial interlude or footer provenance strip.
- **Readability Scrim**: Whenever placing ivory typography over artwork, use a dark petrol vignette (`linear-gradient(90deg, oklch(0.205 0.022 215 / 0.94) 45%, oklch(0.205 0.022 215 / 0.45) 100%)`).

## Surface & Materiality SVG
- **Oil-on-Canvas & Night Film Grain**: Overlay a subtle inline SVG `feTurbulence` (`baseFrequency="0.82"`, `numOctaves="2"`, `opacity: 0.035`, `mix-blend-mode: soft-light`, `pointer-events: none`) to give dark petrol planes cinematic depth instead of flat digital dark gray.
- **Diner Glass Bevel**: Pair `inset 0 1px 0 oklch(0.930 0.028 92 / 0.08)` with a single `--glow-lamp` corner wash.

## Signature SVG Motifs
1. **Curved Corner Mullion Mark**: Crisp `viewBox="0 0 64 24"` inline `<svg>` tracing the iconic bent diner window corner + slim horizontal transom line in `--color-border` with a single glowing amber node (`--color-accent`).
2. **Fluorescent Lamp Indicator**: Minimal horizontal pill-bar rule (`width="36" height="3"`) lighting active navigation sections.

## Kinetic Choreography
- **Slow Cinematic Reveal**: `IntersectionObserver` fades and glides focal panes (`translateY(14px) -> 0`, `620ms var(--ease-atelier)`), echoing quiet late-night stillness.
- **Spotlight Hover & Expandable Windows**: Hovering a project pane softly shifts its warm amber corner glow and raises border contrast (`240ms`); clicking expands a terminal/architecture drawer with crisp `1px` mullions.

## Do / Don't
- **Do** keep the cool-dark canvas (`h ≈ 215`) dominant so the warm amber (`h ≈ 82`) and lit artwork plate feel like an unmistakable pool of light.
- **Do** pair warm ivory ink (`#EEE8D3`) with cool muted sage (`#9EB2AB`) to mirror the warm interior vs. cool street contrast.
- **Don't** tint the entire page amber, put warm glows behind every card, or drop raw unmasked bright images over dark body text.
- **Don't** use pure `#000000` backgrounds, pure `#FFFFFF` glare text, or neon purple/cyan cyberpunk gradients.

## Provenance Card Text
> **Inspired by Edward Hopper's *Nighthawks* (1942)** — midnight petrol shadow, warm diner-lamp focus, and architectural glass partitions.
