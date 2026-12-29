# atelier-ui

> Translate classic world paintings into production Web and App UI design systems — curing the
> default "AI slop" look (pure `#FFFFFF` canvas, purple-blue gradients, centered hero + three
> rounded icon cards, `Inter` everywhere, and pure black drop shadows).

**atelier-ui** is a zero-dependency Agent Skill. Instead of slapping a museum painting onto a hero
banner as a decorative skin, it compiles a painting's underlying **visual grammar** into hard
frontend engineering constraints:

- **OKLCH color budgets** (`65–80%` tinted canvas, `10–20%` tinted ink, `<= 5%` accent, temperature-harmonized semantic states) with verified WCAG AA contrast floors.
- **Movement-true layout, radius, elevation, and motion physics** (flat-color woodblocks ban blur shadows; chiaroscuro uses dark bases with restrained warm focal light; diffuse schools inherit background hue into shadows).
- **Show, Don't Tell previewing**: generates 3 live, interactive UI slices with your **real product name and copy** inside a single offline-capable HTML file so you can choose—or mix—by sight in 10 seconds.
- **Dual intensity (`editorial` vs `app`)**: automatically adapts expressive painting grammar for high-density SaaS dashboards, dev tools, and mobile apps.
- **Built-in Python verification**: standard-library `audit_contrast.py` and `audit_slop.py` catch WCAG AA failures and AI-slop regressions before delivery. No API keys, no npm installs.

---

## Included Painting Presets

| Preset | Masterwork | Mode | Signature Grammar | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **Hopper** | *Nighthawks* (1942) | Dark | Midnight teal-slate rail + single warm diner-lamp focal area | AI / dev tools, IDEs, dark dashboards |
| **Mondrian** | *Composition with Red, Yellow, and Blue* (1930) | Light | `0px` radius, asymmetric 1–2px hairline grid, primary accents `<= 5%` | Docs, B2B, engineering & geek tools |
| **Morandi** | *Natura Morta* (1950s) | Light | Chalk-linen putty, dusty terracotta clay, diffuse hue-tinted shadows | Calm daily apps, journaling, finance, SaaS |
| **Hokusai** | *The Great Wave off Kanagawa* (c. 1831) | Light | Aged washi cream, Prussian indigo, woodblock hard-offset shadows | Launches, cultural/creative web, social-share pages |
| **Song Landscape** | Fan Kuan / Northern Song ink-wash (宋代山水) | Light | Xuan-paper celadon-ivory, 40%+ negative space (留白), cinnabar seal | Chinese reading, knowledge bases, long-form blogs |

Need a painting outside these five (Vermeer, Rothko, Monet, Klimt, Matisse, Bauhaus)? `atelier-ui`
includes a structured [`references/translation-protocol.md`](references/translation-protocol.md) to
compile any painting on the fly and validate its contrast mathematically.

---

## Installation

`atelier-ui` follows the open Agent Skills directory layout (`SKILL.md` + supporting references,
templates, and scripts).

### Claude Code
Clone or copy this folder into your user or project skills directory:

```bash
# User-level (available in all projects)
cp -r /path/to/atelier-ui ~/.claude/skills/atelier-ui

# Or project-level
cp -r /path/to/atelier-ui ./.claude/skills/atelier-ui
```

### Codex CLI / OpenAI Agents
```bash
cp -r /path/to/atelier-ui ~/.codex/skills/atelier-ui
```

### Other Agent Harnesses (Cursor, Windsurf, OpenCode, Antigravity, etc.)
Place the `atelier-ui/` folder in your agent's configured skills directory (for example
`~/.agents/skills/atelier-ui` or `.agents/skills/atelier-ui`) so the agent discovers `SKILL.md`.

---

## Usage Examples

### English
- *"Fix the AI slop UI in `src/app/page.tsx` using a painting-inspired design system."*
- *"Make this AI coding dashboard look like Hopper's Nighthawks, app intensity."*
- *"Design a landing page for our database startup inspired by classic world paintings — show me 3 previews first."*
- *"Mix Mondrian grid + Morandi palette + App intensity for my documentation portal."*
- *"Build a portfolio inspired by Vermeer's Girl with a Pearl Earring."*

### 中文
- 「用名画美化这个页面，去掉 AI 味。」
- 「从世界名画获取设计灵感，给我的知识库产品做 3 个预览方案。」
- 「把这个 SaaS 后台改成霍珀《夜鹰》风格的深色模式，保持应用级信息密度。」
- 「用宋代山水留白美学重构这个中文阅读页面。」
- 「混搭一下：蒙德里安的网格结构 + 莫兰迪配色 + App 模式。」

---

## How the Workflow Runs

1. **Phase 0 — Context Detection**: Reads your existing code/copy first instead of asking redundant questions.
2. **Phase 1 — One Combined Question**: Only asks what cannot be inferred (editorial vs app, light vs dark, preferred painting).
3. **Phase 2 — 3-Slice Interactive Preview Board (Stops for your pick)**: Populates `templates/preview-board.html` with your actual product name and copy, lets you toggle `Editorial / App` and mix `Layout × Palette`, and waits for your choice.
4. **Phase 3 — Token-First Build**: Loads only the selected preset(s), writes `tokens.css` (or Tailwind v4 `@theme`) first, then builds or restyles the UI.
5. **Phase 4 — Automated Audit & Self-Fix**: Runs `audit_contrast.py` and `audit_slop.py` and resolves every error before handoff.

---

## Running the Audit Scripts Manually

Both scripts require **Python 3 standard library only** (`python3 >= 3.8`, zero third-party packages).

### 1. WCAG 2.1 Contrast Audit (`scripts/audit_contrast.py`)
Parses CSS/HTML for `oklch()`, `#hex`, and `rgb()` tokens, converts OKLCH to sRGB, and validates
explicit `--fg`/`--bg` pairs, `/* audit: --color-ink on --color-canvas */` comments, and scoped
ink-on-surface heuristics.

```bash
# Audit an HTML or CSS file automatically
python3 scripts/audit_contrast.py templates/preview-board.html

# Audit explicit foreground / background colors directly
python3 scripts/audit_contrast.py --fg "oklch(0.930 0.028 92)" --bg "oklch(0.205 0.022 215)"

# Inspect all flags
python3 scripts/audit_contrast.py --help
```

Exit codes: `0` all pass, `1` one or more failures, `2` usage/parse error.

### 2. Anti-Slop Static Audit (`scripts/audit_slop.py`)
Scans HTML/CSS for purple-blue slop gradients, pure black shadows (`rgba(0,0,0,...)` / `#000`),
default `Inter`/`Roboto`/`Arial` primary fonts, missing `:focus-visible`, pure `#FFFFFF` page
backgrounds, accent overuse, and centered-hero + 3-rounded-card clichés.

```bash
# Audit target HTML/CSS files
python3 scripts/audit_slop.py templates/preview-board.html src/styles/tokens.css

# Inspect all flags and rules
python3 scripts/audit_slop.py --help
```

Exit codes: `0` no `ERROR` findings, `1` one or more `ERROR` findings, `2` usage error.

---

## Repository Structure

```text
atelier-ui/
├── SKILL.md                           # Phased controller & progressive-disclosure directory (<200 lines)
├── README.md                          # Human guide, installation, usage, and CLI docs
├── presets/
│   ├── index.md                       # 5-preset lookup matrix + cross-preset mixing rules
│   ├── hopper-nighthawks.md           # Dark-mode chiaroscuro preset (AI / dev tools)
│   ├── mondrian-de-stijl.md           # Asymmetric hairline grid preset (docs / B2B / geek)
│   ├── morandi-still-life.md          # Calm dusty-mineral preset (everyday apps / SaaS)
│   ├── hokusai-great-wave.md          # Ukiyo-e Prussian indigo + woodblock offset preset
│   └── song-landscape.md              # Song ink-wash xuan-paper + 40% negative space preset
├── references/
│   ├── app-adaptation.md              # SaaS / dashboard / mobile de-noising & state tokens
│   ├── anti-slop-rules.md             # Banned patterns, quantified rules & real pitfalls
│   └── translation-protocol.md        # Protocol to compile any painting outside the 5 presets
├── templates/
│   └── preview-board.html             # Zero-dependency interactive 3-slice preview + mixer
└── scripts/
    ├── audit_contrast.py              # OKLCH/hex/rgb WCAG 2.1 contrast ratio checker
    └── audit_slop.py                  # Static AI-slop detector (gradients, shadows, fonts, focus)
```

---

## Launch & Showcase Ideas

If you share or demo `atelier-ui` with your team or community, three formats communicate its value instantly:

1. **Before / After "AI Slop vs. Painting" Split**: Take a generic purple-gradient + 3-card SaaS landing page and show the same product copy recompiled into *Hopper's Nighthawks* (dark) and *Mondrian* (light), with zero text changes.
2. **10-Second Preview Board Recording**: Screen-record opening `templates/preview-board.html`, toggling `Editorial -> App`, and live-mixing *"Mondrian Grid + Morandi Palette"* on a real product slice.
3. **Audit Receipt Screenshot**: Show `audit_slop.py` flagging 6 errors on the original AI page and both `audit_contrast.py` and `audit_slop.py` exiting `0` after `atelier-ui` finishes.
