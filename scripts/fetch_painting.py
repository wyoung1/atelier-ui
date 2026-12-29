#!/usr/bin/env python3
"""Fetch high-resolution public-domain painting images for atelier-ui.

Zero third-party dependencies (Python 3 standard library only).
Supports English and Chinese painting names via built-in alias normalization and
queries reliable open public-domain APIs in fallback order:
  1. Art Institute of Chicago API (IIIF)
  2. Metropolitan Museum of Art Collection API
  3. Wikimedia Commons API

Downloads the best verified high-resolution image (>= 600px wide, valid JPEG/PNG/WebP
magic bytes) to <output-dir>/painting.<ext>, writes <output-dir>/painting-meta.json,
and prints a structured JSON summary to stdout.

Usage:
  python3 scripts/fetch_painting.py "The Great Wave off Kanagawa" --output-dir assets
  python3 scripts/fetch_painting.py "千里江山图" --output-dir assets --max-width 2000
"""

from __future__ import annotations

import argparse
import html
import json
import re
import socket
import struct
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple


USER_AGENT = "atelier-ui/2.0 (https://github.com/atelier-ui; public-domain-art-fetcher; Python-urllib)"
HTTP_TIMEOUT = 20
MIN_WIDTH = 600

# Built-in Chinese (and bilingual) classic painting alias map.
# Each entry maps normalized query -> (search_title, optional_artist_hint, extra_commons_query)
PAINTING_ALIASES: Dict[str, Tuple[str, str, str]] = {
    "千里江山图": (
        "A Thousand Li of Rivers and Mountains",
        "Wang Ximeng",
        "王希孟 千里江山图",
    ),
    "神奈川冲浪里": (
        "The Great Wave off Kanagawa",
        "Katsushika Hokusai",
        "Great Wave off Kanagawa Hokusai",
    ),
    "神奈川冲浪裏": (
        "The Great Wave off Kanagawa",
        "Katsushika Hokusai",
        "Great Wave off Kanagawa Hokusai",
    ),
    "夜鹰": (
        "Nighthawks",
        "Edward Hopper",
        "Nighthawks by Edward Hopper",
    ),
    "星月夜": (
        "The Starry Night",
        "Vincent van Gogh",
        "Van Gogh Starry Night",
    ),
    "星空": (
        "The Starry Night",
        "Vincent van Gogh",
        "Van Gogh Starry Night",
    ),
    "戴珍珠耳环的少女": (
        "Girl with a Pearl Earring",
        "Johannes Vermeer",
        "Meisje met de parel Vermeer",
    ),
    "睡莲": (
        "Water Lilies",
        "Claude Monet",
        "Claude Monet Water Lilies",
    ),
    "富春山居图": (
        "Dwelling in the Fuchun Mountains",
        "Huang Gongwang",
        "富春山居图 黄公望",
    ),
    "清明上河图": (
        "Along the River During the Qingming Festival",
        "Zhang Zeduan",
        "清明上河图 张择端",
    ),
    "记忆的永恒": (
        "The Persistence of Memory",
        "Salvador Dali",
        "Persistence of Memory Dali",
    ),
    "呐喊": (
        "The Scream",
        "Edvard Munch",
        "The Scream Edvard Munch",
    ),
    "日出印象": (
        "Impression, Sunrise",
        "Claude Monet",
        "Monet Impression Soleil Levant",
    ),
    "红黄蓝": (
        "Composition with Red, Blue and Yellow",
        "Piet Mondrian",
        "Piet Mondriaan Composition Red Blue Yellow",
    ),
    "红黄蓝的构成": (
        "Composition with Red, Blue and Yellow",
        "Piet Mondrian",
        "Piet Mondriaan Composition Red Blue Yellow",
    ),
    "溪山行旅图": (
        "Travelers Among Mountains and Streams",
        "Fan Kuan",
        "范宽 溪山行旅图",
    ),
    "莫兰迪静物": (
        "Still Life",
        "Giorgio Morandi",
        "Giorgio Morandi Natura Morta",
    ),
    "吻": (
        "The Kiss",
        "Gustav Klimt",
        "Gustav Klimt The Kiss",
    ),
    "蒙娜丽莎": (
        "Mona Lisa",
        "Leonardo da Vinci",
        "Mona Lisa Leonardo da Vinci",
    ),
    "维纳斯的诞生": (
        "The Birth of Venus",
        "Sandro Botticelli",
        "Birth of Venus Botticelli",
    ),
    "最后的晚餐": (
        "The Last Supper",
        "Leonardo da Vinci",
        "Last Supper Leonardo da Vinci",
    ),
    "向日葵": (
        "Sunflowers",
        "Vincent van Gogh",
        "Van Gogh Sunflowers",
    ),
    "倒牛奶的女仆": (
        "The Milkmaid",
        "Johannes Vermeer",
        "Vermeer The Milkmaid",
    ),
    "自由引导人民": (
        "Liberty Leading the People",
        "Eugene Delacroix",
        "Delacroix Liberty Leading the People",
    ),
    "拾穗者": (
        "The Gleaners",
        "Jean-Francois Millet",
        "Millet The Gleaners",
    ),
    "洛神赋图": (
        "Nymph of the Luo River",
        "Gu Kaizhi",
        "洛神赋图 顾恺之",
    ),
    "韩熙载夜宴图": (
        "Night Revels of Han Xizai",
        "Gu Hongzhong",
        "韩熙载夜宴图",
    ),
}

STOPWORDS = {
    "the", "of", "a", "an", "in", "on", "at", "by", "with", "and", "or",
    "to", "for", "from", "off", "during", "among", "painting", "oil", "canvas",
    "file", "jpg", "jpeg", "png", "tif", "tiff", "webp",
}


@dataclass
class PaintingCandidate:
    title: str
    artist: str
    date: str
    source: str
    source_url: str
    image_urls: List[str]
    license: str
    attribution: str
    score: float
    known_width: int = 0
    known_height: int = 0


# ----------------------------- Utility Helpers ----------------------------- #

def _normalize_alias_key(raw: str) -> str:
    cleaned = re.sub(r"[《》〈〉「」『』“”\"'·•\.\s\-—_:：,，!！?？]", "", raw.strip())
    return cleaned.lower()


def _strip_html(text: str) -> str:
    if not text:
        return ""
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def _tokenize(text: str) -> List[str]:
    low = text.lower()
    latin = [t for t in re.findall(r"[a-z0-9]{2,}", low) if t not in STOPWORDS]
    cjk = re.findall(r"[\u4e00-\u9fff]", text)
    return latin + cjk


def _relevance_score(
    query_title: str,
    artist_hint: str,
    cand_title: str,
    cand_artist: str,
    extra_text: str = "",
) -> float:
    """Compute a [0, 1.5] relevance score for matching a candidate to the requested painting."""
    q_tokens = set(_tokenize(query_title))
    a_tokens = set(_tokenize(artist_hint)) if artist_hint else set()
    hay_title = cand_title.lower()
    hay_all = f"{cand_title} {cand_artist} {extra_text}".lower()
    hay_tokens = set(_tokenize(hay_all))
    title_tokens = set(_tokenize(cand_title))

    score = 0.0
    if query_title.lower() in hay_title:
        score += 0.65
    if q_tokens:
        overlap_title = len(q_tokens & title_tokens) / len(q_tokens)
        overlap_all = len(q_tokens & hay_tokens) / len(q_tokens)
        score += 0.55 * overlap_title + 0.30 * overlap_all

    if a_tokens:
        artist_overlap = len(a_tokens & hay_tokens) / len(a_tokens)
        if artist_overlap >= 0.5:
            score += 0.35 * artist_overlap
        else:
            # Penalize candidates that miss the expected artist when we have a known masterwork alias
            score -= 0.25

    # Penalize non-artwork derivative files (frames, stamps, logos, books, covers, details if tiny)
    low_title = cand_title.lower()
    for bad in ("stamp", "postage", "coin", "mug", "lego", "parody", "meme", "graffiti", "book cover", "dvd", "poster"):
        if bad in low_title:
            score -= 0.6

    return score


def _clean_date(text: str) -> str:
    cleaned = _strip_html(text)
    cleaned = re.sub(r"\s*date\s+QS:.*$", "", cleaned, flags=re.IGNORECASE).strip()
    return cleaned[:60]


def _http_get_bytes(url: str, timeout: int = HTTP_TIMEOUT, retries: int = 1) -> Tuple[int, bytes, Dict[str, str]]:
    import time

    for attempt in range(retries + 1):
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": USER_AGENT,
                "Accept": "*/*",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                status = getattr(resp, "status", 200)
                headers = {k.lower(): v for k, v in resp.headers.items()}
                data = resp.read()
                return status, data, headers
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and attempt < retries:
                wait_s = 1.5
                try:
                    ra = e.headers.get("Retry-After") if e.headers else None
                    if ra and ra.isdigit():
                        wait_s = min(float(ra), 3.0)
                except Exception:
                    pass
                time.sleep(wait_s)
                continue
            return e.code, b"", {}
        except (urllib.error.URLError, TimeoutError, socket.timeout, OSError):
            if attempt < retries:
                time.sleep(1.0)
                continue
            return 0, b"", {}
    return 0, b"", {}


def _http_get_json(url: str, timeout: int = HTTP_TIMEOUT) -> Optional[Dict[str, Any]]:
    status, data, _ = _http_get_bytes(url, timeout=timeout, retries=1)
    if status != 200 or not data:
        return None
    try:
        return json.loads(data.decode("utf-8", errors="replace"))
    except json.JSONDecodeError:
        return None


# ----------------------------- Image Validation ----------------------------- #

def inspect_image_bytes(data: bytes) -> Optional[Tuple[str, int, int]]:
    """Verify JPEG/PNG/WebP magic bytes and parse (ext, width, height) using stdlib only."""
    if len(data) < 32:
        return None

    # PNG
    if data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
        w, h = struct.unpack(">II", data[16:24])
        if w > 0 and h > 0:
            return ("png", int(w), int(h))
        return None

    # WebP
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        chunk = data[12:16]
        if chunk == b"VP8X" and len(data) >= 30:
            w = 1 + int.from_bytes(data[24:27], "little")
            h = 1 + int.from_bytes(data[27:30], "little")
            return ("webp", w, h)
        if chunk == b"VP8 " and len(data) >= 30:
            w, h = struct.unpack("<HH", data[26:30])
            return ("webp", w & 0x3FFF, h & 0x3FFF)
        if chunk == b"VP8L" and len(data) >= 25:
            b0, b1, b2, b3 = data[21], data[22], data[23], data[24]
            w = 1 + (((b1 & 0x3F) << 8) | b0)
            h = 1 + (((b3 & 0x0F) << 10) | (b2 << 2) | ((b1 & 0xC0) >> 6))
            return ("webp", w, h)
        return None

    # JPEG
    if data[:2] == b"\xff\xd8":
        pos = 2
        n = len(data)
        sof_markers = {
            0xC0, 0xC1, 0xC2, 0xC3,
            0xC5, 0xC6, 0xC7,
            0xC9, 0xCA, 0xCB,
            0xCD, 0xCE, 0xCF,
        }
        while pos + 4 < n:
            if data[pos] != 0xFF:
                pos += 1
                continue
            while pos < n and data[pos] == 0xFF:
                pos += 1
            if pos >= n:
                break
            marker = data[pos]
            pos += 1
            if marker in (0xD8, 0xD9, 0x01) or (0xD0 <= marker <= 0xD7):
                continue
            if pos + 2 > n:
                break
            seg_len = struct.unpack(">H", data[pos : pos + 2])[0]
            if seg_len < 2 or pos + seg_len > n:
                break
            if marker in sof_markers and seg_len >= 7:
                h, w = struct.unpack(">HH", data[pos + 3 : pos + 7])
                if w > 0 and h > 0:
                    return ("jpg", int(w), int(h))
                return None
            pos += seg_len
        return None

    return None


# ----------------------------- API 1: Art Institute of Chicago ----------------------------- #

def search_aic(
    search_title: str,
    artist_hint: str,
    max_width: int,
) -> List[PaintingCandidate]:
    q = f"{search_title} {artist_hint}".strip() if artist_hint else search_title
    params = urllib.parse.urlencode(
        {
            "q": q,
            "limit": "8",
            "fields": "id,title,artist_display,artist_title,date_display,image_id,is_public_domain,thumbnail",
        }
    )
    url = f"https://api.artic.edu/api/v1/artworks/search?{params}"
    payload = _http_get_json(url, timeout=10)
    if not payload or not payload.get("data"):
        return []

    iiif_url = (payload.get("config") or {}).get("iiif_url") or "https://www.artic.edu/iiif/2"
    candidates: List[PaintingCandidate] = []

    for item in payload["data"]:
        image_id = item.get("image_id")
        if not image_id:
            continue
        is_pd = bool(item.get("is_public_domain"))
        title = str(item.get("title") or "").strip()
        artist = str(item.get("artist_title") or item.get("artist_display") or "Unknown").strip()
        artist_short = artist.splitlines()[0]
        date = str(item.get("date_display") or "").strip()
        thumb = item.get("thumbnail") or {}
        kw = int(thumb.get("width") or 0)
        kh = int(thumb.get("height") or 0)

        score = _relevance_score(search_title, artist_hint, title, artist)
        if is_pd:
            score += 0.25
        else:
            score -= 0.50

        # Build IIIF candidate widths descending (AIC IIIF reliably serves 1686, 1200, 843, and max_width)
        widths = []
        for w_try in (min(max_width, 1686), 1200, 843):
            if w_try not in widths and w_try >= MIN_WIDTH:
                widths.append(w_try)
        image_urls = [f"{iiif_url}/{image_id}/full/{w_try},/0/default.jpg" for w_try in widths]

        art_id = item.get("id")
        candidates.append(
            PaintingCandidate(
                title=title,
                artist=artist_short,
                date=date,
                source="Art Institute of Chicago",
                source_url=f"https://www.artic.edu/artworks/{art_id}",
                image_urls=image_urls,
                license="CC0 Public Domain" if is_pd else "Rights Reserved / Check License",
                attribution=f"{title}, {artist_short} ({date}). Art Institute of Chicago.",
                score=score,
                known_width=kw,
                known_height=kh,
            )
        )

    candidates.sort(key=lambda c: c.score, reverse=True)
    return [c for c in candidates if c.score >= 0.75]


# ----------------------------- API 2: Metropolitan Museum of Art ----------------------------- #

def search_met(
    search_title: str,
    artist_hint: str,
) -> List[PaintingCandidate]:
    q = f"{search_title} {artist_hint}".strip() if artist_hint else search_title
    params = urllib.parse.urlencode({"hasImages": "true", "q": q})
    url = f"https://collectionapi.metmuseum.org/public/collection/v1/search?{params}"
    payload = _http_get_json(url, timeout=10)
    if not payload or not payload.get("objectIDs"):
        return []

    candidates: List[PaintingCandidate] = []
    for obj_id in payload["objectIDs"][:8]:
        obj = _http_get_json(
            f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{obj_id}",
            timeout=12,
        )
        if not obj:
            continue
        img_url = str(obj.get("primaryImage") or "").strip()
        if not img_url:
            continue
        is_pd = bool(obj.get("isPublicDomain"))
        title = str(obj.get("title") or "").strip()
        artist = str(obj.get("artistDisplayName") or "Unknown").strip()
        date = str(obj.get("objectDate") or "").strip()

        score = _relevance_score(search_title, artist_hint, title, artist)
        if is_pd:
            score += 0.25
        else:
            score -= 0.50

        urls = [img_url]
        small = str(obj.get("primaryImageSmall") or "").strip()
        if small and small != img_url:
            urls.append(small)

        candidates.append(
            PaintingCandidate(
                title=title,
                artist=artist,
                date=date,
                source="The Metropolitan Museum of Art",
                source_url=str(obj.get("objectURL") or f"https://www.metmuseum.org/art/collection/search/{obj_id}"),
                image_urls=urls,
                license="CC0 Public Domain" if is_pd else "Check Met License",
                attribution=f"{title}, {artist} ({date}). The Metropolitan Museum of Art.",
                score=score,
            )
        )
        if score >= 1.25 and is_pd:
            break

    candidates.sort(key=lambda c: c.score, reverse=True)
    return [c for c in candidates if c.score >= 0.75]


# ----------------------------- API 3: Wikimedia Commons ----------------------------- #

def search_wikimedia(
    queries: Sequence[str],
    search_title: str,
    artist_hint: str,
    max_width: int,
) -> List[PaintingCandidate]:
    seen_titles: set[str] = set()
    candidates: List[PaintingCandidate] = []
    thumb_width = max(MIN_WIDTH, min(max_width, 1600))

    for q in queries:
        if not q.strip():
            continue
        params = urllib.parse.urlencode(
            {
                "action": "query",
                "format": "json",
                "generator": "search",
                "gsrsearch": q,
                "gsrnamespace": "6",
                "gsrlimit": "12",
                "prop": "imageinfo",
                "iiprop": "url|size|extmetadata|mime",
                "iiurlwidth": str(thumb_width),
            }
        )
        url = f"https://commons.wikimedia.org/w/api.php?{params}"
        payload = _http_get_json(url)
        pages = ((payload or {}).get("query") or {}).get("pages") or {}

        for page in pages.values():
            file_title = str(page.get("title") or "")
            if not file_title or file_title in seen_titles:
                continue
            seen_titles.add(file_title)

            infos = page.get("imageinfo") or []
            if not infos:
                continue
            info = infos[0]
            mime = str(info.get("mime") or "").lower()
            if mime not in ("image/jpeg", "image/png", "image/webp", "image/tiff"):
                continue

            orig_w = int(info.get("width") or 0)
            orig_h = int(info.get("height") or 0)
            if orig_w < MIN_WIDTH:
                continue

            meta = info.get("extmetadata") or {}
            obj_name = _strip_html((meta.get("ObjectName") or {}).get("value", ""))
            desc = _strip_html((meta.get("ImageDescription") or {}).get("value", ""))
            artist_meta = _strip_html((meta.get("Artist") or {}).get("value", ""))
            date_meta = _clean_date((meta.get("DateTimeOriginal") or {}).get("value", ""))
            lic_short = _strip_html((meta.get("LicenseShortName") or {}).get("value", "")) or "Public Domain / Wikimedia Commons"

            clean_file = re.sub(r"^File:", "", file_title)
            clean_file = re.sub(r"\.[a-zA-Z0-9]+$", "", clean_file).replace("_", " ")
            display_title = obj_name if obj_name and len(obj_name) <= 120 else clean_file
            if artist_hint and (not artist_meta or len(artist_meta) < len(artist_hint) and artist_hint.lower().startswith(artist_meta.lower())):
                artist = artist_hint
            else:
                artist = artist_meta[:120] if artist_meta else (artist_hint or "Unknown")

            score = _relevance_score(
                search_title,
                artist_hint,
                f"{display_title} {clean_file}",
                artist,
                extra_text=desc[:240],
            )
            # Also reward direct match against the raw query (important for CJK titles on Commons)
            if q != search_title:
                raw_score = _relevance_score(q, "", f"{display_title} {clean_file}", artist, extra_text=desc[:240])
                score = max(score, raw_score)

            # Prefer well-proportioned high-res paintings over ultra-thin 100px strips unless scroll
            if orig_w >= 1200 and orig_h >= 600:
                score += 0.15
            if "detail" in clean_file.lower() or "crop" in clean_file.lower():
                score -= 0.08
            if "public domain" in lic_short.lower() or "cc0" in lic_short.lower() or "pd" in lic_short.lower():
                score += 0.12

            # Prefer thumburl when original is huge or TIFF, otherwise keep fallback list
            urls: List[str] = []
            thumb_url = str(info.get("thumburl") or "").strip()
            orig_url = str(info.get("url") or "").strip()
            orig_size = int(info.get("size") or 0)

            if mime == "image/tiff":
                if thumb_url:
                    urls.append(thumb_url)
            else:
                if thumb_url and (orig_w > max_width or orig_size > 6_000_000):
                    urls.append(thumb_url)
                    if orig_url and orig_size <= 25_000_000:
                        urls.append(orig_url)
                else:
                    if orig_url and orig_size <= 25_000_000:
                        urls.append(orig_url)
                    if thumb_url and thumb_url not in urls:
                        urls.append(thumb_url)

            if not urls:
                continue

            desc_url = str(info.get("descriptionurl") or f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(file_title.replace(' ', '_'))}")
            candidates.append(
                PaintingCandidate(
                    title=display_title,
                    artist=artist,
                    date=date_meta[:60],
                    source="Wikimedia Commons",
                    source_url=desc_url,
                    image_urls=urls,
                    license=lic_short,
                    attribution=f"{display_title} — {artist}. Wikimedia Commons ({lic_short}).",
                    score=score,
                    known_width=orig_w,
                    known_height=orig_h,
                )
            )

        if any(c.score >= 1.15 for c in candidates):
            break

    candidates.sort(key=lambda c: c.score, reverse=True)
    return [c for c in candidates if c.score >= 0.30]


# ----------------------------- Orchestration ----------------------------- #

def resolve_query(raw_query: str) -> Tuple[str, str, List[str]]:
    """Return (primary_search_title, artist_hint, commons_queries)."""
    stripped = raw_query.strip().strip("《》\"'「」『』")
    norm_key = _normalize_alias_key(stripped)

    if norm_key in PAINTING_ALIASES:
        eng_title, artist, commons_q = PAINTING_ALIASES[norm_key]
        return eng_title, artist, [commons_q, f"{eng_title} {artist}", stripped]

    # Substring alias match (e.g., "王希孟《千里江山图》" or "葛饰北斋 神奈川冲浪里")
    for alias_key, (eng_title, artist, commons_q) in PAINTING_ALIASES.items():
        if alias_key in norm_key:
            return eng_title, artist, [commons_q, f"{eng_title} {artist}", stripped]

    return stripped, "", [stripped]


def download_first_valid(
    candidates: Sequence[PaintingCandidate],
    output_dir: Path,
) -> Optional[Tuple[PaintingCandidate, str, Path, int, int]]:
    for cand in candidates:
        for img_url in cand.image_urls:
            status, data, _ = _http_get_bytes(img_url, timeout=30)
            if status != 200 or not data:
                continue
            info = inspect_image_bytes(data)
            if not info:
                continue
            ext, w, h = info
            if w < MIN_WIDTH:
                continue
            output_dir.mkdir(parents=True, exist_ok=True)
            # Clean any previous painting.* with different extension
            for old in output_dir.glob("painting.*"):
                if old.name != f"painting.{ext}" and old.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"):
                    try:
                        old.unlink()
                    except OSError:
                        pass
            out_path = output_dir / f"painting.{ext}"
            out_path.write_bytes(data)
            return (cand, img_url, out_path, w, h)
    return None


def fetch_painting(query: str, output_dir: Path, max_width: int) -> Dict[str, Any]:
    search_title, artist_hint, commons_queries = resolve_query(query)

    # 1. Art Institute of Chicago API
    aic_cands = search_aic(search_title, artist_hint, max_width=max_width)
    result = download_first_valid(aic_cands, output_dir)

    # 2. Metropolitan Museum of Art Collection API
    if result is None:
        met_cands = search_met(search_title, artist_hint)
        result = download_first_valid(met_cands, output_dir)

    # 3. Wikimedia Commons API
    if result is None:
        wiki_cands = search_wikimedia(commons_queries, search_title, artist_hint, max_width=max_width)
        result = download_first_valid(wiki_cands, output_dir)

    if result is None:
        raise RuntimeError(
            f"Could not find a verified public-domain image (>= {MIN_WIDTH}px wide) for query: '{query}' "
            f"(normalized: '{search_title}')."
        )

    cand, chosen_url, local_path, width, height = result
    meta: Dict[str, Any] = {
        "query": query,
        "title": cand.title,
        "artist": cand.artist,
        "date": cand.date,
        "source": cand.source,
        "source_url": cand.source_url,
        "image_url": chosen_url,
        "local_path": str(local_path),
        "width": width,
        "height": height,
        "aspect_ratio": round(width / height, 4) if height else 0.0,
        "license": cand.license,
        "attribution": cand.attribution,
    }

    meta_path = output_dir / "painting-meta.json"
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return meta


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="fetch_painting.py",
        description="Search and download a high-resolution public-domain painting image (English or Chinese query).",
    )
    p.add_argument("query", help='Painting name in English or Chinese (e.g. "The Great Wave off Kanagawa" or "千里江山图").')
    p.add_argument("--output-dir", default="assets", help="Directory to save painting.<ext> and painting-meta.json (default: assets).")
    p.add_argument("--max-width", type=int, default=2000, help="Preferred max width in pixels for IIIF/Wikimedia thumbnails (default: 2000).")
    return p


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.max_width < MIN_WIDTH:
        print(f"Error: --max-width must be >= {MIN_WIDTH}", file=sys.stderr)
        return 2

    try:
        meta = fetch_painting(args.query, Path(args.output_dir), max_width=args.max_width)
    except Exception as exc:
        print(json.dumps({"error": str(exc), "query": args.query}, ensure_ascii=False, indent=2), file=sys.stderr)
        return 1

    print(json.dumps(meta, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
