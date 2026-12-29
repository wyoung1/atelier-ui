# atelier-ui (v2)

> Translate classic world paintings into museum-grade, art-directed Web and App UI design systems —
> curing BOTH generic "AI slop" (pure `#FFFFFF`, purple-blue gradients, centered hero + 3 rounded
> cards, `Inter`, black shadows) AND timid color-only skinning (bland flat resumes that only swap
> 4 hex codes).

**atelier-ui v2** is a zero-dependency Agent Skill (Python 3 stdlib only, zero API keys, zero pip
or npm installs). Instead of stopping at a timid color palette or slapping raw JPEGs behind text,
it fetches and visually inspects the real painting, then compiles its **full 7-dimension visual
language** into WCAG-verified OKLCH tokens and production UI code:

1. **Automatic Public-Domain Painting Fetcher (`scripts/fetch_painting.py`)**: Searches and
   downloads high-resolution paintings in **English or Chinese** (built-in alias map for classics
   like 《千里江山图》, 《神奈川冲浪里》, 《戴珍珠耳环的少女》, 《夜鹰》, 《星月夜》 + open
   fallback across Art Institute of Chicago, Metropolitan Museum of Art, and Wikimedia Commons).
2. **Smart Two-Route Workflow**:
   - **Route A (You named a painting or gave an image)**: Fetches the painting, visually inspects
     it, builds a 7-Dimension Visual Grammar Blueprint, and implements straight away—**no forced
     3-option picker**.
   - **Route B (Open brief, no painting named)**: Generates a 3-slice interactive preview board
     populated with your real product copy so you can pick or mix in 10 seconds.
3. **7 Concrete Artistic Dimensions**: Spatial & compositional architecture, art-directed cropped
   artwork plates with WCAG-safe scrims, lighting/depth/atmosphere, inline SVG `feTurbulence`
   surface materiality, expressive display typography & editorial details, painting-derived inline
   SVG motifs, and tactile kinetic micro-interactions.
4. **Dual Intensity (`editorial` vs `app`)**: Full museum-grade artistic expression for portfolios,
   launches, and editorial sites; automatic de-noising and 6-state token rigor for SaaS dashboards,
   dev tools, and mobile apps.
5. **Upgraded Python Verification Suite**: `audit_contrast.py` (OKLCH/hex/rgb WCAG 2.1 AA) and
   `audit_slop.py --mode editorial|app` (catches both classic AI slop and timid color-only skinning).

---

## Included Painting Presets

| Preset | Masterwork | Mode | Signature Grammar & Craft | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **Hopper** | *Nighthawks* (1942) | Dark | Midnight teal-slate rail + warm diner-lamp spotlight, glass mullions, cinematic dark plates | AI / dev tools, IDEs, dark portfolios, dark SaaS |
| **Mondrian** | *Composition with Red, Yellow, and Blue* (1930) | Light | `0px` radius, asymmetric `1–2px` hairline grid, matte gesso grain, primary accents `<= 5%` | Docs, engineering sites, B2B, geek tools |
| **Morandi** | *Natura Morta* (1950s) | Light | Chalk-linen putty, dusty terracotta clay, plaster texture, vessel SVG divider, hue-tinted shadows | Calm daily apps, journaling, finance, editorial |
| **Hokusai** | *The Great Wave off Kanagawa* (c. 1831) | Light | Aged washi grain, bokashi sky wash, Prussian indigo keyblocks, cropped wave/Fuji plates, vermilion seal | Portfolios, launches, creative & bilingual web |
| **Song Landscape** | Northern Song Landscape (宋代山水 / 《千里江山图》) | Light | Xuan-paper grain, `40%+` *liúbái* negative space, panoramic scroll crop, mountain SVG divider, cinnabar seal | Chinese reading, portfolios, knowledge bases, essays |

Need any other painting (Vermeer, Monet, Van Gogh, Klimt, Rothko, Matisse, Wang Ximeng, Huang
Gongwang)? Route A fetches the real public-domain image automatically and compiles it via
[`references/translation-protocol.md`](references/translation-protocol.md).

---

## Installation

`atelier-ui` follows the open Agent Skills directory layout (`SKILL.md` + supporting references,
templates, and scripts).

### Claude Code
```bash
cp -r /path/to/atelier-ui ~/.claude/skills/atelier-ui
# Or project-level:
cp -r /path/to/atelier-ui ./.claude/skills/atelier-ui
```

### Codex CLI / OpenAI Agents / Antigravity / Cursor / OpenCode
Copy `atelier-ui/` into your agent's skills directory (e.g. `~/.codex/skills/atelier-ui`,
`~/.agents/skills/atelier-ui`, or `.agents/skills/atelier-ui`).

---

## Usage Examples

### English
- *"Redesign my personal portfolio inspired by Hokusai's The Great Wave off Kanagawa."* *(Route A — fetches painting & builds directly)*
- *"Build a dark AI agent workbench inspired by Hopper's Nighthawks, app intensity."* *(Route A, app mode)*
- *"Fix the AI slop UI in `src/app/page.tsx` using a classic painting — show me 3 previews first."* *(Route B)*
- *"Create an editorial launch page inspired by Vermeer's Girl with a Pearl Earring."* *(Route A — custom painting)*

### 中文
- 「参考《千里江山图》重新设计我的个人主页，要真正有艺术设计感，不要只换个颜色。」*(Route A)*
- 「用葛饰北斋《神奈川冲浪里》的视觉语言重构这个作品集页面。」*(Route A)*
- 「从世界名画获取设计灵感，给我的知识库产品做 3 个预览方案。」*(Route B)*
- 「把这个 SaaS 后台改成霍珀《夜鹰》风格的深色模式，保持应用级信息密度。」*(Route A, app mode)*

---

## Running the Scripts Manually

All three scripts use **Python 3 standard library only** (`python3 >= 3.8`, zero pip packages).

### 1. Public-Domain Painting Fetcher (`scripts/fetch_painting.py`)
Downloads a verified high-resolution image (`>= 600px` wide, valid JPEG/PNG/WebP magic bytes) to
`<output-dir>/painting.<ext>` and writes `<output-dir>/painting-meta.json`.

```bash
# English query
python3 scripts/fetch_painting.py "The Great Wave off Kanagawa" --output-dir assets

# Chinese query (built-in classic alias map + open fallback)
python3 scripts/fetch_painting.py "千里江山图" --output-dir assets --max-width 2000
python3 scripts/fetch_painting.py "戴珍珠耳环的少女" --output-dir assets
```

### 2. WCAG 2.1 Contrast Audit (`scripts/audit_contrast.py`)
```bash
python3 scripts/audit_contrast.py path/to/index.html
python3 scripts/audit_contrast.py --fg "oklch(0.930 0.028 92)" --bg "oklch(0.205 0.022 215)"
```

### 3. Anti-Slop & Anti-Timid-Skinning Audit (`scripts/audit_slop.py`)
```bash
# Editorial mode (default): checks classic AI slop + timid color-only skinning
python3 scripts/audit_slop.py --mode editorial path/to/index.html

# App mode: checks classic AI slop while allowing compact SaaS typography & minimal artwork
python3 scripts/audit_slop.py --mode app path/to/dashboard.html
```

---

## Repository Structure

```text
atelier-ui/
├── SKILL.md                           # v2 controller (Route A/B, 7 artistic dimensions, <= 210 lines)
├── README.md                          # Guide, installation, usage examples, and script CLI docs
├── presets/
│   ├── index.md                       # 5-preset lookup matrix, route guide & mixing rules
│   ├── hopper-nighthawks.md           # Dark chiaroscuro preset + crop, grain, SVG motifs, motion
│   ├── mondrian-de-stijl.md           # Asymmetric hairline grid preset + craft & motion recipes
│   ├── morandi-still-life.md          # Calm dusty-mineral preset + plaster grain, vessel SVG, motion
│   ├── hokusai-great-wave.md          # Ukiyo-e Prussian indigo + wave/Fuji crops, washi grain, seal
│   └── song-landscape.md              # Song ink-wash xuan-paper + scroll crop, mountain SVG, seal
├── references/
│   ├── translation-protocol.md        # Visual inspection & 7-Dimension Visual Grammar Blueprint
│   ├── anti-slop-rules.md             # Classic AI slop + Timid Color-Only Skinning bans & fixes
│   └── app-adaptation.md              # SaaS / dashboard / mobile de-noising & 6-state matrix
├── templates/
│   └── preview-board.html             # Route B interactive 3-slice preview + live mixer
└── scripts/
    ├── fetch_painting.py              # Public-domain painting fetcher (EN/ZH -> AIC/Met/Wikimedia)
    ├── audit_contrast.py              # OKLCH/hex/rgb WCAG 2.1 contrast ratio auditor
    └── audit_slop.py                  # Static AI-slop + timid-skinning auditor (--mode editorial|app)
```
