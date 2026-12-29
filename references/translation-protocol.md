# Painting-to-UI Translation Protocol (v2 — 7-Dimension Visual Grammar Blueprint)

Read this file in **Route A Step 2** (whenever the user names a specific painting or supplies an
image) or whenever compiling a painting outside the 5 curated presets in `presets/index.md`.

Never treat a painting as a 5-color swatch card. Follow this **acquire -> visually inspect ->
decompose across 7 concrete artistic dimensions -> verify** protocol so the finished web UI feels
unmistakably born from the actual artwork.

---

## Step 1: Acquire & Visually Verify the Real Painting (Agent-Native)

Web search, image acquisition, and visual verification belong to the **Agent's own native tools**
(web search, page fetch, browser, `curl`/download, and vision/image reading)—NOT a brittle
hardcoded API script.

1. **If the user provided a reference image**: skip web search and proceed straight to visual
   inspection (Step 1.3) using that image directly.
2. **If the user named a painting (English or Chinese)**:
   - Search for a **high-resolution, watermark-free public-domain image** of the exact painting,
     preferring authoritative open-access museum and archive sources (Wikimedia Commons, The Met
     Open Access, Art Institute of Chicago, Rijksmuseum, National Palace Museum, etc.).
   - Download the image locally (e.g. `assets/painting.<ext>`).
   - Record basic attribution metadata (title, artist, year, source URL, license) so exhibition
     plaques and provenance captions stay accurate.
3. **Mandatory Visual Verification (Before Writing Any Tokens)**:
   - Open and **visually inspect `assets/painting.<ext>` directly** using your vision/image-reading
     capability.
   - Confirm all acceptance criteria:
     - It is the **exact requested painting** (not a parody, book cover, or wrong work).
     - Resolution is **crisp (`>= 800px` wide preferred)**.
     - Image is **free of watermarks, stock overlays, or heavy museum picture frames/borders**.
   - Never design from memory alone—observe the real pixel composition, edge quality, light falloff,
     paper/canvas aging, signature stamps, and distinct focal/detail regions directly from the file.

---

## Step 2: Write a Concise 7-Dimension Visual Grammar Blueprint

Before writing CSS/HTML, record concrete implementation decisions across all **7 dimensions**
observed directly from the inspected image:

### Dimension 1 — Spatial & Compositional Architecture
Identify the painting's dominant visual geometry and translate it into CSS Grid tracks (banning
centered hero + 3 equal rounded cards and flat single-column resumes):
- **Diagonal dynamic tension** (*Great Wave*, Delacroix, baroque action): asymmetric `1.25fr / 1fr`
  or `7fr / 5fr` hero pairing heavy artwork mass on one side with open breathing sky + typographic
  anchor on the other.
- **Horizontal scroll / *liúbái* void** (*A Thousand Li of Rivers and Mountains*, Song landscapes):
  `40%+` negative space, wide panoramic horizon divider, offset reading column (`62ch`) flanked by
  a slim colophon/index rail.
- **Window light & architectural frame** (*Nighthawks*, Vermeer): dark/quiet framing rail (`240px`)
  beside a single lit focal stage divided by crisp `1px` mullions.
- **Neoplastic orthogonal grid** (Mondrian, Bauhaus): continuous `1–2px` shared-border CSS grid
  (`gap: 1px; background: var(--color-border)`) with asymmetric `2fr 1fr 1fr` cells and `0px` radius.
- **Tabletop tonal grouping** (Morandi, Chardin): grouped quiet surface trays (`--color-surface`)
  with sunlit elevated rows (`--color-surface-alt`) and calm breathing margins.

### Dimension 2 — Art-Directed Artwork Integration
Plan **2–3 deliberate visual appearances** of `./assets/painting.<ext>` (for `editorial` mode;
reduce to 0–1 quiet thumbnail/header crop in `app` mode):
1. **Hero Focal Plate or Atmospheric Backdrop**:
   - **Framed Art Plate**: Asymmetric split with `object-fit: cover`, tailored `object-position`
     (e.g., `28% 35%` to frame Hokusai's curling crest + Mount Fuji, or `50% 28%` for Vermeer's
     gaze), subtle museum matting border, and an exhibition plaque (`PLATE 01 · DETAIL`).
   - **Atmospheric Hero Backdrop**: Full-bleed blurred/toned or soft-masked artwork with a
     **WCAG-safe readability scrim** (`linear-gradient` using tinted `--color-canvas` at `0.86–0.95`
     alpha over the text zone) so every text element still passes `>= 4.5:1`.
2. **Secondary Macro-Cropped Detail Plates (Anti-Repetition Rule)**:
   - **NEVER repeat the full recognizable painting silhouette** across multiple plates (`PLATE 02`,
     `PLATE 03`, etc.) via timid `object-position` tweaks alone—that makes the page look like the
     same thumbnail pasted twice.
   - Every secondary detail plate alongside the hero plate MUST show a **genuinely distinct
     magnified detail** using one of two techniques:
     1. **High-magnification CSS zoom** inside an `overflow: hidden` frame: `transform: scale(2.2)`
        to `scale(3.5)` paired with a distinct `transform-origin` (e.g. `transform-origin: 63% 70%`),
        so only an isolated fragment fills the plate; OR
     2. **Pre-cropped detail image slices** (e.g. `./assets/painting-detail-02.<ext>`) saved from
        the high-resolution source.
   - Focus each secondary plate on a distinct element—brushwork texture, a distant mountain peak, a
     figure's gesture, an Edo calligraphy cartouche, or a quiet horizon strip—never a second
     view of the whole composition.
3. **Interactive Detail Lens / Plate Shift**: On hover/focus, gently nudge the plate's focal view
   (e.g., increasing scale slightly from `1` to `1.04` on the hero plate, or from `2.6` to `2.75` on
   a macro detail plate over `500ms var(--ease-atelier)`) and reveal a museum caption strip with the
   recorded provenance (title, artist, year, archive source).

### Dimension 3 — Lighting, Depth & Atmosphere
Translate the painting's light source and tonal depth into CSS layers (banning pure black
`rgba(0,0,0,...)` shadows and generic purple-blue gradients):
- **Bokashi / Sky Gradation** (Hokusai, Turner, Monet): subtle multi-stop tinted atmospheric
  backdrop gradient (`linear-gradient` transitioning between canvas cream, mist gray, and horizon
  indigo at `<= 14%` opacity).
- **Chiaroscuro Spotlight** (Hopper, Vermeer, Rembrandt): dark tinted base (`L ≈ 0.18–0.22`) +
  one directional `radial-gradient` light pool (`<= 14%` alpha) + subtle `1px inset` glass highlight.
- **Atmospheric Depth & Shadows**:
  - *Flat-color / Graphic schools* (Hokusai, Mondrian, Matisse): **zero blur shadows**; use
    `2px–4px` hard offset shadows in `--color-border` (`4px 4px 0 var(--color-border)`).
  - *Diffuse / Atmospheric schools* (Morandi, Song, Monet): hue-inherited diffuse shadows
    (`oklch(L C H / 0.08–0.14)`).

### Dimension 4 — Brushwork, Materiality & Surface Craft
Add tactile physicality without heavy JPEG textures or legibility loss:
- **Inline SVG `feTurbulence` Grain Overlay**: Place a fixed `pointer-events: none` paper/linen/
  silk grain overlay (`opacity: 0.035–0.055`, `mix-blend-mode: multiply` on light / `soft-light` on
  dark) using an inline `<svg>` `<filter id="atelier-grain"><feTurbulence type="fractalNoise" .../></filter>`
  or encoded SVG `data:image/svg+xml` URI.
  - *Washi / Xuan paper*: `baseFrequency="0.65"`, `numOctaves="3"`, warm low opacity (`0.045`).
  - *Oil canvas / linen weave*: `baseFrequency="0.85 0.35"`, `numOctaves="2"`, `opacity: 0.04`.
  - *Mineral / gold-leaf accents*: fine `1px` double-ruled borders (`outline` + `border`), mineral
    pigment tags, or subtle gold-ochre hairline dividers.

### Dimension 5 — Expressive Typography & Editorial Details
Ban `Inter`, `Roboto`, and `Arial`. Create bold editorial hierarchy:
- **Dramatic Display Scale**: Hero `<h1>` MUST command visual authority in `editorial` mode —
  `clamp(3rem, 7vw, 6.25rem)` with tight display line-height (`0.96–1.08`) and crisp tracking.
- **Curated Bilingual / Display Pairings**:
  - *Ukiyo-e / Woodblock*: `Shippori Mincho` + `Noto Serif SC` display, `IBM Plex Sans` + `Noto Sans SC` body, `IBM Plex Mono` catalog indices.
  - *Song / Chinese Landscape*: `Noto Serif SC` / `Songti SC` + `Newsreader` display, `Noto Sans SC` + `Source Sans 3` body.
  - *Dutch Golden Age / Baroque*: `Cormorant Garamond` / `EB Garamond` display, `IBM Plex Sans` body.
  - *Mid-century / Chiaroscuro*: `Fraunces` display, `IBM Plex Sans` body, `IBM Plex Mono` data.
  - *Modernist / De Stijl / Bauhaus*: `Space Grotesk` / `Syne` display, `Plus Jakarta Sans` body, `JetBrains Mono` indices.
  - *Impressionism / Still Life*: `Instrument Serif` / `Newsreader` display, `DM Sans` body.
- **Editorial Craft Details**: Museum catalog markers (`PLATE 01`, `FIG. II`, `01 / EXPERIENCE`),
  vertical CJK colophons (`writing-mode: vertical-rl`) on decorative side rails or hero cartouches,
  square vermilion/cinnabar artist seals (`印`), and ruled ledger hairlines with `tabular-nums`.

### Dimension 6 — Signature Motifs & Custom SVG Craft
Extract **1–2 iconic geometric or ornamental motifs** directly from the inspected painting and draw
them as clean, minimal inline `<svg>` elements (`stroke="currentColor"`, crisp `viewBox`):
- *Great Wave*: stylized crest wave rule divider, framed woodblock cartouche border, or Mount Fuji
  triangular colophon emblem.
- *A Thousand Li of Rivers and Mountains / Song*: layered mineral mountain silhouette divider +
  carved square cinnabar collector's seal (`<svg>` stamp).
- *Nighthawks*: curved diner glass mullion corner bracket + glowing lamp indicator dot.
- *Mondrian*: asymmetric De Stijl intersection anchor mark (`0px` geometric bars).
- *Morandi*: minimal vessel silhouette outline divider.
- *Vermeer*: luminous pearl circle + angled window-light diagonal rule.

### Dimension 7 — Kinetic Choreography & Tactile Micro-interactions
Bring museum-object tactility without distracting gimmickry (always honor `prefers-reduced-motion`):
- **Scroll-Linked Staggered Reveals**: `IntersectionObserver` toggling `.is-visible` with gentle
  translate + opacity choreography (`550–700ms var(--ease-atelier)`, staggered `--delay`).
- **Tactile Hover & Press Physics**: Flat-color buttons translate `(2px, 2px)` collapsing their hard
  offset shadow; artwork plates smoothly zoom/shift focal crop; links draw brush-stroke underlines
  via `scaleX(0 -> 1)`.
- **Expandable Exhibition Drawers / Cards**: Interactive project or detail rows (`<button aria-expanded>`
  or `<details>`) smoothly revealing architecture specs, metrics, or notes without cluttering the
  initial canvas.
- **Utilitarian Polish**: Working copy-to-clipboard with hue-harmonized tactile toast notification
  and a clean `@media print` stylesheet that hides chrome and preserves crisp typography.

---

## Step 3: Synthesize OKLCH Color System & Semantic Tokens

Extract proportional pigments from the inspected painting while respecting strict area budgets:
- **Dominant Canvas (`65–80%`)**: Sample the quietest paper/wall/sky/shadow ground and cap chroma
  at `C <= 0.025` (`L ≈ 0.94–0.96` light mode; `L ≈ 0.18–0.22` dark mode). Never `#FFFFFF` / `#000000`.
- **Secondary Surface (`5–10%`)**: Step `L` by `-0.035..-0.045` (light) or `+0.05` (dark), same hue.
- **Primary & Muted Ink (`10–20%`)**: Sample the darkest pigment (light) or warm highlight (dark)
  with slight chroma (`C = 0.008–0.065`). Verify `--color-ink-muted` passes `>= 4.5:1` on BOTH
  `--color-canvas` AND `--color-surface`.
- **Focal Accent (`<= 5%`)**: Sample 1 primary iconic pigment + optional tiny 1–2% secondary seal/mineral
  accent.
- **Temperature-Harmonized Semantics**: Never paste stock Tailwind neon red/green/blue. Derive
  `--color-success` (`H 145–168`), `--color-warning` (`H 70–82` deep ochre on light!), `--color-danger`
  (`H 24–32`), and `--color-info` (`H 225–255`) at `L = 0.44–0.50` (light) or `L = 0.66–0.78` (dark).

---

## Step 4: Emit Tokens First & Validate Mathematically

1. Emit `tokens.css` (or `<style>` `:root` block) with hex fallbacks, OKLCH overrides, and explicit
   `/* audit: --color-fg on --color-bg */` comments.
2. Apply `references/app-adaptation.md` if intensity is `app`.
3. Run both automated auditors before delivery and fix every `FAIL` or `ERROR`:
   ```bash
   python3 scripts/audit_contrast.py <target-files...>
   python3 scripts/audit_slop.py --mode editorial <target-files...>  # or --mode app
   ```
   If any pair fails WCAG AA, adjust **only `L` (lightness)** in OKLCH while locking `H` and `C`
   to the painting's authentic pigment, then re-run until both scripts exit `0`.
