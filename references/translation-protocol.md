# Custom Painting Translation Protocol

Read this file **ONLY** when the user names a painting outside the 5 curated presets in
`presets/index.md` (for example: Vermeer's *Girl with a Pearl Earring*, Monet's *Water Lilies*,
Rothko's *No. 61*, Klimt's *The Kiss*, Matisse's *The Cut-Outs*, Caravaggio's *Calling of Saint
Matthew*, or Wu Guanzhong's ink geometry).

Follow these **6 deterministic engineering steps** to compile any painting into a WCAG-verified,
anti-slop design system—without relying on vague mood adjectives or pasting images.

---

## Step 1: Extract the Painting's Visual Grammar (Not Its Subject Matter)

Record four concrete structural observations before picking any color value:

1. **Value Key & Light Architecture**:
   - Is the canvas predominantly **light-key** (Monet, Matisse, Vermeer's sunlit plaster wall) or
     **dark-key / chiaroscuro** (Caravaggio, Rembrandt, Rothko dark fields)?
   - Where does the single strongest focal contrast live? (e.g. Vermeer: pearl + ultramarine
     headscarf against deep olive-charcoal backdrop; Rothko: glowing horizontal band against muted
     field).
2. **Proportional Pigment Inventory (Target Area Ratios)**:
   - **Dominant ground (`65–80%`)**: Extract the painting's quietest background ground (wall, sky,
     aged paper, deep shadow) and **desaturate chroma to `C <= 0.025`** in OKLCH so it never
     fatigues the eye as a UI canvas.
   - **Primary ink (`10–20%`)**: Extract the darkest pigment (light mode) or brightest warm
     highlight pigment (dark mode) for text. Keep slight chroma (`C = 0.008–0.060`)—never `#000`
     or `#FFF`.
   - **Secondary surface (`5–10%`)**: Step `L` by `-0.035` to `-0.045` (light mode) or `+0.05`
     (dark mode) while preserving the ground's hue `H`.
   - **Focal accent (`<= 5%`)**: Extract the painting's single most iconic high-chroma pigment
     (Vermeer lapis ultramarine, Klimt antique gold-ochre, Matisse cobalt or vermilion) and
     verify its contrast both as a fill (with `--color-accent-ink`) and as a foreground accent on
     `--color-canvas`.
3. **School -> Edge, Radius, Shadow & Motion Mapping**:

| Painting School / Movement | Border Radius | Borders | Shadows | Motion Feel |
| :--- | :--- | :--- | :--- | :--- |
| **Flat-color / Graphic** (Matisse cut-outs, Bauhaus, Ukiyo-e, De Stijl, Pop) | `0px–4px` | Crisp `1.5–2px` solid tinted ink rules | **Ban blur shadows**; use none or `2–3px` hard offset in `--color-border` | Snappy planar snap (`90–140ms`) |
| **Chiaroscuro / Tenebrism** (Vermeer dark, Caravaggio, Rembrandt, Hopper) | `4px–8px` | Subtle dark-tinted `1px` partitions + faint `inset` highlight | Dark stepped surfaces + single restrained warm/cool directional glow (`<= 0.16` alpha) | Slow cinematic settle (`220–260ms`) |
| **Diffuse / Atmospheric** (Monet, Turner, Morandi, Rothko, Song ink-wash) | `4px–12px` | Hairlines (`1px`) or tonal surface contrast without boxes | Very soft diffuse shadow **inheriting canvas hue** (`oklch(L C H / 0.08–0.12)`), never `#000` | Gentle drift/fade (`220–280ms`) |

4. **Compositional Layout Primitive**:
   - Identify one structural asymmetry from the painting to replace the generic centered hero + 3
     rounded cards:
     - *Vermeer*: Strong left-side window light rail (`30%`) illuminating a crisp focal subject (`70%`).
     - *Rothko*: Stacked full-width tonal color bands with generous vertical padding and zero boxed cards.
     - *Matisse Cut-Outs*: Bold asymmetric modular blocks (`7fr / 5fr`) with crisp paper edges and lively whitespace.
     - *Monet*: Soft layered horizontal water-horizon bands with airy spacing and no heavy gridlines.

---

## Step 2: Synthesize Temperature-Harmonized Semantic Tokens

Never paste default Tailwind red/green/blue (`#EF4444`, `#22C55E`, `#3B82F6`) into a painting
palette—they clash immediately. Instead, derive semantic colors in OKLCH by matching the painting's
**lightness band** and **chroma ceiling**:

- **Light-mode canvas (`L ≈ 0.94–0.96`)**: Set semantic text/icon tokens around `L = 0.44–0.50`,
  matching the painting's chroma range (`C = 0.06–0.09` for muted schools like Morandi/Monet;
  `C = 0.10–0.16` for bold schools like Matisse/Hokusai):
  - `--color-success`: hue `145–168`
  - `--color-warning`: hue `70–82` (never bright yellow text on light canvas—use deep ochre!)
  - `--color-danger`: hue `24–32`
  - `--color-info`: hue `225–255`
- **Dark-mode canvas (`L ≈ 0.18–0.22`)**: Set semantic tokens around `L = 0.66–0.78` with
  restrained chroma (`C = 0.08–0.15`) so they glow softly without vibrating on dark backgrounds.

---

## Step 3: Pick Movement-Appropriate Free Typography

Match historical character in `--font-display` while keeping `--font-body` crisp and modern (ban
`Inter`, `Roboto`, `Arial`):

- **Renaissance / Baroque / Dutch Golden Age** (Vermeer, Rembrandt, Caravaggio): `Cormorant Garamond` or `EB Garamond` / `Newsreader` display + `IBM Plex Sans` or `Source Sans 3` body.
- **Impressionism / Atmospheric** (Monet, Turner): `Instrument Serif` or `Newsreader` display + `DM Sans` body.
- **Modernist / Geometric / Bauhaus** (Kandinsky, Klee, Matisse): `Syne` or `Space Grotesk` display + `Plus Jakarta Sans` body.
- **Abstract Expressionism / Color Field** (Rothko, Newman): `Fraunces` or `Archivo` display + `DM Sans` body.
- **East Asian Ink / Modern Chinese** (Wu Guanzhong, Bada Shanren, Qi Baishi): `Noto Serif SC` / `Shippori Mincho` display + `Noto Sans SC` + `IBM Plex Sans` body.

---

## Step 4: Emit Tokens with Mandatory Audit Annotations

Always generate `tokens.css` (and Tailwind v4 `@theme` if used) with both hex fallbacks and OKLCH
values, plus explicit `/* audit: --color-fg on --color-bg */` comments covering:
1. `--color-ink` on `--color-canvas` and `--color-surface`
2. `--color-ink-muted` on `--color-canvas` and `--color-surface`
3. `--color-accent-ink` on `--color-accent`
4. `--color-success`, `--color-warning`, `--color-danger`, `--color-info` on `--color-canvas`

---

## Step 5: Apply Intensity Mode (`editorial` vs `app`)

If the user is building a SaaS dashboard, tool, or mobile app, apply `references/app-adaptation.md`
immediately after generating the custom tokens: remove atmospheric glows from data tables, enforce
all 6 interactive state tokens, and keep interactive input borders `>= 3.0:1`.

---

## Step 6: Validate Mathematically Before Showing the User

Run both scripts against your generated preview slice or `tokens.css`:

```bash
python3 scripts/audit_contrast.py <file>
python3 scripts/audit_slop.py <file>
```

If any pair fails `4.5:1` (body) or `3.0:1` (large/UI), adjust **only `L` (lightness)** in OKLCH
first while keeping `H` (hue) and `C` (chroma) locked to the painting's authentic pigment—then
re-run until both scripts exit `0`.
