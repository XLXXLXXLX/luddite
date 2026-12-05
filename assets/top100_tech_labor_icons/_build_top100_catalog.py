# -*- coding: utf-8 -*-
"""
Master verifier, deduplicator, and catalog generator for:
Top 100 Cultural Icons of Human, Society, and Labor-Technology Relations.

Outputs:
1. master_manifest.json (100 validated records)
2. TOP100_TECH_LABOR_ICONS_CATALOG.md (full illustrated Markdown encyclopedia with dual Domain & Theme indices)
3. INDEX_GALLERY.html (zero-dependency local interactive filterable visual gallery)
"""

import hashlib
import html
import json
import pathlib
import sys
from PIL import Image

BASE = pathlib.Path(__file__).resolve().parent
BASE_URI = BASE.as_uri()

MODULES = [
    (
        "01_myth_folklore_and_labor_lore",
        "模块一｜神话传说、工匠民俗与劳工抗争原型（#001–#012）",
        "文学与民间叙事",
        "涵盖古希腊与古代中国造物神话、中欧泥人传说、启蒙时代藏人自动机，以及英美工业化进程中织工、雇农、筑路锤工、伐木工、炼钢工与工团主义者创造的集体抗争符号。",
    ),
    (
        "02_classic_industrial_and_modern_lit",
        "模块二｜近代工业化至现代经典文学与戏剧（#013–#026）",
        "文学与民间叙事",
        "从歌德笔下围海造陆的晚年浮士德、玛丽·雪莱的现代普罗米修斯，经梅尔维尔的华尔街抄写员、狄更斯的焦煤镇织工、恰佩克首创“Robot”一词的生化苦役戏剧，直至夏衍《包身工》与老舍《骆驼祥子》。",
    ),
    (
        "03_postwar_scifi_cyberpunk_and_global_lit",
        "模块三｜战后科幻、赛博朋克与当代世界文学（#027–#038）",
        "文学与民间叙事",
        "聚焦二战后自动化工厂反叛（冯内古特《自动钢琴》）、机器人三定律的劳务契约本质、赛博朋克零工佣兵、元宇宙限时披萨骑手、生殖与器官商品化阶层，以及《三体》与《北京折叠》中的当代中国技术想象。",
    ),
    (
        "04_painting_prints_murals_and_photo",
        "模块四｜绘画、版画、壁画与工业纪实摄影（#039–#051）",
        "视觉与造型艺术",
        "串联启蒙铁匠铺、布莱克的单维圆规理性、1829年蒸汽奇点讽刺画、门采尔轧铁车间、梵高木织机牢笼、珂勒惠支织工起义、海因童工与技工摄影、里维拉底特律流水线壁画、铆工露西与大庆“铁人”王进喜。",
    ),
    (
        "05_sculpture_avantgarde_and_installation",
        "模块五｜现代雕塑、达达先锋派与当代装置艺术（#052–#061）",
        "视觉与造型艺术",
        "追踪20世纪初未来主义速度崇拜到一战后《凿岩机》截肢转向、达达机械头颅、苏联不锈钢工农巨像、白南准闭路电视佛、斯特拉克肌电第三只手、古尔斯基算法仓库摄影、孙原彭禹《难自禁》擦血机械臂及生成式AI争议画作。",
    ),
    (
        "06_world_cinema_industrial_and_dystopian",
        "模块六｜世界影史经典：工业规训、反乌托邦与人机异化（#062–#076）",
        "电影与动态影像",
        "汇聚梅里爱月球炮弹、《大都会》机械玛丽亚与十小时巨钟、《摩登时代》齿轮流浪汉、劳资联手围剿新面料的《白衣人》、红眼HAL 9000、《银翼杀手》复制人奴工、外骨骼女工蕾普莉、私有化警员机械战警、荒地砸打印机白领与矩阵电池舱。",
    ),
    (
        "07_contemporary_screen_doc_and_animation",
        "模块七｜21世纪影视剧集、劳工纪录片与世界动画（#077–#088）",
        "电影与动态影像",
        "涵盖宫崎骏踏鞴制铁场女工、义体归国家所有的草薙素子、跨国神经远程焊工《睡眠经销商》、压垃圾机器人瓦力、基因改造“马人”苦力、肯·洛奇笔下被扫码枪支配的快递司机、《美国工厂》机械臂、《齐马蓝》、《人生切割术》与当代平台骑手纪实。",
    ),
    (
        "08_games_comics_music_and_pop_icons",
        "模块八｜大众娱乐：电子游戏、漫画、流行音乐与互联网符号（#089–#100）",
        "大众娱乐与流行文化",
        "收录争取机器人人权的阿童木、只按一颗按钮的杰森、7G区核电工荷马与格子间呆伯特、Kraftwerk《人·机》音乐工人、《迷墙》绞肉机与双锤、撬棍博士弗里曼、画饼AI监工GLaDOS、427号按键员斯坦利、底特律仿生人民权领袖、末世快递员山姆、初音未来与AI时代职场迷因。",
    ),
]

THEMES = {
    "T1": "技艺盗火、造物越界与工具理性",
    "T2": "机器替代、技能贬值与卢德式抗争",
    "T3": "流水线规训、泰勒制异化与肉身齿轮化",
    "T4": "受造奴工、仿生阶层与机器劳工觉醒",
    "T5": "技术官僚、格子间倦怠与算法零工控制",
    "T6": "赛博格共生、隐形人工与后人类技术政治",
}

FORBIDDEN_TOKENS = [
    "[T1]",
    "[T2]",
    "[T3]",
    "CLM-",
    "PER-",
    "EVT-",
    "ORG-",
    "DEB-",
    "CAS-",
    "LOC-",
    "THE-",
    "1-Hop",
    "start_ns",
    "coverage_status",
    "字字带血",
    "催命符",
    "惊险赌局",
    "万劫不复",
    "怒火中烧",
    "彻底坐不住了",
    "任务示例所称",
    "按本任务要求",
    "提示词要求",
    "待子代理补齐",
]


def validate_and_collect():
    errors = []
    all_items = []
    seen_ids = set()
    seen_md5 = {}

    for folder_code, folder_title, expected_macro, _ in MODULES:
        mpath = BASE / folder_code / "manifest.json"
        if not mpath.exists():
            errors.append(f"Missing manifest: {mpath}")
            continue
        try:
            items = json.loads(mpath.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"Invalid JSON in {mpath}: {e}")
            continue

        for it in items:
            iid = str(it.get("id", "")).strip()
            if not iid:
                errors.append(f"Empty ID in {folder_code}")
                continue
            if iid in seen_ids:
                errors.append(f"Duplicate ID #{iid} in {folder_code}")
            seen_ids.add(iid)

            it["domain_code"] = folder_code
            it["macro_field"] = it.get("macro_field") or expected_macro
            tcode = it.get("theme_code", "T1")
            if tcode in THEMES:
                it["theme_zh"] = THEMES[tcode]

            fname = it.get("file", "")
            fpath = BASE / folder_code / fname if fname else None
            if not fname or not fpath or not fpath.exists():
                errors.append(f"#{iid} ({it.get('name_zh')}): missing image file {fpath}")
            else:
                if fpath.suffix.lower() not in (".jpg", ".png"):
                    errors.append(f"#{iid}: invalid extension {fpath.suffix} (must be .jpg or .png)")
                try:
                    with Image.open(fpath) as im:
                        im.load()
                        w, h = im.size
                    raw_bytes = fpath.read_bytes()
                    md5_12 = hashlib.md5(raw_bytes).hexdigest()[:12]
                    it["width"] = w
                    it["height"] = h
                    it["size_kb"] = round(len(raw_bytes) / 1024, 1)
                    it["md5_12"] = md5_12
                    if md5_12 in seen_md5:
                        errors.append(
                            f"Duplicate image MD5 {md5_12} between #{seen_md5[md5_12]} and #{iid} ({fpath.name})"
                        )
                    else:
                        seen_md5[md5_12] = iid
                except Exception as e:
                    errors.append(f"#{iid}: corrupt image {fpath}: {e}")

            # Check text hygiene
            blob = " ".join(
                str(it.get(k, ""))
                for k in ("name_zh", "work_zh", "visual_desc", "sociological_analysis", "source_credit")
            )
            for bad in FORBIDDEN_TOKENS:
                if bad in blob:
                    errors.append(f"#{iid}: forbidden token '{bad}' found in text")

            all_items.append(it)

    all_items.sort(key=lambda x: int(x["id"]))
    expected_ids = {f"{i:03d}" for i in range(1, 101)}
    missing_ids = sorted(expected_ids - seen_ids)
    if missing_ids:
        errors.append(f"Missing IDs ({len(missing_ids)}): {', '.join(missing_ids)}")

    return all_items, errors


def build_markdown(all_items):
    by_folder = {}
    by_theme = {k: [] for k in THEMES}
    by_macro = {}

    for it in all_items:
        by_folder.setdefault(it["domain_code"], []).append(it)
        by_theme.setdefault(it.get("theme_code", "T1"), []).append(it)
        by_macro.setdefault(it.get("macro_field", "其他"), []).append(it)

    lines = []
    lines.append("# 人与技术、社会与技术、劳动与技术：跨领域百大经典文化形象图谱（100 幅全量核验版）\n")
    lines.append(
        f"> **编纂体例说明**：本图谱横跨**文学与民间叙事**、**视觉与造型艺术**、**电影与动态影像**、**大众娱乐与流行文化**四大文化场域（细分 8 个专题模块与 6 大社会学关系主题），遴选从古典盗火神话、工业革命卢德工匠直至当代生成式人工智能与平台算法零工时代最具代表性的 **100 个核心文化形象**。全部 **100 幅**配图均已下载落盘并通过分辨率、解码完整性与 MD5 去重核验，结构化总表同步保存于 [`master_manifest.json`]({BASE_URI}/master_manifest.json)，交互式筛选画廊见 [`INDEX_GALLERY.html`]({BASE_URI}/INDEX_GALLERY.html)。\n"
    )

    lines.append("## 一、八大领域模块分布总览\n")
    lines.append("| 模块目录 | 宏观场域 | 专题名称 | 收录编号 | 核验图片数 | 子目录索引 |")
    lines.append("| :--- | :--- | :--- | :---: | :---: | :---: |")
    for fcode, ftitle, fmacro, _ in MODULES:
        arr = by_folder.get(fcode, [])
        id_range = f"`#{arr[0]['id']}–#{arr[-1]['id']}`" if arr else "—"
        m_url = f"{BASE_URI}/{fcode}/manifest.json"
        clean_title = ftitle.split("｜", 1)[-1].rsplit("（", 1)[0]
        lines.append(f"| `{fcode}` | {fmacro} | **{clean_title}** | {id_range} | **{len(arr)} 幅** | [manifest.json]({m_url}) |")
    lines.append(f"| **总计** | **四大文化场域** | **全库八大专题（零重复 MD5）** | `#001–#100` | **{len(all_items)} 幅** | [master_manifest.json]({BASE_URI}/master_manifest.json) |\n")

    lines.append("---\n")
    lines.append("## 二、六大社会学与技术政治主题交叉索引\n")
    for tcode, tname in THEMES.items():
        t_items = by_theme.get(tcode, [])
        lines.append(f"### {tcode}｜{tname}（共 {len(t_items)} 个形象）")
        chips = [f"`#{it['id']}` {it['name_zh']}（{it['work_zh']}）" for it in t_items]
        lines.append("- " + " · ".join(chips) + "\n")

    lines.append("---\n")
    lines.append("## 三、百大形象全量图文详录（#001–#100）\n")

    for fcode, ftitle, fmacro, fdesc in MODULES:
        lines.append(f"### {ftitle}\n")
        lines.append(f"> **场域定位**（{fmacro}）：{fdesc}\n")
        arr = by_folder.get(fcode, [])
        for it in arr:
            rel_img = f"{fcode}/{it['file']}"
            abs_img_url = f"{BASE_URI}/{rel_img}"
            lines.append(
                f"#### #{it['id']} {it['name_zh']}（{it['name_en']}）— {it['work_zh']}（{it['year']}）"
            )
            lines.append(
                f"- **分类坐标**：`{it['macro_field']}` · **{it['theme_code']} {it['theme_zh']}** · 关系重心：**{it['relation_focus']}**"
            )
            lines.append(
                f"- **作品与创作者**：{it['work_zh']}（*{it['work_orig']}*）｜{it['creator']}｜{it['country_region']}｜{it['medium']}"
            )
            lines.append(
                f"- **本地图像档案**：[{it['file']}]({abs_img_url})（`{it['width']}×{it['height']}`，{it['size_kb']} KB）｜来源说明：{it.get('source_credit', '')}"
            )
            lines.append(f"- **视觉呈现**：{it['visual_desc']}")
            lines.append(f"- **机制解析**：{it['sociological_analysis']}\n")
            lines.append(f"![#{it['id']} {it['name_zh']}]({rel_img})\n")

    return "\n".join(lines)


def build_html_gallery(all_items):
    cards_json = json.dumps(all_items, ensure_ascii=False)
    themes_json = json.dumps(THEMES, ensure_ascii=False)
    html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>人与技术、社会与技术、劳动与技术：百大经典文化形象图谱</title>
<style>
  :root {{
    --bg: #f6f7f9;
    --card: #ffffff;
    --ink: #171b24;
    --muted: #586174;
    --line: #dfe3ec;
    --accent: #1e3a5f;
    --tag-bg: #eef2f7;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif;
    background: var(--bg);
    color: var(--ink);
    line-height: 1.6;
  }}
  header {{
    background: #121824;
    color: #fff;
    padding: 32px 24px 24px;
    border-bottom: 1px solid #263044;
  }}
  .wrap {{ max-width: 1440px; margin: 0 auto; }}
  h1 {{ margin: 0 0 8px; font-size: 26px; font-weight: 700; letter-spacing: 0.3px; }}
  .subtitle {{ margin: 0; color: #b8c2d4; font-size: 14.5px; max-width: 980px; }}
  .controls {{
    background: #fff;
    border-bottom: 1px solid var(--line);
    padding: 16px 24px;
    position: sticky;
    top: 0;
    z-index: 20;
  }}
  .bar {{
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    align-items: center;
  }}
  input, select {{
    padding: 8px 12px;
    border: 1px solid #cbd2df;
    border-radius: 6px;
    font-size: 14px;
    background: #fff;
    color: var(--ink);
  }}
  input {{ flex: 1 1 260px; }}
  .count {{ font-size: 13.5px; color: var(--muted); font-weight: 600; margin-left: auto; }}
  .grid {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
    gap: 20px;
    padding: 24px;
    max-width: 1488px;
    margin: 0 auto;
  }}
  .card {{
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 10px;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
  }}
  .img-box {{
    height: 250px;
    background: #10141d;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    position: relative;
  }}
  .img-box img {{
    width: 100%;
    height: 100%;
    object-fit: contain;
  }}
  .badge-id {{
    position: absolute;
    top: 10px;
    left: 10px;
    background: rgba(15, 23, 42, 0.85);
    color: #fff;
    padding: 2px 8px;
    border-radius: 4px;
    font-size: 12px;
    font-weight: 700;
  }}
  .body {{ padding: 16px; display: flex; flex-direction: column; gap: 8px; flex: 1; }}
  .title {{ font-size: 17px; font-weight: 700; margin: 0; color: var(--ink); }}
  .work {{ font-size: 13px; color: var(--muted); margin: 0; }}
  .tags {{ display: flex; flex-wrap: wrap; gap: 6px; }}
  .tag {{
    font-size: 11.5px;
    background: var(--tag-bg);
    color: var(--accent);
    padding: 2px 8px;
    border-radius: 4px;
    font-weight: 600;
  }}
  .desc {{ font-size: 13.2px; color: #2b3342; margin: 4px 0 0; text-align: justify; }}
  .visual {{ font-size: 12px; color: var(--muted); border-top: 1px dashed var(--line); padding-top: 8px; margin-top: auto; }}
</style>
</head>
<body>
<header>
  <div class="wrap">
    <h1>人与技术、社会与技术、劳动与技术：百大经典文化形象图谱</h1>
    <p class="subtitle">横跨文学与民间叙事、视觉与造型艺术、电影与动态影像、大众娱乐四大场域 · 8 大专题模块 · 6 大社会学机制主题 · 100 幅本地核验图像</p>
  </div>
</header>
<div class="controls">
  <div class="wrap bar">
    <input id="q" type="search" placeholder="检索人物名、作品名、创作者、机制关键词（如：流水线、卢德、仿生人、零工、织机）..." />
    <select id="macro">
      <option value="">全部宏观场域（4类）</option>
      <option value="文学与民间叙事">文学与民间叙事</option>
      <option value="视觉与造型艺术">视觉与造型艺术</option>
      <option value="电影与动态影像">电影与动态影像</option>
      <option value="大众娱乐与流行文化">大众娱乐与流行文化</option>
    </select>
    <select id="theme">
      <option value="">全部关系主题（T1–T6）</option>
    </select>
    <select id="domain">
      <option value="">全部八大模块（01–08）</option>
      <option value="01_myth_folklore_and_labor_lore">01 神话民俗与劳工原型</option>
      <option value="02_classic_industrial_and_modern_lit">02 近代至现代经典文学戏剧</option>
      <option value="03_postwar_scifi_cyberpunk_and_global_lit">03 战后科幻与当代世界文学</option>
      <option value="04_painting_prints_murals_and_photo">04 绘画版画壁画与纪实摄影</option>
      <option value="05_sculpture_avantgarde_and_installation">05 现代雕塑先锋派与当代装置</option>
      <option value="06_world_cinema_industrial_and_dystopian">06 世界影史经典与工业电影</option>
      <option value="07_contemporary_screen_doc_and_animation">07 21世纪影视纪录片与动画</option>
      <option value="08_games_comics_music_and_pop_icons">08 游戏漫画音乐与网络符号</option>
    </select>
    <span class="count" id="count">显示 100 / 100</span>
  </div>
</div>
<main class="grid" id="grid"></main>
<script>
const ITEMS = {cards_json};
const THEMES = {themes_json};
const themeSel = document.getElementById('theme');
Object.entries(THEMES).forEach(([k, v]) => {{
  const opt = document.createElement('option');
  opt.value = k;
  opt.textContent = k + '｜' + v;
  themeSel.appendChild(opt);
}});

function esc(s) {{
  return String(s || '').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}}

function render() {{
  const q = document.getElementById('q').value.trim().toLowerCase();
  const macro = document.getElementById('macro').value;
  const theme = themeSel.value;
  const domain = document.getElementById('domain').value;
  const filtered = ITEMS.filter(it => {{
    if (macro && it.macro_field !== macro) return false;
    if (theme && it.theme_code !== theme) return false;
    if (domain && it.domain_code !== domain) return false;
    if (q) {{
      const hay = [it.id, it.name_zh, it.name_en, it.work_zh, it.work_orig, it.creator, it.medium, it.sociological_analysis, it.visual_desc, it.relation_focus].join(' ').toLowerCase();
      if (!hay.includes(q)) return false;
    }}
    return true;
  }});
  document.getElementById('count').textContent = `显示 ${{filtered.length}} / ${{ITEMS.length}}`;
  document.getElementById('grid').innerHTML = filtered.map(it => `
    <article class="card">
      <a class="img-box" href="${{esc(it.domain_code)}}/${{esc(it.file)}}" target="_blank" title="点击查看原图 (${{it.width}}×${{it.height}})">
        <span class="badge-id">#${{esc(it.id)}}</span>
        <img loading="lazy" src="${{esc(it.domain_code)}}/${{esc(it.file)}}" alt="${{esc(it.name_zh)}}" />
      </a>
      <div class="body">
        <h2 class="title">${{esc(it.name_zh)}} <small style="font-weight:400;color:#64748b;font-size:13px;">${{esc(it.name_en)}}</small></h2>
        <p class="work">${{esc(it.work_zh)}}（${{esc(it.year)}}）· ${{esc(it.creator)}} · ${{esc(it.country_region)}}</p>
        <div class="tags">
          <span class="tag">${{esc(it.macro_field)}}</span>
          <span class="tag">${{esc(it.theme_code)}} ${{esc(it.theme_zh)}}</span>
          <span class="tag">${{esc(it.relation_focus)}}</span>
        </div>
        <p class="desc">${{esc(it.sociological_analysis)}}</p>
        <div class="visual"><strong>画面：</strong>${{esc(it.visual_desc)}}（${{it.width}}×${{it.height}}）</div>
      </div>
    </article>
  `).join('');
}}
['q','macro','theme','domain'].forEach(id => document.getElementById(id).addEventListener('input', render));
render();
</script>
</body>
</html>
"""
    return html_doc


def main():
    all_items, errors = validate_and_collect()
    print(f"Collected {len(all_items)} items across {len(MODULES)} modules.")
    if errors:
        print(f"VALIDATION ERRORS ({len(errors)}):")
        for e in errors:
            print("  -", e)
        sys.exit(1)

    master_path = BASE / "master_manifest.json"
    master_path.write_text(json.dumps(all_items, ensure_ascii=False, indent=2), encoding="utf-8")

    md_path = BASE / "TOP100_TECH_LABOR_ICONS_CATALOG.md"
    md_path.write_text(build_markdown(all_items), encoding="utf-8")

    html_path = BASE / "INDEX_GALLERY.html"
    html_path.write_text(build_html_gallery(all_items), encoding="utf-8")

    print("SUCCESS: Generated master_manifest.json, TOP100_TECH_LABOR_ICONS_CATALOG.md, and INDEX_GALLERY.html")


if __name__ == "__main__":
    main()
