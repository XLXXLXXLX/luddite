# -*- coding: utf-8 -*-
"""
Generate 4 high-resolution (2400x1350) minimalist academic charts for
07_unexpected_angles_and_charts, strictly using verified scholarly series.
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np

OUT_DIR = r"C:\Users\lsaax\.t3\projects\luddite\talks\luddite-talk\assets\07_unexpected_angles_and_charts"
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.facecolor"] = "white"
plt.rcParams["axes.facecolor"] = "white"
plt.rcParams["savefig.facecolor"] = "white"

C_INK = "#111827"
C_SUB = "#4B5563"
C_MUTED = "#6B7280"
C_GRID = "#E5E7EB"
C_RED = "#B91C1C"
C_RED_LIGHT = "#FEE2E2"
C_BLUE = "#1D4ED8"
C_TEAL = "#0F766E"
C_SLATE = "#334155"
C_AMBER = "#B45309"
C_CARD_BG = "#F8FAFC"
C_CARD_BORDER = "#CBD5E1"


def style_ax(ax, grid_axis="y"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#9CA3AF")
    ax.spines["bottom"].set_color("#9CA3AF")
    ax.tick_params(colors=C_INK, labelsize=11.5)
    if grid_axis:
        ax.grid(axis=grid_axis, color=C_GRID, linestyle="--", linewidth=1.0, alpha=0.85)
    ax.set_axisbelow(True)


def add_header(fig, title, subtitle):
    fig.text(0.5, 0.945, title, ha="center", va="top", fontsize=20.5, fontweight="bold", color=C_INK)
    fig.text(0.5, 0.892, subtitle, ha="center", va="top", fontsize=12.8, color=C_SUB)


def make_chart_01():
    fig = plt.figure(figsize=(16, 9), dpi=150)
    add_header(
        fig,
        "英国早期工业革命棉纺织业名义周薪崩塌与实际购买力折损（1806–1830）",
        "高生产率增长部门与劳动报酬腰斩并存：推动李嘉图 1821 年《论机器》理论转向的核心经验证据"
    )

    ax1 = fig.add_axes([0.062, 0.15, 0.375, 0.645])
    ax2 = fig.add_axes([0.625, 0.15, 0.345, 0.645])

    style_ax(ax1, "y")
    ax1.set_title("A. 棉纺织业三组名义周薪演变（Wood 1910e，旧便士 d.）", fontsize=14, fontweight="bold", color=C_INK, pad=14, loc="left")

    ax1.plot([1806, 1820, 1830], [240, 99, 75], color=C_RED, linewidth=3.4, marker="o", markersize=9, label="棉业手工织布工（计件折算周薪）", zorder=4)
    ax1.plot([1806, 1815, 1820], [200, 150, 108], color=C_SLATE, linewidth=2.8, linestyle="--", marker="s", markersize=8, label="全棉纺织业人数加权平均", zorder=3)
    ax1.plot([1806, 1820], [121, 124], color=C_TEAL, linewidth=2.8, marker="^", markersize=8.5, label="棉纺工厂操作工（名义粘性）", zorder=3)

    ax1.annotate("240d. (20先令)", xy=(1806, 240), xytext=(1806.6, 247), fontsize=11.2, fontweight="bold", color=C_RED)
    ax1.annotate("99d.\n(较1806跌 -58.8%)", xy=(1820, 99), xytext=(1815.8, 63), fontsize=10.8, fontweight="bold", color=C_RED,
                 arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.2))
    ax1.annotate("75d.\n(-68.8%)", xy=(1830, 75), xytext=(1826.2, 42), fontsize=10.8, fontweight="bold", color=C_RED)

    ax1.annotate("200d.", xy=(1806, 200), xytext=(1806.6, 205), fontsize=11.0, fontweight="bold", color=C_SLATE)
    ax1.annotate("150d.", xy=(1815, 150), xytext=(1815.4, 156), fontsize=11.0, fontweight="bold", color=C_SLATE)
    ax1.annotate("108d. (-46.0%)", xy=(1820, 108), xytext=(1820.6, 104), fontsize=10.8, fontweight="bold", color=C_SLATE)

    ax1.annotate("121d.", xy=(1806, 121), xytext=(1806.6, 106), fontsize=11.0, fontweight="bold", color=C_TEAL)
    ax1.annotate("124d. (+2.5%)", xy=(1820, 124), xytext=(1820.6, 131), fontsize=10.8, fontweight="bold", color=C_TEAL)

    ax1.set_xticks([1806, 1815, 1820, 1830])
    ax1.set_xlim(1804.5, 1832.5)
    ax1.set_ylim(20, 285)
    ax1.set_ylabel("名义周薪（旧便士 d.，12d. = 1先令）", fontsize=12, color=C_INK)
    ax1.legend(loc="upper right", frameon=True, facecolor="white", edgecolor=C_CARD_BORDER, fontsize=10.5)

    ax1.text(
        0.025, 0.04,
        "注：1780–1800“黄金时代”手织工每周4天约得 480d.（40先令）；\n至1830年代每日劳作14–16小时、每周6天，周薪反跌至 75d.。",
        transform=ax1.transAxes, fontsize=9.8, color=C_SUB,
        bbox=dict(boxstyle="round,pad=0.42", facecolor=C_CARD_BG, edgecolor=C_CARD_BORDER, lw=1)
    )

    style_ax(ax2, "x")
    ax2.set_title("B. 实际工资跌幅与实物购买力佐证（独立口径）", fontsize=14, fontweight="bold", color=C_INK, pad=14, loc="left")

    labels = [
        "棉纺工厂操作工实际周薪\n(1806–1820, Allen CPI)",
        "全棉纺织业加权实际周薪\n(1806–1820, Allen/Clark CPI)",
        "议会报告食物购买力均值*\n(1797–1804 vs 1818–1825)",
        "手工织布工实际周薪\n(1820 较 1800 峰值水平)"
    ]
    vals = [-10.0, -50.0, -63.3, -75.0]
    colors = [C_TEAL, C_SLATE, C_AMBER, C_RED]
    y_pos = np.arange(len(labels))

    bars = ax2.barh(y_pos, vals, height=0.50, color=colors, edgecolor="none", alpha=0.92)
    ax2.axvline(0, color=C_INK, linewidth=1.2)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(labels, fontsize=11.0, color=C_INK)
    ax2.invert_yaxis()
    ax2.set_xlim(-95, 5)
    ax2.set_xlabel("累计变化幅度（%）", fontsize=12, color=C_INK)

    note_tags = [
        ("约 -10%", "通胀蚕食固定名义工资"),
        ("约 -50%", "高生产率部门整体腰斩"),
        ("-63.3%", "281磅 → 103磅食物"),
        ("约 -75%", "跌至黄金时代约 25%")
    ]
    for bar, (pct_str, sub_str), col in zip(bars, note_tags, colors):
        w = bar.get_width()
        ax2.text(w - 1.8, bar.get_y() + bar.get_height() / 2, pct_str,
                 va="center", ha="right", fontsize=11.2, fontweight="bold", color=col)
        ax2.text(-1.8, bar.get_y() + bar.get_height() / 2 + 0.35, sub_str,
                 va="center", ha="right", fontsize=9.6, color=C_SUB)

    ax2.text(
        0.02, 0.03,
        "机器扩张与就业滞留悖论（独立年份统计）：\n"
        "• 英国动力织机：1813年 ~2,400台 → 1820年 14,150台 → 1833年 ≥100,000台\n"
        "• 手工织布工：1806年 184,000人 → 1815年 ~200,000人 → 1820年 240,000人\n"
        "  （圈地堵死农业退路，1820年动力织布厂仅雇11,000人，无力吸纳被挤出劳力）",
        transform=ax2.transAxes, fontsize=9.5, color=C_INK,
        bbox=dict(boxstyle="round,pad=0.45", facecolor=C_CARD_BG, edgecolor=C_CARD_BORDER, lw=1)
    )
    ax2.set_ylim(4.65, -0.55)

    fig.text(
        0.062, 0.032,
        "数据来源：Acemoglu & Johnson (2024, NBER w32416)，整理自 Wood (1910e, Tables 40–41)、Allen (2007)、Clark (2010) 及 *1835年英国议会手织工特别委员会报告。\n"
        "口径说明：1835年报告食物购买力（1797–1804周均281磅 vs 1818–1825周均103磅）与 Wood (1806–1830) 属独立统计口径，分列展示。",
        fontsize=9.8, color=C_MUTED
    )

    out_path = os.path.join(OUT_DIR, "chart_01_weaver_wages_1806_1820.png")
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


def make_chart_02():
    fig = plt.figure(figsize=(16, 9), dpi=150)
    add_header(
        fig,
        "1811–1812 诺丁汉郡卢德毁机事件的城乡倒挂与乡村“权宜生计”收缩",
        "纠偏“城市温和宪政工会”刻板印象：87.0% 独立毁机爆发于周边针织村镇（Matthew Roberts 2017）"
    )

    ax1 = fig.add_axes([0.195, 0.15, 0.295, 0.645])
    ax2 = fig.add_axes([0.535, 0.15, 0.435, 0.645])

    style_ax(ax1, "x")
    ax1.set_title("A. 诺丁汉郡 123 起独立毁机事件空间分布", fontsize=14, fontweight="bold", color=C_INK, pad=14, loc="left")

    cats = [
        "周边乡村教区与小城镇合计\n(占全郡独立毁机 87.0%)",
        "  ├─ 其余涉案乡村教区合计",
        "  ├─ Radford 村 (西北5英里内)",
        "  ├─ Basford 村 (西北5英里内)",
        "  ├─ Arnold 村 (西北5英里内)",
        "  └─ Bulwell 村 (西北5英里内)",
        "诺丁汉市区 (Nottingham)\n(仅占全郡独立毁机 13.0%)"
    ]
    counts = [107, 61, 16, 15, 8, 7, 16]
    bar_colors = [C_RED, "#DC2626", "#EF4444", "#EF4444", "#F87171", "#F87171", C_BLUE]
    y_pos = np.arange(len(cats))

    bars = ax1.barh(y_pos, counts, height=0.58, color=bar_colors, alpha=0.92)
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(cats, fontsize=10.8, color=C_INK)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 142)
    ax1.set_xlabel("独立毁机事件起数（总计 N = 123 起）", fontsize=12, color=C_INK)

    for i, (bar, c) in enumerate(zip(bars, counts)):
        pct = c / 123.0 * 100
        col = C_RED if i == 0 else (C_BLUE if i == 6 else C_INK)
        weight = "bold" if i in (0, 2, 6) else "normal"
        extra = " ← 单村追平市区！" if i == 2 else ""
        ax1.text(c + 2.0, bar.get_y() + bar.get_height() / 2, f"{c} 起 ({pct:.1f}%){extra}",
                 va="center", ha="left", fontsize=10.5, fontweight=weight, color=col)

    ax1.axhline(0.5, color=C_GRID, linestyle=":", linewidth=1)
    ax1.axhline(5.5, color=C_GRID, linestyle=":", linewidth=1)

    ax2.axis("off")
    ax2.set_title("B. 城乡抗争路线分岔与乡村“权宜生计经济”收缩背景", fontsize=14, fontweight="bold", color=C_INK, pad=14, loc="left")

    box_top = FancyBboxPatch((0.0, 0.56), 1.0, 0.40, boxstyle="round,pad=0.015,rounding_size=0.02",
                             transform=ax2.transAxes, facecolor=C_CARD_BG, edgecolor=C_CARD_BORDER, linewidth=1.2)
    ax2.add_patch(box_top)
    ax2.text(0.03, 0.905, "城乡行动剧目对照：市区偏重议会请愿 vs. 乡村动用“传统农村恐怖工具箱”",
             transform=ax2.transAxes, fontsize=11.8, fontweight="bold", color=C_INK)

    ax2.text(0.03, 0.82, "1812年议会请愿签名数（绝对人数口径）：", transform=ax2.transAxes, fontsize=10.8, color=C_SUB, fontweight="bold")
    ax2.add_patch(plt.Rectangle((0.03, 0.752), 0.50, 0.042, transform=ax2.transAxes, color=C_BLUE, alpha=0.88))
    ax2.text(0.545, 0.773, "诺丁汉市区：2,629 人签名", transform=ax2.transAxes, va="center", fontsize=10.8, fontweight="bold", color=C_BLUE)
    ax2.add_patch(plt.Rectangle((0.03, 0.692), 0.395, 0.042, transform=ax2.transAxes, color=C_SLATE, alpha=0.78))
    ax2.text(0.44, 0.713, "诺丁汉郡其余全境：2,078 人签名", transform=ax2.transAxes, va="center", fontsize=10.8, color=C_SLATE)

    ax2.text(0.03, 0.625, "东米德兰 151 起报告事件中近 1/4 为辅助性抗议（1811.10–1812.02 高峰期）：",
             transform=ax2.transAxes, fontsize=10.5, color=C_SUB, fontweight="bold")
    ax2.text(0.03, 0.58, "• 乡村纵火袭击：17 起   >   书面恐吓信：14 封（纵火几乎全部发生于乡村）",
             transform=ax2.transAxes, fontsize=10.8, fontweight="bold", color=C_RED)

    cards = [
        (0.0, 0.28, 0.482, 0.24, C_RED, "84,475 英亩",
         "1787–1810 诺丁汉郡议会圈地面积",
         "历史最大圈地潮断绝拾柴与放牧公权；\n失去拾柴权致全年燃料费耗去约1个月工资"),
        (0.518, 0.28, 0.482, 0.24, C_SLATE, "1,160 人",
         "23 处涉案地点人口中位数（1811普查）",
         "123起毁机仅20起在>2,500人城镇；林地、\n河道与两层底楼工坊构成乡村“地形阻力”"),
        (0.0, 0.00, 0.482, 0.24, C_TEAL, "22.4% / 27.7%",
         "涉案教区以农业为主生计家庭占比",
         "有资料涉案村镇合计 22.4%；Arnold、Basford、\nBulwell 三大高频村合计达 27.7%"),
        (0.518, 0.00, 0.482, 0.24, C_AMBER, "1,900 名正规军",
         "1812.02 派驻诺丁汉平叛兵力峰值",
         "900骑兵 + 1,000步兵，创英国地方平叛历史\n最高驻军纪录；乡村粗袜工周薪仅约 7先令")
    ]
    for (x, y, w, h, accent, big_num, title, desc) in cards:
        card = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.012,rounding_size=0.02",
                              transform=ax2.transAxes, facecolor="white", edgecolor=C_CARD_BORDER, linewidth=1.2)
        ax2.add_patch(card)
        ax2.add_patch(plt.Rectangle((x, y + h - 0.018), w, 0.018, transform=ax2.transAxes, color=accent))
        ax2.text(x + 0.03, y + h - 0.068, big_num, transform=ax2.transAxes, fontsize=16.0, fontweight="bold", color=accent)
        ax2.text(x + 0.03, y + h - 0.118, title, transform=ax2.transAxes, fontsize=10.4, fontweight="bold", color=C_INK)
        ax2.text(x + 0.03, y + 0.026, desc, transform=ax2.transAxes, fontsize=9.5, color=C_SUB, linespacing=1.35)

    fig.text(
        0.062, 0.032,
        "数据来源：Matthew Roberts, \"Rural Luddism and the makeshift economy of the Nottinghamshire Framework Knitters\", Social History, 42(3), 2017。\n"
        "口径说明：诺丁汉郡123起独立毁机事件（1811.03–04及1811.10–1812.02）与东米德兰三郡151起报告事件（含纵火、袭击、恐吓）属不同子集；84,475英亩为全郡累计议会圈地总量。",
        fontsize=9.8, color=C_MUTED
    )

    out_path = os.path.join(OUT_DIR, "chart_02_nottingham_rural_vs_urban.png")
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


def make_chart_03():
    fig = plt.figure(figsize=(16, 9), dpi=150)
    add_header(
        fig,
        "美国战后两阶段自动化替代效应 vs. 新任务复归效应对比（1947–2017）",
        "1987 年后自动化替代加速而新任务创造腰斩，导致劳动需求增长与生产率脱钩（Acemoglu & Restrepo 2019）"
    )

    ax1 = fig.add_axes([0.068, 0.155, 0.405, 0.64])
    ax2 = fig.add_axes([0.555, 0.155, 0.412, 0.64])

    style_ax(ax1, "y")
    ax1.set_title("A. 私营部门劳动任务内容年均效应分解（% / 年）", fontsize=14, fontweight="bold", color=C_INK, pad=14, loc="left")

    periods = ["1947–1987\n战后四十年（43个私营行业）", "1987–2017\n近三十年（61个私营行业）"]
    x = np.arange(len(periods))
    width = 0.24

    disp = [-0.48, -0.70]
    rein = [0.47, 0.35]
    net = [-0.01, -0.35]

    b1 = ax1.bar(x - width, disp, width, color=C_RED, label="自动化替代效应 (Displacement)", alpha=0.92)
    b2 = ax1.bar(x, rein, width, color=C_TEAL, label="新任务复归效应 (Reinstatement)", alpha=0.92)
    b3 = ax1.bar(x + width, net, width, color=C_SLATE, label="任务内容净变动 (Net Effect)", alpha=0.92)

    ax1.axhline(0, color=C_INK, linewidth=1.2)
    ax1.set_xticks(x)
    ax1.set_xticklabels(periods, fontsize=11.5, fontweight="bold", color=C_INK)
    ax1.set_ylim(-1.02, 0.72)
    ax1.set_ylabel("对劳动需求的年均贡献率（% / 年）", fontsize=12, color=C_INK)
    ax1.legend(loc="upper right", frameon=True, facecolor="white", edgecolor=C_CARD_BORDER, fontsize=10.5)

    for bar, val, col in [(b1[0], "-0.48%", C_RED), (b1[1], "-0.70%", C_RED),
                          (b2[0], "+0.47%", C_TEAL), (b2[1], "+0.35%", C_TEAL),
                          (b3[0], "≈ -0.01%\n(大体平衡)", C_SLATE), (b3[1], "-0.35%\n(累计约 -10%)", C_SLATE)]:
        y_val = bar.get_height()
        offset = 0.03 if y_val >= 0 else -0.035
        va = "bottom" if y_val >= 0 else "top"
        ax1.text(bar.get_x() + bar.get_width() / 2, y_val + offset, val,
                 ha="center", va=va, fontsize=11.0, fontweight="bold", color=col)

    ax1.annotate(
        "制造业替代达 -1.10%/年\n（30年累计削减约 -30%）",
        xy=(1 - width - 0.11, -0.60), xytext=(-0.12, -0.92),
        fontsize=10.2, fontweight="bold", color=C_RED,
        bbox=dict(boxstyle="round,pad=0.38", facecolor=C_RED_LIGHT, edgecolor=C_RED, lw=1),
        arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.3, connectionstyle="arc3,rad=0.12")
    )

    style_ax(ax2, "y")
    ax2.set_title("B. 宏观生产率效应 vs. 人均实际工资总额年增速（% / 年）", fontsize=14, fontweight="bold", color=C_INK, pad=14, loc="left")

    prod = [2.40, 1.54]
    wage_bill = [2.50, 1.33]
    w2 = 0.27

    p_bars = ax2.bar(x - w2 / 2 - 0.03, prod, w2, color=C_BLUE, label="生产率效应（人均对数GDP驱动）", alpha=0.9)
    w_bars = ax2.bar(x + w2 / 2 + 0.03, wage_bill, w2, color=C_INK, label="人均实际工资总额实际年增速", alpha=0.88)

    ax2.set_xticks(x)
    ax2.set_xticklabels(periods, fontsize=11.5, fontweight="bold", color=C_INK)
    ax2.set_xlim(-0.48, 1.56)
    ax2.set_ylim(0, 3.90)
    ax2.set_ylabel("年均增长率（% / 年）", fontsize=12, color=C_INK)

    for bar, txt, col, dx in [
        (p_bars[0], "+2.40%/年", C_BLUE, -0.02),
        (w_bars[0], "+2.50%/年\n(与生产率同步扩张)", C_INK, 0.04),
        (p_bars[1], "+1.54%/年", C_BLUE, -0.02),
        (w_bars[1], "+1.33%/年\n(2000年后近乎停滞)", C_RED, 0.06),
    ]:
        ax2.text(bar.get_x() + bar.get_width() / 2 + dx, bar.get_height() + 0.06, txt,
                 ha="center", va="bottom", fontsize=10.6, fontweight="bold", color=col)

    ax2.text(
        0.02, 0.815,
        "跨世纪参照（19世纪农业机械化对比）：1850–1910 美国农业机械化期农业劳动份额\n"
        "由 33% 降至 17%，但工业劳动份额由 47%(1850) 升至 55%(1890)，凭正向构成转移与\n"
        "新任务对冲替代；1987年后税制补贴资本与“平庸自动化”打破了这一均衡。",
        transform=ax2.transAxes, fontsize=9.4, color=C_SUB, linespacing=1.35,
        bbox=dict(boxstyle="round,pad=0.4", facecolor=C_CARD_BG, edgecolor=C_CARD_BORDER, lw=1)
    )
    ax2.legend(loc="upper right", bbox_to_anchor=(0.99, 0.76), frameon=True, facecolor="white", edgecolor=C_CARD_BORDER, fontsize=10.4)

    fig.text(
        0.068, 0.032,
        "数据来源：Daron Acemoglu & Pascual Restrepo, \"Automation and New Tasks: How Technology Displaces and Reinstates Labor\", JEP, 33(2), 2019, pp. 3–30。\n"
        "口径说明：以私营部门实际工资总额除以人口度量劳动需求（替代弹性基准 σ=0.8）；反映美国 1947–2017 结构演变。",
        fontsize=9.8, color=C_MUTED
    )

    out_path = os.path.join(OUT_DIR, "chart_03_acemoglu_displacement_vs_reinstatement.png")
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


def make_chart_04():
    fig = plt.figure(figsize=(16, 9), dpi=150)
    add_header(
        fig,
        "美国自动化暴露群体实际工资变动与“租金消散”生产率损耗（1980–2016）",
        "企业内生优先自动化高薪工会化“好工作”（高租金任务），由暴露群体独自承担租金损失并抵消约 90% 直接生产率增益"
    )

    ax1 = fig.add_axes([0.065, 0.155, 0.385, 0.64])
    ax2 = fig.add_axes([0.625, 0.155, 0.345, 0.64])

    style_ax(ax1, "y")
    ax1.set_title("A. 自动化对各群体实际工资累计冲击分解（ρ=35%，%）", fontsize=14, fontweight="bold", color=C_INK, pad=14, loc="left")

    groups = [
        "全美平均实际工资\n(全因素实际 +29.15%)",
        "非大学学历女性\n(全因素实际 +10.6%)",
        "非大学学历男性\n(全因素实际 -6.5%)"
    ]
    gx = np.arange(len(groups))
    w = 0.24

    base_comp = [4.54, 2.40, -2.40]
    rent_comp = [-4.08, -4.60, -5.60]
    total_auto = [0.456, -2.20, -8.00]

    b_base = ax1.bar(gx - w, base_comp, w, color=C_BLUE, label="竞争性基础工资分量（含跨组涟漪）", alpha=0.9)
    b_rent = ax1.bar(gx, rent_comp, w, color=C_AMBER, label="工人租金消散分量（100%本组独担）", alpha=0.9)
    b_tot = ax1.bar(gx + w, total_auto, w, color=C_RED, label="自动化净工资效应合计 (ρ=35%)", alpha=0.92)

    ax1.axhline(0, color=C_INK, linewidth=1.2)
    ax1.set_xticks(gx)
    ax1.set_xticklabels(groups, fontsize=11.0, fontweight="bold", color=C_INK)
    ax1.set_ylim(-10.6, 6.8)
    ax1.set_ylabel("1980–2016 累计变动（dln 口径，%）", fontsize=12, color=C_INK)
    ax1.legend(loc="upper right", frameon=True, facecolor="white", edgecolor=C_CARD_BORDER, fontsize=10.2)

    for bars_list, fmt_col in [(b_base, C_BLUE), (b_rent, C_AMBER), (b_tot, C_RED)]:
        for bar in bars_list:
            v = bar.get_height()
            lbl = "+0.46%" if abs(v - 0.456) < 0.01 else (f"{v:+.2f}%" if abs(v - round(v, 1)) > 0.005 else f"{v:+.1f}%")
            off = 0.22 if v >= 0 else -0.28
            va = "bottom" if v >= 0 else "top"
            ax1.text(bar.get_x() + bar.get_width() / 2, v + off, lbl,
                     ha="center", va=va, fontsize=10.2, fontweight="bold", color=fmt_col)

    ax1.text(
        0.025, 0.035,
        "组间不平等解释力：自动化单独解释 1980–2016 组间不平等的 51.87%\n"
        "（其中竞争性基础工资变动占 41.79%，高租金消散独占约 10 个百分点）。",
        transform=ax1.transAxes, fontsize=9.6, color=C_INK,
        bbox=dict(boxstyle="round,pad=0.38", facecolor=C_CARD_BG, edgecolor=C_CARD_BORDER, lw=1)
    )

    style_ax(ax2, "x")
    ax2.set_title("B. 自动化对全要素生产率（TFP）的配置效率抵消", fontsize=14, fontweight="bold", color=C_INK, pad=14, loc="left")

    tfp_labels = [
        "直接成本节约增益\n(Hulten 基准, π=30%)",
        "配置效率恶化损耗\n(非效率租金消散占 -2.70%)",
        "基准模型净 TFP 贡献\n(GMM 估计 ρ = 35%)",
        "敏感性：低租金消散\n(ρ = 20%)",
        "敏感性：高租金消散\n(ρ = 50%，净效应转负)"
    ]
    tfp_vals = [3.02, -2.72, 0.304, 1.27, -0.47]
    tfp_cols = [C_TEAL, C_RED, C_INK, C_SLATE, C_RED]
    ty = np.arange(len(tfp_labels))

    t_bars = ax2.barh(ty, tfp_vals, height=0.50, color=tfp_cols, alpha=0.9)
    ax2.axvline(0, color=C_INK, linewidth=1.2)
    ax2.axhline(2.5, color=C_GRID, linestyle=":", linewidth=1.2)
    ax2.set_yticks(ty)
    ax2.set_yticklabels(tfp_labels, fontsize=10.8, color=C_INK)
    ax2.invert_yaxis()
    ax2.set_xlim(-3.9, 4.6)
    ax2.set_xlabel("1980–2016 累计 TFP 贡献（dln 口径，%）", fontsize=12, color=C_INK)

    notes_tfp = [
        "+3.02%",
        "-2.72%",
        "+0.304%  (抵消约 90% 直接增益)",
        "+1.27%",
        "-0.47%  (抵消逾 100%)"
    ]
    for bar, txt, col in zip(t_bars, notes_tfp, tfp_cols):
        v = bar.get_width()
        if v >= 0:
            ax2.text(v + 0.12, bar.get_y() + bar.get_height() / 2, txt, va="center", ha="left", fontsize=10.5, fontweight="bold", color=col)
        else:
            ax2.text(v - 0.12, bar.get_y() + bar.get_height() / 2, txt.split("  ")[0], va="center", ha="right", fontsize=10.5, fontweight="bold", color=col)
            if "  " in txt:
                ax2.text(0.12, bar.get_y() + bar.get_height() / 2, txt.split("  ")[1], va="center", ha="left", fontsize=10.0, color=C_RED, fontweight="bold")

    ax2.text(
        0.025, 0.03,
        "宏观反差：1980–2016 美国全因素实际 TFP 增 +35%，而自动化净贡献仅 +0.304%\n"
        "（总消费净贡献 +0.456%），表明近四十年生产率增长几乎全靠新任务与非自动化创新。",
        transform=ax2.transAxes, fontsize=9.3, color=C_INK, linespacing=1.35,
        bbox=dict(boxstyle="round,pad=0.38", facecolor=C_CARD_BG, edgecolor=C_CARD_BORDER, lw=1)
    )
    ax2.set_ylim(5.55, -0.55)

    fig.text(
        0.065, 0.032,
        "数据来源：Daron Acemoglu & Pascual Restrepo, Automation and Rent Dissipation, NBER Working Paper No. 32536 (June 2024, Rev. Oct 2025), Table 1。\n"
        "模型设定：美国 500 个人口群体 × 49 个 BEA 行业非竞争性市场一般均衡校准（GMM 估计共同租金消散系数 ρ=0.35, s.e.=0.12；区别于完全竞争市场核算口径）。",
        fontsize=9.8, color=C_MUTED
    )

    out_path = os.path.join(OUT_DIR, "chart_04_microwork_or_exposure_wages.png")
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


if __name__ == "__main__":
    for fn in (make_chart_01, make_chart_02, make_chart_03, make_chart_04):
        p = fn()
        print("Saved:", p)
