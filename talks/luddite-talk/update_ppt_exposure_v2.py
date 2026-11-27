# -*- coding: utf-8 -*-
"""
Surgically update the user-edited `20261124-AI时代与卢德运动-完整版_v1.pptx`
(preserving 100% of the user's manual text & layout edits, including Slide 16's
full-width bottom quote box and Slide 25's bullet 4), updating:
  1. Slide 25 bullets 1-2 + bespoke `华文中宋` AI Exposure -> Cost-Feasible funnel chart (Acemoglu 2024)
  2. Slide 13 duplicate opening line removal
  3. Slide 15 single-line citation wrap cleanup
If `v1.pptx` is locked open by PowerPoint (`~$...`), writes `完整版_v2.pptx`; otherwise updates `v1.pptx` AND writes `v2.pptx`.
"""

import pathlib
import shutil
import tempfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Inches, Pt
from PIL import Image

TALK_DIR = pathlib.Path(r"C:\Users\lsaax\.t3\projects\luddite\talks\luddite-talk")
ASSETS = TALK_DIR / "assets"
V1_PPTX = TALK_DIR / "20261124-AI时代与卢德运动-完整版_v1.pptx"
V2_PPTX = TALK_DIR / "20261124-AI时代与卢德运动-完整版_v2.pptx"
LOCK_V1 = TALK_DIR / "~$20261124-AI时代与卢德运动-完整版_v1.pptx"

FONT_MAIN = "华文中宋"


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


def apply_autofit_scale(text_frame, font_scale_pct: int = 86, ln_spc_reduction_pct: int = 10):
    bodyPr = text_frame._txBody.find(qn("a:bodyPr"))
    for child in list(bodyPr):
        if child.tag.endswith(("noAutofit", "normAutofit", "spAutoFit")):
            bodyPr.remove(child)
    fs = font_scale_pct * 1000
    ls = ln_spc_reduction_pct * 1000
    bodyPr.append(parse_xml(f'<a:normAutofit {nsdecls("a")} fontScale="{fs}" lnSpcReduction="{ls}"/>'))


def build_ai_exposure_funnel_chart() -> pathlib.Path:
    """Render a crisp, high-legibility `华文中宋` bookplate chart of Acemoglu (2024) AI exposure funnel."""
    out_path = ASSETS / "07_unexpected_angles_and_charts" / "chart_ppt_ai_exposure_funnel_serif.png"

    plt.rcParams["font.sans-serif"] = [FONT_MAIN, "STZhongsong", "SimSun", "Times New Roman"]
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["axes.unicode_minus"] = False

    fig = plt.figure(figsize=(6.8, 6.3), dpi=240)
    fig.patch.set_facecolor("white")

    # Title block
    fig.text(
        0.06, 0.93,
        "从“AI暴露率”到经济可行替代的折算",
        fontsize=15.5, color="#1F1F1F", weight="bold", ha="left", va="top"
    )
    fig.text(
        0.06, 0.865,
        "美国工资账单加权劳动任务份额（十年期基准，Acemoglu 2024）",
        fontsize=10.8, color="#555555", ha="left", va="top"
    )

    ax = fig.add_axes([0.07, 0.36, 0.87, 0.43])
    ax.set_facecolor("white")

    stages = [
        "全部劳动任务基准\n（按职业工资总额加权）",
        "技术上暴露于AI的任务\n（Eloundou等“AI暴露率”汇总）",
        "十年内成本划算可替代的任务\n（暴露任务中仅约 23% 经济可行）",
    ]
    vals = [100.0, 20.0, 4.6]
    colors = ["#D6D6D6", "#3F5E5A", "#8B2626"]
    text_colors = ["#434343", "#2F4845", "#8B2626"]

    y = np.arange(len(stages))
    bars = ax.barh(y, vals, height=0.50, color=colors, edgecolor="none")

    ax.invert_yaxis()
    ax.set_xlim(0, 118)
    ax.set_yticks([])
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#888888")
    ax.spines["bottom"].set_color("#888888")
    ax.grid(axis="x", linestyle=":", color="#DCDCDC", linewidth=0.9)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", labelsize=10.5, colors="#434343")
    ax.set_xlabel("占总劳动任务（工资加权）百分比（%）", fontsize=10.8, color="#333333")

    for i, (bar, stg, v, tc) in enumerate(zip(bars, stages, vals, text_colors)):
        cy = bar.get_y()
        # Stage label right above the bar for crisp projector readability
        ax.text(
            1.2, cy - 0.06, stg.replace("\n", " "),
            ha="left", va="bottom", fontsize=10.8, color="#1F1F1F"
        )
        val_txt = f"{v:.0f}%" if v == 100.0 or v == 20.0 else f"{v:.1f}%"
        ax.text(
            v + 2.0, cy + bar.get_height() / 2 + 0.02, val_txt,
            ha="left", va="center", fontsize=13.0, color=tc, weight="bold"
        )

    ax.set_ylim(2.55, -0.55)

    # Subtle hairline & Hulten macro upper bound note at bottom
    fig.lines.append(plt.Line2D([0.06, 0.94], [0.245, 0.245], transform=fig.transFigure, color="#D4D4D4", linewidth=0.9))
    fig.text(
        0.06, 0.215,
        "由此推算未来十年宏观净上限（Hulten 定理）：\n"
        "• 全要素生产率（TFP）十年累计增幅 ≤ 0.66%（难学任务折减后 ≤ 0.53%，年均约 0.06%）\n"
        "• 远低于商业机构乐观渲染（如高盛 2023 预测全球 GDP +7%、年均生产率 +1.5 个百分点）",
        fontsize=9.5, color="#333333", ha="left", va="top", linespacing=1.50
    )
    fig.text(
        0.06, 0.025,
        "数据来源：Eloundou et al. (2023/2024)；Daron Acemoglu, The Simple Macroeconomics of AI (2024).",
        fontsize=8.8, color="#666666", ha="left", va="bottom"
    )

    fig.savefig(out_path, dpi=240, facecolor="white")
    plt.close(fig)
    return out_path


def main():
    chart_path = build_ai_exposure_funnel_chart()

    tmp_in = pathlib.Path(tempfile.gettempdir()) / "_safe_user_v1.pptx"
    shutil.copyfile(V1_PPTX, tmp_in)
    prs = Presentation(str(tmp_in))

    # 1. Slide 13 (index 12): remove accidental duplicate first paragraph if still present
    s13 = prs.slides[12]
    for sh in s13.shapes:
        if sh.has_text_frame and sh != s13.placeholders[0]:
            tf = sh.text_frame
            if len(tf.paragraphs) > 1 and "我们也许得了解工匠的世界" in tf.paragraphs[0].text:
                p0_el = tf.paragraphs[0]._p
                p0_el.getparent().remove(p0_el)
                print("Removed duplicate opening line on Slide 13.")

    # 2. Slide 15 (index 14): shorten citation slightly so it sits cleanly on 1 line
    s15 = prs.slides[14]
    for sh in s15.shapes:
        if sh.has_text_frame and sh != s15.placeholders[0]:
            for p in sh.text_frame.paragraphs:
                if "拉德福德街头《框架针织工宣言》" in p.text:
                    for r in p.runs:
                        r.text = ""
                    p.runs[0].text = "——《框架针织工宣言》（1812.1.1，落款“舍伍德森林，内德·卢德办公室”）"
                    set_run_font(p.runs[0], FONT_MAIN, italic=True)
                    print("Cleaned Slide 15 citation line wrap.")

    # 3. Slide 25 (index 24): update bullets 1-2 (keep 3 & user's bullet 4!) + swap chart
    s25 = prs.slides[24]
    old_pic_pos = None
    for sh in list(s25.shapes):
        if sh.shape_type == MSO_SHAPE_TYPE.PICTURE:
            old_pic_pos = (sh.left, sh.top, sh.width, sh.height)
            sh._element.getparent().remove(sh._element)
        elif sh.has_text_frame and sh != s25.placeholders[0]:
            tf = sh.text_frame
            # Keep user's exact bullet 3 and bullet 4 text (preserving Shift+Enter soft break!)
            b3_text = tf.paragraphs[2].text.replace("_x000B_", "\n").replace("\x0b", "\n")
            b4_text = tf.paragraphs[3].text.replace("_x000B_", "\n").replace("\x0b", "\n")

            tf.clear()
            tf.word_wrap = True
            apply_autofit_scale(tf, font_scale_pct=82, ln_spc_reduction_pct=10)

            new_bullets = [
                "职业的AI暴露率：按任务耗时能否被大模型压缩过半衡量（Eloundou等），编程、客服、文书等脑力职业暴露率最高，现场体力岗最低；真实工资单数据验证，暴露率越高，初级岗与外包缩水越显著（斯坦福ADP：高暴露职业22—25岁就业相对降约13%—20%）。",
                "成本硬约束（阿西莫格鲁，2024）：“技术上暴露”不等于“替人划算”。全美约20%任务暴露于AI，但算上算力与部署成本，十年内比雇人便宜的仅占其中23%（总任务的4.6%，十年TFP增幅≤0.66%）——离“全民失业”还很远。",
                b3_text,
                b4_text,
            ]
            for idx, txt in enumerate(new_bullets):
                p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
                p.level = 0
                parts = txt.split("\n")
                for p_idx, part in enumerate(parts):
                    if p_idx > 0:
                        p._p.append(parse_xml(f"<a:br {nsdecls('a')}/>"))
                    r = p.add_run()
                    r.text = part
                    set_run_font(r, FONT_MAIN)

    with Image.open(chart_path) as im:
        iw, ih = im.size
    aspect = iw / ih
    pic_w = 4.35
    pic_h = pic_w / aspect
    pic_left = 12.68 - pic_w
    pic_top = 1.63 + (5.25 - pic_h) / 2
    s25.shapes.add_picture(
        str(chart_path),
        Inches(pic_left),
        Inches(pic_top),
        width=Inches(pic_w),
        height=Inches(pic_h),
    )

    is_locked = LOCK_V1.exists()
    prs.save(str(V2_PPTX))
    print(f"Saved {V2_PPTX}")
    if not is_locked:
        prs.save(str(V1_PPTX))
        print(f"Also updated {V1_PPTX} in place (not locked).")
    else:
        print(f"Note: {V1_PPTX.name} is currently open in PowerPoint ({LOCK_V1.name} exists); saved cleanly to {V2_PPTX.name} to avoid lock conflict.")


if __name__ == "__main__":
    main()
