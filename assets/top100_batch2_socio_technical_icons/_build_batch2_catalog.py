# -*- coding: utf-8 -*-
"""
Master verifier, cross-batch deduplicator (against Batch 1 #001-#100),
and catalog/gallery builder for Batch 2 (#101-#200):
Socio-Technical Relations, Tacit Craft, Shopfloor Politics, Maintenance & Infrastructure.

Outputs inside assets/top100_batch2_socio_technical_icons/:
1. batch2_master_manifest.json (100 validated records, #101-#200)
2. TOP100_BATCH2_SOCIO_TECHNICAL_CATALOG.md (full illustrated Markdown encyclopedia)
3. BATCH2_GALLERY.html (zero-dependency interactive visual gallery for #101-#200)
4. COMBINED_200_GALLERY.html (unified 200-item gallery switching between Batch 2 & Batch 1 without touching Batch 1)
"""

import hashlib
import json
import pathlib
import re
import sys
from PIL import Image

BASE = pathlib.Path(__file__).resolve().parent
BATCH1_BASE = BASE.parent / "top100_tech_labor_icons"
BASE_URI = BASE.as_uri()
BATCH1_URI = BATCH1_BASE.as_uri()

MODULES = [
    (
        "01_craft_tacit_skill_and_codification",
        "模块 B01｜匠艺哲思、近代工场图谱与知识编码（#101–#112）",
        "视觉与造型艺术",
        "从《庄子》轮扁斫轮的身体默会知识（mētis）与汉阴丈人对效率机心的省察，经《论金属》《天工开物》《百科全书》对工匠秘密的视觉编码、贾卡24000张穿孔纸卡丝绸像，直至搅炼工高技能瓶颈与维也纳 ISOTYPE 统计工人木刻。",
    ),
    (
        "02_industrial_conflict_and_labor_literature",
        "模块 B02｜机器冲突、工厂制度与劳工文学戏剧（#113–#126）",
        "文学与民间叙事",
        "摒弃抽象科幻套路，直入工业文学核心现场：《雪莉》空谷毛纺厂夜袭、左拉矿井破坏与机车迷恋、豪普特曼《织工》与托勒《机器破坏者》、芝加哥倒向拆解流水线、被加数机两分钟裁汰的“零先生”、无护照废船司炉工、茅盾《春蚕》、《野麦岭》缫丝女工、莱维笔下装配钳工福索内与珠三角冲床诗歌。",
    ),
    (
        "03_postwar_socio_technical_lit_and_sf",
        "模块 B03｜当代技术政治、标准作业内化与社会科幻（#127–#138）",
        "文学与民间叙事",
        "聚焦气门调校的日常维修哲学、控制论官僚机器讽刺、无政府卫星的劳务调配计算机、耳麦按秒指挥的快餐店软件《曼纳》、专利绝育种子与生物发条苦力、跨国网游刷金工工会、贵屿电子垃圾拆解、便利店 SOP 人格内化、物联网 DRM 维修权抗争与自动化工作流死锁。",
    ),
    (
        "04_photography_and_critical_visual_art",
        "模块 B04｜动素摄影、电话总机女工、工业类型学与基础设施批判艺术（#139–#151）",
        "视觉与造型艺术",
        "串联吉尔布雷思指尖灯泡“时间—动作轨迹摄影”、贝尔人工交换台活体女接线员、唇抿夜光镭画笔的表盘女工、福特胭脂河“去工人化”精准主义摄影、鲁尔区高炉遗像类型学、塞拉佩拉达五万背矿袋工人、塞库拉集装箱海运批判《鱼的故事》、AI行星级解剖图谱与法罗基“操作性机器视觉”。",
    ),
    (
        "05_time_maintenance_and_kinetic_art",
        "模块 B05｜时间打卡、维护艺术与反生产主义先锋装置（#152–#161）",
        "视觉与造型艺术",
        "涵盖汉娜·赫希达达轴承拼贴、杜尚单身汉研磨机、丁格利27分钟自毁废品机器、尤克莱斯与8500名纽约环卫工握手的《维护艺术》、谢德庆连续一年每整点打考勤卡行为、1981年旧金山白领反终端刊物《被处理的世界》、边境代工厂女工自拍影像、推冰块消融徒劳寓言、99部旧手机制造虚拟堵车与马尼拉内容审核员纪实。",
    ),
    (
        "06_shopfloor_clerical_and_infrastructural_cinema",
        "模块 B06｜车间政治、白领科层与基础设施世界电影（#162–#175）",
        "电影与动态影像",
        "从1895年走出卢米埃尔底片厂大门的女工与克莱尔全自动留声机钓鱼乌托邦，到《恐惧的代价》运硝化甘油的玩命外包司机、IBM大型机入驻电视台资料室的《电脑风云》、《公寓春光》百人计算器矩阵、塞内加尔被没收马车的车夫、金棕榈奖《工人阶级上天堂》断指计件王、戈达尔横切面罢工车间、《让娜·迪尔曼》家务流水线、《丝克伍事件》核燃料焊缝造假、《妙想天开》游击管道工、《月球》三年期克隆矿工与《雪国列车》引擎童工。",
    ),
    (
        "07_documentary_tv_and_industrial_animation",
        "模块 B07｜工业变迁纪录片、深度剧集与东亚硬核动画（#176–#188）",
        "电影与动态影像",
        "收录1936年《夜邮》列车高速分拣工、押井守《机动警察》工程机甲与过劳程序员OS木马、大友克洋《老人Z》全自动核能护理床、王兵《铁西区》冶炼工与《苦钱》童装平缝机作坊、《火线》对抗无人港口的巴尔的摩码头工会、《星空清理者》轨道残骸回收课、《二十四城记》军工车工、《切尔诺贝利》控制室科层、《杨之后》二手家政仿生人维修、《安道尔》通电地板竞赛监狱、《熊家餐厅》失控打单机与《白箱》动画工期调度。",
    ),
    (
        "08_games_graphic_novels_and_sound_culture",
        "模块 B08｜机制叙事游戏、图像小说与声音技术文化（#189–#200）",
        "大众娱乐与流行文化",
        "零网络梗图，严选高完成度媒介经典：鲁布·戈德堡26道擦嘴工程漫画、《铳梦》排污管下的废铁镇、《BLAME!》丢失管理员权限后无限铺路的建设者、《银河铁道999》机械身体阶级分化与活体螺丝钉、《请出示文件》针式罚单边检桌、《肯塔基零号公路》电费债务骷髅酒厂工、《迷走深空：碎舰师》十二亿克隆债拆船工、《公民沉睡者》计划报废义体零工、《极乐迪斯科》码头工会罢工、洛马克斯囚犯砍木号子录音、BBC磁带手绘声波女技师与底特律汽车厂废墟中挪用808鼓机的Techno先驱。",
    ),
]

THEMES = {
    "S1": "默会手艺、身体技艺与知识编码",
    "S2": "机器政治、行业道德经济与车间博弈",
    "S3": "时间规训、空间隔绝与科层文书机器",
    "S4": "隐形维护、家务再生产与基础设施底层",
    "S5": "技术产权、债务肉身与受控护理基础设施",
    "S6": "故障越轨、逆向挪用与另类技术想象",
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


def load_batch1():
    b1_path = BATCH1_BASE / "master_manifest.json"
    if not b1_path.exists():
        return [], {}
    b1 = json.loads(b1_path.read_text(encoding="utf-8"))
    b1_md5 = {it["md5_12"]: f"Batch1 #{it['id']} ({it['name_zh']})" for it in b1 if it.get("md5_12")}
    return b1, b1_md5


def validate_and_collect():
    errors = []
    all_items = []
    seen_ids = set()
    _, b1_md5 = load_batch1()
    seen_md5 = dict(b1_md5)

    for folder_code, folder_title, default_macro, _ in MODULES:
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
            it["macro_field"] = it.get("macro_field") or default_macro
            tcode = it.get("theme_code", "S1")
            if tcode in THEMES:
                it["theme_zh"] = THEMES[tcode]
            else:
                errors.append(f"#{iid}: invalid theme_code {tcode}")

            fname = it.get("file", "")
            fpath = BASE / folder_code / fname if fname else None
            if not fname or not fpath or not fpath.exists():
                errors.append(f"#{iid} ({it.get('name_zh')}): missing image file {fpath}")
            else:
                if fpath.suffix.lower() not in (".jpg", ".png"):
                    errors.append(f"#{iid}: invalid extension {fpath.suffix}")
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
                            f"Duplicate image MD5 {md5_12} between {seen_md5[md5_12]} and #{iid} ({fpath.name})"
                        )
                    else:
                        seen_md5[md5_12] = f"Batch2 #{iid}"
                except Exception as e:
                    errors.append(f"#{iid}: corrupt image {fpath}: {e}")

            blob = " ".join(
                str(it.get(k, ""))
                for k in ("name_zh", "work_zh", "visual_desc", "sociological_analysis", "source_credit", "medium")
            )
            for bad in FORBIDDEN_TOKENS:
                if bad in blob:
                    errors.append(f"#{iid}: forbidden token '{bad}' found in text")
            if re.search(r"\bmeme\b|梗图|表情包", blob, flags=re.IGNORECASE):
                errors.append(f"#{iid}: forbidden meme reference found in text")
            if re.search(r"不是.{1,20}而是|并非.{1,20}而是|这并不意味着|当然也不应否认", it.get("sociological_analysis", "")):
                errors.append(f"#{iid}: defensive sentence template found in sociological_analysis")

            all_items.append(it)

    all_items.sort(key=lambda x: int(x["id"]))
    expected_ids = {f"{i:03d}" for i in range(101, 201)}
    missing_ids = sorted(expected_ids - seen_ids)
    if missing_ids:
        errors.append(f"Missing IDs ({len(missing_ids)}): {', '.join(missing_ids)}")

    return all_items, errors


def build_markdown(all_items):
    by_folder = {}
    by_theme = {k: [] for k in THEMES}
    for it in all_items:
        by_folder.setdefault(it["domain_code"], []).append(it)
        by_theme.setdefault(it.get("theme_code", "S1"), []).append(it)

    lines = []
    lines.append("# 社会技术关系、默会技艺、车间政治与隐形基础设施：第二批百大深度文化形象图谱（#101–#200）\n")
    lines.append(
        f"> **编纂说明**：本图谱系在完整保留第一批图谱（[`#001–#100`]({BATCH1_URI}/TOP100_TECH_LABOR_ICONS_CATALOG.md)）基础上，突破“大写的人对决大写的技术”刻板叙事与通俗科幻套路、剔除一切网络梗图后全新遴选的 **100 个深度文化形象（`#101–#200`）**。全库围绕**默会知识编码、车间计件与行规博弈、时钟与文书科层隔绝、隐形维护与再生产底层、技术产权与债务肉身、游击维修与逆向挪用**六大社会技术机制展开，全部 100 幅馆藏/首版/原片图像均已通过解码与跨库 200 图零重复 MD5 核验。结构化数据见 [`batch2_master_manifest.json`]({BASE_URI}/batch2_master_manifest.json)，独立筛选画廊见 [`BATCH2_GALLERY.html`]({BASE_URI}/BATCH2_GALLERY.html)，两批共 200 幅合并检索画廊见 [`COMBINED_200_GALLERY.html`]({BASE_URI}/COMBINED_200_GALLERY.html)。\n"
    )

    lines.append("## 一、八大专题模块分布总览\n")
    lines.append("| 模块目录 | 主体场域 | 专题名称 | 收录编号 | 核验图片数 | 子目录索引 |")
    lines.append("| :--- | :--- | :--- | :---: | :---: | :---: |")
    for fcode, ftitle, fmacro, _ in MODULES:
        arr = by_folder.get(fcode, [])
        id_range = f"`#{arr[0]['id']}–#{arr[-1]['id']}`" if arr else "—"
        m_url = f"{BASE_URI}/{fcode}/manifest.json"
        clean_title = ftitle.split("｜", 1)[-1].rsplit("（", 1)[0]
        lines.append(f"| `{fcode}` | {fmacro} | **{clean_title}** | {id_range} | **{len(arr)} 幅** | [manifest.json]({m_url}) |")
    lines.append(
        f"| **总计** | **四大文化场域** | **第二批八大深度模块（与第一批零重复 MD5）** | `#101–#200` | **100 幅** | [batch2_master_manifest.json]({BASE_URI}/batch2_master_manifest.json) |\n"
    )

    lines.append("---\n")
    lines.append("## 二、六大社会技术关系主题交叉索引（S1–S6）\n")
    for tcode, tname in THEMES.items():
        t_items = by_theme.get(tcode, [])
        lines.append(f"### {tcode}｜{tname}（共 {len(t_items)} 个形象）")
        chips = [f"`#{it['id']}` {it['name_zh']}（{it['work_zh']}）" for it in t_items]
        lines.append("- " + " · ".join(chips) + "\n")

    lines.append("---\n")
    lines.append("## 三、第二批百大形象全量图文详录（#101–#200）\n")

    for fcode, ftitle, fmacro, fdesc in MODULES:
        lines.append(f"### {ftitle}\n")
        lines.append(f"> **专题导引**：{fdesc}\n")
        arr = by_folder.get(fcode, [])
        for it in arr:
            rel_img = f"{fcode}/{it['file']}"
            abs_img_url = f"{BASE_URI}/{rel_img}"
            lines.append(f"#### #{it['id']} {it['name_zh']}（{it['name_en']}）— {it['work_zh']}（{it['year']}）")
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


def build_gallery_html(items, title, subtitle, include_batch_filter=False):
    cards_json = json.dumps(items, ensure_ascii=False)
    batch_sel_html = ""
    if include_batch_filter:
        batch_sel_html = """
    <select id="batch">
      <option value="">全部两批（共 200 幅）</option>
      <option value="2">第二批深度社会技术图谱（#101–#200）</option>
      <option value="1">第一批基础经典图谱（#001–#100）</option>
    </select>"""

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<style>
  :root {{
    --bg: #f5f6f8;
    --card: #ffffff;
    --ink: #151922;
    --muted: #566073;
    --line: #dce1eb;
    --accent: #183654;
    --tag-bg: #edf1f7;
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
    background: #101622;
    color: #fff;
    padding: 30px 24px 22px;
    border-bottom: 1px solid #253047;
  }}
  .wrap {{ max-width: 1440px; margin: 0 auto; }}
  h1 {{ margin: 0 0 8px; font-size: 25px; font-weight: 700; }}
  .subtitle {{ margin: 0; color: #b9c3d6; font-size: 14px; max-width: 1060px; }}
  .controls {{
    background: #fff;
    border-bottom: 1px solid var(--line);
    padding: 14px 24px;
    position: sticky;
    top: 0;
    z-index: 20;
  }}
  .bar {{ display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }}
  input, select {{
    padding: 8px 12px;
    border: 1px solid #cbd2df;
    border-radius: 6px;
    font-size: 13.5px;
    background: #fff;
    color: var(--ink);
  }}
  input {{ flex: 1 1 250px; }}
  .count {{ font-size: 13.5px; color: var(--muted); font-weight: 600; margin-left: auto; }}
  .grid {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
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
    height: 255px;
    background: #0f131c;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    position: relative;
  }}
  .img-box img {{ width: 100%; height: 100%; object-fit: contain; }}
  .badge-id {{
    position: absolute;
    top: 10px;
    left: 10px;
    background: rgba(15, 23, 42, 0.86);
    color: #fff;
    padding: 2px 8px;
    border-radius: 4px;
    font-size: 12px;
    font-weight: 700;
  }}
  .body {{ padding: 16px; display: flex; flex-direction: column; gap: 8px; flex: 1; }}
  .title {{ font-size: 16.5px; font-weight: 700; margin: 0; color: var(--ink); }}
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
  .desc {{ font-size: 13.2px; color: #2a3240; margin: 4px 0 0; text-align: justify; }}
  .visual {{ font-size: 12px; color: var(--muted); border-top: 1px dashed var(--line); padding-top: 8px; margin-top: auto; }}
</style>
</head>
<body>
<header>
  <div class="wrap">
    <h1>{title}</h1>
    <p class="subtitle">{subtitle}</p>
  </div>
</header>
<div class="controls">
  <div class="wrap bar">
    <input id="q" type="search" placeholder="检索形象、作品、创作者、技术器物或机制词（如：提花机、集装箱、打卡、计件、默会、维修）..." />{batch_sel_html}
    <select id="macro">
      <option value="">全部宏观场域（4类）</option>
      <option value="文学与民间叙事">文学与民间叙事</option>
      <option value="视觉与造型艺术">视觉与造型艺术</option>
      <option value="电影与动态影像">电影与动态影像</option>
      <option value="大众娱乐与流行文化">大众娱乐与流行文化</option>
    </select>
    <select id="theme">
      <option value="">全部机制主题</option>
    </select>
    <span class="count" id="count"></span>
  </div>
</div>
<main class="grid" id="grid"></main>
<script>
const ITEMS = {cards_json};
const themeSel = document.getElementById('theme');
const seenThemes = new Map();
ITEMS.forEach(it => {{
  const key = it.theme_code + '｜' + it.theme_zh;
  if (!seenThemes.has(it.theme_code)) seenThemes.set(it.theme_code, key);
}});
Array.from(seenThemes.entries()).sort().forEach(([k, label]) => {{
  const opt = document.createElement('option');
  opt.value = k;
  opt.textContent = label;
  themeSel.appendChild(opt);
}});

function esc(s) {{
  return String(s || '').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}}

function render() {{
  const q = document.getElementById('q').value.trim().toLowerCase();
  const macro = document.getElementById('macro').value;
  const theme = themeSel.value;
  const batchEl = document.getElementById('batch');
  const batchVal = batchEl ? batchEl.value : '';
  const filtered = ITEMS.filter(it => {{
    if (batchVal && String(it._batch) !== batchVal) return false;
    if (macro && it.macro_field !== macro) return false;
    if (theme && it.theme_code !== theme) return false;
    if (q) {{
      const hay = [it.id, it.name_zh, it.name_en, it.work_zh, it.work_orig, it.creator, it.medium, it.sociological_analysis, it.visual_desc, it.relation_focus].join(' ').toLowerCase();
      if (!hay.includes(q)) return false;
    }}
    return true;
  }});
  document.getElementById('count').textContent = `显示 ${{filtered.length}} / ${{ITEMS.length}}`;
  document.getElementById('grid').innerHTML = filtered.map(it => {{
    const imgHref = it._img_rel || (it.domain_code + '/' + it.file);
    return `
    <article class="card">
      <a class="img-box" href="${{esc(imgHref)}}" target="_blank" title="点击查看原图 (${{it.width}}×${{it.height}})">
        <span class="badge-id">#${{esc(it.id)}}</span>
        <img loading="lazy" src="${{esc(imgHref)}}" alt="${{esc(it.name_zh)}}" />
      </a>
      <div class="body">
        <h2 class="title">${{esc(it.name_zh)}} <small style="font-weight:400;color:#64748b;font-size:12.5px;">${{esc(it.name_en)}}</small></h2>
        <p class="work">${{esc(it.work_zh)}}（${{esc(it.year)}}）· ${{esc(it.creator)}} · ${{esc(it.country_region)}}</p>
        <div class="tags">
          <span class="tag">${{esc(it.macro_field)}}</span>
          <span class="tag">${{esc(it.theme_code)}} ${{esc(it.theme_zh)}}</span>
          <span class="tag">${{esc(it.relation_focus)}}</span>
        </div>
        <p class="desc">${{esc(it.sociological_analysis)}}</p>
        <div class="visual"><strong>画面：</strong>${{esc(it.visual_desc)}}（${{it.width}}×${{it.height}}）</div>
      </div>
    </article>`;
  }}).join('');
}}
['q','macro','theme','batch'].forEach(id => {{
  const el = document.getElementById(id);
  if (el) el.addEventListener('input', render);
}});
render();
</script>
</body>
</html>
"""


def main():
    b2_items, errors = validate_and_collect()
    print(f"Collected {len(b2_items)} Batch-2 items across {len(MODULES)} modules.")
    if errors:
        print(f"VALIDATION ERRORS ({len(errors)}):")
        for e in errors:
            print("  -", e)
        sys.exit(1)

    (BASE / "batch2_master_manifest.json").write_text(
        json.dumps(b2_items, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (BASE / "TOP100_BATCH2_SOCIO_TECHNICAL_CATALOG.md").write_text(build_markdown(b2_items), encoding="utf-8")
    (BASE / "BATCH2_GALLERY.html").write_text(
        build_gallery_html(
            b2_items,
            "社会技术关系、默会技艺、车间政治与隐形基础设施：第二批百大深度文化形象图谱（#101–#200）",
            "摒弃空泛“人 vs 技术”套话与网络梗图 · 聚焦默会知识编码、车间计件博弈、科层时钟隔绝、隐形维护再生产、债务肉身与逆向技术挪用 · 100 幅本地核验图像",
            include_batch_filter=False,
        ),
        encoding="utf-8",
    )

    b1_items, _ = load_batch1()
    if b1_items:
        combined = []
        for it in b2_items:
            c = dict(it)
            c["_batch"] = 2
            c["_img_rel"] = f"{it['domain_code']}/{it['file']}"
            combined.append(c)
        for it in b1_items:
            c = dict(it)
            c["_batch"] = 1
            c["_img_rel"] = f"../top100_tech_labor_icons/{it['domain_code']}/{it['file']}"
            combined.append(c)
        (BASE / "COMBINED_200_GALLERY.html").write_text(
            build_gallery_html(
                combined,
                "技术、劳动与社会关系：两批共 200 幅跨领域文化形象总览画廊（#001–#200）",
                "默认优先展示第二批深度社会技术图谱（#101–#200），可通过顶部筛选器切换查看第二批、第一批或全量 200 幅核验图像",
                include_batch_filter=True,
            ),
            encoding="utf-8",
        )

    print("SUCCESS: Generated batch2_master_manifest.json, TOP100_BATCH2_SOCIO_TECHNICAL_CATALOG.md, BATCH2_GALLERY.html, and COMBINED_200_GALLERY.html")


if __name__ == "__main__":
    main()
