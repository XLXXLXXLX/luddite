# -*- coding: utf-8 -*-
"""
Build `20261124-AI时代与卢德运动-完整版_v1.pptx` directly from the user's
handwritten draft `20261124-AI时代与卢德运动-手写草稿.pptx`, preserving its exact
slide master, layouts, `华文中宋` typography, dark-charcoal theme colors, and
authorial voice, with zero internet memes and restrained museum/archival plates.
"""

import copy
import os
import pathlib
import shutil

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.enum.text import MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Inches, Pt
from PIL import Image

TALK_DIR = pathlib.Path(r"C:\Users\lsaax\.t3\projects\luddite\talks\luddite-talk")
ASSETS = TALK_DIR / "assets"
SRC_PPTX = TALK_DIR / "20261124-AI时代与卢德运动-手写草稿.pptx"
OUT_PPTX = TALK_DIR / "20261124-AI时代与卢德运动-完整版_v1.pptx"

FONT_MAIN = "华文中宋"


def build_serif_acemoglu_chart() -> pathlib.Path:
    """Render a clean, monochrome+brick book-plate chart in 华文中宋 matching the PPT aesthetic."""
    out_path = ASSETS / "07_unexpected_angles_and_charts" / "chart_ppt_acemoglu_serif.png"

    plt.rcParams["font.sans-serif"] = [FONT_MAIN, "STZhongsong", "SimSun", "Times New Roman"]
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["axes.unicode_minus"] = False

    fig, ax = plt.subplots(figsize=(6.8, 6.2), dpi=240)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    periods = ["1947–1987\n（战后四十年）", "1987–2017\n（近三十年）"]
    x = np.arange(len(periods))
    w = 0.23

    disp = [-0.48, -0.70]
    rein = [0.47, 0.35]
    net = [-0.01, -0.35]

    c_disp = "#8B2626"   # restrained bookplate crimson
    c_rein = "#3F5E5A"   # muted slate-teal
    c_net = "#262626"    # charcoal ink

    b1 = ax.bar(x - w, disp, w, color=c_disp, label="自动化替代效应")
    b2 = ax.bar(x, rein, w, color=c_rein, label="新任务创造效应")
    b3 = ax.bar(x + w, net, w, color=c_net, label="劳动需求净变动")

    ax.axhline(0, color="#262626", linewidth=1.1)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#888888")
    ax.spines["bottom"].set_color("#888888")
    ax.grid(axis="y", linestyle=":", color="#D4D4D4", linewidth=0.9)
    ax.set_axisbelow(True)

    ax.set_xticks(x)
    ax.set_xticklabels(periods, fontsize=12.5, color="#1F1F1F")
    ax.tick_params(axis="y", labelsize=11, colors="#434343")
    ax.set_ylim(-0.92, 0.84)
    ax.set_xlim(-0.52, 1.52)
    ax.set_ylabel("对劳动需求的年均贡献率（% / 年）", fontsize=11.5, color="#333333")

    labels_cfg = [
        (b1[0], "-0.48%", c_disp),
        (b2[0], "+0.47%", c_rein),
        (b3[0], "-0.01%\n（基本抵消）", c_net),
        (b1[1], "-0.70%", c_disp),
        (b2[1], "+0.35%", c_rein),
        (b3[1], "-0.35%\n（累计约-10%）", c_net),
    ]
    for bar, txt, col in labels_cfg:
        yv = bar.get_height()
        dy = 0.025 if yv >= 0 else -0.028
        va = "bottom" if yv >= 0 else "top"
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            yv + dy,
            txt,
            ha="center",
            va=va,
            fontsize=10.8,
            color=col,
            fontweight="bold",
        )

    ax.set_title(
        "美国私营部门自动化替代与新任务创造\n（1947–2017）",
        fontsize=14.5,
        color="#1F1F1F",
        pad=14,
        loc="left",
        fontweight="bold",
    )
    ax.legend(loc="upper right", frameon=False, fontsize=10.8)

    fig.text(
        0.13,
        0.02,
        "数据来源：Acemoglu & Restrepo, Journal of Economic Perspectives, 33(2), 2019.",
        fontsize=9.2,
        color="#666666",
    )
    fig.subplots_adjust(left=0.15, right=0.96, top=0.86, bottom=0.14)
    fig.savefig(out_path, dpi=240, facecolor="white")
    plt.close(fig)
    return out_path


def set_run_font(run, font_name=FONT_MAIN, italic=None, size_pt=None):
    run.font.name = font_name
    if italic is not None:
        run.font.italic = italic
    if size_pt is not None:
        run.font.size = Pt(size_pt)
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:latin", "a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = parse_xml(f'<{tag} {nsdecls("a")} typeface="{font_name}"/>')
            rPr.append(el)
        else:
            el.set("typeface", font_name)


def set_bu_none(paragraph):
    pPr = paragraph._p.get_or_add_pPr()
    pPr.set("marL", "0")
    pPr.set("indent", "0")
    for child in list(pPr):
        if child.tag.endswith(("buNone", "buChar", "buAutoNum", "buBlip")):
            pPr.remove(child)
    pPr.append(parse_xml(f"<a:buNone {nsdecls('a')}/>"))


def apply_autofit_scale(text_frame, font_scale_pct: int = 90, ln_spc_reduction_pct: int = 10):
    bodyPr = text_frame._txBody.find(qn("a:bodyPr"))
    for child in list(bodyPr):
        if child.tag.endswith(("noAutofit", "normAutofit", "spAutoFit")):
            bodyPr.remove(child)
    fs = font_scale_pct * 1000
    ls = ln_spc_reduction_pct * 1000
    bodyPr.append(parse_xml(f'<a:normAutofit {nsdecls("a")} fontScale="{fs}" lnSpcReduction="{ls}"/>'))


def clear_all_slides(prs: Presentation):
    sldIdLst = prs.slides._sldIdLst
    for sldId in list(sldIdLst):
        rId = sldId.rId
        prs.part.drop_rel(rId)
        sldIdLst.remove(sldId)


def add_title_slide(prs: Presentation, title_text: str, subtitle_text: str, img_path: pathlib.Path | None = None, title_pt: float | None = None):
    layout = prs.slide_layouts[0]  # 标题幻灯片
    slide = prs.slides.add_slide(layout)

    t_sh = slide.placeholders[0]
    s_sh = slide.placeholders[1]

    if img_path is not None:
        with Image.open(img_path) as im:
            iw, ih = im.size
        aspect = iw / ih
        if aspect >= 1.15:
            # Landscape engraving (like Slide 10)
            pic_w = 5.95
            pic_h = pic_w / aspect
            if pic_h > 4.60:
                pic_h = 4.60
                pic_w = pic_h * aspect
            pic_left = 12.66 - pic_w
            pic_top = (7.50 - pic_h) / 2
            text_w = pic_left - 0.91 - 0.35
            left_x = 0.91
        else:
            # Portrait engraving (like Slide 01 — keep title on one single line!)
            pic_h = 4.58
            pic_w = pic_h * aspect
            pic_left = 12.80 - pic_w
            pic_top = (7.50 - pic_h) / 2
            text_w = 8.10
            left_x = 1.10

        t_sh.left = Inches(left_x)
        t_sh.top = Inches(1.15)
        t_sh.width = Inches(text_w)
        t_sh.height = Inches(2.60)

        s_sh.left = Inches(left_x)
        s_sh.top = Inches(3.92)
        s_sh.width = Inches(text_w)
        s_sh.height = Inches(1.50)

        slide.shapes.add_picture(
            str(img_path),
            Inches(pic_left),
            Inches(pic_top),
            width=Inches(pic_w),
            height=Inches(pic_h),
        )
    else:
        t_sh.left = Inches(1.15)
        t_sh.top = Inches(1.35)
        t_sh.width = Inches(10.72)
        t_sh.height = Inches(2.50)

        s_sh.left = Inches(1.15)
        s_sh.top = Inches(3.95)
        s_sh.width = Inches(10.72)
        s_sh.height = Inches(1.50)

    # Populate title
    tf_t = t_sh.text_frame
    tf_t.clear()
    p0 = tf_t.paragraphs[0]
    p0.alignment = PP_ALIGN.LEFT
    r0 = p0.add_run()
    r0.text = title_text
    set_run_font(r0, FONT_MAIN, size_pt=title_pt)

    # Populate subtitle
    tf_s = s_sh.text_frame
    tf_s.clear()
    ps = tf_s.paragraphs[0]
    ps.alignment = PP_ALIGN.LEFT
    rs = ps.add_run()
    rs.text = subtitle_text
    set_run_font(rs, FONT_MAIN)

    return slide


def add_content_slide(
    prs: Presentation,
    title_text: str,
    items: list[dict],
    img_path: pathlib.Path | None = None,
    max_img_w: float = 4.25,
    max_img_h: float = 5.10,
    autofit: bool = True,
    font_scale_pct: int | None = None,
):
    """
    items: list of dicts:
      - {"type": "bullet", "level": 0|1|2, "text": "..."}
      - {"type": "plain", "text": "..."}       # no bullet, normal upright
      - {"type": "spacer"}                     # small blank line before quote
      - {"type": "quote", "text": "..."}       # no bullet, italic
      - {"type": "cite", "text": "..."}        # no bullet, italic, right-aligned
    """
    layout = prs.slide_layouts[1]  # 标题和内容
    slide = prs.slides.add_slide(layout)

    t_sh = slide.placeholders[0]
    b_sh = slide.placeholders[1]

    t_sh.left = Inches(0.67)
    t_sh.top = Inches(0.62)
    t_sh.width = Inches(12.00)
    t_sh.height = Inches(0.80)

    tf_t = t_sh.text_frame
    tf_t.clear()
    pt = tf_t.paragraphs[0]
    rt = pt.add_run()
    rt.text = title_text
    set_run_font(rt, FONT_MAIN)

    if img_path is not None:
        with Image.open(img_path) as im:
            iw, ih = im.size
        aspect = iw / ih
        pic_w = max_img_w
        pic_h = pic_w / aspect
        if pic_h > max_img_h:
            pic_h = max_img_h
            pic_w = pic_h * aspect

        right_margin = 12.66
        pic_left = right_margin - pic_w
        pic_top = 1.63 + (5.20 - pic_h) / 2
        gutter = 0.38
        body_w = pic_left - 0.67 - gutter

        b_sh.left = Inches(0.67)
        b_sh.top = Inches(1.63)
        b_sh.width = Inches(body_w)
        b_sh.height = Inches(5.25)

        slide.shapes.add_picture(
            str(img_path),
            Inches(pic_left),
            Inches(pic_top),
            width=Inches(pic_w),
            height=Inches(pic_h),
        )
    else:
        b_sh.left = Inches(0.67)
        b_sh.top = Inches(1.63)
        b_sh.width = Inches(12.00)
        b_sh.height = Inches(5.25)

    tf_b = b_sh.text_frame
    tf_b.clear()
    tf_b.word_wrap = True
    if font_scale_pct is not None:
        apply_autofit_scale(tf_b, font_scale_pct=font_scale_pct, ln_spc_reduction_pct=10)
    elif autofit:
        tf_b.auto_size = MSO_AUTO_SIZE.TEXT_TO_FIT_SHAPE

    for idx, it in enumerate(items):
        p = tf_b.paragraphs[0] if idx == 0 else tf_b.add_paragraph()
        itype = it["type"]
        if itype == "bullet":
            p.level = it.get("level", 0)
            r = p.add_run()
            r.text = it["text"]
            set_run_font(r, FONT_MAIN, size_pt=it.get("size_pt"))
        elif itype == "plain":
            p.level = 0
            set_bu_none(p)
            r = p.add_run()
            r.text = it["text"]
            set_run_font(r, FONT_MAIN, size_pt=it.get("size_pt"))
        elif itype == "spacer":
            p.level = 0
            set_bu_none(p)
            r = p.add_run()
            r.text = ""
            set_run_font(r, FONT_MAIN, size_pt=8)
        elif itype == "quote":
            p.level = 0
            set_bu_none(p)
            r = p.add_run()
            r.text = it["text"]
            set_run_font(r, FONT_MAIN, italic=True, size_pt=it.get("size_pt"))
        elif itype == "cite":
            p.level = 0
            p.alignment = PP_ALIGN.RIGHT
            set_bu_none(p)
            r = p.add_run()
            r.text = it["text"]
            set_run_font(r, FONT_MAIN, italic=True, size_pt=it.get("size_pt"))

    return slide


def B(text: str, level: int = 0, size_pt: float | None = None) -> dict:
    return {"type": "bullet", "level": level, "text": text, "size_pt": size_pt}


def PLAIN(text: str, size_pt: float | None = None) -> dict:
    return {"type": "plain", "text": text, "size_pt": size_pt}


def QUOTE(text: str, size_pt: float | None = None) -> dict:
    return {"type": "quote", "text": text, "size_pt": size_pt}


def CITE(text: str, size_pt: float | None = None) -> dict:
    return {"type": "cite", "text": text, "size_pt": size_pt}


def SPACER() -> dict:
    return {"type": "spacer"}


def extract_draft_image2() -> pathlib.Path:
    """Extract the exact woodcut image (`ppt/media/image2.jpeg`) used on Slide 10 of user's draft."""
    import tempfile
    import zipfile
    out_img = pathlib.Path(tempfile.gettempdir()) / "_draft_slide10_woodcut.jpg"
    with zipfile.ZipFile(SRC_PPTX, "r") as zf:
        out_img.write_bytes(zf.read("ppt/media/image2.jpeg"))
    return out_img


def main():
    chart_acemoglu = build_serif_acemoglu_chart()
    slide10_woodcut = extract_draft_image2()

    prs = Presentation(str(SRC_PPTX))
    clear_all_slides(prs)

    # ------------------------------------------------------------------
    # Slide 01: 封面（保留原构图，替换为大英博物馆 1920x2535 高清版《卢德派领袖》）
    # ------------------------------------------------------------------
    add_title_slide(
        prs,
        "AI时代与卢德运动",
        "劳动者反对技术的历史沿革与今天",
        img_path=ASSETS / "02_luddites_and_machines" / "01_leader_of_the_luddites_1812.jpg",
    )

    # ------------------------------------------------------------------
    # Slide 02: 自我介绍（原封不动保留）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "自我介绍",
        [
            B("某互联网公司程序员（电商业务，非AI方向）"),
            B("毕业不到两年"),
            B("AI使用强度较高"),
            B("工作中不可能不用", 1),
            B("工作外以聊天为主", 1),
            B("对人文社会科学有入门级的兴趣和了解"),
            B("关心劳动与技术、劳动与社会的关系"),
        ],
    )

    # ------------------------------------------------------------------
    # Slide 03: 叠甲（原封不动保留）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "叠甲",
        [
            B("对卢德运动和“劳动者vs技术”做了一些模型化的处理，真实的历史还要更复杂"),
        ],
    )

    # ------------------------------------------------------------------
    # Slide 04: 为什么关注卢德运动？（原封不动保留）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "为什么关注卢德运动？",
        [
            B("此时此刻，恰如彼时彼刻（大概？"),
            B("“卢德主义”与卢德运动，一些说法让人不爽"),
            B("业余研究的兴趣点"),
            B("材料越研究越多——复杂性、交叉性"),
            B("从劳动者反对技术的起源，看后续进程的演化"),
            SPACER(),
            QUOTE(
                "历史地描绘过去并不意味着“按它本来的样子”（兰克）去认识它，而是意味着捕获一种记忆，"
                "意味着当记忆在危险的关头闪现出来时将其把握。历史唯物主义者希望保持住一种过去的意象，"
                "而这种过去的意象也总是出乎意料地呈现在那个在危险的关头被历史选中的人的面前。这种危险既影响了传统的内容，"
                "也影响了传统的接受者。两者都面临同样的威胁，那就是沦为统治阶级的工具。同这种威胁所做的斗争在每个时代都必须赋予新的内容，"
                "这样方能从占绝对优势的随波逐流习性中强行夺取传统。"
            ),
            CITE("——瓦尔特·本雅明《历史哲学论纲》"),
        ],
        font_scale_pct=88,
    )

    # ------------------------------------------------------------------
    # Slide 05: 当下与当年？（原封不动保留）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "当下与当年？",
        [
            B("同样是新技术"),
            B("新技术同样冲击社会"),
            B("冲击带来了社会反应"),
            B("不同群体被冲击的程度不同"),
        ],
    )

    # ------------------------------------------------------------------
    # Slide 06: “卢德主义”：一个怪词（原封不动保留文字，绝不加任何梗图）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "“卢德主义”：一个怪词",
        [
            PLAIN("以下声音不代表任何具体个体，且充满了刻板印象（", size_pt=18),
            B("技术精英："),
            B("星辰大海！", 1),
            B("没有蒸汽机/流水线/互联网/AGI，我们怎么发财/世界市场/地球村/把人打到天上去？", 2),
            B("百姓不懂得体贴我们的心意，骂名我们来担。", 2),
            B("做大蛋糕！技术的问题由技术来解决", 1),
            B("油条会有的，豆浆也会有的；只要纺织机/蒸汽机/流水线/互联网/AGI发动攻势，一切都会好起来。", 2),
            B("“卢德主义者”："),
            B("家园已经沦陷，亿万人得反对新技术。。。", 1),
            B("社交媒体排毒，田园生活，你在哪里？", 1),
            B("1700万行ai-slop代码，证了还不如没证", 1),
        ],
    )

    # ------------------------------------------------------------------
    # Slide 07: 卢德之后：进化、演化，还是？（聚焦反技术传统在左右翼的命运）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "卢德之后：进化、演化，还是？",
        [
            B("简单过一下历史（后面还有详细的"),
            B("激进支流的延续：从英国毁机与拔炉塞罢工，到法国工团主义“怠工”、美国世界产业工人联盟（IWW）"),
            B("19世纪下半叶后，工人阶级阵营内部的压制力量（暂且用这个词"),
            B("左边，许多社会主义者："),
            B("无产阶级代表先进生产力", 1),
            B("破坏机器是斗争的最原始形式，斗争要讲策略，要有纪律……（此处省略一万字）", 1),
            B("模范工人", 1),
            B("右边，温和的工会主义者："),
            B("劳资协调", 1),
            B("模范工人", 1),
            B("好说好商量", 1),
        ],
    )

    # ------------------------------------------------------------------
    # Slide 08: 卢德之后：二战后与今天（配 WGA 罢工现场纪实照）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "卢德之后：进化、演化，还是？",
        [
            B("二战后"),
            B("社会主义阵营中，标志性的怠工现象（问题很复杂，这里不是要流俗地批评", 1),
            B("欧洲社会民主主义：劳动-技术关系的中介制度化，在谈判中引入技术维度（很好，足够好吗？", 1),
            B("1960年代意大利工人主义：“拒绝工作”，重新强调大厂内部的破坏与自主斗争", 1),
            B("今天"),
            B("2023年美国编剧工会（WGA）反AI条款罢工", 1),
            B("2026年反数据中心议程", 1),
        ],
        img_path=ASSETS / "05_neo_luddism_and_protests" / "06_wga_sag_netflix_hq_picket_line.jpg",
        max_img_w=4.35,
    )

    # ------------------------------------------------------------------
    # Slide 09: 卢德运动作为开端（原封不动保留）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "卢德运动作为开端",
        [
            B("这个题目有意义吗"),
            B("后来的哪些形式，是在卢德运动中就可以看到雏形？"),
            B("后来的哪些条件的不同（很多条件！），使得问题不能一概而论？"),
            B("卢德运动本身的条件也很复杂——如果我们能做一道例题，我们也许可以继续做下去？"),
            B("卢德的哪些东西，后来被丢掉了？这其中哪些可以捡回来？"),
        ],
    )

    # ------------------------------------------------------------------
    # Slide 10: 卢德运动史 扉页（原封不动保留草稿木刻版画）
    # ------------------------------------------------------------------
    add_title_slide(
        prs,
        "卢德运动史",
        "交叉性与复杂性",
        img_path=slide10_woodcut,
        title_pt=54.0,
    )

    # ------------------------------------------------------------------
    # Slide 11: 谁是卢德？（保留原文 + 右配 1811《诺丁汉评论报》原始剪报）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "谁是卢德？",
        [
            B("勇敢的内德·卢德将军，带领着卢德反抗军，在英格兰中北部的大地上……"),
            B("工厂主无不闻风丧胆……"),
            B("其实大概没有这样一个人（内德·卢德，你在哪里？"),
            B("据说多年前在莱斯特郡有个暴躁的徒弟因为对雇主不满一怒之下把机器砸了。这件事传播开来，成了英格兰中北部工匠中的一个民俗小故事。"),
            B("所以没有卢德将军，也没有卢德反抗军，只有一个符号；这个符号并不是任意的符号，而是与工匠的生活、劳动世界紧密相关。"),
        ],
        img_path=ASSETS / "01_local_and_primary_docs" / "18_epub_merchant_1811_nottingham_review_ned_ludd_origin.jpg",
        max_img_w=3.95,
    )

    # ------------------------------------------------------------------
    # Slide 12: 工匠的生活和劳动世界（保留原文 + 右配 1783 家庭手织工坊铜版画）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "工匠的生活和劳动世界",
        [
            B("我们也许得了解工匠的世界，才能理解他们的行动。"),
            B("行会、劳动力市场规制、七年学徒制"),
            B("与之配套的伦理和价值观", 1),
            B("家庭生产方式、男性养家"),
            B("手工业的劳动节律，没有工场时钟"),
            B("自备工具和机器，强调工艺和技术"),
            B("他们中的许多人文化水平较高，阅读书籍"),
        ],
        img_path=ASSETS / "02_luddites_and_machines" / "32_domestic_handloom_weaver_family_workshop_1783.jpg",
        max_img_w=4.35,
    )

    # ------------------------------------------------------------------
    # Slide 13: 工业革命的进程（原封不动保留）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "工业革命的进程",
        [
            B("我们也许得了解工匠的世界，才能理解他们的行动。"),
            B("技术进步的进度在不同地区、不同行业均有不同，这使得技术进步的即时后果并不均衡"),
            B("剪绒工和织工由于工业革命和世界市场带来的需求膨胀，度过了所谓“黄金年代”；但随着技术向产业上下游扩散和劳动力成本超过机器成本，雇主自然会去选择应用新机器来打击议价权", 1),
            B("学徒工、女工、童工——所有的非熟练工"),
            B("机器集中到工场、工场时钟与劳动纪律"),
            B("——所有的伦理都受到冲击"),
            B("圈地运动不仅收走土地，还破坏工匠们的副业，降低其抗风险能力"),
        ],
    )

    # ------------------------------------------------------------------
    # Slide 14: 运动爆发（保留三地节奏，补半句区分钩子）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "运动爆发",
        [
            B("1811年，诺丁汉"),
            B("针织袜业：旧式宽幅织袜机与劣质“剪裁袜”", 1),
            B("1812年初，约克郡"),
            B("毛纺呢绒业：起绒机、机械剪绒架与高薪手艺危机", 1),
            B("1812年春，兰开夏"),
            B("新兴棉纺业：蒸汽动力织机、周薪腰斩与跨工种合流", 1),
        ],
    )

    # ------------------------------------------------------------------
    # Slide 15: 诺丁汉郡：针织工反对粗制滥造（修“新机器”口误 + 配 1811 卢德手写宣言原件）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "诺丁汉郡：针织工反对粗制滥造",
        [
            B("宽幅织袜机实际上并不是新发明：雇主雇佣非熟练工先织出整匹针织布，再用剪刀剪开缝制成粗糙易破的“剪裁袜”低价倾销，同时压低工价、收取苛刻机租甚至以实物代薪。"),
            B("交涉无果后定向砸机：1811年3月11日织袜工集会，当晚赴阿诺德村砸毁违规压价袜商的六十余台织机。此后一年东米德兰兹约千台织机被毁，按行规付薪的雇主大多安然无恙，只有用宽幅机做劣质袜、不守行规的雇主遭到攻击。"),
            SPACER(),
            QUOTE(
                "“鉴于蒙上帝恩典的大不列颠、法兰西和爱尔兰先王查理二世颁赐的特许状，框架针织工获授权砸毁一切以欺诈手段制造劣质物品的织机与器械，并销毁由此制造的一切针织货物……我们框架针织工特此宣告前述法令（指 1788 年将毁机定为重罪的议会法案）在一切意图与目的上均属无效。”"
            ),
            CITE("——拉德福德街头《框架针织工宣言》（1812年1月1日，落款“舍伍德森林，内德·卢德办公室”）"),
        ],
        img_path=ASSETS / "01_local_and_primary_docs" / "17_epub_merchant_1811_nottingham_luddite_proclamation.jpg",
        max_img_w=3.65,
        font_scale_pct=82,
    )

    # ------------------------------------------------------------------
    # Slide 16: 约克郡：毛纺业呢绒剪绒工（保留原文并统一引文斜体 + 配 1814 约克郡剪绒工版画）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "约克郡：毛纺业呢绒剪绒工",
        [
            B("呢绒剪绒工的劳动：双手操作重达四五十磅的手工大剪平整绒面，技术门槛高，工资较高，手艺好坏足以决定成布两成的价值。"),
            B("1809年议会废除全套毛纺保护旧法。在工匠协会集中的利兹，雇主顾忌工会威慑不敢大规模引机，几乎未见暴力；在作坊分散区，剪绒工依托酒馆聚会组建突击队，挥舞铁匠伊诺克·泰勒造的大铁锤，去砸同一家铁铺造出的剪绒机架。"),
            B("烈度更高：1812年4月百余人夜袭设防的罗福兹磨坊受挫，重伤者至死未供出同伴；十余天后厂主霍斯福尔遇刺。"),
            SPACER(),
            QUOTE(
                "“即便你出于宽容，承认一个人所占有的一切都归他所有，你很快也会明白，他无权对其财产为所欲为——前提是不得伤害任何生灵。一旦能够证明他的行径有害于社会，那么社会便拥有毋庸置疑的权利，立即制止他卑劣的行径。”"
            ),
            CITE("——约克郡传单《致织工及其他人士书》（1812）"),
        ],
        img_path=ASSETS / "02_luddites_and_machines" / "19_walker_1814_yorkshire_cloth_dresser.jpg",
        max_img_w=4.15,
        font_scale_pct=77,
    )

    # ------------------------------------------------------------------
    # Slide 17: 兰开夏：棉业手织工（补齐留白 + 配 1835 蒸汽动力织布车间钢版画）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "兰开夏：棉业手织工",
        [
            B("从“黄金年代”到周薪腰斩：纺纱先机械化曾让手织工收入短暂高涨；但叠加拿破仑战争封锁与蒸汽动力织机扩张，1806—1820年间棉业手织工名义周薪跌去近六成，约二十万人无处可退。"),
            B("没有古老行会护盾，转向跨工种合流：无皇家特许状可搬；1812年4月强攻米德尔顿、西霍顿蒸汽织机厂时，周边煤矿工拎着矿镐、连同帽匠和妇女一同卷入（出现女性化名“伊丽莎·卢德”），毁机与粮食骚乱交织。"),
            B("最早迈向大众激进政治：同年被捕的曼彻斯特工匠起草请愿书，已把最低工资、废除《反结社法》与议会普选权写进同一份文本。"),
        ],
        img_path=ASSETS / "02_luddites_and_machines" / "31_allom_1835_power_loom_weaving_factory.jpg",
        max_img_w=4.35,
    )

    # ------------------------------------------------------------------
    # Slide 18: 镇压与清算（保留原文补标点 + 配 1812 悬赏 200 英镑通缉告示）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "镇压与清算",
        [
            B("重兵压制与死刑法：尚无现代警察的英国政府向北方派驻上万正规军；1812年通过《破坏织机法》将毁机定为死罪，1813年初约克特别法庭绞决了 17 人。"),
            B("单向废除《工匠法》（1813—1814）："),
            B("先废除治安官核定工资条款；", 1),
            B("又顶着全英各行业工匠超过三十万人的签名请愿，废除了强制七年学徒期条款；", 1),
            B("却完整保留了惩罚工人的《主仆法》刑罚纪律（未完工擅自离职即构成刑事犯罪）。", 1),
        ],
        img_path=ASSETS / "01_local_and_primary_docs" / "29_tna_ho42_119_frame_breaking_200_pound_reward_broadside.jpg",
        max_img_w=3.45,
    )

    # ------------------------------------------------------------------
    # Slide 19: 以骚乱进行的集体谈判（顺着“绑架 / 机器的脆弱性”展开）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "以骚乱进行的集体谈判",
        [
            B("合法渠道封死后的替代谈判：《反结社法》禁止工会又砍掉官府定薪，定向砸机成了逼雇主回谈判桌的威慑手段。"),
            B("“绑架”资本家的机器：工业革命早期，机器散落在无设防的乡村作坊或偏僻河谷水力磨坊，一旦被砸停工损失惨重——这是当时机器的物理脆弱性。"),
            B("随着工厂集中，打击命门也在转移："),
            B("挥大锤砸散装织机（1811—1812 卢德运动）", 1),
            B("拔掉蒸汽机锅炉塞放水停机（1842 北方拔塞大罢工）", 1),
            B("卡住港口航运与城市燃气节点（1889 新工会运动）", 1),
        ],
    )

    # ------------------------------------------------------------------
    # Slide 20: 英格兰的政治与国家对运动的形塑（合并去重 + 修警察时间线 + 补 1825 边界）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "英格兰的政治与国家对运动的形塑",
        [
            B("潘恩等人的激进民主思想传播，与反法浪潮下议会改革议程的低谷"),
            B("拿破仑战争带来的例外状态："),
            B("限制了工匠通过合法途径结社、表达诉求的通道；", 1),
            B("推动资产阶级国家权力的快速扩张，加剧资产阶级与工匠的分野（动荡也倒逼英国在1829年后建立现代警察制度）。", 1),
            B("国家放弃家长制保护转向自由放任，并在1824—1825年划定现代工运边界：允许工会合法谈工资与工时，但把引进机器与生产组织划为雇主专属经营权。"),
            B("后果：工匠遭到压制的同时，经济与政治议程渐渐脱离在地的局限性，从防御性骚乱走向全国维度的无产阶级组织性。"),
        ],
    )

    # ------------------------------------------------------------------
    # Slide 21: 再看卢德之后（汤普森 + 宪章运动，配 1848 宪章大集会银版老照片）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "再看卢德之后",
        [
            QUOTE(
                "“应当这样来看待卢德运动：它起于家长式立法消失的关头，起于把自由放任的政治经济学强加给工人、而不顾其愿望和心意的时刻。……这样我们应当把 1811 至 1813 这几年视为分水岭，它的水一股流回都铎时期，另一股则向前流，流向以后一百年的工厂立法。卢德派有几分像最后一批行会分子，但同时又有几分像最早进行鼓动而导致十小时工作日运动的人。”"
            ),
            CITE("——E. P. 汤普森《英国工人阶级的形成》"),
            B("1815到1842年间，英国激进政治的中坚依然不是最底层的工厂流水线工人，而是鞋匠托马斯·哈代、裁缝弗朗西斯·普雷斯、织袜工格雷弗纳·亨森这样的熟练工匠。"),
            B("宪章运动：对当时的英国工人而言，争取普选权并不是一场温和的自由主义民主启蒙，而是工人阶级试图借“一人一票”实现跨行业联合乃至夺取政权的政治尝试。"),
            B("在与资产阶级国家妥协无望的时代，工匠们把自己的组织方式、文化传统与政治意识，扩散到了广大的英国新无产阶级中。"),
        ],
        img_path=ASSETS / "03_labor_history_1818_1989" / "08_1848_chartist_kennington_common_photo.jpg",
        max_img_w=4.10,
        font_scale_pct=76,
    )

    # ------------------------------------------------------------------
    # Slide 22: 再看卢德之后（工人贵族与新工会主义，配 1852 ASE 入会证书）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "再看卢德之后",
        [
            B("工人贵族转向：1851年成立的机械工联合会（ASE）等“新模范工会”接受了工厂制与机器生产的既成事实，不再挑战宏观政治与生产控制权，转而依靠每周一先令的高额会费、严格的学徒名额限制与健全的失业疾病互助金，垄断熟练技工供给。"),
            B("“新工会主义”：1888年伦敦火柴女工罢工，以及次年伦敦码头工人与煤气工人大罢工，掀起了以非熟练工为主力的“新工会主义”。他们没法靠独门手艺或学徒资历谈判，而是靠卡住港口航运与城市燃气供应的运转节点，建立起不设传统手艺门槛的现代产业工会。"),
            B("技术冲击下，工匠阶层不是无条件地无产阶级化，而是在外部条件的塑造下发生分化，分别汇入不同的阵营。"),
        ],
        img_path=ASSETS / "03_labor_history_1818_1989" / "13b_1852_ase_certificate_be_united.jpg",
        max_img_w=3.55,
    )

    # ------------------------------------------------------------------
    # Slide 23: 技术与无产阶级形成（保留核心韦伯vs马克思题眼并点出结构条件）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "技术与无产阶级形成",
        [
            B("工人贵族还是先锋——马克思主义者如何考虑这种韦伯式的困境？"),
            B("劳动者既可能由于生产和经济位置形成阶级，又可能顺着技能门槛、行业壁垒形成排他性的身份闭合组织。", 1),
            B("高技能群体滑向封闭自保，还是向外连接更广泛的无产阶级，取决于三个具体条件："),
            B("局部妥协与个人退出的通道是否畅通", 1),
            B("存不存在能够贯通不同群体的共同政治议题", 1),
            B("有没有建立起能够承接集体行动的组织结构", 1),
        ],
    )

    # ------------------------------------------------------------------
    # Slide 24: 再看AI时代 扉页（原封不动保留）
    # ------------------------------------------------------------------
    add_title_slide(
        prs,
        "再看AI时代",
        "新的卢德运动？",
        img_path=None,
        title_pt=54.0,
    )

    # ------------------------------------------------------------------
    # Slide 25: 从AI到“全民失业”我们到哪一步了？（配华文中宋版阿西莫格鲁图）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "从AI到“全民失业”我们到哪一步了？",
        [
            B("职业的AI暴露率与真实生产率：阿西莫格鲁等人的研究表明，近三十年自动化替代加速而新任务创造放缓，净生产率增益有限，更多是在挤压原有岗位的收入份额。"),
            B("算力与复杂度成本：能处理复杂上下文的大模型推理成本并不便宜，远没到所有场景都比雇人划算的地步；渲染“取代数亿岗位”，更多替企业冻招、压薪提供了借口。"),
            B("劣币驱逐良币——诺丁汉“剪裁袜”再次上演：新技术不需要做得比熟练工更好，只要够便宜、在管理层眼里“凑合能用”，就足以压低整个行业的定价（如迟钝的AI客服、廉价洗稿）。"),
            B("程序员的一点个人感想：样板代码写得更快了，但在复杂旧业务里审AI代码、排障和线上兜底背锅的负担反而加重；冲击最先落在初级岗位与校招入口上。"),
        ],
        img_path=chart_acemoglu,
        max_img_w=4.30,
    )

    # ------------------------------------------------------------------
    # Slide 26: 今天的工匠是谁？（相似位置与上游幻觉松动）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "今天的工匠是谁？",
        [
            B("从直接的对应关系来看，今天的脑力劳动者：白领、工程师、文化工作者。"),
            B("哪些相同点？"),
            B("都不是最底层的纯体力杂役，在项目与创意协作中保留着局部工作自主权与手艺认同，且同时撞上“新技术扩散 + 宏观减速”的叠加期。", 1),
            B("哪些不同？"),
            B("过去十几年互联网扩张期，程序员处在系统上游——编写算法去拆解、监控骑手、分拣工与基层文员，自己暂未受冲击；", 1),
            B("只要“个人跳槽”这条退出通道足够顺畅，个体化的跳槽就会压倒集体发声；直到眼下初级岗收紧、跳槽退路变窄，体面职业的安全感才开始变薄。", 1),
        ],
    )

    # ------------------------------------------------------------------
    # Slide 27: 对比1811年，今天的困难在哪里？
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "对比1811年，今天的困难在哪里？",
        [
            B("控制与治理手段悬殊：当年英格兰连现代警察都尚未建立；今天除了完备的外部行政治理，大公司内部本身就运转着数字留痕、量化绩效与同辈竞争组成的严密管理机器。"),
            B("空间、组织与认知方式上的隔绝："),
            B("不仅物理上分散在格子间与各自屏幕之后；", 1),
            B("脑力劳动本身习惯把现实抽象成边界清晰的局部模型——模型接口之外的外包、数据标注员、骑手与上下游工人，在日常工作视野里几乎互不可见。", 1),
            B("缺乏现成组织沉淀与分化风险：人员流动快、雇佣短期化，既无1811年的行会与熟人村落，也无美国编剧工会近百年的准入壁垒；少数掌握核心算力与业务决策权的人，很可能分化为封闭的“新工人贵族”。"),
        ],
    )

    # ------------------------------------------------------------------
    # Slide 28: 今天的行动资源，以及“机器的新脆弱性”（配 1770 机械土耳其人藏人剖面铜版画）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "今天的行动资源",
        [
            B("手头仅存的一点传统：技术社区的开源共享习惯、围绕工时/裁员/版权与训练数据的公共讨论、跨公司同行之间的透明信息互通。"),
            B("今天我们如何想象机器的脆弱性？"),
            B("沉重的物理底座：“云端”并不飘在天上，算力扩张高度依赖土地、电力与冷却水（如各地反数据中心运动所卡住的资源瓶颈）；", 1),
            B("对人类劳动的隐性依赖：所谓“全自动”背后依赖持续的人类创作语料、开源维护与庞大的后台人工标注；", 1),
            B("无法替线上事故担责：大模型签不了字、背不了锅，复杂业务系统的排障兜底与停机判断仍在现场劳动者手里。", 1),
        ],
        img_path=ASSETS / "07_unexpected_angles_and_charts" / "01_1770_kempelen_mechanical_turk_3.jpg",
        max_img_w=4.05,
    )

    # ------------------------------------------------------------------
    # Slide 29: 展望（原封不动保留全部四条与本雅明收束）
    # ------------------------------------------------------------------
    add_content_slide(
        prs,
        "展望",
        [
            B("不能单独想象技术赋权，在无产阶级掌握一切之前，技术始终是打击无产阶级的武器。"),
            B("能动性只能通过创造结构来改变结构。技术冲击不会自动转化成阶级团结和行动。"),
            B("熟练劳动者在技术冲击下的反应尤其重要，不仅要关注其命运（当然，也是我自己的命运），更要关注其行动（当然，也是我自己的行动）——这种行动不需要预先符合任何一种单一社会科学模型，用交叉性去克服概念对立造成的困难。"),
            B("本雅明所说的那个“进步的风暴”下，历史中散落排列的事件和废墟，我们也许要做这个废墟中的拾荒者，但这不意味着在历史的旧纸堆和现时的拱廊街里流连忘返，而是把一切看作潜能和现实。"),
        ],
    )

    prs.save(str(OUT_PPTX))
    print(f"Saved {OUT_PPTX} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
