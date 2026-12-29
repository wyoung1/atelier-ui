# Presets Index — Quick Lookup & Mixing Rules

Read this file in **Phase 2** to select 3 visibly contrasting directions for the preview board.
Do **not** open individual preset files until **Phase 3**, after the user picks or mixes a direction.

---

## 5 Curated Painting Presets

| Preset File | Painting & Artist | Value | Mood & Temperature | Signature Layout & Edge Physics | Best Product Types |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `hopper-nighthawks.md` | *Nighthawks* — Edward Hopper (1942) | **Dark** | Cinematic, focused; cool midnight teal + warm diner amber lamp | Dark left rail + single warm directional focal plane; soft warm glow, no harsh `#000` | AI tools, dev tools, IDEs, dark SaaS dashboards, audio/creative apps |
| `mondrian-de-stijl.md` | *Composition with Red, Yellow, and Blue* — Piet Mondrian (1930) | **Light** | Architectural, crisp, rational; warm gesso + oil-charcoal + primary red | Asymmetric 1–2px visible hairline grid, `0px` radius, **zero blur shadows**, hard planar contrast | Docs, developer platforms, B2B SaaS, API portals, technical magazines |
| `morandi-still-life.md` | *Natura Morta* — Giorgio Morandi (1950s) | **Light** | Calm, tactile, low-fatigue; chalk-linen putty + dusty terracotta clay | Gentle asymmetric split & grouped quiet shelves; soft `8–10px` radii, diffuse hue-tinted shadows | Daily productivity apps, journaling, personal finance, healthcare, calm SaaS |
| `hokusai-great-wave.md` | *The Great Wave off Kanagawa* — Katsushika Hokusai (c. 1831) | **Light** | Bold, graphic, kinetic; aged washi ivory + Prussian indigo + vermilion seal | Diagonal editorial tension + framed woodblock plates; `2px` crisp indigo borders + hard `3px` offset shadow (no blur) | Product launches, creative studios, travel/culture, portfolios, social-share web |
| `song-landscape.md` | Northern Song Landscape — Fan Kuan / ink-wash (宋代山水) | **Light** | Serene, scholarly, contemplative; xuan-paper celadon-ivory + pine-soot ink + cinnabar seal | `40%+` negative space (留白), asymmetric reading column + marginalia rail, faint ink hairlines | Chinese/bilingual reading, knowledge bases, research notes, essays, writing tools |

---

## Selecting 3 Contrasting Slices for Phase 2

Always give the user **genuine structural contrast**, not 3 palettes pasted onto the same layout:

- **Default trio for general web/SaaS (if mood unspecified)**:
  1. `hopper-nighthawks` (Dark / Chiaroscuro focal plane)
  2. `mondrian-de-stijl` (Light / Sharp `0px` hairline grid)
  3. `morandi-still-life` (Light / Soft calm diffuse app)
- **Editorial / launch / portfolio brief**:
  1. `hokusai-great-wave` (Graphic woodblock boldness)
  2. `song-landscape` (High negative-space literary calm)
  3. `hopper-nighthawks` (Moody cinematic dark showcase)
- **Chinese reading / knowledge / notes product**:
  1. `song-landscape` (Ink-wash 留白 reading rhythm)
  2. `morandi-still-life` (Warm low-fatigue everyday workspace)
  3. `mondrian-de-stijl` (Structured documentation / wiki grid)
- **Dark-only brief (e.g. AI/dev tool)**:
  1. `hopper-nighthawks` (Midnight teal + warm amber lamp)
  2. `mondrian-de-stijl` grid grammar + Hopper dark palette (hybrid architectural dark)
  3. Custom dark painting via `references/translation-protocol.md` (e.g. Caravaggio chiaroscuro or Rothko deep plum/umber)

---

## Cross-Preset Mixing Rules

Users frequently want to combine axes across slices (e.g., *"Mondrian grid + Morandi palette + App intensity"*).
Follow these deterministic precedence rules so mixes stay cohesive:

1. **Palette owns ALL color tokens** (`--color-canvas`, `--color-surface`, `--color-ink`, `--color-border`, `--color-accent`, semantics, and shadow tint hue). Never cherry-pick an accent from one painting without checking its temperature and WCAG AA contrast against the chosen canvas.
2. **Layout preset owns structure, grid proportions, and negative-space ratio** (e.g., Mondrian's hairline grid tracks, Song's 40%+ asymmetric margins, Hopper's dark rail + focal workspace).
3. **Edge & Elevation physics follow the Layout preset by default**, unless the user asks otherwise—with one hard safety check:
   - If mixing a **flat-color layout** (Mondrian / Hokusai) with a **soft palette** (Morandi / Song), strengthen `--color-border` enough to keep cell dividers visible (`>= 1.8:1` decorative hairline, `>= 3:1` for interactive inputs).
   - If mixing a **dark palette** (Hopper) with a **flat-color layout** (Mondrian / Hokusai), replace dark hard-offset shadows with crisp light-tinted `1px` borders or subtle warm glow so edges never vanish into the dark canvas.
4. **Intensity (`editorial` vs `app`) overrides density, type scale, and state rigor last**: when `app` is selected, apply `references/app-adaptation.md` on top of any preset or mix.
5. **Re-audit every mix**: mixing two valid presets can still fail contrast if a muted ink or secondary border changes surface. Always run `scripts/audit_contrast.py` and `scripts/audit_slop.py` on the merged tokens.
