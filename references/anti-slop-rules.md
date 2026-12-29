# Anti-Slop Rules & Pitfall Catalog

Read this file in **Phase 3** (before writing CSS/HTML) and **Phase 4** (when resolving findings
from `scripts/audit_slop.py` and `scripts/audit_contrast.py`).

AI models converge toward a recognizable "generic SaaS template" because their training data
over-represents boilerplate Tailwind landing pages. These hard engineering rules eliminate that
signature systematically.

---

## 1. Named Banned Patterns (Checked by `scripts/audit_slop.py`)

| Rule ID | Banned Pattern | Why It Screams "AI Slop" | Required Fix |
| :--- | :--- | :--- | :--- |
| `SLOP-GRADIENT` | Purple-blue / indigo-violet-cyan gradients (`#6366f1`, `#8b5cf6`, `#a855f7`, `#7c3aed` to blue/pink) | The #1 visual fingerprint of unedited AI-generated UIs | Replace with solid tinted `--color-canvas` / `--color-surface` or Hopper's single restrained `<= 12%` warm amber focal glow |
| `SLOP-BLACK-SHADOW` | Pure black shadows (`rgba(0, 0, 0, ...)`, `rgb(0 0 0 / ...)`, `#000` in `box-shadow`) | Looks muddy on tinted light paper and disappears on dark petrol surfaces | Flat schools (Mondrian, Hokusai): `0px` blur hard offset in `--color-border` or no shadow. Diffuse schools (Morandi, Song): inherit background hue in `oklch(... / 0.08–0.12)`. Hopper: stepped lightness + subtle warm amber glow |
| `SLOP-DEFAULT-FONT` | `Inter`, `Roboto`, or `Arial` as the primary `--font-body` or `--font-display` | Signals zero typographic intent | Use each preset's curated open font pairing (`Fraunces` + `IBM Plex Sans`, `Space Grotesk` + `Plus Jakarta Sans`, `Instrument Serif` + `DM Sans`, `Shippori Mincho`, `Noto Serif SC` + `Noto Sans SC`) |
| `SLOP-PURE-WHITE` | Pure `#FFFFFF` / `#fff` / `rgb(255,255,255)` as the page `body`/`html` or `--color-canvas` background | Blinding clinical glare; breaks every classic painting's paper/gesso warmth | Use tinted low-chroma neutral canvas (`oklch(0.945–0.960 0.010–0.020 H)`) or dark midnight canvas (`oklch(0.205 0.022 215)`) |
| `SLOP-PURE-BLACK-TEXT` | Pure `#000000` / `#000` for body text | Harsh halation against warm paper | Use tinted charcoal/indigo/umber/pine-soot ink (`oklch(0.19–0.29 0.006–0.062 H)`) |
| `SLOP-MISSING-FOCUS` | Interactive elements with `outline: none` and no `:focus-visible`, or stylesheet completely missing `:focus-visible` | Fails keyboard accessibility and looks unfinished | Define explicit `:focus-visible { outline: 2px solid var(--color-accent); outline-offset: 2px; }` |
| `SLOP-ACCENT-OVERUSE` | Applying `--color-accent` as background on `> 3` distinct structural containers or `> 5%` viewport area | Turns a disciplined accent into a noisy banner wall | Limit solid `--color-accent` fills to the primary CTA, active indicator, and tiny seal/status stamps |
| `SLOP-HERO-3CARDS` | Centered hero (`text-align: center`) immediately followed by 3 equal rounded (`>= 12px`) icon cards | The single most overused AI landing-page template | Use the fixed layout replacements in Section 2 |

---

## 2. Quantified Layout & Budget Rules

1. **Color Area Budget**:
   - Neutral tinted canvas + surfaces: **65–80%**
   - Tinted ink (primary + muted): **10–20%**
   - Accent color(s) combined: **<= 5%**
2. **WCAG 2.1 AA Hard Floor** (checked by `scripts/audit_contrast.py`):
   - Body text (`< 18pt` / `< 14pt bold`): **`>= 4.5:1`** (APCA guidance: `Lc >= 60`)
   - Large display text (`>= 24px` or `>= 18.66px` bold) and interactive UI boundaries: **`>= 3.0:1`** (APCA guidance: `Lc >= 45`)
3. **Typography Discipline**:
   - Maximum **2 primary families** (1 display + 1 body) plus optional monospace for code/tabular data.
   - Body copy measure capped at `60–72ch` (`32–38` CJK characters per line).
   - Never leak style names, artist names, or prompt directives into product copy (no *"Hopper Dashboard"* or *"Mondrian Grid Features"*).
4. **Anti-Kitsch Ban**:
   - Zero canvas-grain/parchment JPEG textures over readable UI.
   - Zero gilded museum frames, brushstroke SVG dividers, wave clipart, or paintings pasted behind hero text.
   - Zero calligraphic/script fonts for body text, navigation, or form labels.

---

## 3. Fixed Pattern Replacements ("Instead of X -> Build Y")

| When the Product Needs... | NEVER Build (Slop Default) | BUILD INSTEAD (Atelier Grammar) |
| :--- | :--- | :--- |
| **Hero section** | Centered `<h1>` + glowing badge pill + 2 centered buttons + blurred purple blob | Asymmetric 2-column split (`7fr / 5fr` or `8fr / 4fr`): left-aligned editorial headline + 1 crisp CTA paired with a real live product preview, terminal, or ruled metric ledger |
| **3+ item feature list** | 3 equal rounded cards (`border-radius: 16px`) each with a colored icon circle on top | **Mondrian**: asymmetric `2fr 1fr 1fr` shared-border hairline grid (`0px` radius). **Song / Morandi**: numbered horizontal-rule index (`01 / 02 / 03`) separated by `1px` hairlines. **Hokusai**: 1 dominant framed showcase plate (`60%`) + stacked ruled list (`40%`). **Hopper**: single framed horizontal window strip divided by `1px` vertical mullions |
| **Pricing / plans** | 3 rounded cards with middle card scaled up and wrapped in a neon purple border | Clean comparison ledger or asymmetric 2-column split where the recommended plan uses a subtle `--color-surface-alt` lift + crisp top `2px` `--color-accent` rule |
| **Dashboard KPIs** | 4 identical rounded cards with huge pastel icon squares and black drop shadows | Single horizontal metric strip with `1px` vertical hairlines, `tabular-nums` monospace figures, and muted semantic delta text |
| **Callout / empty state** | Clipart illustration + centered generic subtitle | Short editorial headline + quiet ruled container + single clear primary CTA button |

---

## 4. Real Pitfalls (`Problem -> Cause -> Fix`)

### Pitfall 1: Morandi / Song Muted Text Fails Contrast on Secondary Surfaces
- **Problem**: `--color-ink-muted` passes `4.5:1` on `--color-canvas` (`L ≈ 0.95`) but drops to `3.9:1` inside a sidebar or card using `--color-surface` (`L ≈ 0.90`).
- **Cause**: Designers test muted ink only against the main page background, forgetting recessed cards and sidebars.
- **Fix**: Always declare `/* audit: --color-ink-muted on --color-surface */` in `tokens.css` and darken `--color-ink-muted` lightness to `L <= 0.48` on light surfaces (or `L >= 0.74` on dark surfaces).

### Pitfall 2: Mondrian Turned Into a Toy-Block Checkerboard
- **Problem**: Every grid cell gets a red, blue, or yellow background fill, making the product look like a children's playroom.
- **Cause**: Mistaking Mondrian's signature primary colors for dominant surface colors instead of remembering that `75%+` of a Mondrian canvas is warm off-white gesso and cool gray.
- **Fix**: Cap `--color-accent`, `--color-accent-blue`, and `--color-accent-yellow` combined at `<= 5%` of viewport area—use them only for the primary CTA, one active tab bar, or a `20px` index tag.

### Pitfall 3: Dark Mode "Black Hole" with Invisible Borders
- **Problem**: In dark themes, buttons and cards vanish into the background or rely on harsh `#FFFFFF` 1px borders.
- **Cause**: Using `#000000` canvas with `rgba(0,0,0,0.4)` shadows (which are invisible on black) and un-tinted gray borders.
- **Fix**: Lift dark canvas to tinted petrol-slate (`L ≈ 0.205`), step surfaces by `+0.05` lightness (`0.255`, `0.305`), use hue-matched borders (`L ≈ 0.38`), and reserve one restrained warm glow (`<= 0.16` alpha) for the primary focus area.

### Pitfall 4: Decorative Display Serifs Breaking High-Density Tables
- **Problem**: A SaaS table rendered with `Instrument Serif` or `Shippori Mincho` in `12px` column headers looks blurry and cramped.
- **Cause**: Applying `editorial` typography tokens verbatim to an `app` interface.
- **Fix**: Follow `references/app-adaptation.md`: restrict display serifs to headings `>= 22px`, switch all controls, tabs, and table cells to `--font-body` + `tabular-nums`.

### Pitfall 5: Mixing Flat-Color Outlines with Blurred Shadows
- **Problem**: Adding `box-shadow: 0 10px 25px rgba(0,0,0,0.15)` to a Hokusai or Mondrian bordered card makes the UI look cheap and muddy.
- **Cause**: Leaving Tailwind's default `shadow-lg` utility class on a component after switching to a flat-color preset.
- **Fix**: Strip every `shadow-sm/md/lg/xl` utility on flat-color presets; use `box-shadow: 3px 3px 0 var(--color-border)` (Hokusai) or `box-shadow: none` (Mondrian).
