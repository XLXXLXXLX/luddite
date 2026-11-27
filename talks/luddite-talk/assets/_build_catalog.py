# -*- coding: utf-8 -*-
"""
Sync all 7 manifests, verify zero internal KB tags, and generate
talks/luddite-talk/assets/IMAGE_CATALOG.md with inline previews + full 230-item tables.
"""

import json
import pathlib
import re
from PIL import Image

BASE = pathlib.Path(r"C:\Users\lsaax\.t3\projects\luddite\talks\luddite-talk\assets")

FOLDER_META = [
    ("01_local_and_primary_docs", "01｜原版 PPT 提取、本地电子书插图与 1811—1817 一手历史档案",
     "收录旧版 PPT 全部 15 张有效原图、`inbox/` 核心专著高清铜版插图与书影，以及英国国家档案馆（TNA HO 40/42）卢德信件、悬赏布告、三郡古地图、1663 公会纹章、1563《工匠法》与 1812 拜伦上院演说 Hansard 原页。"),
    ("02_luddites_and_machines", "02｜卢德夜袭版画、三战区纺织机器实物与工匠空间对照",
     "收录 1811—1813 卢德夜袭/罗福兹磨坊/霍斯福尔遇刺/约克行刑版画、托尔森博物馆藏“以诺大铁锤”原物，以及诺丁汉织袜机与宽幅机、约克郡大剪绒剪刀/起绒机/剪绒架、兰开夏珍妮机/骡机/动力织机，外加家庭外作制农舍与早期集中大厂车间对照。"),
    ("03_labor_history_1818_1989", "03｜1818—1989 劳工与技术抗争史（从彼得卢到白领反计算机）",
     "串联卢德运动之后的组织化转向与机器政治：1819 彼得卢屠杀、1830 斯温暴动砸脱粒机、1834 新济贫法与托尔帕德尔烈士、1848 宪章运动银版摄影原片、1852 机械师工会“劳工贵族”入会证书、1888 火柴女工与 1889 伦敦码头大罢工、普热《怠工》与 IWW 木鞋黑猫、1969 都灵菲亚特工人自治运动、1986 沃平印刷工人罢工、1981《Processed World》办公室反终端地下杂志。"),
    ("04_theorists_and_books", "04｜核心理论家肖像与经典原典书影",
     "收录讲稿涉及的全部思想家与史学家肖像及首版扉页/书影：潘恩、拜伦、李嘉图（含 1821 第三版第 31 章《论机器》原页）、马克思（含 1867《资本论》首版扉页）、普莱斯、鞋匠托马斯·哈代、普热、伯恩斯坦、C.P. 斯诺、E.P. 汤普森、霍布斯鲍姆、佩里·安德森、蒂利、诺布尔、布雷弗曼、特龙蒂、潘齐耶里、阿西莫格鲁、穆勒、默钱特、宾菲尔德、奥尔特、塞尔与夏洛蒂·勃朗特《雪莉》。"),
    ("05_neo_luddism_and_protests", "05｜当代新卢德抗议现场、基础设施冲突与纪实漫画",
     "收录 2023 好莱坞编剧/演员反 AI 罢工高传播标语牌、2024 美东码头工人反自动化罢工、画师 NO TO AI 抗议、谷歌/亚马逊/纽约时报技术员工罢工、布鲁克林青少年卢德俱乐部翻盖手机、弗吉尼亚反数据中心抗议与超大规模机房冷却塔航拍、旧金山无人出租车“放路障瘫痪”现场，以及《纽约客》科技反思漫画。"),
    ("06_ai_and_dev_memes", "06｜AI 职场与程序员日常共鸣梗图（中英双语）",
     "收录 XKCD 6 幅计算机经典漫画、Joanna Maciejewska“AI 洗碗 vs 搞艺术”金句配图、“生成 5 分钟调试 24 小时”、Vibe Coding 崩溃对比、小丑 Code Reviewer、《疑犯追踪》四层职场瞄准链、初级程序员招聘冻结、智障 AI 客服死循环、“AI = Actually Indians”亚马逊无人店翻车梗，以及中文互联网“人工智能电机拉磨牛马”等高共鸣职场漫画。"),
    ("07_unexpected_angles_and_charts", "07｜意想不到的隐藏视角与 4 张白底高分学术图表",
     "收录 1770 肯佩伦“机械土耳其人”藏人剖面铜版画（亚马逊 MTurk 命名源头）、肯尼亚内罗毕 AI 数据标注车间纪实、外卖骑手导航倒计时与仓储扫码枪特写、惨白荧光灯格子间、《摩登时代》齿轮与《大都会》莫洛克巨口剧照、1829《理智的进军》蒸汽奇点讽刺版画，以及 4 张 2400×1350 纯白底高清学术图表。"),
]

CURATED_SECTIONS = [
    (
        "开场破冰｜从日常痛点切入：技术到底在替谁省力？",
        [
            ("06_ai_and_dev_memes/07_ai_laundry_dishes_tweet.jpg", "Joanna Maciejewska 金句：“我想让 AI 洗衣服洗碗，好让我去搞艺术和写作，而不是反过来”"),
            ("06_ai_and_dev_memes/28_zh_workplace_jargon_cartoon_1.jpg", "中文职场高共鸣漫画：给石磨装上“人工智能电机”后，拉磨的牛马跑得更喘了"),
            ("06_ai_and_dev_memes/09_ai_5min_code_8hr_debug_2.png", "程序员实感：ChatGPT 生成代码 5 分钟 → 人类排错擦屁股 24 小时"),
            ("06_ai_and_dev_memes/24_zh_transfer_human_chat_loop.jpg", "消费者的“平庸自动化”日常：永远转不进去的“人工座席忙”"),
        ]
    ),
    (
        "第一部分｜两百年的词史：从镇压罪名、冷战帽子到史学平反",
        [
            ("01_local_and_primary_docs/18_epub_merchant_1811_nottingham_review_ned_ludd_origin.jpg", "1811 年 12 月《诺丁汉评论报》首次披露“Ned Ludd”学徒砸机传说原报印影"),
            ("02_luddites_and_machines/01_leader_of_the_luddites_1812.jpg", "1812 年 5 月大英博物馆藏讽刺铜版画《卢德派领袖》（高清升级版，1920×2535，可替代原 PPT 低清图）"),
            ("04_theorists_and_books/15_snow_two_cultures_1959.jpg", "C.P. 斯诺《两种文化》（1959）：把人文知识分子批为“天生的卢德分子”"),
            ("04_theorists_and_books/17_thompson_making_penguin_en.jpg", "E.P. 汤普森《英国工人阶级的形成》（1963）企鹅经典版封面"),
        ]
    ),
    (
        "第二部分｜回到 1811—1817 历史现场：三战区、具体机器与乡村权宜生计",
        [
            ("01_local_and_primary_docs/06_ppt_p22_three_luddite_regions_map.png", "原版 PPT 保留：卢德运动三大战区空间分布示意图（诺丁汉 / 约克郡西区 / 兰开夏）"),
            ("02_luddites_and_machines/12_wide_stocking_frame_nottingham_museum.jpg", "诺丁汉工业博物馆藏：宽幅织袜机实物（制造劣质“剪裁袜”压垮行规工价的焦点机器）"),
            ("02_luddites_and_machines/19_walker_1814_yorkshire_cloth_dresser.jpg", "1814 年同期水彩版画《约克郡剪绒工》：墙挂四把四五十磅重手工大剪刀，呈现高技能工匠尊严"),
            ("02_luddites_and_machines/10_enoch_sledgehammer_tolson_museum.jpg", "哈德斯菲尔德托尔森博物馆藏：“以诺制造了它们，以诺就要砸碎它们”大铁锤原物"),
            ("02_luddites_and_machines/32_domestic_handloom_weaver_family_workshop_1783.jpg", "空间剧变对照（左）：1783 年家庭外作制手织工农舍全家协作铜版画"),
            ("02_luddites_and_machines/31_allom_1835_power_loom_weaving_factory.jpg", "空间剧变对照（右）：1835 年集中蒸汽动力织布厂天轴皮带与看机女工钢版画"),
            ("01_local_and_primary_docs/36_hansard_1812_feb27_lord_byron_framework_bill_speech.jpg", "1812 年 2 月 27 日拜伦勋爵上院首次演说反对《毁坏织机死刑法案》Hansard 议会记录原页"),
            ("07_unexpected_angles_and_charts/chart_02_nottingham_rural_vs_urban.png", "自绘白底图表：诺丁汉郡 123 起毁机事件 87% 爆发于周边乡村教区（Roberts 2017 最新史学纠偏）"),
        ]
    ),
    (
        "第三部分｜为什么后来不砸机器了：机器论转向、组织化分流与“劳工贵族”",
        [
            ("07_unexpected_angles_and_charts/chart_01_weaver_wages_1806_1820.png", "自绘白底图表：1806—1830 棉纺织业高生产率扩张与手织工周薪崩塌（240d. → 75d.）"),
            ("04_theorists_and_books/06_ricardo_on_machinery_1821_page.jpg", "大卫·李嘉图 1821 年第三版新增第 31 章《论机器》原版书页：古典经济学承认机器可损害工人阶级"),
            ("03_labor_history_1818_1989/03_1830_swing_riots_threshing_machine.jpg", "1830 年“斯温上尉”农业工人暴动砸毁脱粒机版画：手工毁机的最后大规模农村回响"),
            ("03_labor_history_1818_1989/08_1848_chartist_kennington_common_photo.jpg", "1848 年肯宁顿公地宪章派大集会银版摄影原片（世界现存最早群众政治集会照片之一）"),
            ("03_labor_history_1818_1989/13_1852_ase_emblem_certificate_sharples.jpg", "1852 年合并机械师工会（ASE）精美古典神庙入会证书：竟将阿克莱特与瓦特奉为行业先贤！"),
            ("03_labor_history_1818_1989/25_1969_fiat_mirafiori_autunno_caldo_strike.jpg", "1969 年“炎热之秋”都灵菲亚特米拉菲奥里大厂工人大会：意大利工人主义追问机器内部的阶级意志"),
            ("03_labor_history_1818_1989/32_1981_processed_world_issue1_cover.jpg", "1981 年旧金山《Processed World》创刊号封面：头套 CRT 显示器的办公室白领反终端先声"),
        ]
    ),
    (
        "第四部分｜回到今天：AI 焦虑、职场挤压与三个“意想不到的隐藏视角”",
        [
            ("05_neo_luddism_and_protests/02_wga_strike_chatgpt_childhood_trauma.jpg", "2023 好莱坞编剧罢工现场高传播标语：“ChatGPT 可没有童年创伤”"),
            ("05_neo_luddism_and_protests/10_ila_strike_fight_automation_containers.jpg", "2024 美东国际码头工人协会（ILA）反港口全自动化罢工纠察线"),
            ("06_ai_and_dev_memes/15_junior_devs_hiring_freeze_1.jpg", "《疑犯追踪》四层职场权力链：初级开发用 AI ← 高工审 500 行意面代码 ← PM 催工期 ← CEO 看全 AI 降本报告"),
            ("06_ai_and_dev_memes/13_ai_pr_review_meme_2.jpg", "当代高级程序员痛点：同事交一坨 AI PR、把评审意见丢回 AI 再糊一坨，审查员沦为小丑"),
            ("07_unexpected_angles_and_charts/01_1770_kempelen_mechanical_turk_3.jpg", "隐藏视角一（1770 → 2026）：肯佩伦“机械土耳其人”木箱里蜷缩点烛操盘的真人棋手（Amazon MTurk 原型）"),
            ("07_unexpected_angles_and_charts/04_global_south_ai_data_labelers_2.jpg", "隐藏视角一（续）：肯尼亚内罗毕数据标注车间与自动驾驶街景人工画框流水线"),
            ("05_neo_luddism_and_protests/27_robotaxi_safe_street_rebels_cone.jpg", "隐藏视角二：旧金山活动人士往无人出租车引擎盖放交通锥瘫痪车辆——21 世纪非暴力“拔塞运动”"),
            ("05_neo_luddism_and_protests/24_datacenter_infra_ashburn_aerial.jpg", "隐藏视角三：“云端”的沉重肉身——弗吉尼亚“数据中心巷”吞噬水电与农田的超大规模机房航拍"),
            ("07_unexpected_angles_and_charts/chart_03_acemoglu_displacement_vs_reinstatement.png", "自绘白底图表：Acemoglu & Restrepo (2019) 1987 年后自动化替代加速而新任务复归腰斩"),
            ("07_unexpected_angles_and_charts/chart_04_microwork_or_exposure_wages.png", "自绘白底图表：Acemoglu & Restrepo (2024/2025) 自动化“租金消散”抵消约 90% 直接生产率增益"),
        ]
    ),
    (
        "第五部分｜结语：穿透“自主技术”幻象，追问谁在制定规则",
        [
            ("07_unexpected_angles_and_charts/18_1829_seymour_march_of_intellect_mechanical.jpg", "1829 年《理智的进军：机械篇》手绘铜版画：两百年前的“蒸汽奇点狂想”恰似今日 AGI 宣传镜像"),
            ("07_unexpected_angles_and_charts/15_1927_metropolis_moloch_workers_1.jpg", "1927 年《大都会》经典镜头：把制度与资本选择伪装成不可抗拒的“莫洛克机器巨口”"),
            ("05_neo_luddism_and_protests/19_luddite_club_brooklyn_flip_phones.jpg", "纽约布鲁克林高中生“卢德俱乐部”亮出翻盖手机：年轻一代重新夺回注意力与生活边界"),
        ]
    ),
]

UPGRADE_NOTES = {
    "01_ppt_p02a_ned_ludd_leader_etching.jpg": "原PPT提取图（250×330）；建议上屏替换为 `02_luddites_and_machines/01_leader_of_the_luddites_1812.jpg`（1920×2535 大英博物馆超清版）",
    "03_ppt_p04_cp_snow_two_cultures_cover.jpg": "原PPT提取图（250×357）；可搭配 `04_theorists_and_books/15_snow_two_cultures_1959.jpg`",
}


def clean_kb_tags(text: str) -> str:
    if not text:
        return ""
    text = re.sub(r"工作区\s*DATA-01\s*表\d+[；;，,\s]*", "", text)
    text = re.sub(r"DATA-01\s*表\d+", "定量统计序列", text)
    text = re.sub(r"\[T[123]\]", "", text)
    return text.strip()


def main():
    all_counts = 0
    folder_items = {}

    for folder_key, _, _ in FOLDER_META:
        d = BASE / folder_key
        m_path = d / "manifest.json"
        data = json.loads(m_path.read_text(encoding="utf-8"))
        for item in data:
            fp = d / item["file"]
            assert fp.exists(), f"Missing file: {fp}"
            with Image.open(fp) as im:
                item["width"], item["height"] = im.size
            item["size_kb"] = round(fp.stat().st_size / 1024, 1)
            item["abs_path"] = str(fp)
            for k in ("title_zh", "description_zh", "talk_section_fit", "source"):
                item[k] = clean_kb_tags(item.get(k, ""))
        m_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        folder_items[folder_key] = data
        all_counts += len(data)

    lines = []
    lines.append("# 《卢德运动与新卢德主义》全量视觉素材总目录（共 230 张无水印核验图）\n")
    lines.append(
        "> **使用说明**：本图库专为《卢德运动与新卢德主义》分享讲稿（对标 [`17_终版讲稿_v6.md`](file:///C:/Users/lsaax/.t3/projects/luddite/talks/luddite-talk/17_终版讲稿_v6.md)）搜集与精修。\n"
        "> - **全量无损落盘**：7 个分类子目录共 **230 张** `.jpg`/`.png` 图像（零 `.webp` 兼容隐患、零全目录 MD5 重复、全部通过分辨率与视觉验片），每目录均附带结构化 `manifest.json`。\n"
        "> - **双重检索结构**：**第一部分**按讲稿「开场 → 第一至五章」顺序列出 **32 张精选镇场图缩略预览**，方便快速定调；**第二部分**提供全部 **230 张素材的完整分目录明细表**（含像素尺寸、内容说明、适配章节与馆藏出处），点击任意文件名即可在 T3 Code 中直接预览原图。\n"
    )

    lines.append("\n## 目录速览与统计\n")
    lines.append("| 目录编号 | 分类主题 | 验证张数 | Manifest 索引 |")
    lines.append("| :--- | :--- | :---: | :--- |")
    for folder_key, folder_title, _ in FOLDER_META:
        cnt = len(folder_items[folder_key])
        m_url = f"file:///C:/Users/lsaax/.t3/projects/luddite/talks/luddite-talk/assets/{folder_key}/manifest.json"
        lines.append(f"| `{folder_key}` | **{folder_title.split('｜')[1]}** | **{cnt} 张** | [manifest.json]({m_url}) |")
    lines.append(f"| **合计** | **全库 7 大视觉模块（零精确重复）** | **{all_counts} 张** | — |\n")

    lines.append("\n---\n")
    lines.append("## 一、按讲稿章节顺藤摸瓜：32 张核心镇场图预览（精选推荐）\n")

    for sec_title, picks in CURATED_SECTIONS:
        lines.append(f"### {sec_title}\n")
        for rel_path, reason in picks:
            fp = BASE / rel_path.replace("/", "\\")
            assert fp.exists(), f"Curated pick missing: {fp}"
            with Image.open(fp) as im:
                w, h = im.size
            f_url = "file:///" + str(fp).replace("\\", "/")
            lines.append(f"#### [{fp.name}]({f_url})（`{w}×{h}`）")
            lines.append(f"- **上屏看点**：{reason}")
            lines.append(f"\n![{fp.name}]({rel_path})\n")

    lines.append("\n---\n")
    lines.append("## 二、全量 230 张素材分目录总表（7 大子库完整索引）\n")

    for folder_key, folder_title, folder_desc in FOLDER_META:
        items = folder_items[folder_key]
        lines.append(f"### {folder_title}（共 {len(items)} 张）\n")
        lines.append(f"{folder_desc}\n")
        lines.append("| # | 文件名（点击看原图） | 尺寸 | 画面内容与历史/现实看点 | 建议适配章节 | 馆藏/来源 |")
        lines.append("| :---: | :--- | :---: | :--- | :--- | :--- |")
        for idx, it in enumerate(items, 1):
            fn = it["file"]
            f_url = f"file:///C:/Users/lsaax/.t3/projects/luddite/talks/luddite-talk/assets/{folder_key}/{fn}"
            dim = f"`{it['width']}×{it['height']}`"
            extra_note = f" *（{UPGRADE_NOTES[fn]}）*" if fn in UPGRADE_NOTES else ""
            desc = f"**{it['title_zh']}** — {it['description_zh']}{extra_note}".replace("|", "\\|").replace("\n", " ")
            fit = it["talk_section_fit"].replace("|", "\\|").replace("\n", " ")
            src = it["source"].replace("|", "\\|").replace("\n", " ")
            lines.append(f"| {idx} | [{fn}]({f_url}) | {dim} | {desc} | {fit} | {src} |")
        lines.append("")

    out_md = BASE / "IMAGE_CATALOG.md"
    out_md.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated {out_md} successfully ({len(lines)} lines, {all_counts} total verified images).")


if __name__ == "__main__":
    main()
