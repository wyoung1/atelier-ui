#!/usr/bin/env python3
"""WCAG 2.1 contrast ratio auditor for atelier-ui CSS/HTML files.

Zero third-party dependencies (Python 3 standard library only).
Supports hex (#RGB, #RGBA, #RRGGBB, #RRGGBBAA), rgb()/rgba(), and oklch() colors,
accurate OKLCH -> OKLab -> linear sRGB -> WCAG 2.1 relative luminance conversion,
alpha compositing, explicit CLI pairs, CSS comment declarations, HTML data-audit-pair(s),
and scoped ink-on-surface heuristics.

Exit codes:
  0  All checked pairs pass
  1  One or more pairs fail contrast threshold
  2  CLI usage error or invalid input
"""

from __future__ import annotations

import argparse
import math
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple


RGBA = Tuple[float, float, float, float]  # sRGB channels in [0, 1], alpha in [0, 1]


@dataclass(frozen=True)
class AuditPair:
    source: str
    scope: str
    fg_label: str
    bg_label: str
    fg_raw: str
    bg_raw: str
    fg_rgba: RGBA
    bg_rgba: RGBA
    threshold: float
    origin: str  # "cli" | "annotation" | "heuristic"


# ----------------------------- Color Parsing & Math ----------------------------- #

HEX_RE = re.compile(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")
RGB_RE = re.compile(r"^rgba?\(\s*([^)]+)\s*\)$", re.IGNORECASE)
OKLCH_RE = re.compile(r"^oklch\(\s*([^)]+)\s*\)$", re.IGNORECASE)


def _clamp01(v: float) -> float:
    return 0.0 if v < 0.0 else (1.0 if v > 1.0 else v)


def _parse_alpha(token: str) -> float:
    token = token.strip()
    if token.endswith("%"):
        return _clamp01(float(token[:-1]) / 100.0)
    return _clamp01(float(token))


def _parse_angle_deg(token: str) -> float:
    token = token.strip().lower()
    if token.endswith("deg"):
        return float(token[:-3])
    if token.endswith("rad"):
        return math.degrees(float(token[:-3]))
    if token.endswith("grad"):
        return float(token[:-4]) * 0.9
    if token.endswith("turn"):
        return float(token[:-4]) * 360.0
    return float(token)


def oklch_to_srgb(L: float, C: float, h_deg: float, alpha: float = 1.0) -> RGBA:
    """Convert CSS OKLCH (L in [0,1], C >= 0, h in degrees) to sRGB RGBA in [0,1]."""
    h_rad = math.radians(h_deg)
    a = C * math.cos(h_rad)
    b = C * math.sin(h_rad)

    # OKLab to LMS (Björn Ottosson's exact reference matrices)
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b

    l = l_ * l_ * l_
    m = m_ * m_ * m_
    s = s_ * s_ * s_

    # LMS to linear sRGB
    r_lin = +4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g_lin = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    b_lin = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s

    def compand(c: float) -> float:
        c = _clamp01(c)
        if c <= 0.0031308:
            return 12.92 * c
        return 1.055 * (c ** (1.0 / 2.4)) - 0.055

    return (compand(r_lin), compand(g_lin), compand(b_lin), _clamp01(alpha))


def parse_color(raw: str) -> Optional[RGBA]:
    """Parse hex, rgb()/rgba(), or oklch() string into sRGB RGBA tuple in [0,1]."""
    s = raw.strip()
    if not s:
        return None

    # Strip !important if present
    s = re.sub(r"\s*!important\s*$", "", s, flags=re.IGNORECASE).strip()

    # Hex
    m = HEX_RE.match(s)
    if m:
        h = m.group(1)
        if len(h) in (3, 4):
            r = int(h[0] * 2, 16) / 255.0
            g = int(h[1] * 2, 16) / 255.0
            b = int(h[2] * 2, 16) / 255.0
            a = int(h[3] * 2, 16) / 255.0 if len(h) == 4 else 1.0
            return (r, g, b, a)
        r = int(h[0:2], 16) / 255.0
        g = int(h[2:4], 16) / 255.0
        b = int(h[4:6], 16) / 255.0
        a = int(h[6:8], 16) / 255.0 if len(h) == 8 else 1.0
        return (r, g, b, a)

    # rgb() / rgba()
    m = RGB_RE.match(s)
    if m:
        inner = m.group(1).strip()
        alpha = 1.0
        if "/" in inner:
            left, right = inner.split("/", 1)
            alpha = _parse_alpha(right)
            parts = [p for p in re.split(r"[\s,]+", left.strip()) if p]
        elif "," in inner:
            parts = [p.strip() for p in inner.split(",") if p.strip()]
            if len(parts) == 4:
                alpha = _parse_alpha(parts[3])
                parts = parts[:3]
        else:
            parts = [p for p in inner.split() if p]
            if len(parts) == 4:
                alpha = _parse_alpha(parts[3])
                parts = parts[:3]
        if len(parts) != 3:
            return None
        try:
            channels: List[float] = []
            for p in parts:
                if p.endswith("%"):
                    channels.append(_clamp01(float(p[:-1]) / 100.0))
                else:
                    channels.append(_clamp01(float(p) / 255.0))
            return (channels[0], channels[1], channels[2], alpha)
        except ValueError:
            return None

    # oklch()
    m = OKLCH_RE.match(s)
    if m:
        inner = m.group(1).strip()
        alpha = 1.0
        if "/" in inner:
            left, right = inner.split("/", 1)
            try:
                alpha = _parse_alpha(right)
            except ValueError:
                return None
            parts = [p for p in left.strip().split() if p]
        else:
            parts = [p for p in inner.split() if p]
        if len(parts) != 3:
            return None
        try:
            l_str, c_str, h_str = parts
            L = float(l_str[:-1]) / 100.0 if l_str.endswith("%") else float(l_str)
            C = float(c_str[:-1]) * 0.004 if c_str.endswith("%") else float(c_str)
            H = 0.0 if h_str.lower() == "none" else _parse_angle_deg(h_str)
            return oklch_to_srgb(L, C, H, alpha)
        except ValueError:
            return None

    return None


def composite_over(fg: RGBA, bg: RGBA) -> RGBA:
    """Alpha-composite foreground over opaque background."""
    fa = fg[3]
    if fa >= 0.9999:
        return (fg[0], fg[1], fg[2], 1.0)
    r = fg[0] * fa + bg[0] * (1.0 - fa)
    g = fg[1] * fa + bg[1] * (1.0 - fa)
    b = fg[2] * fa + bg[2] * (1.0 - fa)
    return (_clamp01(r), _clamp01(g), _clamp01(b), 1.0)


def relative_luminance(rgb: RGBA) -> float:
    """WCAG 2.1 relative luminance."""
    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * lin(rgb[0]) + 0.7152 * lin(rgb[1]) + 0.0722 * lin(rgb[2])


def contrast_ratio(fg: RGBA, bg: RGBA) -> float:
    """WCAG 2.1 contrast ratio in [1, 21]."""
    eff_fg = composite_over(fg, bg)
    l1 = relative_luminance(eff_fg)
    l2 = relative_luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def apca_lc_estimate(fg: RGBA, bg: RGBA) -> float:
    """Approximate APCA-W3 Lc polarity-aware lightness contrast (informational)."""
    eff_fg = composite_over(fg, bg)
    def y_apca(c: RGBA) -> float:
        y = 0.2126729 * (c[0] ** 2.4) + 0.7151522 * (c[1] ** 2.4) + 0.0721750 * (c[2] ** 2.4)
        return y if y >= 0.022 else y + (0.022 - y) ** 1.414

    y_txt = y_apca(eff_fg)
    y_bg = y_apca(bg)
    if abs(y_bg - y_txt) < 0.0005:
        return 0.0
    if y_bg > y_txt:
        sapc = (y_bg ** 0.56 - y_txt ** 0.57) * 1.14
        return 0.0 if sapc < 0.1 else (sapc - 0.027) * 100.0
    sapc = (y_bg ** 0.65 - y_txt ** 0.62) * 1.14
    return 0.0 if sapc > -0.1 else (sapc + 0.027) * 100.0


def rgba_to_hex(c: RGBA) -> str:
    return "#{:02X}{:02X}{:02X}".format(
        round(_clamp01(c[0]) * 255),
        round(_clamp01(c[1]) * 255),
        round(_clamp01(c[2]) * 255),
    )


# ----------------------------- CSS / HTML Extraction ----------------------------- #

STYLE_TAG_RE = re.compile(r"<style\b[^>]*>(.*?)</style>", re.IGNORECASE | re.DOTALL)
DATA_AUDIT_RE = re.compile(
    r'data-audit-pairs?\s*=\s*["\']([^"\']+)["\']', re.IGNORECASE
)
AUDIT_COMMENT_RE = re.compile(
    r"/\*\s*audit\s*:\s*(.+?)\s*\*/", re.IGNORECASE | re.DOTALL
)
PAIR_EXPR_RE = re.compile(
    r"^\s*(?P<fg>--[a-zA-Z0-9_-]+|#[0-9a-fA-F]{3,8}|(?:rgba?|oklch)\([^)]+\))\s+"
    r"on\s+"
    r"(?P<bg>--[a-zA-Z0-9_-]+|#[0-9a-fA-F]{3,8}|(?:rgba?|oklch)\([^)]+\))"
    r"(?:\s*(?:>=|@)?\s*(?P<thresh>\d+(?:\.\d+)?|large|ui|aa|aaa))?\s*$",
    re.IGNORECASE,
)
VAR_DECL_RE = re.compile(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;{}]+?)\s*(?:;|$)")
VAR_REF_RE = re.compile(r"^var\(\s*(--[a-zA-Z0-9_-]+)(?:\s*,\s*([^)]+))?\s*\)$")


def _extract_css_blocks(css: str) -> List[Tuple[str, str]]:
    """Extract leaf CSS rule blocks as (selector, body) handling nested @media/@supports."""
    blocks: List[Tuple[str, str]] = []
    n = len(css)
    i = 0

    def walk(start: int, end: int, prefix: str = "") -> None:
        pos = start
        while pos < end:
            # Skip comments outside rules so they don't pollute selectors
            if css.startswith("/*", pos):
                close = css.find("*/", pos + 2, end)
                pos = end if close == -1 else close + 2
                continue
            brace = css.find("{", pos, end)
            if brace == -1:
                break
            header = css[pos:brace].strip()
            # Find matching closing brace
            depth = 1
            j = brace + 1
            while j < end and depth > 0:
                if css.startswith("/*", j):
                    close = css.find("*/", j + 2, end)
                    j = end if close == -1 else close + 2
                    continue
                if css[j] == "{":
                    depth += 1
                elif css[j] == "}":
                    depth -= 1
                j += 1
            body = css[brace + 1 : j - 1]
            # Strip comments and preceding at-rule statements (e.g. @import "...";) from header
            clean_header = re.sub(r"/\*.*?\*/", "", header, flags=re.DOTALL)
            if ";" in clean_header:
                clean_header = clean_header.rsplit(";", 1)[-1]
            clean_header = re.sub(r"\s+", " ", clean_header).strip()
            if clean_header.startswith("@") and not clean_header.lower().startswith("@theme"):
                # Recurse into @media / @supports / @layer
                walk(brace + 1, j - 1, prefix=f"{prefix}{clean_header} > ")
            else:
                blocks.append((f"{prefix}{clean_header or ':root'}", body))
            pos = j

    walk(0, n)
    return blocks


def _parse_threshold(spec: Optional[str], default: float) -> float:
    if not spec:
        return default
    low = spec.lower()
    if low in ("large", "ui"):
        return 3.0
    if low == "aa":
        return 4.5
    if low == "aaa":
        return 7.0
    return float(spec)


def _resolve_color(
    token_or_color: str,
    local_vars: Dict[str, str],
    global_vars: Dict[str, str],
    depth: int = 0,
) -> Tuple[Optional[RGBA], str]:
    """Resolve a color literal or CSS custom property name to (RGBA, raw_value)."""
    if depth > 6:
        return None, token_or_color
    val = token_or_color.strip()
    if val.startswith("--"):
        raw = local_vars.get(val) or global_vars.get(val)
        if raw is None:
            return None, val
        val = raw.strip()
    m_var = VAR_REF_RE.match(val)
    if m_var:
        ref_name = m_var.group(1)
        fallback = m_var.group(2)
        rgba, resolved_raw = _resolve_color(ref_name, local_vars, global_vars, depth + 1)
        if rgba is not None:
            return rgba, resolved_raw
        if fallback:
            return _resolve_color(fallback, local_vars, global_vars, depth + 1)
        return None, val
    return parse_color(val), val


def _parse_audit_specs(raw_spec: str, default_thresh: float) -> List[Tuple[str, str, float]]:
    results: List[Tuple[str, str, float]] = []
    for chunk in re.split(r"[;\n]+", raw_spec):
        chunk = chunk.strip()
        if not chunk:
            continue
        m = PAIR_EXPR_RE.match(chunk)
        if m:
            results.append(
                (m.group("fg"), m.group("bg"), _parse_threshold(m.group("thresh"), default_thresh))
            )
    return results


def _heuristic_pairs_for_scope(
    scope_vars: Dict[str, str],
    global_vars: Dict[str, str],
    default_thresh: float,
) -> List[Tuple[str, str, float]]:
    """Infer sensible fg/bg pairs within a CSS scope defining tokens."""
    pairs: List[Tuple[str, str, float]] = []
    keys = set(scope_vars.keys())
    all_keys = keys | set(global_vars.keys())

    # Identify surfaces defined in this scope (or fallback to global canvas if ink is defined here)
    bg_candidates = [k for k in ("--color-canvas", "--color-surface", "--color-bg", "--bg") if k in keys]
    fg_candidates = [
        k for k in sorted(keys)
        if any(p in k for p in ("-ink", "-text", "-fg"))
        and "accent-ink" not in k
        and "on-accent" not in k
        and "disabled" not in k
    ]

    if fg_candidates and not bg_candidates:
        for fallback_bg in ("--color-canvas", "--color-surface", "--color-bg"):
            if fallback_bg in all_keys:
                bg_candidates.append(fallback_bg)
                break

    for fg in fg_candidates:
        for bg in bg_candidates:
            if fg != bg:
                pairs.append((fg, bg, default_thresh))

    # Accent ink on accent
    if "--color-accent" in keys or "--color-accent-ink" in keys:
        if "--color-accent" in all_keys and "--color-accent-ink" in all_keys:
            pairs.append(("--color-accent-ink", "--color-accent", default_thresh))
        elif "--color-accent" in all_keys and "--color-on-accent" in all_keys:
            pairs.append(("--color-on-accent", "--color-accent", default_thresh))

    # Semantic tokens on canvas
    primary_bg = "--color-canvas" if "--color-canvas" in all_keys else (bg_candidates[0] if bg_candidates else None)
    if primary_bg:
        for sem in ("--color-success", "--color-warning", "--color-danger", "--color-info"):
            if sem in keys:
                pairs.append((sem, primary_bg, default_thresh))

    return pairs


def extract_pairs_from_file(
    path: Path, default_thresh: float, use_heuristics: bool
) -> Tuple[List[AuditPair], Dict[str, str]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    is_html = path.suffix.lower() in (".html", ".htm", ".vue", ".svelte") or "<style" in text.lower()

    css_chunks = STYLE_TAG_RE.findall(text) if is_html else [text]
    combined_css = "\n".join(css_chunks)

    # First pass: collect global (:root / @theme) variables
    blocks = _extract_css_blocks(combined_css)
    global_vars: Dict[str, str] = {}
    parsed_blocks: List[Tuple[str, str, Dict[str, str]]] = []

    for selector, body in blocks:
        # Remove comments before variable parsing so commented-out tokens are ignored
        body_no_comments = re.sub(r"/\*.*?\*/", "", body, flags=re.DOTALL)
        local_vars: Dict[str, str] = {}
        for m in VAR_DECL_RE.finditer(body_no_comments):
            var_name, var_val = m.group(1).strip(), m.group(2).strip()
            # Keep only parseable color literals or var() references so fallback hex isn't overwritten by non-color
            if parse_color(var_val) is not None or VAR_REF_RE.match(var_val):
                local_vars[var_name] = var_val
        if any(s.strip() in (":root", "@theme", "html", "body") for s in selector.split(",")):
            global_vars.update(local_vars)
        parsed_blocks.append((selector, body, local_vars))

    pairs: List[AuditPair] = []
    seen: set[Tuple[str, str, str]] = set()

    def add_pair(
        scope: str,
        fg_tok: str,
        bg_tok: str,
        thresh: float,
        local_vars: Dict[str, str],
        origin: str,
    ) -> None:
        key = (scope, fg_tok, bg_tok)
        if key in seen:
            return
        fg_rgba, fg_raw = _resolve_color(fg_tok, local_vars, global_vars)
        bg_rgba, bg_raw = _resolve_color(bg_tok, local_vars, global_vars)
        if fg_rgba is None or bg_rgba is None:
            return
        seen.add(key)
        pairs.append(
            AuditPair(
                source=str(path),
                scope=scope,
                fg_label=fg_tok,
                bg_label=bg_tok,
                fg_raw=fg_raw,
                bg_raw=bg_raw,
                fg_rgba=fg_rgba,
                bg_rgba=bg_rgba,
                threshold=thresh,
                origin=origin,
            )
        )

    # Top-level comments outside rule blocks
    for m_com in AUDIT_COMMENT_RE.finditer(combined_css):
        pass  # handled per-block below; also capture any top-level annotations

    for selector, body, local_vars in parsed_blocks:
        # 1. Explicit /* audit: ... */ comments inside this block
        for m_com in AUDIT_COMMENT_RE.finditer(body):
            for fg_tok, bg_tok, thresh in _parse_audit_specs(m_com.group(1), default_thresh):
                add_pair(selector, fg_tok, bg_tok, thresh, local_vars, "annotation")

        # 2. Scoped heuristic pairing
        if use_heuristics and local_vars:
            for fg_tok, bg_tok, thresh in _heuristic_pairs_for_scope(local_vars, global_vars, default_thresh):
                add_pair(selector, fg_tok, bg_tok, thresh, local_vars, "heuristic")

    # 3. HTML data-audit-pair / data-audit-pairs attributes
    if is_html:
        for m_attr in DATA_AUDIT_RE.finditer(text):
            for fg_tok, bg_tok, thresh in _parse_audit_specs(m_attr.group(1), default_thresh):
                add_pair("html[data-audit-pair]", fg_tok, bg_tok, thresh, global_vars, "annotation")

    return pairs, global_vars


# ----------------------------- CLI Entrypoint ----------------------------- #

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="audit_contrast.py",
        description="Verify WCAG 2.1 contrast ratios for OKLCH, hex, and rgb() colors in CSS/HTML.",
    )
    p.add_argument(
        "files",
        nargs="*",
        help="CSS or HTML files to audit.",
    )
    p.add_argument(
        "--fg",
        help="Explicit foreground color (hex, rgb(), oklch(), or --token if a file is provided).",
    )
    p.add_argument(
        "--bg",
        help="Explicit background color (hex, rgb(), oklch(), or --token if a file is provided).",
    )
    p.add_argument(
        "--threshold",
        type=float,
        default=4.5,
        help="Minimum WCAG 2.1 contrast ratio (default: 4.5 for normal text; use 3.0 for large/UI).",
    )
    p.add_argument(
        "--large",
        action="store_true",
        help="Shortcut for --threshold 3.0 (WCAG AA large text / UI components).",
    )
    p.add_argument(
        "--no-heuristics",
        action="store_true",
        help="Only check explicit --fg/--bg and /* audit: ... */ / data-audit-pair declarations.",
    )
    return p


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    threshold = 3.0 if args.large else args.threshold
    if threshold < 1.0 or threshold > 21.0:
        print("Error: --threshold must be between 1.0 and 21.0", file=sys.stderr)
        return 2

    if bool(args.fg) != bool(args.bg):
        print("Error: --fg and --bg must be provided together.", file=sys.stderr)
        return 2

    if not args.files and not (args.fg and args.bg):
        parser.print_help(sys.stderr)
        return 2

    all_pairs: List[AuditPair] = []
    merged_global_vars: Dict[str, str] = {}

    for f in args.files:
        path = Path(f)
        if not path.is_file():
            print(f"Error: file not found: {f}", file=sys.stderr)
            return 2
        file_pairs, gvars = extract_pairs_from_file(
            path, default_thresh=threshold, use_heuristics=not args.no_heuristics
        )
        all_pairs.extend(file_pairs)
        merged_global_vars.update(gvars)

    if args.fg and args.bg:
        fg_rgba, fg_raw = _resolve_color(args.fg, merged_global_vars, merged_global_vars)
        bg_rgba, bg_raw = _resolve_color(args.bg, merged_global_vars, merged_global_vars)
        if fg_rgba is None:
            print(f"Error: could not parse --fg color '{args.fg}'", file=sys.stderr)
            return 2
        if bg_rgba is None:
            print(f"Error: could not parse --bg color '{args.bg}'", file=sys.stderr)
            return 2
        all_pairs.append(
            AuditPair(
                source="CLI",
                scope="explicit",
                fg_label=args.fg,
                bg_label=args.bg,
                fg_raw=fg_raw,
                bg_raw=bg_raw,
                fg_rgba=fg_rgba,
                bg_rgba=bg_rgba,
                threshold=threshold,
                origin="cli",
            )
        )

    if not all_pairs:
        print("No color pairs found to audit. Add --color-* tokens or /* audit: --fg on --bg */ comments.", file=sys.stderr)
        return 2

    passed = 0
    failed = 0

    for pair in all_pairs:
        ratio = contrast_ratio(pair.fg_rgba, pair.bg_rgba)
        lc = apca_lc_estimate(pair.fg_rgba, pair.bg_rgba)
        ok = ratio >= pair.threshold
        status = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
        else:
            failed += 1
        fg_hex = rgba_to_hex(pair.fg_rgba)
        bg_hex = rgba_to_hex(pair.bg_rgba)
        print(
            f"[{status}] {ratio:5.2f}:1 (req >= {pair.threshold:.1f}:1, APCA Lc {abs(lc):4.1f}) "
            f"| {pair.source} ({pair.scope}) "
            f"| {pair.fg_label} ({fg_hex}) on {pair.bg_label} ({bg_hex}) [{pair.origin}]"
        )

    total = passed + failed
    print(f"\nContrast Audit Summary: {passed}/{total} PASS, {failed} FAIL")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
