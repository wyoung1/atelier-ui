# Preset: Giorgio Morandi — *Natura Morta* (Still Life, 1950s)

## Design Thesis
Giorgio Morandi spent decades painting humble ceramic vessels in chalky, sun-muted earth pigments
where form emerges through whisper-quiet tonal steps rather than loud saturation. Compiled into UI,
Morandi creates the ultimate low-fatigue everyday application palette: warm chalk-linen surfaces,
roasted umber ink, dusty terracotta accents, and hue-tinted diffuse shadows that feel calm even
after eight hours of daily use.

---

## OKLCH Color System & Verified Contrast

Soft artistic palettes are notorious for failing muted-text contrast; every pair below is mathematically
verified inside sRGB gamut and passes WCAG 2.1 AA (APCA guidance: body `Lc >= 88`, muted `Lc >= 60`,
accent button `Lc >= 68`).

| Token | OKLCH Value | Hex Fallback | Role | Verified Contrast |
| :--- | :--- | :--- | :--- | :--- |
| `--color-canvas` | `oklch(0.945 0.016 78)` | `#F3ECE1` | Warm chalk-linen putty canvas | Base |
| `--color-surface` | `oklch(0.905 0.020 74)` | `#E8DED1` | Dusty oatmeal-clay grouped container / sidebar | Base surface |
| `--color-surface-alt` | `oklch(0.968 0.012 80)` | `#F9F4EC` | Sunlit plaster elevated card / active input | Elevated surface |
| `--color-ink` | `oklch(0.290 0.022 58)` | `#342921` | Roasted umber-espresso primary ink | `12.06:1` on canvas / `10.67:1` on surface |
| `--color-ink-muted` | `oklch(0.480 0.022 64)` | `#675B51` | Dusty taupe-stone secondary text | `5.59:1` on canvas / `4.94:1` on surface |
| `--color-border` | `oklch(0.785 0.022 72)` | `#C2B7AA` | Soft clay-sand structural hairline | Subtle tonal border |
| `--color-accent` | `oklch(0.500 0.092 42)` | `#8F5037` | Kiln-fired dusty terracotta primary CTA | `5.30:1` on canvas |
| `--color-accent-ink` | `oklch(0.965 0.012 78)` | `#F8F3EB` | Warm chalk cream text on terracotta | `5.63:1` on accent |
| `--color-success` | `oklch(0.460 0.072 145)` | `#3D633E` | Dusty olive-sage success | `5.87:1` on canvas |
| `--color-warning` | `oklch(0.490 0.088 75)` | `#7D581E` | Raw sienna ochre warning | `5.41:1` on canvas |
| `--color-danger` | `oklch(0.470 0.110 28)` | `#8E3F36` | Muted Venetian clay error | `6.13:1` on canvas |
| `--color-info` | `oklch(0.470 0.068 240)` | `#34607D` | Dusty stoneware slate-blue info | `5.74:1` on canvas |

### Concrete Area Budget
- **74–80%** `--color-canvas` + `--color-surface` + `--color-surface-alt` (tonal ceramic neutrals)
- **14–18%** `--color-ink` + `--color-ink-muted` (warm umber and taupe typography)
- **4–6%** `--color-border` + subtle warm shadows (quiet vessel separation)
- **<= 4%** `--color-accent` (terracotta primary CTA, checked toggles, active pills)

---

## Ready-to-Copy Tokens

### CSS Custom Properties (`tokens.css`)
```css
:root {
  /* Palette — Giorgio Morandi, Natura Morta (1950s) */
  /* audit: --color-ink on --color-canvas */
  /* audit: --color-ink on --color-surface */
  /* audit: --color-ink-muted on --color-canvas */
  /* audit: --color-ink-muted on --color-surface */
  /* audit: --color-accent-ink on --color-accent */
  /* audit: --color-success on --color-canvas */
  /* audit: --color-danger on --color-canvas */
  --color-canvas: #F3ECE1;
  --color-canvas: oklch(0.945 0.016 78);
  --color-surface: #E8DED1;
  --color-surface: oklch(0.905 0.020 74);
  --color-surface-alt: #F9F4EC;
  --color-surface-alt: oklch(0.968 0.012 80);
  --color-ink: #342921;
  --color-ink: oklch(0.290 0.022 58);
  --color-ink-muted: #675B51;
  --color-ink-muted: oklch(0.480 0.022 64);
  --color-border: #C2B7AA;
  --color-border: oklch(0.785 0.022 72);
  --color-accent: #8F5037;
  --color-accent: oklch(0.500 0.092 42);
  --color-accent-ink: #F8F3EB;
  --color-accent-ink: oklch(0.965 0.012 78);
  --color-success: #3D633E;
  --color-success: oklch(0.460 0.072 145);
  --color-warning: #7D581E;
  --color-warning: oklch(0.490 0.088 75);
  --color-danger: #8E3F36;
  --color-danger: oklch(0.470 0.110 28);
  --color-info: #34607D;
  --color-info: oklch(0.470 0.068 240);

  /* Diffuse Ceramic Geometry & Hue-Inherited Shadows */
  --radius-sm: 6px;
  --radius-md: 10px;
  --radius-lg: 14px;
  --shadow-soft: 0 2px 10px -2px oklch(0.34 0.026 62 / 0.08), 0 1px 2px oklch(0.34 0.026 62 / 0.06);
  --shadow-float: 0 12px 28px -8px oklch(0.34 0.026 62 / 0.12);

  /* Typography */
  --font-display: "Instrument Serif", "Newsreader", Georgia, serif;
  --font-body: "DM Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, SFMono-Regular, Menlo, monospace;

  /* Motion — Gentle Settling */
  --ease-atelier: cubic-bezier(0.25, 0.9, 0.35, 1);
  --dur-fast: 150ms;
  --dur-base: 260ms;
}
```

### Tailwind v4 `@theme`
```css
@import "tailwindcss";

@theme {
  --color-canvas: oklch(0.945 0.016 78);
  --color-surface: oklch(0.905 0.020 74);
  --color-surface-alt: oklch(0.968 0.012 80);
  --color-ink: oklch(0.290 0.022 58);
  --color-ink-muted: oklch(0.480 0.022 64);
  --color-border: oklch(0.785 0.022 72);
  --color-accent: oklch(0.500 0.092 42);
  --color-accent-ink: oklch(0.965 0.012 78);
  --color-success: oklch(0.460 0.072 145);
  --color-warning: oklch(0.490 0.088 75);
  --color-danger: oklch(0.470 0.110 28);
  --color-info: oklch(0.470 0.068 240);

  --font-display: "Instrument Serif", Georgia, serif;
  --font-sans: "DM Sans", system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, monospace;
  --radius-sm: 6px;
  --radius-md: 10px;
  --radius-lg: 14px;
}
```

---

## Layout Primitives
- **Tonal Shelf Grouping**: Place related items in a quiet `--color-surface` tray (`14px` outer radius) with sunlit `--color-surface-alt` inset rows—mirrors Morandi's grouped vessels resting on a tabletop.
- **Calm Asymmetric Two-Pane Workspace**: A warm oatmeal navigation column (`240px`) beside an airy linen main stage with generous internal padding (`24–32px`) and calm horizontal dividers instead of boxed icon cards.
- **Stacked Editorial Rhythm**: Left-aligned serif headline + short intro beside a tactile live preview panel or structured checklist, never a loud centered hero with badges.

## Radius, Border, Shadow & Motion Grammar
- **Radius**: Soft ceramic edges (`6px` inputs/buttons, `10px` cards, `14px` outer trays). Avoid extreme `24px+` bubble cards.
- **Borders**: `1px solid var(--color-border)` used sparingly—prefer surface value steps (`canvas` vs `surface` vs `surface-alt`) before adding borders.
- **Shadows (Diffuse School)**: **Never pure black** (`rgba(0,0,0,...)`). Every shadow inherits the warm umber hue (`oklch(0.34 0.026 62 / 0.08–0.12)`) with gentle diffusion.
- **Motion**: Calm, unhurried ease (`220–260ms`) with tiny `1–2px` lift on hover.

## Typography Pairing
- **Display**: `Instrument Serif` (editorial hero/titles, regular `400`, refined `1.08` line-height) or `Newsreader` (`500`) for multi-line headings.
- **Body**: `DM Sans` (`400/500`, `15px`, `1.6` line-height) — warm geometric clarity with friendly counters.
- **Numbers / Metadata**: `IBM Plex Mono` (`tabular-nums`) for timestamps, balances, and counts.

## Editorial vs. App Adjustments
- **Editorial**: Pair `Instrument Serif` display titles (`clamp(2.4rem, 4.5vw, 3.6rem)`) with airy `56–80px` section breathing room and soft `--shadow-float` on focal artifacts.
- **App (`references/app-adaptation.md`)**: Swap `Instrument Serif` for `DM Sans` `600` inside toolbars, sidebar headers, and table titles; tighten radii to `6–8px`; strengthen interactive input borders to `oklch(0.64 0.024 68)` so form fields remain immediately clear; enforce `2px solid var(--color-accent)` `:focus-visible`.

## Art-Directed Artwork Cropping
- **Reference Artwork**: Acquire a high-resolution (`>= 800px` wide preferred), watermark-free public-domain or open-access museum image of a Giorgio Morandi *Natura Morta* (1950s still life — e.g. Wikimedia Commons or museum archive) using your native web/download tools, save locally to `./assets/painting.<ext>`, record attribution, and visually inspect it.
- **Quiet Tabletop Hero Plate**: Present `./assets/painting.jpg` inside a matted `--color-surface-alt` tray (`padding: 14px; border-radius: 14px; box-shadow: var(--shadow-float)`) with `object-fit: cover; object-position: 50% 56%;` emphasizing the softly clustered ceramic horizon line and pale studio wall.
- **Secondary Tonal Detail**: Never repeat the full tabletop silhouette via timid `object-position` alone. Inside an `overflow: hidden` sidebar frame, apply high-magnification zoom (`transform: scale(2.8); transform-origin: 45% 65%;`) or a pre-cropped detail slice isolating chalky brushwork texture and a single vessel rim, paired with a muted hairline caption.

## Surface & Materiality SVG
- **Chalk-Plaster & Linen Grain**: Layer a soft inline SVG `feTurbulence` (`baseFrequency="0.72"`, `numOctaves="3"`, `opacity: 0.04`, `mix-blend-mode: multiply`, `pointer-events: none`) to convey dry matte pigment over warm putty surfaces.

## Signature SVG Motifs
1. **Minimal Vessel Silhouette Rule**: A whisper-thin `1px` inline `<svg>` (`viewBox="0 0 120 22"`) outlining three overlapping bottle/bowl necks in `--color-border` as an editorial section break.
2. **Kiln Stamp Dot**: A tactile terracotta ring-and-dot `<svg>` marker (`10x10`) indicating active reading sections.

## Kinetic Choreography
- **Unhurried Ceramic Settle**: `IntersectionObserver` gently glides elements (`translateY(12px) -> 0`, `640ms var(--ease-atelier)`); hovered plates lift `2px` while deepening their hue-tinted umber shadow (`--shadow-float`); expandable drawers open with smooth height/opacity easing (`260ms`).

## Do / Don't
- **Do** lean on subtle lightness steps (`0.968` / `0.945` / `0.905`) and matted artwork plates to organize hierarchy quietly.
- **Do** keep semantic badges muted and mineral (`#3D633E`, `#7D581E`, `#34607D`) so status pills never scream neon.
- **Don't** lighten `--color-ink-muted` below `4.5:1` on `--color-surface`—Morandi's biggest trap is unreadable beige-on-beige text.
- **Don't** drop cool gray (`#6B7280`), pure black drop shadows, or pure `#FFFFFF` components into this palette.

## Provenance Card Text
> **Inspired by Giorgio Morandi's *Natura Morta* (1950s)** — chalk-linen neutrals, kiln-fired terracotta accents, and diffuse warm-umber shadows.
