# -*- coding: utf-8 -*-
"""
Shared image discovery, download, Pillow verification, format normalization,
and contact-sheet visual QA toolkit for the Top 100 Cultural Icons project.
All saved images are verified with PIL and saved strictly as .jpg or .png.
"""

import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import time
import urllib.parse
from PIL import Image, ImageDraw, ImageFont

BROWSER_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)
WIKI_UA = "ScholarKBCulturalIcons/1.0 (https://en.wikipedia.org/wiki/Technology_and_society; academic-research)"


def curl_get_text(url, ua=BROWSER_UA, timeout=18):
    cmd = [
        "curl.exe",
        "-s",
        "-L",
        "--retry",
        "2",
        "--retry-delay",
        "1",
        "--max-time",
        str(timeout),
        "-A",
        ua,
        url,
    ]
    res = subprocess.run(cmd, capture_output=True)
    if res.returncode != 0 or not res.stdout:
        return ""
    return res.stdout.decode("utf-8", errors="ignore")


def get_wiki_lead_and_files(title, lang="en", thumb_width=1280):
    """
    Fetch lead pageimage AND file images from a Wikipedia article (follows redirects,
    includes both Wikimedia Commons and local fair-use media hosted on en/zh/ja Wikipedia).
    """
    api = f"https://{lang}.wikipedia.org/w/api.php"
    params = urllib.parse.urlencode(
        {
            "action": "query",
            "titles": title,
            "prop": "pageimages|images",
            "piprop": "original|thumbnail|name",
            "pithumbsize": str(thumb_width),
            "imlimit": "20",
            "redirects": "1",
            "format": "json",
        }
    )
    raw = curl_get_text(f"{api}?{params}", ua=WIKI_UA)
    if not raw:
        return []
    try:
        data = json.loads(raw)
    except Exception:
        return []

    pages = data.get("query", {}).get("pages", {})
    out = []
    file_titles = []
    page_canonical = title.replace(" ", "_")

    for pid, p in pages.items():
        if str(pid).startswith("-"):
            continue
        page_canonical = p.get("title", title).replace(" ", "_")
        orig = (p.get("original") or {}).get("source")
        thumb = (p.get("thumbnail") or {}).get("source")
        is_special_fmt = orig and orig.lower().endswith((".svg", ".tif", ".tiff", ".pdf", ".djvu", ".xcf"))
        best = thumb if is_special_fmt else (orig or thumb)
        alt = orig if best == thumb else thumb
        if best:
            out.append(
                {
                    "title": p.get("pageimage", page_canonical),
                    "url": best,
                    "fallback_url": alt,
                    "page_url": f"https://{lang}.wikipedia.org/wiki/{urllib.parse.quote(page_canonical)}",
                    "source": f"Wikipedia ({lang}) Lead Image",
                }
            )
        for im in p.get("images") or []:
            ft = im.get("title", "")
            if ft and not any(
                bad in ft.lower()
                for bad in (
                    "commons-logo",
                    "wikiquote",
                    "wikisource",
                    "wikibooks",
                    "wiktionary",
                    "question_book",
                    "ambox",
                    "edit-clear",
                    "disambig",
                    "folder_hexagonal",
                    "portal",
                    "symbol_",
                    "flag_of_",
                    "speaker_icon",
                    "lock-",
                    "padlock",
                    "crystal_clear",
                    "nuvola",
                    "oojs_ui",
                    ".svg",
                    ".ogg",
                    ".oga",
                    ".webm",
                    ".ogv",
                )
            ):
                file_titles.append(ft)

    if file_titles:
        batch = file_titles[:10]
        params2 = urllib.parse.urlencode(
            {
                "action": "query",
                "titles": "|".join(batch),
                "prop": "imageinfo",
                "iiprop": "url|size|mime",
                "iiurlwidth": str(thumb_width),
                "format": "json",
            }
        )
        raw2 = curl_get_text(f"{api}?{params2}", ua=WIKI_UA)
        if raw2:
            try:
                d2 = json.loads(raw2)
                for fp in d2.get("query", {}).get("pages", {}).values():
                    iis = fp.get("imageinfo") or []
                    if not iis:
                        continue
                    ii = iis[0]
                    w = ii.get("width", 0)
                    h = ii.get("height", 0)
                    if w and w < 180 and h and h < 180:
                        continue
                    mime = ii.get("mime", "")
                    dl = (
                        ii.get("thumburl")
                        if ("svg" in mime or "tiff" in mime or ii.get("size", 0) > 6_500_000)
                        else (ii.get("url") or ii.get("thumburl"))
                    )
                    if dl and all(x["url"] != dl for x in out):
                        out.append(
                            {
                                "title": fp.get("title", "").replace("File:", ""),
                                "url": dl,
                                "fallback_url": ii.get("thumburl"),
                                "page_url": ii.get("descriptionurl")
                                or f"https://{lang}.wikipedia.org/wiki/{urllib.parse.quote(page_canonical)}",
                                "source": f"Wikipedia ({lang}) Article Media",
                            }
                        )
            except Exception:
                pass
    return out


def search_wiki_titles(query, lang="en", limit=5):
    """Search Wikipedia article titles matching query."""
    api = f"https://{lang}.wikipedia.org/w/api.php"
    params = urllib.parse.urlencode(
        {
            "action": "query",
            "list": "search",
            "srsearch": query,
            "srlimit": str(limit),
            "format": "json",
        }
    )
    raw = curl_get_text(f"{api}?{params}", ua=WIKI_UA)
    if not raw:
        return []
    try:
        items = json.loads(raw).get("query", {}).get("search", [])
        return [it.get("title") for it in items if it.get("title")]
    except Exception:
        return []


def search_commons(query, limit=12, thumb_width=1280):
    """Search Wikimedia Commons File namespace."""
    params = urllib.parse.urlencode(
        {
            "action": "query",
            "generator": "search",
            "gsrsearch": query,
            "gsrnamespace": "6",
            "gsrlimit": str(limit),
            "prop": "imageinfo",
            "iiprop": "url|size|mime|extmetadata",
            "iiurlwidth": str(thumb_width),
            "format": "json",
        }
    )
    url = f"https://commons.wikimedia.org/w/api.php?{params}"
    raw = curl_get_text(url, ua=WIKI_UA)
    if not raw:
        return []
    try:
        data = json.loads(raw)
    except Exception:
        return []
    pages = data.get("query", {}).get("pages", {})
    out = []
    for p in pages.values():
        iis = p.get("imageinfo") or []
        if not iis:
            continue
        ii = iis[0]
        mime = ii.get("mime", "")
        if any(x in mime for x in ("pdf", "djvu", "audio", "video")):
            continue
        if "svg" in mime or "tiff" in mime:
            dl_url = ii.get("thumburl")
        else:
            dl_url = ii.get("thumburl") if ii.get("size", 0) > 6_500_000 else (ii.get("url") or ii.get("thumburl"))
        if not dl_url:
            continue
        ext = ii.get("extmetadata") or {}
        lic = (ext.get("LicenseShortName", {}) or {}).get("value", "Public Domain / CC")
        out.append(
            {
                "title": p.get("title", "").replace("File:", ""),
                "url": dl_url,
                "fallback_url": ii.get("thumburl"),
                "page_url": ii.get("descriptionurl", ""),
                "width": ii.get("width", 0),
                "height": ii.get("height", 0),
                "license": lic,
                "source": "Wikimedia Commons",
            }
        )
    return out


def search_bing_images(query, limit=15, ensearch=True):
    """Search Bing Images HTML and parse murl/turl metadata."""
    q = urllib.parse.quote(query)
    es = "&ensearch=1" if ensearch else ""
    url = f"https://www.bing.com/images/search?q={q}&form=HDRSC2&first=1{es}"
    raw = curl_get_text(url, ua=BROWSER_UA)
    if not raw:
        return []
    matches = re.findall(r'm="(\{[^"]*?murl[^"]*?\})"', raw)
    out = []
    seen = set()
    for m in matches:
        try:
            d = json.loads(html.unescape(m))
        except Exception:
            continue
        murl = d.get("murl")
        if not murl or murl in seen:
            continue
        seen.add(murl)
        out.append(
            {
                "title": (d.get("t") or "").strip(),
                "url": murl,
                "fallback_url": d.get("turl", ""),
                "page_url": d.get("purl", ""),
                "source": "Web Visual Archive",
            }
        )
        if len(out) >= limit:
            break
    return out


def _normalize_and_stat(src_path, out_dir, slug, min_width=220, min_height=180):
    os.makedirs(out_dir, exist_ok=True)
    with Image.open(src_path) as im:
        im.load()
        w, h = im.size
        fmt = (im.format or "").upper()
        if w < min_width or h < min_height:
            return None
        if fmt in ("JPEG", "JPG"):
            ext = ".jpg"
            final_path = os.path.join(out_dir, f"{slug}{ext}")
            if os.path.abspath(src_path) != os.path.abspath(final_path):
                shutil.copyfile(src_path, final_path)
        elif fmt == "PNG":
            ext = ".png"
            final_path = os.path.join(out_dir, f"{slug}{ext}")
            if os.path.abspath(src_path) != os.path.abspath(final_path):
                shutil.copyfile(src_path, final_path)
        else:
            ext = ".png"
            final_path = os.path.join(out_dir, f"{slug}{ext}")
            conv = im.convert("RGBA") if im.mode in ("RGBA", "LA", "P") else im.convert("RGB")
            conv.save(final_path, format="PNG")

    with open(final_path, "rb") as f:
        md5_12 = hashlib.md5(f.read()).hexdigest()[:12]

    return {
        "file": os.path.basename(final_path),
        "abs_path": os.path.abspath(final_path),
        "width": w,
        "height": h,
        "size_kb": round(os.path.getsize(final_path) / 1024, 1),
        "md5_12": md5_12,
    }


def copy_local_verified(local_path, out_dir, slug, source_credit="Local Verified Archive", page_url=""):
    slug = re.sub(r"[^a-zA-Z0-9_\-]+", "_", slug).strip("_")[:80]
    if not os.path.exists(local_path):
        return None
    stat = _normalize_and_stat(local_path, out_dir, slug, min_width=200, min_height=160)
    if not stat:
        return None
    stat["downloaded_from"] = f"local:{local_path}"
    stat["page_url"] = page_url
    stat["source_type"] = source_credit
    return stat


def download_and_verify(
    candidates,
    out_dir,
    slug,
    min_width=240,
    min_height=180,
    sleep_sec=0.35,
    exclude_substrings=None,
):
    """
    Accepts candidate dicts [{'url':..., 'fallback_url':..., 'page_url':..., 'source':..., 'title':...}]
    or URL strings. Downloads first valid image >= min_width x min_height, normalizes to .jpg/.png.
    """
    os.makedirs(out_dir, exist_ok=True)
    slug = re.sub(r"[^a-zA-Z0-9_\-]+", "_", slug).strip("_")[:80]
    tmp_path = os.path.join(out_dir, f"_tmp_{slug}_{os.getpid()}")
    excl = [s.lower() for s in (exclude_substrings or [])]

    norm_candidates = []
    for c in candidates:
        if isinstance(c, str):
            norm_candidates.append({"url": c, "fallback_url": None, "page_url": c, "source": "Direct URL", "title": ""})
        elif isinstance(c, dict) and c.get("url"):
            t_low = (c.get("title") or "") + " " + (c.get("url") or "")
            if excl and any(bad in t_low.lower() for bad in excl):
                continue
            norm_candidates.append(c)

    for cand in norm_candidates:
        urls_to_try = [u for u in [cand.get("url"), cand.get("fallback_url")] if u]
        for target_url in urls_to_try:
            ua = WIKI_UA if ("wikimedia.org" in target_url or "wikipedia.org" in target_url) else BROWSER_UA
            cmd = [
                "curl.exe",
                "-s",
                "-L",
                "--retry",
                "2",
                "--retry-delay",
                "1",
                "--max-time",
                "22",
                "-A",
                ua,
                "-o",
                tmp_path,
                target_url,
            ]
            if cand.get("page_url") and "wikimedia.org" not in target_url and "wikipedia.org" not in target_url:
                cmd.extend(["-e", cand["page_url"]])
            subprocess.run(cmd, capture_output=True)
            if sleep_sec > 0:
                time.sleep(sleep_sec)

            if not os.path.exists(tmp_path) or os.path.getsize(tmp_path) < 2500:
                if os.path.exists(tmp_path):
                    try:
                        os.remove(tmp_path)
                    except OSError:
                        pass
                continue

            try:
                # Remove any prior file with opposite extension before saving
                for old_ext in (".jpg", ".png"):
                    old_p = os.path.join(out_dir, f"{slug}{old_ext}")
                    if os.path.exists(old_p):
                        try:
                            os.remove(old_p)
                        except OSError:
                            pass
                stat = _normalize_and_stat(tmp_path, out_dir, slug, min_width=min_width, min_height=min_height)
                if os.path.exists(tmp_path):
                    try:
                        os.remove(tmp_path)
                    except OSError:
                        pass
                if not stat:
                    continue
                stat["downloaded_from"] = target_url
                stat["page_url"] = cand.get("page_url") or target_url
                stat["source_type"] = cand.get("source", "Web")
                stat["matched_title"] = cand.get("title", "")
                return stat
            except Exception:
                if os.path.exists(tmp_path):
                    try:
                        os.remove(tmp_path)
                    except OSError:
                        pass
                continue
    return None


def smart_fetch_icon(
    out_dir,
    slug,
    wiki_en_titles=None,
    wiki_zh_titles=None,
     wiki_ja_titles=None,
    commons_queries=None,
    bing_queries=None,
    min_width=240,
    min_height=180,
    exclude_substrings=None,
):
    """
    Multi-source waterfall:
    1) Wikimedia Commons targeted search (if commons_queries given first for artworks)
    2) English / Chinese / Japanese Wikipedia article lead & media
    3) Bing Images search
    """
    candidates = []
    for t in (wiki_en_titles or []):
        candidates.extend(get_wiki_lead_and_files(t, lang="en"))
    for q in (commons_queries or []):
        candidates.extend(search_commons(q, limit=10))
    for t in (wiki_zh_titles or []):
        candidates.extend(get_wiki_lead_and_files(t, lang="zh"))
    for t in (wiki_ja_titles or []):
        candidates.extend(get_wiki_lead_and_files(t, lang="ja"))

    if candidates:
        res = download_and_verify(
            candidates,
            out_dir,
            slug,
            min_width=min_width,
            min_height=min_height,
            exclude_substrings=exclude_substrings,
        )
        if res:
            return res

    bing_cands = []
    for q in (bing_queries or []):
        has_cjk = bool(re.search(r"[\u4e00-\u9fff\u3040-\u30ff]", q))
        bing_cands.extend(search_bing_images(q, limit=15, ensearch=not has_cjk))
    if bing_cands:
        res = download_and_verify(
            bing_cands,
            out_dir,
            slug,
            min_width=min_width,
            min_height=min_height,
            exclude_substrings=exclude_substrings,
        )
        if res:
            return res

    return None


def build_contact_sheet(manifest_items, img_dir, out_sheet_path, cols=4, cell_w=360, cell_h=300):
    """
    Render a labeled visual QA grid of all downloaded images in img_dir so a multimodal
    agent can inspect every image in a single read_file call.
    """
    n = len(manifest_items)
    if n == 0:
        return None
    rows = (n + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell_w, rows * cell_h), (248, 249, 250))
    draw = ImageDraw.Draw(sheet)

    try:
        font = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", 14)
    except Exception:
        font = ImageFont.load_default()

    for idx, item in enumerate(manifest_items):
        r, c = divmod(idx, cols)
        x0, y0 = c * cell_w, r * cell_h
        draw.rectangle([x0 + 3, y0 + 3, x0 + cell_w - 4, y0 + cell_h - 4], outline=(200, 205, 212), width=1)
        label = f"#{item.get('id','')} {item.get('name_zh','')[:14]}"
        sub = f"{item.get('file','MISSING')} ({item.get('width',0)}x{item.get('height',0)})"
        draw.text((x0 + 10, y0 + 8), label, fill=(20, 25, 35), font=font)
        draw.text((x0 + 10, y0 + 28), sub[:38], fill=(90, 100, 115), font=font)

        fname = item.get("file")
        fpath = os.path.join(img_dir, fname) if fname else ""
        if fpath and os.path.exists(fpath):
            try:
                with Image.open(fpath) as im:
                    im_rgb = im.convert("RGB")
                    im_rgb.thumbnail((cell_w - 20, cell_h - 62))
                    px = x0 + (cell_w - im_rgb.width) // 2
                    py = y0 + 52 + (cell_h - 60 - im_rgb.height) // 2
                    sheet.paste(im_rgb, (px, py))
            except Exception as e:
                draw.text((x0 + 20, y0 + 120), f"ERR: {e}", fill=(200, 30, 30), font=font)
        else:
            draw.text((x0 + 20, y0 + 120), "MISSING IMAGE", fill=(200, 30, 30), font=font)

    sheet.save(out_sheet_path, format="JPEG", quality=88)
    return out_sheet_path
