---
name: atelier-ui
description: >
  Translates classic world paintings into museum-grade, art-directed Web and App UI design systems
  by acquiring and visually inspecting the actual painting with the agent's native web and vision
  tools, decomposing it across 7 artistic dimensions (spatial architecture, art-directed artwork
  integration, lighting/atmosphere, surface materiality, expressive typography, custom SVG motifs,
  and kinetic micro-interactions), and compiling WCAG-verified OKLCH tokens plus production UI code.
  Use for portfolios, landing pages, editorial sites, blogs, documentation portals, SaaS dashboards,
  AI/dev tools, mobile web apps, or rescuing timid/generic AI-generated interfaces.
  Triggers: "用名画美化这个页面", "从世界名画获取设计灵感", "去掉AI味", "给页面换个名画风格",
  "名画设计系统", "make this UI look like Hopper's Nighthawks", "painting-inspired design system",
  "fix AI slop UI", "redesign this page like a painting", "atelier-ui".
  Zero API keys; includes deterministic stdlib Python scripts for WCAG 2.1 OKLCH contrast auditing
  and anti-slop + anti-timid-skinning verification.
---

# atelier-ui (v2) — Painting-to-UI Art Direction & Design System Controller

Compile a classic painting's **complete visual language**—not just a timid palette swap—into
art-directed, WCAG-verified frontend tokens and production UI code.

## Core Principles (Hard Rules)

1. **Reference-First, Never Palette-Only**: A painting is not 5 hex codes. Extract layout tension,
   cropped artwork framing, directional light, paper/brush materiality, expressive typography,
   custom SVG motifs, and tactile motion. Reject timid color-only resumes.
2. **OKLCH Color Budget & WCAG AA Floor**:
   - **65–80%** tinted low-chroma neutral canvas (ban pure `#FFFFFF`).
   - **10–20%** tinted ink text (ban pure `#000000` for body text).
   - **<= 5%** accent area (primary CTA, active indicators, collector seals/stamps).
   - **Hard WCAG AA floor**: `>= 4.5:1` body text, `>= 3.0:1` large text / UI boundaries
     (APCA `Lc >= 60` body / `Lc >= 45` large guidance). Harmonize semantic colors to the painting's
     temperature.
3. **Curated Artwork & Materiality Craft (Ban Kitsch, Not Art)**:
   - **DO** integrate the real downloaded painting via art-directed hero plates, genuinely distinct
     macro-cropped secondary detail plates (`overflow: hidden` + `transform: scale(2.2–3.5)` with a
     distinct `transform-origin`, or pre-cropped detail slices), soft-masked atmospheric hero
     backdrops with WCAG-safe readability scrims, museum exhibition plaques, and subtle inline SVG
     painterly textures (`feTurbulence`).
   - **BAN** repeating the full recognizable painting silhouette across multiple plates via timid
     `object-position` tweaks alone, raw unmasked busy JPEG backgrounds behind unstyled body text,
     gilded clip-art frames, illegible script body fonts, and leaking painting/style names into
     product UI headings.
4. **Movement-True Physics**:
   - Flat-color schools (Mondrian, Hokusai, Matisse): **ban blur shadows**; use `1.5–2px` solid
     tinted borders or hard-offset woodblock/planar shadows (`3px 3px 0 var(--color-border)`).
   - Chiaroscuro (Hopper, Vermeer, Caravaggio): dark tinted planes + single warm/cool directional
     spotlight (`<= 0.16` alpha).
   - Diffuse schools (Morandi, Song, Monet): low-opacity shadows inheriting background hue, never `#000`.
5. **Dual Intensity Switch (`editorial` vs `app`)**:
   - `editorial` (portfolios, landing pages, essays, launches): deliver ALL **7 Artistic Dimensions**
     below with bold scale contrast and tactile exhibition craft.
   - `app` (SaaS, dashboards, dev tools, mobile apps): keep palette temperature, structural ethos,
     and crisp state rigor while dialing back artwork plates, textures, and display scale per
     `references/app-adaptation.md`.

## The 7 Concrete Artistic Dimensions

Every `editorial` build MUST implement all 7 dimensions (`app` mode dials back #2, #4, #5 cleanly):

1. **Spatial & Compositional Architecture**: Break flat uniform resume/card lists. Mirror the
   painting's structural tension (asymmetric `7fr / 5fr` hero, diagonal woodblock balance,
   `40%+` *liúbái* reading scroll, Mondrian shared-border hairline grid, or Hopper glass window).
2. **Art-Directed Artwork Integration**: Use `./assets/painting.<ext>` deliberately—a hero plate or
   atmospheric backdrop behind readability scrims, gallery specimen plaques (`PLATE 01 · DETAIL`),
   and hover lens shifts. **Anti-repetition / macro-crop rule**: never repeat the full recognizable
   painting silhouette across multiple plates via timid `object-position` tweaks alone; every
   secondary detail plate (`PLATE 02`, `PLATE 03`, etc.) MUST show a genuinely distinct magnified
   detail—via high-magnification CSS zoom (`transform: scale(2.2)` to `scale(3.5)` with a distinct
   `transform-origin` inside `overflow: hidden`) or pre-cropped detail slices—focusing on brushwork
   texture, a distant peak, a figure's gesture, or a horizon strip.
3. **Lighting, Depth & Atmosphere**: Translate the painting's light physics—bokashi sky gradients,
   chiaroscuro corner spotlights, layered mist/mountain depth, and hue-tinted elevation shadows
   (never pure black `rgba(0,0,0,...)`).
4. **Brushwork, Materiality & Surface Craft**: Subtle inline SVG `feTurbulence` paper/washi/linen
   grain overlays (`opacity: 0.03–0.06`, `pointer-events: none`), mineral/gold-leaf accents,
   incised ink rules, or layered ink-wash edges.
5. **Expressive Typography & Editorial Details**: Dramatic display scale contrast
   (`clamp(3rem, 7vw, 6.5rem)`), curated display serif / CJK Mincho or Songti + crisp sans pairings
   (ban `Inter`/`Roboto`/`Arial`), catalog numbering (`01`, `PLATE II`), optional vertical CJK
   colophons or cinnabar/hanko seals, and ruled ledger hairlines.
6. **Signature Motifs & Custom SVG Craft**: Extract 1–2 crisp, geometric or ornamental inline SVG
   motifs from the painting (woodblock wave crest divider, cinnabar seal stamp, window mullion mark,
   mineral mountain silhouette, or De Stijl corner anchor).
7. **Kinetic Choreography & Tactile Micro-interactions**: Scroll-linked `IntersectionObserver`
   staggered reveals, hover plate/light shifts, click-to-expand exhibition drawers/cards,
   brush-stroke link underlines, tactile copy-with-toast & clean `@media print` stylesheets.

## Two-Route Workflow (Zero Unnecessary Friction)

### Phase 0: Detect Context & Route (DO NOT STOP)
Inspect the workspace and user prompt before asking anything:
- Read existing files to extract product/person name, real copy, stack, and `editorial` vs `app`.
- Decide the route immediately:
  - **Route A** — User named a specific painting (English or Chinese) OR provided a reference image.
  - **Route B** — User did NOT specify a painting (open request like "make this look like a classic painting").

### Route A: Named Painting or Provided Image (Direct Execution — NO 3-Option Board!)
**HARD RULE**: NEVER generate a 3-painting selection board or force a 3-way choice in Route A!
1. **Acquire & Visually Verify (Agent-Native — No Fetch Script)**:
   - Web search, image acquisition, and visual QA belong to your own native tools (web search, page
     fetch, browser, `curl`/download, and vision/image reading), NOT a brittle hardcoded API script.
   - **If the user provided a reference image**: skip web search and inspect that image directly.
   - **If the user named a painting**: search for a high-resolution, watermark-free public-domain
     image (prefer authoritative open-access museum/archive sources: Wikimedia Commons, The Met,
     Art Institute of Chicago, Rijksmuseum, National Palace Museum, etc.), download it locally
     (e.g. `assets/painting.<ext>`), and record basic attribution (title, artist, year, source URL,
     license).
   - **Mandatory visual check**: visually inspect the downloaded image to confirm it is the exact
     painting, crisp (`>= 800px` wide preferred), and free of watermarks or heavy borders before
     extracting the 7-Dimension Visual Grammar Blueprint.
2. **7-Dimension Visual Grammar Blueprint**:
   - Read `references/translation-protocol.md` (plus the matching `presets/<name>.md` if it maps
     to one of the 5 presets, and `references/anti-slop-rules.md`).
   - Synthesize a concise 7-Dimension Blueprint directly from what you **see** in the image:
     exact crop coordinates, light direction, pigment OKLCH values, texture recipe, typography
     pairing, 1–2 SVG motifs, and interaction choreography.
3. **Token-First Build (DO NOT STOP FOR OUTLINE APPROVAL)**:
   - Write `tokens.css` (or Tailwind v4 `@theme` / `<style>` tokens) with OKLCH values, hex
     fallbacks, and `/* audit: --color-fg on --color-bg */` annotations.
   - Implement the full art-directed UI directly using the real downloaded artwork and all 7
     dimensions (or `references/app-adaptation.md` for `app` mode). Proceed straight to Phase 4.

### Route B: No Painting Specified (3-Slice Interactive Preview Board)
1. Only if critical context (intensity/mood) is missing from both prompt and repo, ask **at most
   one** concise combined intake question.
2. Read `presets/index.md` and `templates/preview-board.html`, then generate a 3-slice interactive
   preview HTML populated with the user's **real product name and copy**.
3. **STOP ONCE** and ask the user to pick one slice—or mix axes (e.g., *"Mondrian grid + Morandi
   palette + App mode"*).
4. Once chosen, acquire and visually verify the chosen painting locally (`assets/painting.<ext>`)
   using your own native web search, download, and vision tools (for `editorial` builds, applying
   the same acceptance criteria as Route A Step 1), read ONLY the chosen preset file(s) +
   `references/anti-slop-rules.md`, write tokens first, and build the complete UI. Proceed to
   Phase 4.

### Phase 4: Automated Audit, Self-Fix & Delivery (DO NOT STOP BEFORE PASSING)
1. Run both verification scripts against every generated/modified HTML and CSS file:
   ```bash
   python3 scripts/audit_contrast.py <target-files...>
   python3 scripts/audit_slop.py --mode editorial <target-files...>   # or --mode app
   ```
2. Fix EVERY `FAIL` and `ERROR` (including contrast failures, AI-slop regressions, and timid
   color-only skinning errors in `editorial` mode) and re-run until both scripts exit `0`.
3. Deliver the finished files with a concise summary of the 7 extracted artistic dimensions and
   verified audit receipts.

## Supporting Files (Progressive Disclosure)

| File | Exact Phase to Read / Run | Purpose |
| :--- | :--- | :--- |
| `references/translation-protocol.md` | Route A Step 2 / custom painting | Visual inspection & 7-Dimension Visual Grammar Blueprint protocol |
| `presets/index.md` | Route B Step 2 | 5-preset lookup matrix + cross-preset mixing rules |
| `templates/preview-board.html` | Route B Step 2 (Route B ONLY) | Zero-dependency 3-slice interactive preview + mixer |
| `presets/*.md` (`hopper`, `mondrian`, `morandi`, `hokusai`, `song`) | ONLY when that painting is selected | Verified OKLCH tokens + artwork crops, SVG textures, motifs, motion |
| `references/app-adaptation.md` | ONLY if intensity is `app` | SaaS/dashboard/mobile de-noising & 6-state component token matrix |
| `references/anti-slop-rules.md` | Before CSS & during Phase 4 fixes | Classic AI slop + Timid Color-Only Skinning bans & Before/After fixes |
| `scripts/audit_contrast.py` | Phase 4 (execute, don't rewrite) | OKLCH/hex/rgb WCAG 2.1 contrast ratio auditor |
| `scripts/audit_slop.py` | Phase 4 (execute, don't rewrite) | AI-slop & timid-skinning static auditor (`--mode editorial\|app`) |

## Known Pitfalls

- **Forcing Route B when user named a painting**: Wastes a turn and frustrates users who already
  chose a painting. Always enter Route A, fetch the painting, inspect it, and build.
- **Timid color-only skinning**: Swapping background/button hex codes on a flat resume layout fails
  both users and `audit_slop.py --mode editorial`. Commit to all 7 dimensions.
- **Unmasked busy artwork behind text**: Always crop deliberately and layer a tinted readability
  scrim (`>= 4.5:1`) whenever typography overlaps artwork.
- **Unverified muted text & accent creep**: Check `--color-ink-muted` on BOTH `--color-canvas` and
  `--color-surface`, and cap solid accent fills at `<= 5%` viewport area.
