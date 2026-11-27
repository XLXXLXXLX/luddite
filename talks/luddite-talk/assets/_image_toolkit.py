# -*- coding: utf-8 -*-
"""
Shared image search, download, verification, and format normalization toolkit
for Luddite talk visual asset collection.
All saved images are verified with Pillow and normalized to .jpg or .png
(auto-converting .webp/.bmp/.tiff -> .png) so PowerPoint & Markdown always support them.
"""

import hashlib
import html
import json
import os
import re
import subprocess
import time
import urllib.parse
from PIL import Image

BROWSER_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)
WIKI_UA = "LudditeHistoricalResearch/1.0 (https://en.wikipedia.org/wiki/Luddite; research-archive)"


def _curl_get_text(url, ua=BROWSER_UA, timeout=15):
    cmd = [
        "curl.exe",
        "-s",
        "-L",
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


def search_commons(query, limit=15, thumb_width=1400):
    """Search Wikimedia Commons File namespace and return list of dicts."""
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
    raw = _curl_get_text(url, ua=WIKI_UA, timeout=15)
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
        if "svg" in mime or "pdf" in mime or "djvu" in mime or "tiff" in mime:
            dl_url = ii.get("thumburl")
        else:
            # Prefer 1400px thumb if original is huge (>8MB), else original
            dl_url = ii.get("thumburl") if ii.get("size", 0) > 6_000_000 else (ii.get("url") or ii.get("thumburl"))
        if not dl_url:
            continue
        ext = ii.get("extmetadata") or {}
        desc = re.sub(r"<[^>]+>", "", (ext.get("ImageDescription", {}) or {}).get("value", "")).strip()
        lic = (ext.get("LicenseShortName", {}) or {}).get("value", "Public Domain / CC")
        out.append(
            {
                "title": p.get("title", "").replace("File:", ""),
                "url": dl_url,
                "orig_url": ii.get("url", dl_url),
                "page_url": ii.get("descriptionurl", ""),
                "width": ii.get("width", 0),
                "height": ii.get("height", 0),
                "description": desc[:300],
                "license": lic,
                "source": "Wikimedia Commons",
            }
        )
    return out


def get_wikipedia_page_images(page_title, lang="en", thumb_width=1400):
    """Get lead image and media items from a Wikipedia article."""
    encoded = urllib.parse.quote(page_title.replace(" ", "_"))
    url = f"https://{lang}.wikipedia.org/api/rest_v1/page/media-list/{encoded}"
    raw = _curl_get_text(url, ua=WIKI_UA, timeout=15)
    if not raw:
        return []
    try:
        data = json.loads(raw)
    except Exception:
        return []
    out = []
    for item in data.get("items", []):
        if item.get("type") != "image":
            continue
        title = item.get("title", "").replace("File:", "")
        srcset = item.get("srcset") or []
        best_src = None
        for s in reversed(srcset):
            if s.get("src"):
                best_src = s["src"]
                break
        if not best_src:
            continue
        if best_src.startswith("//"):
            best_src = "https:" + best_src
        # Upgrade thumb width if possible
        best_src = re.sub(r"/(\d+)px-", f"/{thumb_width}px-", best_src)
        cap = ((item.get("caption") or {}).get("text") or "").strip()
        out.append(
            {
                "title": title,
                "url": best_src,
                "page_url": f"https://{lang}.wikipedia.org/wiki/{encoded}",
                "description": cap[:300],
                "source": f"Wikipedia ({lang})",
            }
        )
    return out


def search_bing_images(query, limit=15, ensearch=True):
    """Search Bing Images HTML and parse embedded murl metadata."""
    q = urllib.parse.quote(query)
    es = "&ensearch=1" if ensearch else ""
    url = f"https://www.bing.com/images/search?q={q}&form=HDRSC2&first=1{es}"
    raw = _curl_get_text(url, ua=BROWSER_UA, timeout=15)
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
                "thumb_url": d.get("turl", ""),
                "page_url": d.get("purl", ""),
                "description": (d.get("desc") or "").strip(),
                "source": "Web / Bing Images",
            }
        )
        if len(out) >= limit:
            break
    return out


def search_archive_org(query, rows=12):
    """Search Internet Archive image items."""
    params = urllib.parse.urlencode(
        {
            "q": f"({query}) AND mediatype:(image)",
            "fl[]": "identifier,title,description,year",
            "rows": str(rows),
            "output": "json",
        }
    )
    url = f"https://archive.org/advancedsearch.php?{params}"
    raw = _curl_get_text(url, ua=BROWSER_UA, timeout=15)
    if not raw:
        return []
    try:
        docs = json.loads(raw).get("response", {}).get("docs", [])
    except Exception:
        return []
    out = []
    for d in docs:
        ident = d.get("identifier")
        if not ident:
            continue
        out.append(
            {
                "title": d.get("title", ident),
                "url": f"https://archive.org/services/img/{ident}",
                "highres_meta_url": f"https://archive.org/metadata/{ident}",
                "page_url": f"https://archive.org/details/{ident}",
                "description": str(d.get("description", ""))[:300],
                "source": "Internet Archive",
            }
        )
    return out


def download_image(
    url,
    out_dir,
    slug,
    fallback_url=None,
    min_width=280,
    min_height=200,
    referer=None,
    sleep_sec=0.35,
):
    """
    Download an image, verify with PIL, convert WEBP/BMP/TIFF/GIF-static to PNG/JPG,
    reject corrupt/tiny/HTML files, and return metadata dict or None.
    """
    os.makedirs(out_dir, exist_ok=True)
    slug = re.sub(r"[^a-zA-Z0-9_\-\u4e00-\u9fff]+", "_", slug).strip("_")[:80]
    tmp_path = os.path.join(out_dir, f"_tmp_{slug}_{os.getpid()}")

    urls_to_try = [u for u in [url, fallback_url] if u]
    for candidate in urls_to_try:
        ua = WIKI_UA if ("wikimedia.org" in candidate or "wikipedia.org" in candidate) else BROWSER_UA
        cmd = [
            "curl.exe",
            "-s",
            "-L",
            "--max-time",
            "20",
            "-A",
            ua,
            "-o",
            tmp_path,
            candidate,
        ]
        if referer:
            cmd.extend(["-e", referer])
        subprocess.run(cmd, capture_output=True)
        if sleep_sec > 0:
            time.sleep(sleep_sec)

        if not os.path.exists(tmp_path) or os.path.getsize(tmp_path) < 2500:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
            continue

        try:
            with Image.open(tmp_path) as im:
                im.load()
                w, h = im.size
                fmt = (im.format or "").upper()
                if w < min_width or h < min_height:
                    os.remove(tmp_path)
                    continue

                if fmt in ("JPEG", "JPG"):
                    ext = ".jpg"
                    final_path = os.path.join(out_dir, f"{slug}{ext}")
                    if os.path.exists(final_path):
                        os.remove(final_path)
                    os.replace(tmp_path, final_path)
                elif fmt == "PNG":
                    ext = ".png"
                    final_path = os.path.join(out_dir, f"{slug}{ext}")
                    if os.path.exists(final_path):
                        os.remove(final_path)
                    os.replace(tmp_path, final_path)
                else:
                    # Convert WEBP / GIF / TIFF / BMP to PNG for universal PPTX compatibility
                    ext = ".png"
                    final_path = os.path.join(out_dir, f"{slug}{ext}")
                    conv = im.convert("RGBA") if im.mode in ("RGBA", "LA", "P") else im.convert("RGB")
                    conv.save(final_path, format="PNG")
                    os.remove(tmp_path)

                with open(final_path, "rb") as f:
                    sha = hashlib.md5(f.read()).hexdigest()[:12]

                return {
                    "file": os.path.basename(final_path),
                    "abs_path": os.path.abspath(final_path),
                    "width": w,
                    "height": h,
                    "size_kb": round(os.path.getsize(final_path) / 1024, 1),
                    "md5_12": sha,
                    "downloaded_from": candidate,
                }
        except Exception:
            if os.path.exists(tmp_path):
                try:
                    os.remove(tmp_path)
                except OSError:
                    pass
            continue

    return None
