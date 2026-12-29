---
name: atelier-ui
description: >
  Translates classic world paintings into production Web and App UI design systems, outputting
  WCAG-verified OKLCH design tokens (CSS custom properties and Tailwind v4 @theme), an interactive
  3-slice HTML preview board using the user's real copy, and restyled or newly built UI code.
  Use for landing pages, blogs, portfolios, documentation sites, SaaS dashboards, AI/dev tools,
  mobile web apps, or rescuing generic AI-generated interfaces.
  Triggers: "用名画美化这个页面", "从世界名画获取设计灵感", "去掉AI味", "给页面换个名画风格",
  "名画设计系统", "make this UI look like Hopper's Nighthawks", "painting-inspired design system",
  "fix AI slop UI", "redesign this page like a painting", "atelier-ui".
  Unlike decorative theme skins, atelier-ui compiles a painting's visual grammar—OKLCH area
  budgets, non-cliché layout structure, movement-specific edge/shadow/motion physics, typography,
  and editorial-vs-app de-noising—into hard engineering constraints with zero API keys and built-in
  Python contrast and anti-slop audit scripts.
---

# atelier-ui — Painting-to-UI Design System Controller

Compile a classic painting's visual grammar into verified frontend tokens, layout rules, and
production UI code. Never slap on a decorative skin.

## Core Principles (Hard Rules)

1. **Show, Don't Tell**: Never present abstract color swatches or prose mood boards. Render 3
   live, interactive UI slices using the user's actual product name and copy in a single
   zero-dependency preview board so they decide by sight in ~10 seconds.
2. **OKLCH Color Budget**:
   - **65–80%** tinted, low-chroma neutral canvas (ban pure `#FFFFFF`).
   - **10–20%** tinted ink text (ban pure `#000000` for text).
   - **<= 5%** accent area (primary CTA, active indicators, tiny highlights only).
   - **Hard WCAG AA floor**: `>= 4.5:1` body text, `>= 3.0:1` large text / UI controls (use APCA
     Lc >= 60 body / Lc >= 45 large as perceptual guidance). Harmonize semantic colors
     (`success`, `warning`, `danger`, `info`) to the painting's temperature.
3. **Break the AI-Slop Layout Default**: Never default to centered hero + 3 rounded icon cards +
   purple-blue gradient + pure black shadow + `Inter`/`Roboto`/`Arial`. Match the movement's
   structural grammar (e.g. Mondrian visible hairline grid, Song 40%+ asymmetric negative space,
   Hopper dark rail + single warm focal plane).
4. **Movement-True Physics**:
   - Flat-color schools (Mondrian, Hokusai, Matisse): **ban blur shadows**; use 1–2px solid borders
     or hard offset shadows.
   - Chiaroscuro (Hopper): dark tinted base + restrained soft warm glow.
   - Diffuse schools (Morandi, Song): low-opacity shadows inheriting the background hue, never `#000`.
5. **Dual Intensity Switch (`editorial` vs `app`)**:
   - `editorial` (landing pages, blogs, portfolios): expressive display typography, wide negative
     space, strong movement signature.
   - `app` (SaaS, dashboards, mobile apps): de-noise micro-textures, tighten spacing and type scale,
     downgrade ornamental serifs, enforce `hover`, `focus-visible`, `active`, `disabled`, and
     `error` state tokens.
6. **Anti-Kitsch & Clean Copy**: No canvas-texture JPEGs, gilded frames, script body fonts, or
   paintings pasted as hero backgrounds. Never leak prompt instructions or painting names into
   product copy (an optional subtle provenance footnote may be offered only after delivery).

## Workflow (Phase 0 -> Phase 4)

### Phase 0: Detect Context (DO NOT STOP)
Inspect the workspace before asking anything:
- Determine whether this is a **new page** or an **existing codebase** (HTML/CSS, Tailwind, React,
  Vue, etc.).
- Read existing files to extract the product name, real copy, component structure, stack, and
  whether it is `editorial` or `app`. Never ask for information already visible in the repo.

### Phase 1: Single Intake Question (STOP ONLY IF INFO IS MISSING)
If any critical choice cannot be inferred from the user's prompt or workspace, ask **at most once**
in **one combined concise message** with concrete options:
1. **Intensity / Product type**: `editorial` (landing / blog / portfolio) vs `app` (SaaS /
   dashboard / mobile app).
2. **Value & mood**: light vs dark, calm vs bold.
3. **Painting preference**: pick from our 5 curated directions (or let me pick 3 contrasting ones),
   or name any specific painting.

Skip any item already answered. If the user already specified everything, proceed straight to Phase 2.

### Phase 2: 3-Slice Interactive Preview Board (**MANDATORY STOP**)
1. Read `presets/index.md` to choose 3 visibly contrasting directions that fit the brief (if the
   user named a painting outside the 5 presets, also read `references/translation-protocol.md` to
   derive one of the 3 slices).
2. Read `templates/preview-board.html` and generate a working preview HTML file (e.g.
   `atelier-preview.html`) populated with the user's **real product name, navigation, headline,
   CTA, content list/metrics, and input**. Do NOT leave "Atelier Notes" placeholder copy.
3. **STOP HERE** and ask the user to pick one direction—or **mix** across slices (e.g., *"Mondrian
   grid + Morandi palette + App intensity"*). Tell them the file path so they can open it directly.

### Phase 3: Token-First Implementation (DO NOT STOP FOR OUTLINE APPROVAL)
Once the user selects a preset or mix:
1. Read **only** the chosen preset file(s) under `presets/` (plus `references/app-adaptation.md` if
   intensity is `app`, and `references/anti-slop-rules.md` before writing CSS).
2. Generate `tokens.css` (or Tailwind v4 `@theme` block) **first**, defining `--color-*` tokens
   with OKLCH values, hex fallbacks, `/* audit: --color-fg on --color-bg */` annotations, and state
   tokens.
3. Build or restyle the target UI directly using those tokens and the preset's layout, radius,
   elevation, motion, and typography rules. Do **not** pause to ask approval for wireframes or outlines.

### Phase 4: Automated Audit, Self-Fix & Delivery (DO NOT STOP BEFORE PASSING)
1. Run both verification scripts against all generated/modified CSS and HTML files:
   ```bash
   python3 scripts/audit_contrast.py <target-files...>
   python3 scripts/audit_slop.py <target-files...>
   ```
2. If either script exits non-zero, fix every reported `FAIL` or `ERROR` and re-run until both
   exit `0`. Never waive a WCAG AA contrast failure.
3. Deliver the finished files and report the audit results concisely. **Only after delivery**,
   briefly mention optional next steps (e.g. adding a subtle provenance footnote like *"Inspired by
   Hopper's Nighthawks"*, generating a social-share OG card, or deploying).

## Supporting Files (Progressive Disclosure)

| File | Exact Phase to Read | Purpose |
| :--- | :--- | :--- |
| `presets/index.md` | Phase 2 (before choosing 3 slices) | Quick lookup of all 5 presets + mixing rules |
| `templates/preview-board.html` | Phase 2 (when building preview) | Zero-dependency 3-slice interactive preview template |
| `references/translation-protocol.md` | Phase 2/3 (ONLY if custom painting) | Step-by-step protocol for paintings outside the 5 presets |
| `presets/hopper-nighthawks.md` | Phase 3 (ONLY if Hopper selected) | Dark-mode chiaroscuro preset for AI/dev tools |
| `presets/mondrian-de-stijl.md` | Phase 3 (ONLY if Mondrian selected) | Asymmetric hairline grid preset curing rounded-card slop |
| `presets/morandi-still-life.md` | Phase 3 (ONLY if Morandi selected) | Calm dusty-mineral everyday app preset |
| `presets/hokusai-great-wave.md` | Phase 3 (ONLY if Hokusai selected) | Ukiyo-e Prussian blue + hard-offset woodblock preset |
| `presets/song-landscape.md` | Phase 3 (ONLY if Song selected) | Xuan-paper ink-wash preset with 40%+ negative space |
| `references/app-adaptation.md` | Phase 3 (ONLY if `app` intensity) | SaaS/dashboard/mobile de-noising & component state rules |
| `references/anti-slop-rules.md` | Phase 3/4 (before CSS & audit fixes) | Named banned patterns, fixed replacements, pitfall catalog |
| `scripts/audit_contrast.py` | Phase 4 (execute, don't rewrite) | OKLCH/hex/rgb WCAG 2.1 contrast ratio auditor |
| `scripts/audit_slop.py` | Phase 4 (execute, don't rewrite) | Static detector for AI-slop gradients, shadows, fonts, focus |

## Known Pitfalls

- **Loading all 5 presets at once**: Wastes context and blends palettes into mush. Always read
  `presets/index.md` first and open only the chosen preset file(s) in Phase 3.
- **Kitsch over grammar**: Putting a museum JPEG in the hero or plastering canvas-grain PNGs over
  a dashboard ruins legibility. Extract proportional color, structure, edge physics, and type rhythm.
- **Unverified muted text**: Soft artistic palettes (Morandi, Song) easily dip below `4.5:1` on
  secondary surfaces (`--color-surface`). Always run `scripts/audit_contrast.py` on both canvas and
  surface pairings.
- **Accent creep**: Turning every card header or sidebar block into the accent color breaks the
  `<= 5%` budget and turns Mondrian or Hokusai into a clownish dashboard.
- **Editorial typography in App mode**: High-contrast display serifs at 12px table cells destroy
  scannability. Switch to `references/app-adaptation.md` whenever building dense tools.
- **Style names leaked into UI**: Never render "Hopper Mode" or "De Stijl Layout" inside the user's
  actual product headings or badges.
