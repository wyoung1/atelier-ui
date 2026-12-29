# Presets Index — Quick Lookup, Route Selection & Mixing Rules (v2)

- **Route A (User named a painting)**: Skip the 3-slice board! Use your native web search, download,
  and vision tools to acquire and visually verify the painting (`assets/painting.<ext>`), read
  `references/translation-protocol.md` (plus the matching preset below if it maps to one of these
  5), and build directly.
- **Route B (No painting specified)**: Read this file to pick 3 visibly contrasting slices for
  `templates/preview-board.html`. Do **not** open individual preset files until the user chooses
  or mixes a direction.

---

## 5 Curated Painting Presets (Enriched with 7 Artistic Dimensions)

| Preset File | Painting & Artist (Search Terms) | Value | Signature Visual Grammar & Craft | Best Product Types |
| :--- | :--- | :--- | :--- | :--- |
| `hopper-nighthawks.md` | *Nighthawks* — Edward Hopper (1942) · `"Nighthawks"` / `"夜鹰"` | **Dark** | Midnight petrol rail + warm diner-lamp focal spotlight, glass bevel mullions, cinematic crop plate, slow settle motion | AI tools, dev tools, IDEs, dark portfolios, dark SaaS |
| `mondrian-de-stijl.md` | *Composition with Red, Yellow, and Blue* — Piet Mondrian (1930) · `"红黄蓝"` | **Light** | `0px` radius, continuous `1–2px` charcoal hairline grid, matte gesso grain, primary accents `<= 5%`, mechanical planar snap | Docs, engineering portfolios, B2B SaaS, API portals |
| `morandi-still-life.md` | *Natura Morta* — Giorgio Morandi (1950s) · `"莫兰迪静物"` | **Light** | Chalk-linen putty, dusty terracotta clay, plaster grain, silhouette vessel divider, diffuse hue-tinted shadows | Daily productivity apps, journaling, finance, calm editorial |
| `hokusai-great-wave.md` | *The Great Wave off Kanagawa* — Katsushika Hokusai (c. 1831) · `"The Great Wave off Kanagawa"` / `"神奈川冲浪里"` | **Light** | Aged washi grain, bokashi sky wash, Prussian indigo keyblocks, cropped wave/Fuji plates, hard-offset woodblock shadows, vermilion hanko seal | Portfolios, launches, creative studios, cultural/bilingual web |
| `song-landscape.md` | Northern Song Landscape — Fan Kuan / Wang Ximeng (宋代山水) · `"千里江山图"` / `"溪山行旅图"` | **Light** | Xuan-paper grain, `40%+` *liúbái* negative space, panoramic scroll detail band, layered mountain SVG divider, cinnabar seal | Chinese/bilingual reading, portfolios, knowledge bases, essays |

---

## Selecting 3 Contrasting Slices (Route B ONLY)

Always give the user **genuine structural contrast**, not 3 palettes pasted onto the same layout:

- **Default trio for general web/SaaS**:
  1. `hopper-nighthawks` (Dark / Chiaroscuro focal plane)
  2. `mondrian-de-stijl` (Light / Sharp `0px` hairline grid)
  3. `morandi-still-life` (Light / Soft calm diffuse shelves)
- **Editorial / launch / portfolio brief**:
  1. `hokusai-great-wave` (Graphic woodblock boldness + cropped plates)
  2. `song-landscape` (High negative-space literary scroll + mineral accents)
  3. `hopper-nighthawks` (Moody cinematic dark exhibition)
- **Chinese reading / knowledge / personal site**:
  1. `song-landscape` (Ink-wash *liúbái* reading rhythm)
  2. `hokusai-great-wave` (East Asian woodblock typography + indigo contrast)
  3. `mondrian-de-stijl` (Structured engineering index grid)
- **Dark-only brief (e.g. AI/dev tool)**:
  1. `hopper-nighthawks` (Midnight teal + warm amber lamp)
  2. `mondrian-de-stijl` grid grammar + Hopper dark palette (hybrid architectural dark)
  3. Custom dark painting acquired via native web search + `references/translation-protocol.md` (e.g. Vermeer or Caravaggio)

---

## Cross-Preset Mixing Rules

When a user combines axes across slices (e.g., *"Mondrian grid + Morandi palette + App intensity"*):

1. **Palette owns ALL color tokens** (`--color-canvas`, `--color-surface`, `--color-ink`, `--color-border`,
   `--color-accent`, semantics, and shadow/grain tint hue).
2. **Layout preset owns structure, grid proportions, artwork crop framing, and negative-space ratio**.
3. **Edge & Elevation physics follow the Layout preset** — with safety checks:
   - Mixing a **flat-color layout** (Mondrian / Hokusai) with a **soft palette** (Morandi / Song):
     strengthen `--color-border` so cell rules remain crisp (`>= 1.8:1` decorative, `>= 3.0:1` inputs).
   - Mixing a **dark palette** (Hopper) with a **flat-color layout** (Mondrian / Hokusai): replace
     dark hard-offset shadows with crisp light-tinted `1px` borders or subtle warm glow.
4. **Intensity (`editorial` vs `app`) overrides last**: `app` mode applies `references/app-adaptation.md`
   to dial back artwork plates, surface grain, and display scale while preserving state rigor.
5. **Re-audit every mix**: Run both `scripts/audit_contrast.py` and `scripts/audit_slop.py --mode <editorial|app>`.
