#!/usr/bin/env python3
"""Static anti-slop & anti-timid-skinning UI auditor for atelier-ui HTML/CSS files (v2).

Zero third-party dependencies (Python 3 standard library only).
Checks HTML/CSS files for signature "AI slop" regressions (both modes):
  - SLOP-GRADIENT        (ERROR): Purple-blue / indigo-violet slop gradients
  - SLOP-BLACK-SHADOW    (ERROR): Pure black shadows (rgba(0,0,0,...) / #000)
  - SLOP-DEFAULT-FONT    (ERROR): Inter, Roboto, or Arial as the primary font
  - SLOP-MISSING-FOCUS   (ERROR): Missing :focus-visible or outline:none without replacement
  - SLOP-PURE-WHITE      (ERROR): Pure #FFFFFF canvas / body / html background
  - SLOP-PURE-BLACK-TEXT (WARN):  Pure #000000 body text or --color-ink
  - SLOP-ACCENT-OVERUSE  (WARN/ERROR): Accent token used as background on too many selectors
  - SLOP-HERO-3CARDS     (ERROR): Centered hero + 3 equal rounded icon cards cliché

And in --mode editorial (default) for HTML files, checks against "timid color-only skinning":
  - SLOP-TIMID-DISPLAY   (ERROR): Missing expressive display scale (clamp() or >= 2.75rem / 44px)
  - SLOP-TIMID-CRAFT     (ERROR): Missing visual/artistic craft (<svg>, feTurbulence, <img>, or atmospheric gradients)
  - SLOP-TIMID-MOTION    (ERROR): Missing motion/interactivity craft (transition, @keyframes, <details>, or interactive JS)

Exit codes:
  0  No ERROR findings (WARNs allowed unless --fail-on-warn)
  1  One or more ERROR findings
  2  CLI usage error or nonexistent file
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional, Tuple


@dataclass(frozen=True)
class Finding:
    severity: str  # "ERROR" | "WARN"
    file: str
    line: int
    rule_id: str
    message: str
    fix_hint: str


# ----------------------------- Helpers ----------------------------- #

def _strip_css_comments_preserve_lines(css: str) -> str:
    """Replace /* ... */ with spaces while preserving newline counts for exact line numbers."""
    def repl(match: re.Match[str]) -> str:
        return "".join("\n" if ch == "\n" else " " for ch in match.group(0))

    return re.sub(r"/\*.*?\*/", repl, css, flags=re.DOTALL)


def _line_of_offset(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def _extract_css_segments(text: str, is_html: bool) -> List[Tuple[str, int]]:
    """Return list of (css_chunk, starting_line_1based)."""
    if not is_html:
        return [(text, 1)]
    segments: List[Tuple[str, int]] = []
    for m in re.finditer(r"<style\b[^>]*>(.*?)</style>", text, flags=re.IGNORECASE | re.DOTALL):
        start_line = _line_of_offset(text, m.start(1))
        segments.append((m.group(1), start_line))
    return segments


def _iter_css_rules(css_clean: str, base_line: int) -> List[Tuple[str, str, int]]:
    """Extract (selector, body, body_start_line) for CSS rules."""
    rules: List[Tuple[str, str, int]] = []
    n = len(css_clean)

    def walk(start: int, end: int) -> None:
        pos = start
        while pos < end:
            brace = css_clean.find("{", pos, end)
            if brace == -1:
                break
            raw_selector = css_clean[pos:brace]
            if ";" in raw_selector:
                raw_selector = raw_selector.rsplit(";", 1)[-1]
            selector = re.sub(r"\s+", " ", raw_selector.strip())
            depth = 1
            j = brace + 1
            while j < end and depth > 0:
                if css_clean[j] == "{":
                    depth += 1
                elif css_clean[j] == "}":
                    depth -= 1
                j += 1
            body = css_clean[brace + 1 : j - 1]
            sel_line = base_line + css_clean.count("\n", 0, pos)
            if selector.startswith("@") and not selector.lower().startswith("@theme"):
                walk(brace + 1, j - 1)
            else:
                rules.append((selector, body, sel_line))
            pos = j

    walk(0, n)
    return rules


# ----------------------------- Rule Implementations ----------------------------- #

SLOP_PURPLE_HEXES = {
    "#6366f1", "#4f46e5", "#818cf8",  # Tailwind indigo
    "#8b5cf6", "#7c3aed", "#a78bfa",  # Tailwind violet
    "#a855f7", "#9333ea", "#c084fc",  # Tailwind purple
    "#667eea", "#764ba2", "#6c5ce7", "#7b2ff7",  # classic AI hero purples
}
SLOP_BLUE_OR_PINK_HEXES = {
    "#3b82f6", "#2563eb", "#60a5fa", "#06b6d4", "#0ea5e9",
    "#ec4899", "#f472b6", "#d946ef", "#22d3ee", "#38bdf8",
    "#6366f1", "#8b5cf6", "#a855f7", "#7c3aed", "#764ba2", "#667eea",
}

GRADIENT_START_RE = re.compile(r"(?:linear|radial|conic)-gradient\s*\(", re.IGNORECASE)


def _iter_gradients(text: str) -> List[Tuple[int, str]]:
    """Return list of (start_offset, inner_args) using balanced parentheses."""
    results: List[Tuple[int, str]] = []
    n = len(text)
    for m in GRADIENT_START_RE.finditer(text):
        pos = m.end()
        depth = 1
        while pos < n and depth > 0:
            ch = text[pos]
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
            pos += 1
        if depth == 0:
            results.append((m.start(), text[m.end() : pos - 1]))
    return results
TW_SLOP_GRADIENT_RE = re.compile(
    r"\bfrom-(?:indigo|violet|purple)-\d{3}\b[^\"'>]*\b(?:via|to)-(?:blue|indigo|violet|purple|cyan|sky|pink|fuchsia)-\d{3}\b"
    r"|\bfrom-(?:blue|cyan|sky)-\d{3}\b[^\"'>]*\b(?:via|to)-(?:indigo|violet|purple|fuchsia)-\d{3}\b",
    re.IGNORECASE,
)

BLACK_SHADOW_PROP_RE = re.compile(
    r"(?:box-shadow|text-shadow|filter)\s*:\s*([^;{}]+)", re.IGNORECASE
)
PURE_BLACK_IN_SHADOW_RE = re.compile(
    r"rgba?\(\s*0\s*[,\s]\s*0\s*[,\s]\s*0(?:\s*[,/]\s*[^)]+)?\)"
    r"|#000(?:000)?(?![0-9a-fA-F])"
    r"|\bblack\b",
    re.IGNORECASE,
)

FONT_DECL_RE = re.compile(
    r"(?:font-family|--font-(?:display|body|sans|heading))\s*:\s*([^;{}]+)",
    re.IGNORECASE,
)
BANNED_PRIMARY_FONTS = {"inter", "roboto", "arial"}

PURE_WHITE_RE = re.compile(
    r"^(?:#fff(?:fff)?|white|rgb\(\s*255\s*[,\s]\s*255\s*[,\s]\s*255\s*\))$",
    re.IGNORECASE,
)
PURE_BLACK_RE = re.compile(
    r"^(?:#000(?:000)?|black|rgb\(\s*0\s*[,\s]\s*0\s*[,\s]\s*0\s*\))$",
    re.IGNORECASE,
)

BG_DECL_RE = re.compile(r"(?:^|[;\s])background(?:-color)?\s*:\s*([^;{}]+)", re.IGNORECASE)
COLOR_DECL_RE = re.compile(r"(?:^|[;\s])color\s*:\s*([^;{}]+)", re.IGNORECASE)
CANVAS_TOKEN_RE = re.compile(r"--color-canvas\s*:\s*([^;{}]+)", re.IGNORECASE)
INK_TOKEN_RE = re.compile(r"--color-ink\s*:\s*([^;{}]+)", re.IGNORECASE)
FONT_SIZE_RE = re.compile(r"font-size\s*:\s*([^;{}]+)", re.IGNORECASE)
TW_DISPLAY_SIZE_RE = re.compile(r"\btext-(?:5xl|6xl|7xl|8xl|9xl)\b|\btext-\[(?:4[4-9]|[5-9]\d|\d{3,})px\]|\btext-\[(?:2\.7[5-9]|2\.[89]\d|[3-9](?:\.\d+)?)rem\]")


def _has_expressive_display_scale(all_css_clean: str, raw_html: str) -> bool:
    """Return True if CSS/HTML defines expressive editorial display sizing (clamp() or >= 2.75rem / 44px)."""
    for m in FONT_SIZE_RE.finditer(all_css_clean):
        val = m.group(1).strip().lower()
        if "clamp(" in val:
            return True
        m_rem = re.search(r"(\d+(?:\.\d+)?)\s*r?em\b", val)
        if m_rem and float(m_rem.group(1)) >= 2.75:
            return True
        m_px = re.search(r"(\d+(?:\.\d+)?)\s*px\b", val)
        if m_px and float(m_px.group(1)) >= 44.0:
            return True
    if TW_DISPLAY_SIZE_RE.search(raw_html):
        return True
    return False


def _has_visual_artistic_craft(all_css_clean: str, raw_html: str) -> bool:
    """Return True if HTML/CSS includes visual craft (inline <svg>, feTurbulence, <img>, or atmospheric gradients)."""
    if re.search(r"<svg\b", raw_html, re.IGNORECASE):
        return True
    if re.search(r"feTurbulence", raw_html, re.IGNORECASE):
        return True
    if re.search(r"<img\b[^>]+src=", raw_html, re.IGNORECASE):
        return True
    if re.search(r"data:image/svg\+xml", raw_html, re.IGNORECASE):
        return True
    if _iter_gradients(all_css_clean):
        return True
    return False


def _has_motion_or_interactivity(all_css_clean: str, raw_html: str) -> bool:
    """Return True if HTML/CSS includes motion or interactive craft."""
    if re.search(r"\btransition(?:-property|-duration)?\s*:", all_css_clean, re.IGNORECASE):
        return True
    if re.search(r"@keyframes\b", all_css_clean, re.IGNORECASE):
        return True
    if re.search(r"<details\b", raw_html, re.IGNORECASE):
        return True
    if re.search(r"<script\b", raw_html, re.IGNORECASE):
        return True
    return False


def audit_file(path: Path, mode: str = "editorial") -> List[Finding]:
    text = path.read_text(encoding="utf-8", errors="replace")
    fname = str(path)
    is_html = path.suffix.lower() in (".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte") or "<html" in text.lower() or "<style" in text.lower()
    is_document_html = path.suffix.lower() in (".html", ".htm") or "<html" in text.lower()
    findings: List[Finding] = []

    css_segments = _extract_css_segments(text, is_html)
    all_css_clean = ""
    all_rules: List[Tuple[str, str, int]] = []

    for chunk, start_line in css_segments:
        clean = _strip_css_comments_preserve_lines(chunk)
        all_css_clean += "\n" + clean
        rules = _iter_css_rules(clean, start_line)
        all_rules.extend(rules)

        # 1. SLOP-GRADIENT in CSS
        for start_off, raw_expr in _iter_gradients(clean):
            expr = raw_expr.lower()
            hexes = set(re.findall(r"#[0-9a-f]{3,8}", expr))
            has_purple = bool(hexes & SLOP_PURPLE_HEXES) or bool(
                re.search(r"\b(?:purple|violet|indigo|blueviolet|mediumslateblue)\b", expr)
            )
            has_blue_or_second = (
                len(hexes & (SLOP_PURPLE_HEXES | SLOP_BLUE_OR_PINK_HEXES)) >= 2
                or bool(re.search(r"\b(?:blue|cyan|indigo|violet|purple|pink|magenta)\b", expr))
            )
            # Also catch oklch purple-blue slop gradients (hue ~260-310 paired with hue ~220-260)
            oklch_hues = [float(h) for h in re.findall(r"oklch\(\s*[\d.]+%?\s+[\d.]+%?\s+([\d.]+)", expr)]
            has_oklch_slop = any(265 <= h <= 315 for h in oklch_hues) and any(215 <= h <= 275 for h in oklch_hues)

            if (has_purple and has_blue_or_second) or has_oklch_slop:
                line = start_line + clean.count("\n", 0, start_off)
                findings.append(
                    Finding(
                        severity="ERROR",
                        file=fname,
                        line=line,
                        rule_id="SLOP-GRADIENT",
                        message="Detected purple-blue AI-slop gradient.",
                        fix_hint="Replace with solid tinted --color-canvas/--color-surface or a subtle painting-harmonized focal glow (<= 12% opacity).",
                    )
                )

        # 2. SLOP-BLACK-SHADOW in CSS
        for m in BLACK_SHADOW_PROP_RE.finditer(clean):
            val = m.group(1)
            if "none" in val.lower() and not PURE_BLACK_IN_SHADOW_RE.search(val):
                continue
            if PURE_BLACK_IN_SHADOW_RE.search(val):
                line = start_line + clean.count("\n", 0, m.start())
                findings.append(
                    Finding(
                        severity="ERROR",
                        file=fname,
                        line=line,
                        rule_id="SLOP-BLACK-SHADOW",
                        message=f"Pure black shadow detected: {m.group(0).strip()[:80]}",
                        fix_hint="Use hue-inherited oklch(... / 0.08-0.12) shadows (diffuse schools), hard offset var(--color-border) (flat schools), or warm focal glow (Hopper).",
                    )
                )

        # 3. SLOP-DEFAULT-FONT in CSS
        for m in FONT_DECL_RE.finditer(clean):
            first_font = m.group(1).split(",")[0].strip().strip("\"'").lower()
            if first_font in BANNED_PRIMARY_FONTS:
                line = start_line + clean.count("\n", 0, m.start())
                findings.append(
                    Finding(
                        severity="ERROR",
                        file=fname,
                        line=line,
                        rule_id="SLOP-DEFAULT-FONT",
                        message=f"Banned generic default font '{first_font}' used as primary family.",
                        fix_hint="Use a curated painting-aligned pairing (e.g. Fraunces + IBM Plex Sans, Space Grotesk + Plus Jakarta Sans, Instrument Serif + DM Sans, Shippori Mincho, or Noto Serif/Sans SC).",
                    )
                )

    # Tailwind purple-blue slop gradients in HTML/JSX
    if is_html:
        for m in TW_SLOP_GRADIENT_RE.finditer(text):
            line = _line_of_offset(text, m.start())
            findings.append(
                Finding(
                    severity="ERROR",
                    file=fname,
                    line=line,
                    rule_id="SLOP-GRADIENT",
                    message=f"Tailwind purple-blue slop gradient class: {m.group(0)[:80]}",
                    fix_hint="Remove purple/indigo-to-blue gradient classes and use your preset's --color-canvas and --color-surface tokens.",
                )
            )
        # Inline style black shadows or pure white body background
        for m in re.finditer(r'style\s*=\s*["\']([^"\']+)["\']', text, flags=re.IGNORECASE):
            st = m.group(1)
            line = _line_of_offset(text, m.start())
            if "shadow" in st.lower() and PURE_BLACK_IN_SHADOW_RE.search(st):
                findings.append(
                    Finding(
                        severity="ERROR",
                        file=fname,
                        line=line,
                        rule_id="SLOP-BLACK-SHADOW",
                        message="Pure black shadow inside inline style attribute.",
                        fix_hint="Replace pure black shadow with hue-tinted or movement-true elevation token.",
                    )
                )

    # 4 & 5 & 6. Rule-level checks: pure white canvas, pure black ink, accent overuse, focus-visible
    has_focus_visible = bool(re.search(r":focus-visible\b", all_css_clean))
    has_interactive_styles = False
    accent_bg_selectors: List[Tuple[str, int]] = []
    has_centered_hero_css = False
    has_3col_grid_css = False
    has_large_card_radius = False

    for selector, body, line in all_rules:
        sel_low = selector.lower()
        if any(tok in sel_low for tok in ("button", "input", "select", "textarea", ".btn", "a:", "a ", "[role=\"tab\"]")):
            has_interactive_styles = True

        # Pure white canvas check
        for m in CANVAS_TOKEN_RE.finditer(body):
            val = m.group(1).strip()
            if PURE_WHITE_RE.match(val):
                findings.append(
                    Finding(
                        severity="ERROR",
                        file=fname,
                        line=line,
                        rule_id="SLOP-PURE-WHITE",
                        message="--color-canvas is pure white (#FFFFFF).",
                        fix_hint="Tint --color-canvas to a low-chroma paper/gesso neutral (e.g. oklch(0.955 0.012 88)).",
                    )
                )

        if any(s.strip() in ("body", "html", "html, body") for s in sel_low.split(",")):
            for m in BG_DECL_RE.finditer(body):
                val = m.group(1).strip()
                if PURE_WHITE_RE.match(val):
                    findings.append(
                        Finding(
                            severity="ERROR",
                            file=fname,
                            line=line,
                            rule_id="SLOP-PURE-WHITE",
                            message=f"Pure white page background on '{selector}'.",
                            fix_hint="Set body background to var(--color-canvas) using a tinted low-chroma neutral.",
                        )
                    )
            for m in COLOR_DECL_RE.finditer(body):
                val = m.group(1).strip()
                if PURE_BLACK_RE.match(val):
                    findings.append(
                        Finding(
                            severity="WARN",
                            file=fname,
                            line=line,
                            rule_id="SLOP-PURE-BLACK-TEXT",
                            message=f"Pure #000000 text on '{selector}'.",
                            fix_hint="Use tinted charcoal/indigo/umber ink (var(--color-ink), oklch L 0.19-0.29).",
                        )
                    )

        for m in INK_TOKEN_RE.finditer(body):
            val = m.group(1).strip()
            if PURE_BLACK_RE.match(val):
                findings.append(
                    Finding(
                        severity="WARN",
                        file=fname,
                        line=line,
                        rule_id="SLOP-PURE-BLACK-TEXT",
                        message="--color-ink is pure #000000.",
                        fix_hint="Use tinted charcoal, umber, indigo, or pine-soot ink instead of pure black.",
                    )
                )

        # outline: none without :focus-visible
        if re.search(r"outline\s*:\s*(?:none|0)\b", body, re.IGNORECASE) and not has_focus_visible:
            findings.append(
                Finding(
                    severity="ERROR",
                    file=fname,
                    line=line,
                    rule_id="SLOP-MISSING-FOCUS",
                    message=f"'outline: none/0' on '{selector}' with no :focus-visible rule in file.",
                    fix_hint="Add explicit :focus-visible { outline: 2px solid var(--color-accent); outline-offset: 2px; }.",
                )
            )

        # Accent overuse heuristic (ignore interactive/micro selectors like active/hover/dot/badge/seal/btn-primary)
        for m in BG_DECL_RE.finditer(body):
            val = m.group(1).strip()
            if re.search(r"var\(\s*--color-accent\s*\)", val):
                if not re.search(r"(?:hover|active|focus|checked|primary|cta|seal|badge|dot|pill|bar|tab|selected)", sel_low):
                    accent_bg_selectors.append((selector, line))

        # Centered hero + 3 rounded cards CSS clues
        if "hero" in sel_low and re.search(r"text-align\s*:\s*center", body, re.IGNORECASE):
            has_centered_hero_css = True
        if re.search(r"grid-template-columns\s*:\s*repeat\(\s*3\s*,", body, re.IGNORECASE):
            if any(k in sel_low for k in ("card", "feature", "grid", "benefit")):
                has_3col_grid_css = True
        if any(k in sel_low for k in ("card", "feature")):
            m_rad = re.search(r"border-radius\s*:\s*(\d+)px", body, re.IGNORECASE)
            if m_rad and int(m_rad.group(1)) >= 12:
                has_large_card_radius = True

    # Missing :focus-visible overall
    if (has_interactive_styles or (is_html and re.search(r"<(?:button|input|a\s+href)", text, re.IGNORECASE))) and not has_focus_visible:
        if all_css_clean.strip():
            findings.append(
                Finding(
                    severity="ERROR",
                    file=fname,
                    line=1,
                    rule_id="SLOP-MISSING-FOCUS",
                    message="Interactive controls present but stylesheet defines zero :focus-visible rules.",
                    fix_hint="Define :focus-visible with a high-contrast ring using var(--color-accent).",
                )
            )

    # Accent overuse threshold
    if len(accent_bg_selectors) >= 6:
        first_sel, first_line = accent_bg_selectors[0]
        findings.append(
            Finding(
                severity="ERROR",
                file=fname,
                line=first_line,
                rule_id="SLOP-ACCENT-OVERUSE",
                message=f"--color-accent used as solid background on {len(accent_bg_selectors)} structural selectors (starting at '{first_sel}').",
                fix_hint="Keep accent fills <= 5% viewport area (primary CTA, active indicators, and small seals only).",
            )
        )
    elif len(accent_bg_selectors) >= 4:
        first_sel, first_line = accent_bg_selectors[0]
        findings.append(
            Finding(
                severity="WARN",
                file=fname,
                line=first_line,
                rule_id="SLOP-ACCENT-OVERUSE",
                message=f"--color-accent used as solid background on {len(accent_bg_selectors)} structural selectors (starting at '{first_sel}').",
                fix_hint="Verify total accent area remains <= 5% of the viewport.",
            )
        )

    # 7. Centered hero + 3 rounded icon cards heuristic
    if is_html:
        tw_centered_hero = bool(re.search(r'class="[^"]*hero[^"]*text-center|class="[^"]*text-center[^"]*hero', text, re.IGNORECASE))
        tw_3cards = bool(re.search(r"grid-cols-3", text)) and bool(re.search(r"rounded-(?:xl|2xl|3xl)", text))
        card_count = len(re.findall(r'class="[^"]*\b(?:feature-card|icon-card|card)\b', text, re.IGNORECASE))
        if (has_centered_hero_css or tw_centered_hero) and ((has_3col_grid_css and has_large_card_radius) or tw_3cards) and card_count >= 3:
            hero_m = re.search(r"hero", text, re.IGNORECASE)
            hero_line = _line_of_offset(text, hero_m.start()) if hero_m else 1
            findings.append(
                Finding(
                    severity="ERROR",
                    file=fname,
                    line=hero_line,
                    rule_id="SLOP-HERO-3CARDS",
                    message="Detected generic centered hero + 3 equal rounded cards layout cliché.",
                    fix_hint="Replace with an asymmetric 2-column hero and movement-true layout (Mondrian hairline grid, Song ruled catalog, Hokusai asymmetric plate, or Hopper window strip).",
                )
            )

    # 8. Editorial-mode checks against timid color-only skinning (HTML documents only)
    if mode == "editorial" and is_document_html:
        if not _has_expressive_display_scale(all_css_clean, text):
            findings.append(
                Finding(
                    severity="ERROR",
                    file=fname,
                    line=1,
                    rule_id="SLOP-TIMID-DISPLAY",
                    message="Editorial HTML lacks expressive display typography scale (no font-size clamp() or >= 2.75rem / 44px heading).",
                    fix_hint="Give the hero <h1> dramatic editorial scale (e.g. font-size: clamp(3rem, 7vw, 6rem)) with tight line-height and curated display serif/Mincho/Songti pairing.",
                )
            )

        if not _has_visual_artistic_craft(all_css_clean, text):
            findings.append(
                Finding(
                    severity="ERROR",
                    file=fname,
                    line=1,
                    rule_id="SLOP-TIMID-CRAFT",
                    message="Editorial HTML lacks visual/artistic craft (no artwork <img>, inline <svg>, feTurbulence texture, or atmospheric gradient layers).",
                    fix_hint="Move beyond color-only skinning: integrate cropped artwork plates (./assets/painting.<ext>), inline SVG feTurbulence paper/canvas grain, custom SVG motifs, or atmospheric gradients.",
                )
            )

        if not _has_motion_or_interactivity(all_css_clean, text):
            findings.append(
                Finding(
                    severity="ERROR",
                    file=fname,
                    line=1,
                    rule_id="SLOP-TIMID-MOTION",
                    message="Editorial HTML lacks motion or interactive craft (no CSS transition, @keyframes, <details>, or interactive JS).",
                    fix_hint="Add movement-true transitions, scroll-linked IntersectionObserver reveals, hover plate shifts, or expandable exhibition drawers/cards.",
                )
            )

    return findings


# ----------------------------- CLI Entrypoint ----------------------------- #

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="audit_slop.py",
        description="Static detector for AI-slop & timid-skinning UI anti-patterns in HTML and CSS files.",
    )
    p.add_argument(
        "files",
        nargs="+",
        help="HTML and/or CSS files to inspect.",
    )
    p.add_argument(
        "--mode",
        choices=("editorial", "app"),
        default="editorial",
        help="Audit intensity mode: 'editorial' (default, checks timid color-only skinning) or 'app' (compact SaaS/tool mode).",
    )
    p.add_argument(
        "--fail-on-warn",
        action="store_true",
        help="Exit with code 1 on WARN findings as well as ERROR findings.",
    )
    return p


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    if not (argv if argv is not None else sys.argv[1:]):
        parser.print_help(sys.stderr)
        return 2
    args = parser.parse_args(argv)

    all_findings: List[Finding] = []
    for f in args.files:
        path = Path(f)
        if not path.is_file():
            print(f"Error: file not found: {f}", file=sys.stderr)
            return 2
        all_findings.extend(audit_file(path, mode=args.mode))

    errors = [x for x in all_findings if x.severity == "ERROR"]
    warns = [x for x in all_findings if x.severity == "WARN"]

    for item in all_findings:
        print(f"[{item.severity}] {item.file}:{item.line} {item.rule_id} — {item.message}")
        print(f"        Fix: {item.fix_hint}")

    if not all_findings:
        print(f"Anti-Slop Audit ({args.mode}): CLEAN ({len(args.files)} file(s) checked, 0 ERROR, 0 WARN)")
        return 0

    print(f"\nAnti-Slop Audit ({args.mode}) Summary: {len(errors)} ERROR, {len(warns)} WARN across {len(args.files)} file(s)")
    if errors or (args.fail_on_warn and warns):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
