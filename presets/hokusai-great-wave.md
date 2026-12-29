# Preset: Katsushika Hokusai — *The Great Wave off Kanagawa* (c. 1831)

## Design Thesis
Hokusai's ukiyo-e woodblock print pairs aged warm washi paper with bold Prussian blue (*bero-ai*)
keyblocks, crisp ink outlines, and a single graphic vermilion seal. Translated into modern UI, it
delivers instant East-West recognition and high social-share memorability through flat color planes,
crisp indigo ink rules, and solid hard-offset woodblock shadows—banning muddy blur shadows entirely.

---

## OKLCH Color System & Verified Contrast

All tokens sit inside the sRGB gamut and pass WCAG 2.1 AA (APCA guidance: body `Lc >= 94`, muted
`Lc >= 70`, accent button `Lc >= 82`).

| Token | OKLCH Value | Hex Fallback | Role | Verified Contrast |
| :--- | :--- | :--- | :--- | :--- |
| `--color-canvas` | `oklch(0.955 0.018 88)` | `#F5F0E3` | Aged warm washi-paper canvas | Base |
| `--color-surface` | `oklch(0.915 0.022 92)` | `#E8E3D3` | Sea-mist rice paper secondary panel | Base surface |
| `--color-surface-alt` | `oklch(0.972 0.014 88)` | `#FAF5EB` | Crisp crest-foam elevated card / input | Elevated surface |
| `--color-ink` | `oklch(0.240 0.062 252)` | `#05203B` | Deep Prussian sumi-indigo primary ink | `14.44:1` on canvas / `12.81:1` on surface |
| `--color-ink-muted` | `oklch(0.440 0.055 248)` | `#3A5570` | Weathered indigo slate secondary text | `6.78:1` on canvas / `6.01:1` on surface |
| `--color-border` | `oklch(0.320 0.068 252)` | `#163454` | Carved woodblock keyblock indigo rule | `11.35:1` on canvas |
| `--color-accent` | `oklch(0.390 0.112 254)` | `#0E457F` | Vivid Prussian blue (*bero-ai*) primary CTA | `8.48:1` on canvas |
| `--color-accent-ink` | `oklch(0.965 0.014 88)` | `#F7F3E9` | Washi ivory text on Prussian blue / seal | `8.73:1` on accent |
| `--color-accent-seal` | `oklch(0.515 0.160 32)` | `#B13824` | Hanko vermilion seal badge & micro-accent | `5.33:1` on canvas / `5.57:1` with `--color-accent-ink` |
| `--color-success` | `oklch(0.440 0.080 168)` | `#16604A` | Deep pine-jade woodblock green | `6.53:1` on canvas |
| `--color-warning` | `oklch(0.500 0.100 72)` | `#865812` | Aged ochre-bamboo warning | `5.37:1` on canvas |
| `--color-danger` | `oklch(0.500 0.160 30)` | `#AC3225` | Vermilion ink error state | `5.70:1` on canvas |
| `--color-info` | `oklch(0.390 0.112 254)` | `#0E457F` | Prussian blue informational state | `8.48:1` on canvas |

### Concrete Area Budget
- **70–76%** `--color-canvas` + `--color-surface` + `--color-surface-alt` (warm washi paper breathing room)
- **16–20%** `--color-ink` + `--color-ink-muted` + `--color-border` (woodblock outlines and indigo typography)
- **<= 5%** `--color-accent` + `--color-accent-seal` combined (Prussian CTA + tiny vermilion seal stamp)

---

## Ready-to-Copy Tokens

### CSS Custom Properties (`tokens.css`)
```css
:root {
  /* Palette — Katsushika Hokusai, The Great Wave off Kanagawa (c. 1831) */
  /* audit: --color-ink on --color-canvas */
  /* audit: --color-ink on --color-surface */
  /* audit: --color-ink-muted on --color-canvas */
  /* audit: --color-ink-muted on --color-surface */
  /* audit: --color-accent-ink on --color-accent */
  /* audit: --color-accent-ink on --color-accent-seal */
  /* audit: --color-success on --color-canvas */
  /* audit: --color-danger on --color-canvas */
  --color-canvas: #F5F0E3;
  --color-canvas: oklch(0.955 0.018 88);
  --color-surface: #E8E3D3;
  --color-surface: oklch(0.915 0.022 92);
  --color-surface-alt: #FAF5EB;
  --color-surface-alt: oklch(0.972 0.014 88);
  --color-ink: #05203B;
  --color-ink: oklch(0.240 0.062 252);
  --color-ink-muted: #3A5570;
  --color-ink-muted: oklch(0.440 0.055 248);
  --color-border: #163454;
  --color-border: oklch(0.320 0.068 252);
  --color-accent: #0E457F;
  --color-accent: oklch(0.390 0.112 254);
  --color-accent-ink: #F7F3E9;
  --color-accent-ink: oklch(0.965 0.014 88);
  --color-accent-seal: #B13824;
  --color-accent-seal: oklch(0.515 0.160 32);
  --color-success: #16604A;
  --color-success: oklch(0.440 0.080 168);
  --color-warning: #865812;
  --color-warning: oklch(0.500 0.100 72);
  --color-danger: #AC3225;
  --color-danger: oklch(0.500 0.160 30);
  --color-info: #0E457F;
  --color-info: oklch(0.390 0.112 254);

  /* Ukiyo-e Flat-Color Print Physics — Zero Blur Shadow */
  --radius-sm: 2px;
  --radius-md: 4px;
  --radius-lg: 4px;
  --shadow-print: 3px 3px 0 var(--color-border);
  --shadow-print-sm: 2px 2px 0 var(--color-border);

  /* Typography */
  --font-display: "Shippori Mincho", "Noto Serif SC", "Source Han Serif SC", Georgia, serif;
  --font-body: "IBM Plex Sans", "Noto Sans SC", -apple-system, BlinkMacSystemFont, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, SFMono-Regular, Menlo, monospace;

  /* Motion — Crisp Woodblock Press */
  --ease-atelier: cubic-bezier(0.2, 0.8, 0.2, 1);
  --dur-fast: 110ms;
  --dur-base: 180ms;
}
```

### Tailwind v4 `@theme`
```css
@import "tailwindcss";

@theme {
  --color-canvas: oklch(0.955 0.018 88);
  --color-surface: oklch(0.915 0.022 92);
  --color-surface-alt: oklch(0.972 0.014 88);
  --color-ink: oklch(0.240 0.062 252);
  --color-ink-muted: oklch(0.440 0.055 248);
  --color-border: oklch(0.320 0.068 252);
  --color-accent: oklch(0.390 0.112 254);
  --color-accent-ink: oklch(0.965 0.014 88);
  --color-accent-seal: oklch(0.515 0.160 32);
  --color-success: oklch(0.440 0.080 168);
  --color-warning: oklch(0.500 0.100 72);
  --color-danger: oklch(0.500 0.160 30);
  --color-info: oklch(0.390 0.112 254);

  --font-display: "Shippori Mincho", "Noto Serif SC", Georgia, serif;
  --font-sans: "IBM Plex Sans", "Noto Sans SC", system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, monospace;
  --radius-sm: 2px;
  --radius-md: 4px;
  --radius-lg: 4px;
}
```

---

## Layout Primitives
- **Asymmetric Diagonal Tension**: Open with a wide `35–40%` breathing sky/margin on the upper right or left, balancing a heavy, crisp-framed primary block on the opposite side—mirroring the towering wave balanced against the small, distant Mount Fuji.
- **Framed Woodblock Plates**: Give featured items crisp `1.5px–2px` indigo borders with a `3px 3px 0` hard offset shadow and an optional tiny vertical or square vermilion seal tag (`--color-accent-seal`) for chapter/version numbers.
- **Stepped Two-Tier Lists**: Instead of 3 identical centered cards, pair one dominant framed showcase plate (`60%` width) with a stacked ruled ledger (`40%` width).

## Radius, Border, Shadow & Motion Grammar
- **Radius**: Crisp print corners (`2px–4px` max). Never `16px+` pill cards.
- **Borders**: `1.5px` or `2px solid var(--color-border)` on primary plates and interactive buttons; `1px` indigo rules inside lists.
- **Shadows (Flat-Color School)**: **Ban all blur shadows.** Use only solid hard-offset shadows in `--color-border` (`3px 3px 0 var(--color-border)` on editorial plates, `2px 2px 0` on buttons), never pure `#000000`.
- **Motion**: Tactile woodblock press—buttons translate `(2px, 2px)` on `:active` as their hard offset collapses to `0 0` (`110ms`).

## Typography Pairing
- **Display**: `Shippori Mincho` (with `Noto Serif SC` fallback for CJK) — razor-sharp incised serif strokes reminiscent of carved woodblocks.
- **Body**: `IBM Plex Sans` + `Noto Sans SC` (`400/500`, `15–16px`, `1.6` line-height) for crisp multilingual legibility.
- **Indices / Stamps**: `IBM Plex Mono` (`0.75rem`, uppercase) for edition stamps and metadata.

## Editorial vs. App Adjustments
- **Editorial**: `2px` woodblock borders, `3px 3px 0` hard-offset shadows on key plates, expressive `Shippori Mincho` headlines, small vermilion seal badges for tags/editions.
- **App (`references/app-adaptation.md`)**: Drop hard-offset shadows from passive data panels (keep them ONLY on primary CTA buttons and popovers); thin borders to `1px` with softer inner row dividers (`oklch(0.76 0.030 248)`); use `IBM Plex Sans` `600` for UI chrome headings; enforce `2px solid var(--color-accent-seal)` or `--color-accent` `:focus-visible` ring.

## Art-Directed Artwork Cropping
- **Reference Artwork**: Acquire a high-resolution (`>= 800px` wide preferred), watermark-free public-domain print of *The Great Wave off Kanagawa* (Katsushika Hokusai, c. 1831 — e.g. The Met Open Access, Art Institute of Chicago, or Wikimedia Commons) using your native web/download tools, save locally to `./assets/painting.<ext>`, record attribution, and visually inspect it.
- **Hero Focal Plate**: Display `./assets/painting.jpg` inside a `2px solid var(--color-border)` woodblock plate (`box-shadow: 4px 4px 0 var(--color-border)`) using `object-fit: cover; object-position: 34% 46%;` to frame the towering Prussian-blue crest curving over distant Mount Fuji. Pair with an exhibition plaque (`PLATE 01 · WOODBLOCK DETAIL`) below or tucked in a crisp corner cartouche.
- **Secondary Detail Plate (Interlude / Philosophy Band)**: Never repeat the full recognizable wave silhouette via timid `object-position` tweaks alone. Wrap the image in `overflow: hidden` with high-magnification CSS zoom (`transform: scale(2.8); transform-origin: 64% 68%;` to isolate snow-capped Mount Fuji inside the wave trough, or `transform: scale(3.0); transform-origin: 9% 18%;` to isolate the vertical Edo calligraphy cartouche / foam claw brushwork)—or use a pre-cropped detail slice—with a subtle hover lens nudge (`scale(2.8)` -> `scale(2.92)`).
- **Readability Scrim (If Used as Backdrop)**: Layer a tinted washi-bokashi scrim (`linear-gradient(105deg, oklch(0.955 0.018 88 / 0.94) 48%, oklch(0.955 0.018 88 / 0.52) 100%)`) so all ink copy stays `>= 10:1`.

## Surface & Materiality SVG
- **Washi Paper Grain (`feTurbulence`)**: Layer a fixed full-viewport inline SVG texture (`opacity: 0.045; mix-blend-mode: multiply; pointer-events: none;`) using `<feTurbulence type="fractalNoise" baseFrequency="0.68" numOctaves="3" stitchTiles="stitch" />` to evoke fibrous mulberry paper without heavy JPEGs.
- **Bokashi Sky Wash**: Mirror Hokusai's graded twilight horizon behind the hero with a restrained `linear-gradient(180deg, oklch(0.88 0.036 68 / 0.34) 0%, oklch(0.955 0.018 88 / 0) 58%)`.

## Signature SVG Motifs
1. **Wave-Crest Rule Divider**: Minimal `viewBox="0 0 180 18"` inline `<svg>` repeating two incised Prussian-indigo arc crests flanked by `1px` keyblock lines (`stroke="currentColor" fill="none"`).
2. **Hanko Vermilion Seal (`印`)**: Crisp `28x28` inline `<svg>` square border in `--color-accent-seal` containing a carved monogram or catalog mark for the hero colophon and footer sign-off.

## Kinetic Choreography
- **Scroll Reveals**: `IntersectionObserver` staggering sections upward (`translateY(18px) -> 0`, `520ms var(--ease-atelier)`), disabled cleanly under `prefers-reduced-motion: reduce`.
- **Woodblock Press & Plate Lens**: Primary buttons depress `(2px, 2px)` collapsing their hard offset shadow (`110ms`); art plates gently zoom (`scale(1.04)`) and shift `object-position` over `550ms` on hover; project rows expand smoothly into architectural detail drawers.

## Do / Don't
- **Do** preserve generous warm washi negative space so the Prussian blue ink and cropped woodblock plates breathe like a fine exhibition print.
- **Do** reserve `--color-accent-seal` (`#B13824`) for tiny 1–2% seal accents (hanko stamps, live dots, active catalog markers).
- **Don't** plaster an unmasked busy painting behind raw body paragraphs, use cartoon wave clipart, or mix blurred gray drop shadows with woodblock outlines.

## Provenance Card Text
> **Inspired by Katsushika Hokusai's *The Great Wave off Kanagawa* (c. 1831)** — aged washi paper, Prussian-blue keyblocks, hard-offset woodblock planes, and a vermilion seal accent.
