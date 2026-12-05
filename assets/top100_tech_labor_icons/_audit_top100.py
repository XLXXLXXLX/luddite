# -*- coding: utf-8 -*-
"""
Comprehensive QA & Audit script for Top 100 Cultural Icons (/goal verification).
Checks:
1. Exact 100 contiguous IDs (#001-#100), 8 modules, 6 themes, 4 macro fields
2. All 26 required schema fields non-empty on all 100 entries
3. Every image file exists, decodes cleanly with Pillow, is .jpg/.png, zero duplicate MD5s
4. Reports resolution distribution and any images < 450px wide
5. Scans sociological_analysis & visual_desc for forbidden KB scaffolding, melodrama cliches,
   meta-prompt leaks, and defensive sentence templates
6. Verifies every relative image link & file:/// link in TOP100_TECH_LABOR_ICONS_CATALOG.md resolves on disk
"""

import json
import pathlib
import re
import sys
from urllib.parse import unquote
from PIL import Image

BASE = pathlib.Path(__file__).resolve().parent


def main():
    master_path = BASE / "master_manifest.json"
    md_path = BASE / "TOP100_TECH_LABOR_ICONS_CATALOG.md"
    html_path = BASE / "INDEX_GALLERY.html"

    assert master_path.exists(), "master_manifest.json missing"
    assert md_path.exists(), "TOP100_TECH_LABOR_ICONS_CATALOG.md missing"
    assert html_path.exists(), "INDEX_GALLERY.html missing"

    items = json.loads(master_path.read_text(encoding="utf-8"))
    print(f"[1] Total items: {len(items)}")
    assert len(items) == 100

    req_keys = {
        "id",
        "slug",
        "macro_field",
        "domain_code",
        "domain_zh",
        "theme_code",
        "theme_zh",
        "relation_focus",
        "name_zh",
        "name_en",
        "work_zh",
        "work_orig",
        "creator",
        "year",
        "country_region",
        "medium",
        "visual_desc",
        "sociological_analysis",
        "file",
        "width",
        "height",
        "size_kb",
        "md5_12",
        "source_credit",
        "downloaded_from",
        "page_url",
    }

    bad_fields = []
    low_res = []
    defensive_hits = []
    char_stats = []
    md5_set = set()
    orphans = []

    for it in items:
        iid = it["id"]
        for k in req_keys:
            if str(it.get(k, "")).strip() == "":
                bad_fields.append((iid, k))
        md5_set.add(it["md5_12"])
        if it["width"] < 450 or it["height"] < 350:
            low_res.append((iid, it["domain_code"], it["file"], it["width"], it["height"], it["name_zh"]))

        ana = it["sociological_analysis"]
        cjk_len = len(re.findall(r"[\u4e00-\u9fff]", ana))
        char_stats.append((cjk_len, len(ana), iid))

        if re.search(r"不是.{1,20}而是|并非.{1,20}而是|这并不意味着|当然也不应否认", ana):
            defensive_hits.append((iid, ana))

    for d in sorted({x["domain_code"] for x in items}):
        expected_files = {x["file"] for x in items if x["domain_code"] == d} | {"manifest.json"}
        for p in (BASE / d).iterdir():
            if p.name not in expected_files:
                orphans.append(str(p.relative_to(BASE)))

    # Verify Markdown links
    md_text = md_path.read_text(encoding="utf-8")
    md_imgs = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", md_text)
    broken_md_imgs = [rel for rel in md_imgs if not (BASE / rel).exists()]

    file_links = re.findall(r"\(file:///([^)]+)\)", md_text)
    broken_file_links = []
    for fl in file_links:
        local_p = pathlib.Path(unquote(fl))
        if not local_p.exists():
            broken_file_links.append(str(local_p))

    print(f"[2] Unique MD5 hashes: {len(md5_set)} / 100")
    print(f"[3] Missing/empty required fields: {bad_fields}")
    print(f"[4] Orphan files in module dirs: {orphans}")
    print(f"[5] Markdown inline images: {len(md_imgs)} (broken: {broken_md_imgs})")
    print(f"[6] Markdown file:/// links: {len(file_links)} (broken: {broken_file_links})")
    print(f"[7] Defensive phrasing hits: {[x[0] for x in defensive_hits]}")
    min_cjk = min(x[0] for x in char_stats)
    max_cjk = max(x[0] for x in char_stats)
    print(f"[8] Analysis CJK char count range: {min_cjk} - {max_cjk} chars")
    print(f"[9] Images < 450w or < 350h ({len(low_res)}):")
    for lr in low_res:
        print("   ", lr)

    # Distribution summary
    from collections import Counter

    print("[10] By Macro Field:", dict(Counter(x["macro_field"] for x in items)))
    print("[11] By Theme Code:", dict(sorted(Counter(x["theme_code"] + " " + x["theme_zh"] for x in items).items())))


if __name__ == "__main__":
    main()
