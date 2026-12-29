# App Adaptation Guide (`intensity: app`)

Read this file in **Phase 3** whenever the target is a **SaaS workspace, analytics dashboard,
admin console, developer tool, or mobile web app**.

Editorial painting grammar prioritizes atmosphere, slow reading, and sculptural emptiness.
Application UI prioritizes **scan speed, dense state clarity, repeat daily ergonomics, and
unambiguous interactive affordances**. App mode keeps the painting's palette temperature,
proportion, and structural ethos—while systematically **de-noising** editorial flourishes.

---

## 1. The 5 Automatic De-Noising Rules

| Editorial Feature | App Mode Adjustment | Engineering Rule |
| :--- | :--- | :--- |
| Decorative gradients / ambient glows (e.g. Hopper `--glow-lamp`) | Strip from tables, forms, modals, and toolbars; permit at most a `<= 6%` opacity hint on empty states or top header | `background-image: none` on `.data-table`, `.panel`, `.form-shell` |
| Micro-textures / grain overlays / heavy frame shadows (e.g. Hokusai `3px 3px 0` on every card) | Remove hard-offset shadows from passive data cards; keep them ONLY on primary CTA buttons or popovers | Passive containers use `1px solid var(--color-border)` or tonal surface steps |
| Expressive display serifs (`Instrument Serif`, `Fraunces`, `Shippori Mincho`, `Noto Serif SC`) | Reserve strictly for empty-state titles or top-level page `<h1>` (`>= 24px`); downgrade all sidebar labels, table headers, KPI titles, and button copy to `--font-body` `500–600` | Never use display serif below `22px` or inside `<button>`, `<th>`, `<label>` |
| Wide editorial spacing & `40%+` outer margins | Tighten outer shell margins (`16–24px`), card padding (`12–16px`), and row height (`36–44px`) while preserving clear alignment | Base spacing unit `4px`; keep `44px` minimum touch target on mobile |
| Thick `2px` editorial gridlines (Mondrian / Hokusai) | Thin interior rules to `1px` and soften table row dividers to a mid-tone border so 40-row tables stay scannable | Outer structural frame: `1px solid var(--color-border)`; inner row rule: `color-mix(in oklch, var(--color-border) 38%, transparent)` |

---

## 2. Mandatory Component State Token Matrix

Every interactive element in `app` mode MUST define all six states using the painting's OKLCH hue
(never generic browser blue `#005FCC` or pure black overlays):

```css
:root {
  /* Derive interactive states from your chosen preset's OKLCH tokens */
  --state-hover-bg: color-mix(in oklch, var(--color-ink) 6%, transparent);
  --state-active-bg: color-mix(in oklch, var(--color-ink) 11%, transparent);
  --state-accent-hover: color-mix(in oklch, var(--color-accent) 88%, var(--color-ink));
  --state-accent-active: color-mix(in oklch, var(--color-accent) 78%, var(--color-ink));
  --state-focus-ring: 0 0 0 2px var(--color-canvas), 0 0 0 4px var(--color-accent);
  --state-disabled-bg: color-mix(in oklch, var(--color-surface) 70%, var(--color-canvas));
  --state-disabled-ink: color-mix(in oklch, var(--color-ink-muted) 68%, var(--color-canvas));
  --state-error-bg: color-mix(in oklch, var(--color-danger) 11%, var(--color-canvas));
  --state-error-border: var(--color-danger);
}
```

### Hard Interactive Requirements
1. **Hover (`:hover`)**: Measurable background or border shift (`110–150ms`), never `transform: scale(1.05)` on dense rows or inputs.
2. **Focus Visible (`:focus-visible`)**: Mandatory high-contrast double ring (`--state-focus-ring`) on every `<button>`, `<a>`, `<input>`, `<select>`, `<textarea>`, and `[tabindex]`. **Never** write `outline: none` without a `:focus-visible` replacement.
3. **Active (`:active`)**: Immediate pressed feedback (`--state-active-bg` or `translate(1px, 1px)` for flat-color schools).
4. **Disabled (`:disabled`, `[aria-disabled="true"]`)**: Set `cursor: not-allowed`, remove shadow/hover transitions, keep text legible enough to identify why it is locked (do not fade to `opacity: 0.2`).
5. **Error (`[aria-invalid="true"]`, `.is-error`)**: Combine `1.5px solid var(--color-danger)`, subtle `--state-error-bg`, and an inline text message using `--color-danger` (`>= 4.5:1` on canvas)—never rely on color alone.
6. **Selected / Current (`[aria-current="page"]`, `[aria-selected="true"]`)**: Pair a `2px–3px` accent edge bar with `--color-surface-alt` background so selected state survives monochrome/colorblind viewing.

---

## 3. Compact App Type Scale & Density Rules

| Role | Size | Weight | Line-Height | Font Family | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Page Title (`h1`) | `1.375rem` (`22px`) | `600` | `1.25` | `--font-display` or `--font-body` | Max 1 per screen |
| Panel / Section Header (`h2`) | `0.9375rem` (`15px`) | `600` | `1.35` | `--font-body` | Always sans-serif in app mode |
| Body / Table Cell | `0.875rem` (`14px`) | `400` | `1.45` | `--font-body` | Use `tabular-nums` for numeric columns |
| Control / Button / Input | `0.875rem` (`14px`) | `500` | `1.2` | `--font-body` | Min height `36px` desktop / `44px` mobile |
| Metadata / Badge / Header Label | `0.75rem` (`12px`) | `500` | `1.3` | `--font-mono` or `--font-body` | Must still pass `>= 4.5:1` WCAG AA! |

---

## 4. Data Visualization & Status Harmony

- **Semantic Status Pills**: Use a `10–14%` tinted fill (`color-mix(in oklch, var(--color-success) 12%, var(--color-canvas))`) paired with the full-contrast semantic token text (`var(--color-success)`). Verify the text-on-tint contrast stays `>= 4.5:1`.
- **Charts & Sparklines**: Derive 4–5 categorical series from the painting's palette (`--color-accent`, `--color-info`, `--color-success`, `--color-warning`, `--color-ink-muted`) instead of default rainbow Chart.js colors.
- **Inputs & Contrast Floor**: On soft palettes (Morandi, Song), decorative `--color-border` (`~1.6:1`) is intentionally gentle for dividers, **but interactive `<input>` and `<select>` borders MUST be darkened to achieve `>= 3.0:1` UI component contrast** (WCAG 1.4.11 Non-text Contrast) against the surrounding surface.

---

## 5. Mobile Web App Specifics (`< 640px`)

- Collapse left sidebars (Hopper, Morandi, Song) into a bottom bar or slide-over sheet using `--color-surface` + `1px solid var(--color-border)`.
- Keep primary CTA reachable in the thumb zone or pinned compact header; never stack 3 decorative hero elements above the primary action.
- Preserve touch targets `>= 44x44px` (`min-height: 44px`) and avoid hover-only tooltips for essential actions.
