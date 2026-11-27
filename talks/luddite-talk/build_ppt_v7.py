# -*- coding: utf-8 -*-
"""
生成《卢德运动与新卢德主义》v7 白底极简版 PPT（基于 17_终版讲稿_v6.md 与 18_PPT规划与上屏切分_v7.md）
设计纪律：
1. 零生造词：所有上屏文字严格取自 17_终版讲稿_v6.md 原词原句，绝不添加 AI 压缩四字词或大纲脚手架。
2. 上屏与口头分离：一手史料/经典引文墙去掉底部解读剧透；普通页精简为清晰短句锚点、时间轴或双/三栏对照；完整讲稿段落写入备注栏。
3. 纯白底墨黑极简排版：控制行宽、拉开字号层级与留白呼吸感，无花哨卡片与装饰图标。
"""

import math
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from pptx.oxml import parse_xml


WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BLACK = RGBColor(0x00, 0x00, 0x00)
INK = RGBColor(0x18, 0x18, 0x18)
SUB_INK = RGBColor(0x33, 0x33, 0x33)
MUTED = RGBColor(0x66, 0x66, 0x66)
KICKER_GRAY = RGBColor(0x7A, 0x7A, 0x7A)
PAGE_GRAY = RGBColor(0x99, 0x99, 0x99)
RULE_GRAY = RGBColor(0xDC, 0xDC, 0xDC)
LIGHT_RULE = RGBColor(0xE8, 0xE8, 0xE8)
QUOTE_BAR = RGBColor(0x1A, 0x1A, 0x1A)

FONT_NAME = "Microsoft YaHei"
TOTAL_SLIDES = 29


def set_slide_white(slide):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = WHITE


def remove_placeholders(slide):
    for shp in list(slide.placeholders):
        sp = shp._element
        sp.getparent().remove(sp)


def disable_bullet(paragraph):
    pPr = paragraph._p.get_or_add_pPr()
    for tag in ("a:buChar", "a:buAutoNum", "a:buFont", "a:buClr", "a:buSzPct", "a:buSzPts"):
        el = pPr.find(qn(tag))
        if el is not None:
            pPr.remove(el)
    if pPr.find(qn("a:buNone")) is None:
        pPr.append(parse_xml('<a:buNone xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"/>'))
    pPr.set("marL", "0")
    pPr.set("indent", "0")


def style_run(run, size_pt, bold=False, color=INK, italic=False):
    run.font.name = FONT_NAME
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = BLACK if (bold and color == INK) else color
    rPr = run._r.get_or_add_rPr()
    ea = rPr.find(qn("a:ea"))
    if ea is None:
        ea = parse_xml(f'<a:ea xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" typeface="{FONT_NAME}"/>')
        rPr.append(ea)
    else:
        ea.set("typeface", FONT_NAME)


def _strip_shape_shadow(shp):
    shp.shadow.inherit = False
    style = shp._element.find(qn("p:style"))
    if style is not None:
        eff = style.find(qn("a:effectRef"))
        if eff is not None:
            eff.set("idx", "0")


def add_line_rule(slide, left_in, top_in, width_in, height_pt=0.75, color=RULE_GRAY):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(left_in),
        Inches(top_in),
        Inches(width_in),
        Pt(height_pt),
    )
    shp.fill.solid()
    shp.fill.fore_color.rgb = color
    shp.line.fill.background()
    _strip_shape_shadow(shp)
    return shp


def add_vert_rule(slide, left_in, top_in, height_in, width_pt=2.25, color=QUOTE_BAR):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(left_in),
        Inches(top_in),
        Pt(width_pt),
        Inches(height_in),
    )
    shp.fill.solid()
    shp.fill.fore_color.rgb = color
    shp.line.fill.background()
    _strip_shape_shadow(shp)
    return shp


def add_rich_paragraph(
    tf,
    text,
    first=False,
    size_pt=18,
    color=INK,
    line_spacing=1.38,
    space_after_pt=14,
    left_indent_in=0.0,
    hanging_in=0.0,
    align=PP_ALIGN.LEFT,
):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    disable_bullet(p)
    p.alignment = align
    p.line_spacing = line_spacing
    p.space_after = Pt(space_after_pt)
    if left_indent_in > 0 or hanging_in > 0:
        pPr = p._p.get_or_add_pPr()
        pPr.set("marL", str(int(Inches(left_indent_in))))
        pPr.set("indent", str(-int(Inches(hanging_in))))

    parts = text.split("**")
    for idx, part in enumerate(parts):
        if not part:
            continue
        run = p.add_run()
        run.text = part
        style_run(run, size_pt=size_pt, bold=(idx % 2 == 1), color=color)
    return p


def set_notes(slide, notes_text):
    if not notes_text:
        return
    tf = slide.notes_slide.notes_text_frame
    tf.text = notes_text.strip()


def estimate_Visual_units(text):
    plain = text.replace("**", "")
    units = 0.0
    for ch in plain:
        units += 0.55 if ord(ch) < 128 else 1.0
    return units


def estimate_box_height_in(text, width_in, font_pt, line_spacing=1.38):
    char_w_in = (font_pt / 72.0) * 1.03
    chars_per_line = max(8.0, (width_in - 0.08) / char_w_in)
    lines = 0
    for seg in text.split("\n"):
        u = estimate_Visual_units(seg)
        lines += max(1, math.ceil(u / chars_per_line))
    line_h_in = (font_pt * line_spacing) / 72.0
    return lines * line_h_in


def add_page_number(slide, idx):
    tb = slide.shapes.add_textbox(Inches(11.58), Inches(7.00), Inches(0.80), Inches(0.28))
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    r = p.add_run()
    r.text = f"{idx:02d} / {TOTAL_SLIDES}"
    style_run(r, size_pt=10.5, bold=False, color=PAGE_GRAY)


def add_header(slide, kicker, title, slide_idx):
    if kicker:
        kb = slide.shapes.add_textbox(Inches(0.95), Inches(0.40), Inches(10.5), Inches(0.28))
        ktf = kb.text_frame
        ktf.margin_left = ktf.margin_right = ktf.margin_top = ktf.margin_bottom = 0
        kp = ktf.paragraphs[0]
        kr = kp.add_run()
        kr.text = kicker
        style_run(kr, size_pt=11.5, bold=False, color=KICKER_GRAY)

    tb = slide.shapes.add_textbox(Inches(0.95), Inches(0.68), Inches(11.43), Inches(0.62))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.BOTTOM
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = title
    style_run(r, size_pt=25.5, bold=True, color=BLACK)

    add_line_rule(slide, 0.95, 1.42, 11.43, height_pt=0.75, color=RULE_GRAY)
    add_page_number(slide, slide_idx)


def add_cover_slide(prs, title, subtitle, notes=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_white(slide)
    remove_placeholders(slide)

    tb = slide.shapes.add_textbox(Inches(1.05), Inches(2.45), Inches(11.2), Inches(1.25))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = title
    style_run(r, size_pt=46, bold=True, color=BLACK)

    add_line_rule(slide, 1.05, 3.82, 2.1, height_pt=2.0, color=BLACK)

    if subtitle:
        sb = slide.shapes.add_textbox(Inches(1.05), Inches(4.08), Inches(11.2), Inches(0.8))
        stf = sb.text_frame
        stf.word_wrap = True
        stf.margin_left = stf.margin_right = stf.margin_top = stf.margin_bottom = 0
        sp = stf.paragraphs[0]
        sr = sp.add_run()
        sr.text = subtitle
        style_run(sr, size_pt=20, bold=False, color=MUTED)

    set_notes(slide, notes)
    return slide


def add_section_slide(prs, slide_idx, section_title, section_sub="", questions=None, notes=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_white(slide)
    remove_placeholders(slide)

    top_y = 2.10 if questions else 2.55
    tb = slide.shapes.add_textbox(Inches(1.05), Inches(top_y), Inches(11.2), Inches(1.1))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = section_title
    style_run(r, size_pt=38, bold=True, color=BLACK)

    rule_y = top_y + 1.18
    add_line_rule(slide, 1.05, rule_y, 1.8, height_pt=1.75, color=BLACK)

    cur_y = rule_y + 0.25
    if section_sub:
        sb = slide.shapes.add_textbox(Inches(1.05), Inches(cur_y), Inches(11.2), Inches(0.65))
        stf = sb.text_frame
        stf.word_wrap = True
        stf.margin_left = stf.margin_right = stf.margin_top = stf.margin_bottom = 0
        sp = stf.paragraphs[0]
        sr = sp.add_run()
        sr.text = section_sub
        style_run(sr, size_pt=21, bold=False, color=MUTED)
        cur_y += 0.78

    if questions:
        qb = slide.shapes.add_textbox(Inches(1.05), Inches(cur_y + 0.10), Inches(10.8), Inches(2.0))
        qtf = qb.text_frame
        qtf.word_wrap = True
        qtf.margin_left = qtf.margin_right = qtf.margin_top = qtf.margin_bottom = 0
        for idx, q in enumerate(questions, 1):
            add_rich_paragraph(
                qtf,
                f"**{idx}.**  {q}",
                first=(idx == 1),
                size_pt=18,
                color=INK,
                line_spacing=1.4,
                space_after_pt=12,
                left_indent_in=0.35,
                hanging_in=0.35,
            )

    add_page_number(slide, slide_idx)
    set_notes(slide, notes)
    return slide


def add_text_wall_slide(
    prs,
    slide_idx,
    kicker,
    title,
    paragraphs,
    font_size=19,
    line_spacing=1.45,
    space_after=16,
    notes="",
):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_white(slide)
    remove_placeholders(slide)
    add_header(slide, kicker, title, slide_idx)

    body = slide.shapes.add_textbox(Inches(0.95), Inches(1.75), Inches(10.95), Inches(5.10))
    btf = body.text_frame
    btf.word_wrap = True
    btf.margin_left = btf.margin_right = btf.margin_top = btf.margin_bottom = 0
    btf.vertical_anchor = MSO_ANCHOR.TOP

    for i, para in enumerate(paragraphs):
        add_rich_paragraph(
            btf,
            para,
            first=(i == 0),
            size_pt=font_size,
            color=INK,
            line_spacing=line_spacing,
            space_after_pt=space_after,
        )

    set_notes(slide, notes)
    return slide


def add_pure_quote_slide(
    prs,
    slide_idx,
    kicker,
    title,
    quote_text,
    quote_source,
    lead_text=None,
    quote_size=21,
    lead_size=17.5,
    notes="",
):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_white(slide)
    remove_placeholders(slide)
    add_header(slide, kicker, title, slide_idx)

    quote_w = 10.30
    q_h = estimate_box_height_in(quote_text, quote_w, quote_size, line_spacing=1.48)
    src_h = 0.42 if quote_source else 0.0
    total_q_h = q_h + src_h + 0.16

    if lead_text:
        lead_h = estimate_box_height_in(lead_text, 10.95, lead_size, line_spacing=1.38) + 0.12
        lb = slide.shapes.add_textbox(Inches(0.95), Inches(1.75), Inches(10.95), Inches(lead_h))
        ltf = lb.text_frame
        ltf.word_wrap = True
        ltf.margin_left = ltf.margin_right = ltf.margin_top = ltf.margin_bottom = 0
        add_rich_paragraph(ltf, lead_text, first=True, size_pt=lead_size, color=SUB_INK, line_spacing=1.38, space_after_pt=6)
        quote_top = 1.75 + lead_h + 0.36
    else:
        avail_top = 1.75
        avail_bot = 6.75
        quote_top = max(1.95, avail_top + (avail_bot - avail_top - total_q_h) * 0.42)

    add_vert_rule(slide, 1.12, quote_top + 0.05, max(0.9, total_q_h - 0.12), width_pt=2.5, color=QUOTE_BAR)
    qb = slide.shapes.add_textbox(Inches(1.42), Inches(quote_top), Inches(quote_w), Inches(total_q_h + 0.25))
    qtf = qb.text_frame
    qtf.word_wrap = True
    qtf.margin_left = qtf.margin_right = qtf.margin_top = qtf.margin_bottom = 0
    add_rich_paragraph(qtf, quote_text, first=True, size_pt=quote_size, color=BLACK, line_spacing=1.48, space_after_pt=16)
    if quote_source:
        add_rich_paragraph(qtf, quote_source, first=False, size_pt=15, color=MUTED, line_spacing=1.25, space_after_pt=0)

    set_notes(slide, notes)
    return slide


def add_timeline_slide(
    prs,
    slide_idx,
    kicker,
    title,
    rows,
    left_w=2.35,
    font_size=16.5,
    notes="",
):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_white(slide)
    remove_placeholders(slide)
    add_header(slide, kicker, title, slide_idx)

    right_x = 0.95 + left_w + 0.25
    right_w = 12.38 - right_x
    cur_y = 1.66

    for idx, (period, desc) in enumerate(rows):
        row_h = max(
            estimate_box_height_in(period, left_w, font_size, line_spacing=1.30),
            estimate_box_height_in(desc, right_w, font_size, line_spacing=1.35),
        )
        lb = slide.shapes.add_textbox(Inches(0.95), Inches(cur_y), Inches(left_w), Inches(row_h + 0.12))
        ltf = lb.text_frame
        ltf.word_wrap = True
        ltf.margin_left = ltf.margin_right = ltf.margin_top = ltf.margin_bottom = 0
        add_rich_paragraph(ltf, f"**{period}**", first=True, size_pt=font_size, color=BLACK, line_spacing=1.30, space_after_pt=0)

        rb = slide.shapes.add_textbox(Inches(right_x), Inches(cur_y), Inches(right_w), Inches(row_h + 0.12))
        rtf = rb.text_frame
        rtf.word_wrap = True
        rtf.margin_left = rtf.margin_right = rtf.margin_top = rtf.margin_bottom = 0
        add_rich_paragraph(rtf, desc, first=True, size_pt=font_size, color=INK, line_spacing=1.35, space_after_pt=0)

        cur_y += row_h + 0.16
        if idx < len(rows) - 1:
            add_line_rule(slide, 0.95, cur_y, 11.43, height_pt=0.5, color=LIGHT_RULE)
            cur_y += 0.16

    set_notes(slide, notes)
    return slide


def add_clean_list_slide(
    prs,
    slide_idx,
    kicker,
    title,
    items,
    lead_text=None,
    numbered=False,
    font_size=18,
    line_spacing=1.38,
    space_after=16,
    notes="",
):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_white(slide)
    remove_placeholders(slide)
    add_header(slide, kicker, title, slide_idx)

    body = slide.shapes.add_textbox(Inches(0.95), Inches(1.72), Inches(11.05), Inches(5.15))
    btf = body.text_frame
    btf.word_wrap = True
    btf.margin_left = btf.margin_right = btf.margin_top = btf.margin_bottom = 0
    btf.vertical_anchor = MSO_ANCHOR.TOP

    first_para = True
    if lead_text:
        add_rich_paragraph(
            btf,
            lead_text,
            first=True,
            size_pt=font_size - 0.5,
            color=SUB_INK,
            line_spacing=line_spacing,
            space_after_pt=space_after + 2,
        )
        first_para = False

    for idx, item in enumerate(items, 1):
        prefix = f"**{idx}.**  " if numbered else "—  "
        add_rich_paragraph(
            btf,
            prefix + item,
            first=first_para,
            size_pt=font_size,
            color=INK,
            line_spacing=line_spacing,
            space_after_pt=space_after,
            left_indent_in=0.38,
            hanging_in=0.38,
        )
        first_para = False

    set_notes(slide, notes)
    return slide


def add_proposition_conditions_slide(
    prs,
    slide_idx,
    kicker,
    title,
    headline,
    sub_text,
    cond_lead,
    conditions,
    notes="",
):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_white(slide)
    remove_placeholders(slide)
    add_header(slide, kicker, title, slide_idx)

    add_vert_rule(slide, 0.95, 1.78, 1.68, width_pt=3.0, color=BLACK)
    hb = slide.shapes.add_textbox(Inches(1.22), Inches(1.72), Inches(10.8), Inches(1.80))
    htf = hb.text_frame
    htf.word_wrap = True
    htf.margin_left = htf.margin_right = htf.margin_top = htf.margin_bottom = 0
    add_rich_paragraph(htf, f"**{headline}**", first=True, size_pt=22, color=BLACK, line_spacing=1.35, space_after_pt=10)
    add_rich_paragraph(htf, sub_text, first=False, size_pt=16.8, color=SUB_INK, line_spacing=1.36, space_after_pt=0)

    add_line_rule(slide, 0.95, 3.74, 11.43, height_pt=0.5, color=RULE_GRAY)

    cb = slide.shapes.add_textbox(Inches(0.95), Inches(3.98), Inches(11.05), Inches(2.90))
    ctf = cb.text_frame
    ctf.word_wrap = True
    ctf.margin_left = ctf.margin_right = ctf.margin_top = ctf.margin_bottom = 0
    add_rich_paragraph(ctf, cond_lead, first=True, size_pt=17.5, color=INK, line_spacing=1.36, space_after_pt=14)
    for idx, cond in enumerate(conditions, 1):
        add_rich_paragraph(
            ctf,
            f"**{idx}.**  {cond}",
            first=False,
            size_pt=18,
            color=BLACK,
            line_spacing=1.36,
            space_after_pt=12,
            left_indent_in=0.38,
            hanging_in=0.38,
        )

    set_notes(slide, notes)
    return slide


def add_two_col_slide(
    prs,
    slide_idx,
    kicker,
    title,
    lead_text,
    left_heading,
    left_items,
    right_heading,
    right_items,
    font_size=17,
    notes="",
):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_white(slide)
    remove_placeholders(slide)
    add_header(slide, kicker, title, slide_idx)

    col_top = 1.75
    if lead_text:
        lead_h = estimate_box_height_in(lead_text, 11.2, 17, line_spacing=1.36) + 0.14
        lb = slide.shapes.add_textbox(Inches(0.95), Inches(1.68), Inches(11.2), Inches(lead_h))
        ltf = lb.text_frame
        ltf.word_wrap = True
        ltf.margin_left = ltf.margin_right = ltf.margin_top = ltf.margin_bottom = 0
        add_rich_paragraph(ltf, lead_text, first=True, size_pt=17, color=SUB_INK, line_spacing=1.36, space_after_pt=4)
        col_top = 1.68 + lead_h + 0.26

    col_h = 6.82 - col_top
    add_vert_rule(slide, 6.66, col_top, col_h - 0.15, width_pt=0.75, color=RULE_GRAY)

    for x_left, heading, col_items in (
        (0.95, left_heading, left_items),
        (6.96, right_heading, right_items),
    ):
        add_line_rule(slide, x_left, col_top, 1.3, height_pt=1.75, color=BLACK)
        tb = slide.shapes.add_textbox(Inches(x_left), Inches(col_top + 0.14), Inches(5.35), Inches(col_h - 0.15))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        add_rich_paragraph(
            tf,
            f"**{heading}**",
            first=True,
            size_pt=font_size + 2,
            color=BLACK,
            line_spacing=1.3,
            space_after_pt=14,
        )
        for item in col_items:
            add_rich_paragraph(
                tf,
                "—  " + item,
                first=False,
                size_pt=font_size,
                color=INK,
                line_spacing=1.38,
                space_after_pt=13,
                left_indent_in=0.34,
                hanging_in=0.34,
            )

    set_notes(slide, notes)
    return slide


def add_three_col_slide(
    prs,
    slide_idx,
    kicker,
    title,
    columns,
    font_size=15.5,
    notes="",
):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_white(slide)
    remove_placeholders(slide)
    add_header(slide, kicker, title, slide_idx)

    col_top = 1.78
    col_w = 3.52
    gap = 0.435
    col_h = 5.05

    for idx, (period, heading, items) in enumerate(columns):
        x_left = 0.95 + idx * (col_w + gap)
        add_line_rule(slide, x_left, col_top, 1.1, height_pt=1.75, color=BLACK)

        tb = slide.shapes.add_textbox(Inches(x_left), Inches(col_top + 0.14), Inches(col_w), Inches(col_h))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        add_rich_paragraph(tf, f"**{period}**", first=True, size_pt=13.5, color=MUTED, line_spacing=1.2, space_after_pt=3)
        add_rich_paragraph(tf, f"**{heading}**", first=False, size_pt=18, color=BLACK, line_spacing=1.28, space_after_pt=14)
        for item in items:
            add_rich_paragraph(
                tf,
                "—  " + item,
                first=False,
                size_pt=font_size,
                color=INK,
                line_spacing=1.35,
                space_after_pt=11,
                left_indent_in=0.28,
                hanging_in=0.28,
            )

        if idx < 2:
            sep_x = x_left + col_w + gap / 2.0
            add_vert_rule(slide, sep_x, col_top, col_h - 0.15, width_pt=0.5, color=LIGHT_RULE)

    set_notes(slide, notes)
    return slide


def build_deck(out_path):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # P01 封面
    add_cover_slide(
        prs,
        "卢德运动与新卢德主义",
        "1811 — 2026",
        notes=(
            "卢德运动，是发生于 1811 至 1817 年间、英格兰中部与北部地区的一场以砸毁机器为标志的历史事件，“卢德主义”的说法便由此衍生。按照词典的常见释义，这个词常用来指代怀旧、田园式的观念，或者泛指各种反对新技术的行动。\n\n"
            "2026 年的今天，人工智能正把人们卷入新一轮剧烈的技术变动，不少人称之为“第四次工业革命”。在这个节点回顾卢德运动和卢德主义，究竟有什么意义？如果借卢德主义者的视角反过来看两百年的技术进步史，我们又能看到什么？要回答这些问题，势必得重新走入当年那批手工业者的世界，理解他们的生活与劳动，追溯他们的动机与行动。\n\n"
            "但在此之前，不妨先从现代人的角度，谈一谈“卢德主义”这个已经写进词典的词在两百年里的语境变化。"
        ),
    )

    # ==================== 第一部分 ====================
    k1 = "一 · 两百年的词史"

    # P02
    add_section_slide(
        prs,
        2,
        "一、两百年的词史",
        "“卢德”怎样一路走到今天",
    )

    # P03 时间轴列表
    add_timeline_slide(
        prs,
        3,
        k1,
        "两百年里“卢德主义”的语境变化",
        [
            (
                "19 世纪上半叶",
                "报刊和官员或指责手工业者固守旧技术、攻击私人财产，或视之为被饥饿驱使的暴徒；整个 19 世纪，农业工人砸毁脱粒机、北方工人拔炉塞罢工都被冠以卢德主义之名。",
            ),
            (
                "19 世纪末—20 世纪初",
                "一方面在激进劳工传统中被采纳为正式策略（如法国工团主义者埃米尔·普热讨论怠工与破坏）；另一方面同时遭到主流社会主义政党与熟练技工改良工会的约束。",
            ),
            (
                "二战以后",
                "C. P. 斯诺在 1959 年剑桥演讲《两种文化与科学革命》中把人文知识分子称为“天生的卢德分子”；核能、化工扩张下“新卢德主义”出现；1960 年代意大利工人主义提出“拒绝工作”，重新强调工业破坏的策略意义。",
            ),
            (
                "1990 年代以来",
                "经历明显的概念泛化，从工作场所抗争滑向回归田园生活、戒断社交媒体、倡导“数字排毒”，把抽象科技当作靶子。",
            ),
            (
                "近年",
                "人工智能冲击转向白领阶层和知识劳动者，新的卢德式抗议再次回到工作场所，并被不少当代参与者主动认领。",
            ),
        ],
        font_size=15.8,
        notes=(
            "19 世纪上半叶的英格兰，这个词常被当时的报刊和官员用来批评手工业者的骚乱：有些声音指责这些手工业者固守旧技术，为了一己私利攻击厂主和资本家的私人财产；有些则认为这些人不过是被饥饿驱使的暴徒，毁坏机器只是盲目暴力的一个缩影。后来的整个 19 世纪，在英国两轮工业化浪潮的无数工人运动中，砸毁机器的行为都被单独注目，无论是农业工人砸毁脱粒机的暴动，还是北方工人的拔炉塞罢工，都被冠以卢德主义之名。\n\n"
            "到了 19 世纪末和 20 世纪初，随着世界范围内工会运动和社会主义运动的兴起，毁坏机器的命运开始分化。一方面，它在激进劳工传统中被采纳为正式可用的策略——比如法国工团主义者埃米尔·普热就详细讨论过如何在工厂里通过怠工和破坏达成运动目标；另一方面，它也同时遭到了来自左右两边的约束。在左边，主流社会主义政党遵从无产阶级应当掌握先进生产力的理论模型，并不提倡草根工人自发的毁机行为，而是主张在工作场所争取劳动权利，乃至进一步夺取生产支配权与国家政权；尤其当社会主义者真正背负起国民经济、产业组织和外部危机等多重压力时，工人自下而上的破坏行动往往被压制下去——这一系列做法在具体历史处境中的合理性与紧迫性有待具体讨论，我们先继续往下看。在右边，讲究体面的熟练技工工会与实用主义改良派领导层强调劳资合作、工作伦理与职业秩序，希望压制产业中的对抗，同样反对工人毁坏机器、抵触技术进步。\n\n"
            "二战以后，冷战竞赛与新一轮技术扩张带来了更多关于技术与人类关系的争论。英国物理学家出身的作家兼技术官僚 C. P. 斯诺在 1959 年剑桥演讲《两种文化与科学革命》中，把人文知识分子称为“天生的卢德分子”，批评他们既不愿理解技术、更不愿接纳工业化，并断言穷人只要有机会，就会“以工厂所能接纳的最快速度，从土地上走向了工厂”。几乎同时，面对核能、化工、生物技术的无序扩张，“新卢德主义”思潮开始出现，主张通过抵制技术、保卫规范来调节技术与人的关系。而在战后发达国家工人运动普遍走入法律和劳资协调框架的背景下，少数绕开正规工会的自发行动反而显得格外突出——其中最具代表性的是 1960 年代的意大利工人主义：战后高速工业化把大量南方农业青年卷入北方大厂，他们在与原有工会力量和成熟产业工人的碰撞中激发出极强的斗争性，提出了“拒绝工作”的口号，重新强调工业破坏对工人运动的策略意义。\n\n"
            "1990 年代以来，随着各种“技术反思”思潮普及，新卢德主义经历了一次明显的概念泛化，从指向工作场所技术扩散的劳动者抗争，滑向了回归田园生活、戒断社交媒体、倡导“数字排毒”等宽泛议程。这一次“卢德”虽然常常成了褒义词，但这种把抽象科技当作靶子的理解，与 1811 年卢德运动参与者对技术的理解有着根本不同。直到近几年，人工智能的冲击对象不再局限于传统工业无产阶级，而是转向了更广泛的白领阶层和知识劳动者，新的卢德式抗议才再次回到工作场所，甚至被不少当代参与者主动认领。"
        ),
    )

    # P04 编号分点
    add_clean_list_slide(
        prs,
        4,
        k1,
        "以“卢德”之名展开的行动背后",
        [
            "人类共同体面对技术冲击时，推动技术的公共监管、合理社会化与民主化，要求掌握技术的人或集团承担责任。",
            "掌握生产资料的有产者主导的技术扩张，不断试图通过学习、替代、重构人类劳动及其社会条件，向广大的不掌握生产资料、出卖自身劳动、在工作场所缺少制度性权力的社会阶层发起进攻。后一个阶层，被我们马克思主义者称为“**无产阶级**”。有产者试图借这种攻势压低收入、打击团结、制造阶级同意、驯化阶级意识；无产阶级不得不一次次尝试重新团结起来。",
        ],
        lead_text="回顾这个词两百年的流变，背后始终有两个方面的意识在分别起作用：",
        numbered=True,
        font_size=19,
        line_spacing=1.45,
        space_after=22,
        notes=(
            "回顾这个词两百年的流变，几乎就是回顾了一遍现代技术与反技术的历史。在以“卢德”之名展开的行动背后，始终有两个方面的意识在分别起作用：一方面是人类共同体面对技术冲击时，推动技术的公共监管、合理社会化与民主化，要求掌握技术的人或集团承担责任；另一方面，则是掌握生产资料的有产者主导的技术扩张，不断试图通过学习、替代、重构人类劳动及其社会条件，向广大的不掌握生产资料、出卖自身劳动、在工作场所缺少制度性权力的社会阶层发起进攻。后一个阶层，被我们马克思主义者称为“无产阶级”。有产者试图借这种攻势压低无产阶级的收入、打击无产阶级的团结、制造阶级同意、驯化阶级意识；无产阶级面对资产阶级通过技术发起的攻势，不得不一次次尝试重新团结起来。"
        ),
    )

    # P05 原文文字墙（追问页）
    add_text_wall_slide(
        prs,
        5,
        k1,
        "回到 19 世纪初的英格兰之前",
        [
            "顺着这个逻辑，我们很容易想象卢德运动正是这种阶级反抗的最早尝试。但问题是，卢德运动真的有这么简单吗？",
            "有没有可能，这只是在用 **19 世纪下半叶到 20 世纪初成型的阶级政治图景**，去想象一场 19 世纪初手工业者的骚乱？卢德运动和后来的“阶级—技术”议程究竟有什么区别？它是这种议程的直接先祖吗？还是说在历史进程中，卢德运动身上的一些特质消失了，或者说被压制了？",
            "如果是这样，这些特质对我们今天重新思考人与技术的关系、社会与技术的关系、无产阶级与技术的关系，又有什么额外的启发？",
            "**让我们回到 19 世纪初的英格兰。**",
        ],
        font_size=19,
        line_spacing=1.45,
        space_after=16,
        notes=(
            "顺着这个逻辑，我们很容易想象卢德运动正是这种阶级反抗的最早尝试。但问题是，卢德运动真的有这么简单吗？有没有可能，这只是在用 19 世纪下半叶到 20 世纪初成型的阶级政治图景，去想象一场 19 世纪初手工业者的骚乱？卢德运动和后来的“阶级—技术”议程究竟有什么区别？它是这种议程的直接先祖吗？还是说在历史进程中，卢德运动身上的一些特质消失了，或者说被压制了？如果是这样，这些特质对我们今天重新思考人与技术的关系、社会与技术的关系、无产阶级与技术的关系，又有什么额外的启发？\n\n让我们回到 19 世纪初的英格兰。"
        ),
    )

    # ==================== 第二部分 ====================
    k2 = "二 · 1811 年的英格兰"

    # P06
    add_section_slide(
        prs,
        6,
        "二、1811 年的英格兰",
        "工匠的世界与三个现场",
    )

    # P07 短句分点
    add_clean_list_slide(
        prs,
        7,
        k2,
        "骚动爆发前的英格兰：生产与生计",
        [
            "外作制与工厂制长期并存：绝大多数纺织人口仍分散在家庭作坊和乡村小屋按件取酬，集中工厂尚在扩张途中",
            "长达二十余年的拿破仑战争：大陆封锁、对美贸易禁令与连续歉收让出口震荡、粮价飞涨，技术变动与生存危机绑在一起",
            "半乡村化的混合生计：议会圈地往往隔十到二十年慢慢断掉公地副业退路；家庭作坊内部维系着父权制与家长制秩序",
            "正处在被无产阶级化边缘的熟练手工业者：最看重延续自都铎时代的**七年学徒制与行业行规**——既抵御雇主无限压价，客观上也把妇女、儿童与非熟练劳动者挡在门外",
            "工匠反对的不是新发明或抽象技术进步，而是雇主借机器偷工减料、打破行规、拆解工序（1779 年兰开夏：砸毁 24 锭以上工厂大珍妮机，保留 24 锭以下家用小珍妮机）",
        ],
        font_size=16.8,
        line_spacing=1.36,
        space_after=13,
        notes=(
            "1811 年的英格兰中部与北部，外作制与工厂制长期并存：绝大多数纺织人口仍分散在家庭作坊和乡村小屋里，向商人领原料、交成品、按件取酬；集中厂房、统一动力和钟点规训的工厂还在扩张途中。而这一切又笼罩在长达二十余年的拿破仑战争之下。大陆封锁、对美贸易禁令与连续歉收让出口市场剧烈震荡、粮价飞涨，军工订单与战时征召、退伍潮不断搅动劳动力供给。当时的技术变动从一开始就和战争带来的生存危机绑在一起。\n\n"
            "在这样的环境里，大批纺织工匠过着半乡村化的混合生计：一边在家织袜或织布，一边依靠村庄公地拾柴、放牧、种点口粮补贴家用。18 世纪末以来持续推进的议会圈地运动，通常不会在圈地当年就引发暴动，中间往往隔着十到二十年；但它慢慢断掉了乡村家庭的副业退路，把他们困在日益拥挤、工价不断下滑的纺织计件活里。家庭作坊内部则维系着稳固的父权制与家长制秩序，手艺师傅既是生产的带头人，也是家庭与学徒的权威。这套传统秩序既有保守压抑的一面，也是当时底层社会日常伦理的重要依托。\n\n"
            "所以，后来砸毁机器的卢德派并不是社会最底层的无技能杂役，而是正处在被无产阶级化边缘的熟练手工业者。在当时的纺织业里，手艺师傅、帮工、家庭外作工和小雇主之间的界线还在剧烈滑动，同一行业内不同工种的议价能力也相差悬殊。熟练工匠最看重的防线，是对劳动力市场的规制——尤其是延续自都铎时代的七年学徒制与行业行规。这套规矩既用来控制入行人数、维持体面工价、抵御雇主无限压价，在客观上也把妇女、儿童和大量非熟练劳动者挡在了行会门外。这种既用来抵御资本、又用来排斥其他劳动者的双重性质，在此后一百年的英国工运史里还会反复浮现。\n\n"
            "在这种劳动秩序下，工匠反对的并不是新发明或抽象的技术进步，而是雇主借机器偷工减料、打破行规、拆解工序，夺走工匠对产品质量和生产过程的控制权。早在 1779 年，兰开夏工人就曾砸毁 24 锭以上的工厂大型珍妮纺纱机，却完好保留了 24 锭以下的家用小珍妮机。这和 1990 年代以后泛化的“新卢德主义”把抽象科技当作靶子，出发点完全不同。"
        ),
    )

    # P08 短句分点
    add_clean_list_slide(
        prs,
        8,
        k2,
        "合法渠道的关闭与“内德·卢德”",
        [
            "一头连着行会传统、皇家特许状与友爱社，另一头连着非国教主日学校的识字训练与托马斯·潘恩的激进平等主张",
            "遇到劳资冲突通常先走合法途径（筹款诉讼、向议会请愿、申请治安官仲裁）；合法渠道接连走不通，才动用“以骚乱进行的集体谈判”",
            "当时尚无现代职业警察；1834 年《新济贫法》前，地方乡绅与治安官顾虑失业推高教区济贫税，对大厂主引进机器心存戒备",
            "**1799 与 1800 年通用《反结社法》**：有意识地砍掉治安官核定公道工资的仲裁条款，只保留个体雇佣合同与惩罚工人的刑事条款",
            "**1811 年“内德·卢德将军”**：源自莱斯特郡学徒砸机的民间传说，成为各地工人在不同处境下借用、呼应的共享旗号，并不存在全国统一的地下司令部",
        ],
        font_size=16.8,
        line_spacing=1.36,
        space_after=13,
        notes=(
            "在组织和政治经验上，这批工匠一头连着古老的行会传统、皇家特许状、行业俱乐部以及作为互助基石的友爱社（Friendly Societies），另一头连着正在兴起的平民公共文化：非国教礼拜会和主日学校给了下层工匠识字、读报和演说的训练，托马斯·潘恩等激进思想家的平等主张也在工匠中间广泛流传。遇到劳资冲突时，他们通常先走合法途径：筹款打官司、向议会递交请愿、申请治安官仲裁；只有合法渠道接连走不通，他们才会动用 18 世纪以来英国底层的老办法——埃里克·霍布斯鲍姆所说的“以骚乱进行的集体谈判”。\n\n"
            "到了 19 世纪头十年，这些合法渠道确实在接连关闭。当时的英国还没有现代职业警察，地方秩序依赖土地乡绅与治安官维持。在 1834 年《新济贫法》改革之前，机器造成大量失业会直接推高当地教区的济贫税，许多传统乡绅和治安官对大厂主引进机器其实心存戒备，统治阶级内部并非铁板一块。但威斯敏斯特的中央议会在战争财政压力下，已经开始强推自由放任——先是 1799 与 1800 年的通用《反结社法》。此前英国并非没有禁止工会的法令，但旧传统里隐含着一项对价：禁止工人结社的同时，由国家和治安官出面核定公道工资。1799—1800 年立法有意识地砍掉了工资仲裁条款，只保留个体雇佣合同，把传统的身份保护推向赤裸的个体契约，同时完整保留了惩罚工人的刑事条款。\n\n"
            "就在旧保护松动、战争危机压顶的 1811 年，“内德·卢德”这个名字传开了。据工匠间口耳相传，几十年前莱斯特郡曾有一名学徒叫内德·卢德，因不满师傅责罚，一怒之下砸了织袜机。1811 年后，这个民间传说被各地行动者加工成“内德·卢德将军”的名号。当时英国政府的密探和地方官一度惊恐地报告，英格兰中北部存在一个全国统一的地下反抗军司令部；实际上根本没有这样的中央指挥机构，“内德·卢德”只是各地工人在不同处境下借用、呼应的一个共享旗号。"
        ),
    )

    # P09 诺丁汉郡
    add_clean_list_slide(
        prs,
        9,
        k2,
        "诺丁汉郡（1811—1812）",
        [
            "织袜机原理早在 1589 年已出现，宽幅织袜机也已沿用几十年；抗议针对雇主用宽幅机织整匹布裁剪缝制成粗糙易破的**“剪裁袜”**低价倾销、压低工价、收取高额机租乃至以实物代薪",
            "部分核心针织村镇的友爱社把一部分会员会费拿去买下织袜机出租收租，当针织工抗议机租盘剥时，自己的互助社在财务上反而站到了对立面",
            "毁机高度集中在乡村：两轮高峰期记录的 **123 起**独立事件里，诺丁汉市区仅占 **13%**，近九成分布在周边小村镇（此前二十余年累计圈地 **8.4 万余英亩**）",
            "1811 年 3 月 11 日织袜工在诺丁汉集会，当晚前往邻村阿诺德，专门砸毁违规压价袜商名下六十余台织机，按行规付薪的雇主大多安然无恙",
        ],
        font_size=17.5,
        line_spacing=1.38,
        space_after=15,
        notes=(
            "1811 年 3 月，骚动最先在东米德兰兹的诺丁汉郡爆发。这里砸的并不是什么新机器：针织工使用的织袜机，原理早在 1589 年就已出现，遭到破坏的宽幅织袜机也已沿用了几十年。工人们抗议的，是雇主用宽幅机织出整匹针织布，再用剪刀剪开缝制成粗糙易破的“剪裁袜”低价倾销，同时压低计件工价、收取高额机租甚至以实物代薪。当时的乡村针织社区内部甚至出现了颇为拧巴的一幕：在诺丁汉郡几个核心针织村镇，原本作为工人互助组织的友爱社，竟把一部分会员会费拿去买下织袜机出租收租，结果当针织工抗议机租盘剥时，自己的互助社在财务上反而站到了对立面。\n\n"
            "诺丁汉的毁机也高度集中在乡村：两轮高峰期记录的 123 起独立事件里，发生在诺丁汉市区的只占 13%，近九成分布在周边小村镇——正是此前二十多年累计圈地八万四千多英亩、逐渐失去农副业退路的乡村针织工聚居地。多次交涉无果后，1811 年 3 月 11 日织袜工在诺丁汉集会，当晚前往邻村阿诺德，专门砸毁了违规压价袜商名下的六十余台织机，而按行规付薪的雇主大多安然无恙。"
        ),
    )

    # P10 纯原典引文墙：拉德福德宣言
    add_pure_quote_slide(
        prs,
        10,
        k2,
        "1812 年元旦《框架针织工宣言》",
        "“鉴于蒙上帝恩典的大不列颠、法兰西和爱尔兰先王查理二世颁赐的特许状，框架针织工获授权砸毁一切以欺诈手段制造劣质物品的织机与器械，并销毁由此制造的一切针织货物……我们框架针织工特此宣告前述法令（指 1788 年将毁机定为重罪的议会法案）在一切意图与目的上均属无效。”",
        "——《框架针织工宣言》（1812 年 1 月 1 日，诺丁汉拉德福德，落款“舍伍德森林，内德·卢德办公室”）",
        quote_size=21,
        notes=(
            "1812 年 1 月 1 日，一份落款“舍伍德森林，内德·卢德办公室”的《框架针织工宣言》贴上了拉德福德街头，刻意模仿王室令状的格式写道：（见屏幕引文）\n\n"
            "搬出 1663 年查理二世颁给框架针织工公司的皇家特许状，摆出的是一种“替行业执法”的姿态：违背规矩的是粗制滥造的雇主，工匠砸机则是在恢复行业秩序。"
        ),
    )

    # P11 双栏对照：约克郡西区
    add_two_col_slide(
        prs,
        11,
        k2,
        "约克郡西区（1812）",
        "呢绒剪绒工（总数三千至五千人，景气时周薪可达三十先令）面对水力起绒机与机械剪绒架的替代威胁，先依托跨区组织“布里夫协会”赴议会请愿诉讼整整十年，直到 **1809 年议会废除全套毛纺旧法**后，夜袭毁机才在 1812 年初集中爆发：",
        "利兹",
        [
            "布里夫协会力量强大",
            "雇主顾忌工会威慑，不敢贸然大规模引机",
            "1812 年几乎没有发生毁机暴力",
        ],
        "哈德斯菲尔德与斯彭谷地",
        [
            "作坊分散、正规工会薄弱，强硬厂主率先引机（赫克蒙德怀克教区 1812 年被迫四征高额济贫税）",
            "剪绒工依托小作坊和客栈聚会组建突击队夜袭毁机",
            "本行业成文法被废后，传单中虚构“诺丁汉卢德法庭”借用法权名义",
        ],
        font_size=16.5,
        notes=(
            "1812 年初，冲突向北延伸至毛纺业重镇约克郡西区。与诺丁汉不同，这里的呢绒剪绒工面对的是真正会淘汰自己手艺的新设备——水力起绒机和机械剪绒架。剪绒工总数不过三千至五千人，双手操作重达四五十磅的剪绒剪刀平整绒面，技术门槛极高，景气时周薪可达三十先令，手艺好坏足以决定成布两成的价值，行会意识与父权认同都很强（与此同时，机器带来的失业也让地方治安承受重压，约克郡赫克蒙德怀克教区在 1812 年一年内就被迫征收了四次高额济贫税）。\n\n"
            "面对新机器，剪绒工起初依托跨区组织“布里夫协会”走了整整十年的合法路线，在 1803 至 1806 年筹款上万英镑赴议会请愿诉讼，要求维持都铎时期的毛纺保护法。直到 1809 年议会废除全套毛纺旧法、彻底撤掉了合法屏障，夜袭毁机才在 1812 年初集中爆发。约克郡内部的地理分布很能说明组织强弱与暴力的关系：在布里夫协会力量强大的利兹，雇主顾忌工会威慑，不敢贸然大规模引机，利兹几乎没有发生毁机暴力；而在作坊分散、正规工会薄弱的哈德斯菲尔德与斯彭谷地，强硬厂主率先引机，剪绒工便依托小作坊和客栈聚会组建突击队，挥舞当地铁匠伊诺克·泰勒锻造的大铁锤，去砸同一家铁铺造出的剪绒机架。因为本行业的成文法已经被废，他们甚至在传单里虚构出一个“诺丁汉卢德法庭”来借用诺丁汉的法权名义。"
        ),
    )

    # P12 纯原典引文墙：约克郡传单
    add_pure_quote_slide(
        prs,
        12,
        k2,
        "1812 年约克郡传单《致棉织工及其他人士书》",
        "“即便你出于宽容，承认一个人所占有的一切都归他所有，你很快也会明白，他无权对其财产为所欲为——前提是不得伤害任何生灵。一旦能够证明他的行径有害于社会，那么社会便拥有毋庸置疑的权利，立即制止他卑劣的行径。”",
        "——《致棉织工及其他人士书》（1812 年，约克郡档案）",
        quote_size=21.5,
        notes=(
            "针对报刊指责他们侵犯私有财产，约克郡档案中保存的一份 1812 年传单《致棉织工及其他人士书》反驳道：（见屏幕引文）\n\n"
            "在 1812 年这批纺织工人眼里，问题在于资本家对生产工具不受约束的绝对支配权——只要机器的使用危害共同体生存，社会就有权介入制止。"
        ),
    )

    # P13 兰开夏郡
    add_clean_list_slide(
        prs,
        13,
        k2,
        "兰开夏郡（1812）",
        [
            "到 1813 年全英国蒸汽动力织机不过 **2,400 台**左右，棉业手织工仍有 **20 万人**；动力织机的直接替代威胁叠加战争封锁与连续歉收，1806 至 1820 年间英国棉纺业加权实际周薪几乎减半",
            "1812 年 4 月米德尔顿与西霍顿两场大规模动力织机厂攻防战，爆发在各地织工正式代表委员会分裂之后；地方邻里纽带把带着矿镐的煤矿工、帽匠和木匠拉进了同一现场",
            "缺乏古老行会传统的新兴棉纺区借用“内德·卢德”凝聚移民工人、矿工与改革派，甚至出现了“伊丽莎·卢德”这样的女性署名",
            "同年被捕的曼彻斯特青年工匠，起草的请愿书已经把**普选权、反常备军与最低工资、废除《反结社法》**写进了同一份文本",
        ],
        font_size=17.5,
        line_spacing=1.38,
        space_after=15,
        notes=(
            "第三个现场是西北部的兰开夏郡。按经济史估算，到 1813 年全英国的蒸汽动力织机不过两千四百台左右，而棉业手织工仍有二十万人。对 1812 年的兰开夏手织工来说，动力织机已经构成直接而紧迫的替代威胁，而眼前的生存绝境还叠加着拿破仑战争封锁、连续歉收与工资崩塌——1806 至 1820 年间，英国棉纺业加权实际周薪几乎减半。1812 年 4 月，米德尔顿和西霍顿两场大规模动力织机厂攻防战爆发，恰好发生在各地织工正式代表委员会因是否接受加薪而分裂之后；正式委员会虽然散了，地方邻里纽带却把带着矿镐的煤矿工、帽匠和木匠拉进了同一现场。在缺乏古老行会传统的新兴棉纺区，“内德·卢德”成了凝聚移民工人、矿工与改革派的外来符号，甚至出现了“伊丽莎·卢德”这样的女性署名；同年被捕的曼彻斯特青年工匠，起草的请愿书已经把普选权、反常备军与最低工资、废除《反结社法》写进了同一份文本。"
        ),
    )

    # P14 军事镇压与废除《工匠法》
    add_clean_list_slide(
        prs,
        14,
        k2,
        "1812—1817：军事镇压与废除《工匠法》",
        [
            "政府向北方调派上万名驻军；议会在 1812 年 3 月顶着诗人拜伦的反对通过《破坏织机法》将毁机定为死罪，1813 年初约克特别法庭绞决了 **17 人**",
            "议会在 **1813 至 1814 年分两步彻底废除了 1563 年伊丽莎白《工匠法》**——1813 年废除治安官核定工资条款，1814 年顶着全英工匠超过 **30 万人**的签名请愿，废除强制七年学徒期条款",
            "议会以贸易自由之名拆掉了保护工人的那一半，却把惩罚工人的**《主仆法》刑罚条款**（未完工擅自离职即构成刑事犯罪）完整保留下来，并在 1823 年进一步加重",
            "随着重兵压制、旧法废除及 1812 年夏对美贸易禁令撤销后经济暂时缓和，骚动逐渐回落；1814 至 1816 年东米德兰兹仍有复发，至 1817 年落幕",
        ],
        font_size=17.5,
        line_spacing=1.38,
        space_after=15,
        notes=(
            "面对三地动荡，英国政府动用了军事与立法的双重清算。一方面，尚无职业警察的政府向北方调派上万名驻军，议会在 1812 年 3 月顶着诗人拜伦的反对通过《破坏织机法》，将毁机定为死罪，1813 年初约克特别法庭绞决了 17 人。另一方面，议会在 1813 至 1814 年分两步彻底废除了 1563 年伊丽莎白《工匠法》——1813 年废除治安官核定工资条款，1814 年顶着全英各行业工匠超过三十万人的签名请愿，废除了强制七年学徒期条款。原本双向的《工匠法》既包含定薪与学徒保护，也包含惩罚工人的主仆纪律（未完工擅自离职即构成刑事犯罪）；议会以贸易自由之名拆掉了保护工人的那一半，却把惩罚工人的《主仆法》刑罚条款完整保留下来，并在 1823 年进一步加重。\n\n"
            "随着重兵压制、旧法废除，加上 1812 年夏对美贸易禁令撤销后经济暂时缓和，骚动逐渐回落；1814 至 1816 年东米德兰兹虽仍有复发，至 1817 年，经典意义上的卢德运动落幕。"
        ),
    )

    # P15 纯原典引文墙：汤普森
    add_pure_quote_slide(
        prs,
        15,
        k2,
        "1811—1813：汤普森笔下的分水岭",
        "“应当这样来看待卢德运动：它起于家长式立法消失的关头，起于把自由放任的政治经济学强加给工人、而不顾其愿望和心意的时刻。……这样我们应当把 1811 至 1813 这几年视为分水岭，它的水一股流回都铎时期，另一股则向前流，流向以后一百年的工厂立法。卢德派有几分像最后一批行会分子，但同时又有几分像最早进行鼓动而导致十小时工作日运动的人。”",
        "——E. P. 汤普森《英国工人阶级的形成》第十四章（1963）",
        quote_size=20,
        notes=(
            "E. P. 汤普森在《英国工人阶级的形成》第十四章中这样概括这一历史关口：（见屏幕引文）"
        ),
    )

    # ==================== 第三部分 ====================
    k3 = "三 · 卢德之后（1815—1889）"

    # P16 章节页（附本节两问）
    add_section_slide(
        prs,
        16,
        "三、卢德之后",
        "19 世纪英国工人阶级的分化与重组",
        questions=[
            "工人对生产技术的直接否决权，是怎么在制度上被剥离出去的？",
            "同样是高技能劳动者，为什么在不同时期会走出截然相反的政治方向？",
        ],
        notes=(
            "1817 年之后，英国工人阶级在随后七十多年里走过了一条极其曲折的道路。其中有两个问题直接关乎我们对后世工运与今天处境的理解：第一，工人对生产技术的直接否决权，是怎么在制度上被剥离出去的？第二，同样是高技能劳动者，为什么在不同时期会走出截然相反的政治方向？"
        ),
    )

    # P17 纯原典引文墙：蒂利
    add_pure_quote_slide(
        prs,
        17,
        k3,
        "国家权力集中与抗争转向",
        "“随着战争扩张、税收增加、军事动员、议会权力膨胀以及选举重要性上升……我们完全可以称之为抗争的‘全国化’与‘议会化’。议会和全国性官员成了远比 1750 年代更为显赫的诉求对象，抗争本身的节奏也因此越来越直接地紧贴政府的重大行动与议会辩论的节拍。”",
        "——查尔斯·蒂利《1758—1834 年大不列颠的民众抗争》（1995）",
        quote_size=20.5,
        notes=(
            "19 世纪前半叶英国民众抗争形态的转向，背后是国家权力结构的集中。查尔斯·蒂利对英国抗争史的研究指出，拿破仑战争时期的军事动员与财政汲取，把决定民生命运的权力从地方治安官迅速收拢到了中央议会：（见屏幕引文）\n\n"
            "当废除毛纺旧法、死刑法和废除《工匠法》全由威斯敏斯特拍板时，夜间砸毁本地某个雇主的织机已经扭转不了全国性的立法变更，工人抗争不可避免地转向跨郡联合、全国请愿与议会政治。"
        ),
    )

    # P18 原典引文墙：1824-1825 制度边界
    add_pure_quote_slide(
        prs,
        18,
        k3,
        "1824—1825 年划定的制度边界",
        "“工人在任何商业或制造业经营中企图篡夺控制权的做法——这种做法与出资并承担风险的雇主所必需的权威完全不相容。”",
        "——英国议会特别委员会报告（1825 年）",
        lead_text="1824 年议会废除《反结社法》后罢工涌现；1825 年议会通过修正案，将合法结社严格限制在**工资与工时**的协商范围内。1825 年议会特别委员会报告所斥责的正是：",
        quote_size=22,
        lead_size=17.5,
        notes=(
            "而在工会争取合法地位的过程中，一道关键的制度边界在 1824 至 1825 年划定了下来。1824 年议会废除《反结社法》后，各地罢工迅速涌现，随即引来船东与雇主集团的强烈反扑。1825 年议会通过修正案，将合法结社严格限制在工资与工时的协商范围内，其余行为重新适用普通法共谋罪和模糊的“骚扰阻挠”罪名。1825 年议会特别委员会报告写明了立法者的底线，它所斥责的正是：（见屏幕引文）\n\n"
            "现代工业关系的基本格局就此成型：工会被允许坐下来谈工资和工时，至于引进什么机器、怎样切分工序、如何组织生产，则被划为雇主专属的经营管理权。"
        ),
    )

    # P19 原典引文墙：李嘉图与马克思
    add_pure_quote_slide(
        prs,
        19,
        k3,
        "李嘉图《论机器》与马克思《资本论》",
        "“可以写出整整一部历史，说明 1830 年以来的许多发明，都只是作为资本对付工人暴动的武器而出现的。”",
        "——卡尔·马克思《资本论》第一卷第十三章（1867）",
        lead_text="大卫·李嘉图在目睹手织工工资崩塌和 1819 年彼得卢惨案后，于 1821 年《政治经济学及赋税原理》第三版专门增写《论机器》一章，罕见地修正早年看法，承认机器替代人力常常会损害劳动阶级的利益。",
        quote_size=22,
        lead_size=17.5,
        notes=(
            "古典政治经济学代表人物大卫·李嘉图在目睹手织工工资崩塌和 1819 年彼得卢惨案后，于 1821 年《政治经济学及赋税原理》第三版专门增写《论机器》一章，罕见地修正早年看法，承认机器替代人力常常会损害劳动阶级的利益。马克思在 1867 年《资本论》第一卷第十三章中说得更直白：（见屏幕引文）\n\n"
            "尽管如此，随着现代工运沿着 1825 年划定的合法轨道逐步定型，一种默认技术创新本身不受质疑的进步观，还是同时影响了资本阵营与相当一部分社会主义左翼——这也正是第一部分提到的工运内部左右两翼共同约束毁机的制度背景。过去被叙述为不可逆转的经济规律，未来被许诺为终将惠及全社会的进步，无产阶级在工作现场直接质疑具体技术的空间，就这样被一步步挤掉了。"
        ),
    )

    # P20 三栏对照：三次分化与重组
    add_three_col_slide(
        prs,
        20,
        k3,
        "1815—1889：英国工人阶级的三次分化与重组",
        [
            (
                "1815 — 1842",
                "激进工匠与宪章运动",
                [
                    "旧行会保护已被废除，1832 年《改革法案》纳入工业中等阶级却把工人挡在门外",
                    "鞋匠哈代、裁缝普雷斯、织袜工亨森等熟练工匠成为跨行业全国动员中坚",
                    "**普选权**并不是温和的自由主义启蒙，而是试图借“一人一票”实现跨行业联合乃至夺取政权的政治尝试",
                    "1842 年北方“拔锅炉塞大罢工”：工资罢工与人民宪章政治诉求合流",
                ],
            ),
            (
                "1850 — 1860s",
                "新模范工会与“工人贵族”",
                [
                    "维多利亚中期世界工业垄断与殖民扩张带来厚利，体制向顶层熟练技工让渡局部利益",
                    "1851 年机械工联合会（ASE）：接受机器生产，靠高额会费、严控学徒名额与互助金摆脱“饥饿驱动”，稳定存续",
                    "抵御资本的组织能力同时用来维持行业门槛，把非熟练工与女性挡在门外；叠加英爱族群摩擦，形成强“团体意识”而缺“霸权意识”",
                ],
            ),
            (
                "1870 — 1880s",
                "新工会主义",
                [
                    "周期性经济萧条接连冲击英国，工业垄断优势松动",
                    "1888 年伦敦火柴女工罢工、1889 年伦敦码头工人与煤气工人大罢工",
                    "既没有独门手艺也没有学徒资历，靠卡住港口航运与城市燃气节点，以跨行业募捐声援建立不设传统手艺门槛的现代产业工会",
                ],
            ),
        ],
        font_size=14.8,
        notes=(
            "在 1825 年之后近七十年里，英国工人阶级也并没有沿着单一路径走向统一，而是在不同结构条件下经历了三次大的分化与重组。\n\n"
            "1815 到 1842 年间，英国激进政治的中坚依然不是最底层的工厂流水线工人，而是鞋匠托马斯·哈代、裁缝弗朗西斯·普雷斯、织袜工格雷弗纳·亨森这样的熟练工匠。他们识字、懂组织、熟悉公共辩论；促使他们跨出狭窄行业利益、投身普遍政治抗争的，是当时的国家与资本几乎堵死了所有局部妥协的出路——旧行会保护已被废除，1832 年《改革法案》把工业中等阶级纳入体制却把工人挡在门外，下层民众毫无选举权。在局部自救无门的情况下，他们吸收托马斯·潘恩以来的激进民主思想，建立起跨行业的全国政治动员网络——宪章运动。\n\n"
            "对当时的英国工人而言，宪章运动争取的普选权并不是一场温和的自由主义民主启蒙，而是工人阶级试图借“一人一票”实现跨行业联合乃至夺取政权的政治尝试。在早期马克思主义者和第一代社会民主主义者的判断里，既然无产阶级占人口多数，赢得普选权就意味着赢得政权的现实可能（直到世纪末伯恩施坦的时代，这一预设才发生动摇）。1842 年北方工业区爆发“拔锅炉塞大罢工”时，工人们不再挥舞大锤砸毁机器，而是拔掉蒸汽机锅炉塞放出热水，以较小的物理动作瘫痪全城工厂动力，直接把工资罢工与人民宪章的政治诉求合为一股。\n\n"
            "1848 年欧洲革命退潮后，宪章派走向瓦解，英国的外部与内部条件也发生了翻转。维多利亚中期的世界工业垄断与殖民扩张带来了厚利，体制开始有余地向顶层熟练技工让渡局部利益。1851 年成立的机械工联合会（ASE）等“新模范工会”接受了工厂制与机器生产的既成事实，不再挑战宏观政治与生产控制权，转而依靠每周一先令的高额会费、严格的学徒名额限制与健全的失业疾病互助金，垄断熟练技工供给。\n\n"
            "这套新组织极大增强了工会的抗风险能力，使工人组织摆脱了早期随粮价和商业危机大起大落的“饥饿驱动”，得以稳定存续。但它也把霍布斯鲍姆所说的“工人贵族”固定了下来，呈现出劳工史上一个绕不开的悖论：高技能劳动者用来抵御资本的组织能力，一旦放进有利的妥协环境里，同样可以用来维持行业门槛、把非熟练工与女性劳动者挡在门外。再加上同一时期雇主和报刊刻意放大英格兰本土工人与爱尔兰移民工人的族群摩擦（马克思在 1870 年的通信中指出，这正是英国工人阶级“虽有组织却在政治上无力”的症结），19 世纪中叶的英国工运形成了佩里·安德森所概括的局面：拥有极强的行业自卫能力（“团体意识”），却缺乏重塑整个社会秩序的政治抱负（“霸权意识”）。\n\n"
            "直到 1870—1880 年代，周期性经济萧条接连冲击英国，工业垄断优势松动，被新模范工会排斥在外的群体才重新打开局面。1888 年伦敦火柴女工罢工，以及次年伦敦码头工人与煤气工人大罢工，掀起了以非熟练工为主力的“新工会主义”。这批劳动者既没有独门手艺，也没有机械工的学徒资历，没法靠技术垄断谈判；他们靠的是卡住港口航运与城市燃气供应的运转节点，以跨行业的募捐和声援建立起不设传统手艺门槛的现代产业工会。"
        ),
    )

    # P21 核心命题与三个条件
    add_proposition_conditions_slide(
        prs,
        21,
        k3,
        "创造结构，与高技能群体分化的条件",
        "能动性只有通过创造结构来改变结构。",
        "从传统行会共同体、宪章派全国请愿网络、新模范工会职业互助体制，到新工会主义的跨行业节点动员，每一次实质性的推进，都在于创造出能够承接集体行动的新组织结构；每一种结构在打开新局面的同时也会划出新的边界。",
        "高技能群体在技术转型期究竟滑向封闭自保，还是向外连接更广泛的无产阶级，取决于三个具体条件：",
        [
            "局部妥协与个人退出的通道是否畅通",
            "存不存在能够贯通不同群体的共同政治议题",
            "有没有建立起相应的组织结构",
        ],
        notes=(
            "把这七八十年连起来看，同样是高技能劳动者，在 1811—1842 年能够成为激进政治的骨干，在 1850—1860 年代却收窄为保守自保的“工人贵族”；而当手艺壁垒变成障碍时，新的力量又在行业门槛之外重新组织起来。贯穿其中的规律其实很清楚：能动性只有通过创造结构来改变结构。从卢德派依托的传统行会共同体，到宪章派的全国请愿网络、新模范工会的职业互助体制，再到新工会主义的跨行业节点动员，每一次实质性的推进，都在于劳动者创造出了能够承接集体行动的新组织结构；同时，每一种被创造出来的结构，在打开新局面的同时也会划出新的边界。至于高技能群体在技术转型期究竟滑向封闭自保，还是向外连接更广泛的无产阶级，取决于三个非常具体的条件：局部妥协与个人退出的通道是否畅通、存不存在能够贯通不同群体的共同政治议题、以及有没有建立起相应的组织结构。"
        ),
    )

    # ==================== 第四部分 ====================
    k4 = "四 · 重返 2026"

    # P22 章节页
    add_section_slide(
        prs,
        22,
        "四、重返 2026",
        "AI 冲击、脑力劳动者的分化与当代困境",
    )

    # P23 平实看清 AI 此刻在改变什么
    add_clean_list_slide(
        prs,
        23,
        k4,
        "平实看清 AI 此刻在改变什么",
        [
            "复杂的后端系统开发、陈旧遗留代码维护与跨模块故障排查中，大模型离“全面取代熟练工程师”还很远，且受顶尖模型算力与推理开销的硬约束",
            "基础客服、初级编码、常规文案与商业翻译已大规模缩减：新技术不需要做得比熟练工更好，只要足够廉价、在管理层眼里“凑合能用”，就足以把原有的行业定价压下去（逻辑上与 1811 年诺丁汉“剪裁袜”一致）",
            "眼下最普遍改写的是企业的用人预期、招聘门槛与劳资议价筹码：高暴露行业资深员工在职存量暂稳，年轻从业者、应届新人的录用比例与外包率先显著收缩",
        ],
        font_size=18,
        line_spacing=1.42,
        space_after=18,
        notes=(
            "放到人工智能快速渗透的 2026 年，首先需要对当下技术变革的真实尺度做一点降温。在复杂的后端系统开发、陈旧遗留代码维护以及跨模块故障排查中，当前的大模型离“全面取代熟练工程师”其实还很远，生成结果依然粗糙，离不开有经验的工程师拆解问题、审核把关与兜底承担责任；何况还有硬性的成本约束——真正能处理复杂任务的顶尖模型，算力与推理开销并不便宜，远没有到在所有场景下都比雇人划算的地步。笼统宣称 AI 已经抹平了高技能岗位的专业门槛，并不符合事实。\n\n"
            "但另一面的冲击同样真实。在基础客服、初级编码、常规文案与商业翻译等环节，岗位缩减和替代已经大规模发生，而且往往伴随着明显的降质：今天许多企业的 AI 客服相当迟钝，用户体验明显变差，却照样顶掉了大量人工坐席。对此也有观点指出，新技术根本不需要做得比熟练工更好，只要足够廉价、在管理层眼里“凑合能用”，就足以把原有的行业定价压下去。这在逻辑上和 1811 年诺丁汉袜商推销粗糙易破的“剪裁袜”几乎完全一致——质量倒退并不妨碍资本用它把整个行业的工价压低。\n\n"
            "所以，AI 眼下最普遍改写的，首先还不是宏观生产率，而是企业的用人预期、招聘门槛与劳资议价筹码。商业媒体与咨询机构反复渲染“AI 即将取代数亿岗位”，客观上替企业管理层提供了现成的借口——裁员、冻招、压薪本是资方的财务决策，在舆论上却被包装成了不可抗拒的技术趋势。从目前已有的劳动力市场追踪数据看，冲击最先落在了招聘入口上：高暴露行业里资深员工的在职存量暂时稳固，年轻从业者与应届新人的录用比例却显著收缩，企业普遍倾向于靠少招新人、削减外包来消化成本压力。"
        ),
    )

    # P24 程序员与脑力劳动者的位置变化
    add_clean_list_slide(
        prs,
        24,
        k4,
        "程序员与脑力劳动者的位置变化",
        [
            "生成式 AI 普及之前，外卖网约车派单算法、物流仓秒级动作监控与后台管理系统早已推动骑手、分拣工与基层白领的去技能化；程序员因处在规则与工具编写的上游，像 19 世纪中叶旁观非熟练工被替代的熟练技工一样暂未受冲击",
            "过去二三十年行业扩张期带来**一种隐含的期许和承诺**：只要个人保持技术更新，市场上总能找到下一份甚至待遇更好的职位——顺畅的个人跳槽（“退出”）压倒了集体发声动力（退出、忍受、抗争）",
            "眼下许多中国程序员与白领正处在这种期许开始落空的阶段：退路还没有彻底断绝，但招聘市场已经变得扑朔迷离，“技术越发展、懂技术的人越稀缺值钱”的行业信念开始动摇",
        ],
        font_size=18,
        line_spacing=1.42,
        space_after=18,
        notes=(
            "在生成式 AI 普及之前，不少软件工程师习惯把自己的日常工作看作单纯解决效率问题的中性技术开发。可如果回顾过去十几年互联网与企业软件在现实中干了什么——外卖与网约车的派单压缩算法、大型物流仓的秒级动作监控、把基层文员和客服切碎成标准化脚本的后台管理系统——成千上万的骑手、分拣工与基层白领，早已处在软件系统推动的去技能化与严密规训之中。过去之所以觉得技术进步温和，很大程度上是因为作为规则与工具的编写者，程序员处在这套系统的上游，暂时没有被自己参与搭建的机器反过来改写处境，就像 19 世纪中叶旁观非熟练工被替代的熟练技工。\n\n"
            "支撑这种平静心态的，还有过去二三十年行业扩张期带来的一种隐含的期许和承诺：雇佣关系虽然缺乏长期保障、业务线随时可能裁撤，但只要个人保持技术更新，市场上总能找到下一份甚至待遇更好的职位。人在面对工作场所危机时，无非退出、忍受、抗争三条路；只要个人跳槽这条“退出”通道足够顺畅，个体化的跳槽就自然会压倒任何集体发声的动力。\n\n"
            "眼下许多中国程序员与白领正处在这种期许开始落空的阶段：退路还没有彻底断绝，但招聘市场已经变得扑朔迷离。当研发、设计、运营与客服同步收紧初级岗位，“技术越发展、懂技术的人越稀缺值钱”的行业信念开始动摇，高薪与体面职业的安全感也随之变薄。"
        ),
    )

    # P25 与 1811 年相比，今天的困难在哪里
    add_clean_list_slide(
        prs,
        25,
        k4,
        "与 1811 年相比，今天的困难在哪里",
        [
            "**控制与治理手段的悬殊**：1811 年英格兰尚无现代职业警察；当代社会既有外部完备的国家行政治理，每个大型企业内部本身也运转着细密的数字留痕、量化绩效指标、末位淘汰与同辈竞争机制。",
            "**空间、组织与认知方式上的隔绝**：不仅物理上分散于格子间与远程屏幕之后，脑力劳动的日常职能就是把复杂现实抽象为边界清晰的局部模型做优化——外包程序员、低薪数据标注员、平台骑手与上下游工人往往只表现为接口背后的参数、延迟指标或成本项，彼此互不可见。",
            "**既有制度与传统资源的匮乏**：2023 年美国编剧工会（WGA）罢工倚仗影视工业延续近百年的工会架构与准入壁垒，并不是可简单平移的本土经验；新兴技术与白领行业雇佣高度短期化、人员频繁流动，既无古老特许状与熟人社会，也缺少长期沉淀的行业组织。",
        ],
        lead_text="相似点主要在劳动位置：都不是最底层的体力杂役，对具体工作流程仍保留一定自主度，且同时撞上新技术渗透与宏观经济减速。但组织与行动的结构性障碍沉重得多：",
        numbered=True,
        font_size=16.5,
        line_spacing=1.35,
        space_after=13,
        notes=(
            "如果拿今天受冲击的白领、程序员去和 1811 年的卢德工匠做比较，两者的相似点主要在劳动位置上：他们都不是最底层的体力杂役，在弹性团队、项目制与创意协作中，对自己的具体工作流程仍保留着一定自主度，并且都同时撞上了新技术渗透与宏观经济减速的叠加期。\n\n"
            "但一旦涉及到如何组织与行动，当代脑力劳动者面对的结构性障碍要比两百年前沉重得多。\n\n"
            "首先是控制与治理手段的悬殊。1811 年的英格兰连现代职业警察制度都尚未建立，乡村与早期工场的日常监管相当粗疏；而在当代社会，不论是外部完备的国家行政治理，还是企业内部高度体系化的管理控制——细密的数字留痕、量化绩效指标、末位淘汰与同辈竞争机制——每个大型企业内部本身就运转着一套严密的治理机器。\n\n"
            "其次是空间、组织与认知方式上的隔绝。当年诺丁汉的针织工与约克郡的剪绒工能够带着学徒行动，前提是师傅、学徒与邻里生活在同一片街区和作坊里。今天的知识与技术劳动者不仅在物理上分散于格子间与远程屏幕之后，脑力劳动本身的工作方式也在加深这种隔绝：工程师与白领的日常职能，就是把复杂的现实业务抽象成一个个边界清晰的局部模型或系统，再针对给定指标做优化。在这套职业视角里，处在模型边界之外的庞大劳动群体——外包程序员、低薪数据标注员、平台骑手、上下游制造与物流工人——往往只表现为接口背后的一串参数、延迟指标或成本项，彼此在空间、组织归属和日常语言上互不可见。\n\n"
            "最后是既有制度与传统资源的匮乏。人们常拿来举例的 2023 年美国编剧工会（WGA）罢工，之所以能把限制 AI 署名、禁止借 AI 压低稿酬以及训练数据追责写进集体合同，倚仗的是美国影视工业延续近百年的工会架构与行业准入壁垒，并不是一个可以简单平移的本土经验。而在雇佣高度短期化、人员频繁流动的新兴技术与白领行业里，既不存在 1811 年工匠能够援引的古老特许状与世代聚居的熟人社会，也缺少长期沉淀的行业组织；偶有援引《劳动法》的线上声援或局部维权，往往随着人员流动迅速消散，很难留存为稳定的组织形态。"
        ),
    )

    # P26 双栏对照：脑力劳动者内部的分化
    add_two_col_slide(
        prs,
        26,
        k4,
        "脑力劳动者内部的分化",
        "放回英国“工人贵族”的比较视野里，不必停留在究竟会充当“带头人”还是“抱团自保”的猜测上——**这一群体内部本身就会发生剧烈分化**：",
        "少部分高阶从业者",
        [
            "掌握 AI 工具主导权、核心算力与业务决策权",
            "在缺乏跨阶层连结条件的情况下，大概率利用手头的技术优势加固自身壁垒，成为新一代封闭的“劳动者贵族”",
            "把降本压力转嫁给初级岗位、外包团队与底层数据劳工",
        ],
        "大批普通脑力劳动者",
        [
            "被挤出高薪圈层，发现跳槽退路越走越窄",
            "在反复的现实挤压中，被迫面对能否与其他劳动群体建立**“跨阶层、但不跨阶级”**的连结这一难题",
        ],
        font_size=17.5,
        notes=(
            "把这些约束放回前文英国“工人贵族”的比较视野里，我们就不必停留在非黑即白的猜测上——去争论今天的脑力劳动者究竟会充当跨阶层联合的带头人，还是会像 19 世纪 60 年代的新模范工会那样抱团自保。更符合历史经验的判断是，这一群体内部本身就会发生剧烈分化：在缺乏跨阶层连结条件的情况下，少部分掌握 AI 工具主导权、核心算力与业务决策权的高阶从业者，大概率会利用手头的技术优势加固自身壁垒，成为新一代封闭的“劳动者贵族”，把降本压力转嫁给初级岗位、外包团队与底层数据劳工；而另一大批被挤出高薪圈层、发现跳槽退路越走越窄的普通脑力劳动者，才会在反复的现实挤压中，被迫面对能否与其他劳动群体建立“跨阶层、但不跨阶级”的连结这一难题。"
        ),
    )

    # ==================== 第五部分 ====================
    k5 = "五 · 结语"

    # P27 章节页
    add_section_slide(
        prs,
        27,
        "五、结语",
        notes="两百年的卢德运动与英国无产阶级形成史，给不出针对 2026 年的现成药方，但它至少帮我们把两件底线性质的事实挑明了。",
    )

    # P28 两件事实
    add_clean_list_slide(
        prs,
        28,
        k5,
        "两百年历史挑明的两件事",
        [
            "**在更广泛的社会权力格局发生改变之前，很难想象无产阶级能够单独获得对技术的支配权。**\n一类指望科技巨头或雇主出于道德自觉主动研发所谓“以人为本的 AI”，另一类把结构性的工作场所问题退缩成个人戒断社交媒体、搞“数字排毒”——这两条路都绕开了生产资料与技术决定权归谁所有的问题。",
            "**能动性只有通过创造结构来改变结构。**\n一种消极等待全面危机降临、以为失业严重到一定程度分散个体就会自动觉醒团结，另一种满足于脱离现实土壤的口号与道德呼吁——历史已经反复证明，冲击本身并不会自动转化为力量；旧结构失灵之后，新结构从来不会自己长出来。",
        ],
        numbered=True,
        font_size=18.5,
        line_spacing=1.44,
        space_after=24,
        notes=(
            "第一件事是，在更广泛的社会权力格局发生改变之前，很难想象无产阶级能够单独获得对技术的支配权。这足以让我们对眼下流行的两类温和方案保持清醒：一类是指望科技巨头或雇主出于道德自觉，主动研发所谓“以人为本的 AI”；另一类是把结构性的工作场所问题退缩成个人生活方式选择，靠戒断社交媒体、搞“数字排毒”来寻求心理缓冲。这两条路都绕开了生产资料与技术决定权归谁所有的问题。\n\n"
            "第二件事是，能动性只有通过创造结构来改变结构。这同样排除了另外两种常见的幻觉：一种是消极等待某场全面危机降临，以为只要失业和挤压严重到一定程度，分散的个体就会自动觉醒并团结起来；另一种则是满足于脱离现实土壤的口号与道德呼吁。19 世纪英国工人的历史已经反复证明，冲击本身并不会自动转化为力量，每一次真正改变处境的尝试，靠的都是把零散的不满锻造成某种具体的组织结构；而旧结构失灵之后，新结构从来不会自己长出来。\n\n"
            "在普遍危机尚未真正改写全局、个人退路也还没有完全关闭的当下，现实中能做的事情无疑非常有限。不过回看历史，1811 年的工匠并不是在拿起铁锤的那一刻才突然具备组织能力的，在此前几十年里，主日学校的识字教育、友爱社的互助账目、小酒馆里的读报与传单讨论，已经先一步铺下了人与人之间的连结。"
        ),
    )

    # P29 原文文字墙（收束页）
    add_text_wall_slide(
        prs,
        29,
        k5,
        "摆在眼前的问题",
        [
            "放在今天这样一个高度原子化的过渡期里，值得留意的或许也只是一些很低限度的变化：在一轮轮裁员、工时争议、版权与训练数据纠纷过去之后，职场人留下的究竟只有各自散去后的沉默，还是能在单一公司的围墙之外，慢慢攒下一点可以复用的行业透明信息、互助经验与公共讨论？当技术精英的光环变淡、过去的职业安全感松动之后，那些最熟悉算法与系统内部逻辑的人，有没有可能走出封闭的职业小圈子，去看见并接触那些长期被挡在“系统模型之外”的劳动者？",
            "两百多年前，卢德运动在后来被现代工业体制压制掉的最宝贵的东西，并不是对机器的敌意，而是**拒绝把技术演进当成不容置疑的自然律**——机器如何引入、劳动如何组织、代价由谁承担，本就是可以公开争夺的政治与社会问题。当技术行业过去那段置身事外的时期逐渐结束，我们手里的专业知识与协作能力，究竟是用来把脚下的行业门槛垫得更高，还是用来参与搭建新的社会连结与结构，这个问题已经摆在眼前了。",
        ],
        font_size=18,
        line_spacing=1.44,
        space_after=20,
        notes=(
            "放在今天这样一个高度原子化的过渡期里，值得留意的或许也只是一些很低限度的变化：在一轮轮裁员、工时争议、版权与训练数据纠纷过去之后，职场人留下的究竟只有各自散去后的沉默，还是能在单一公司的围墙之外，慢慢攒下一点可以复用的行业透明信息、互助经验与公共讨论？当技术精英的光环变淡、过去的职业安全感松动之后，那些最熟悉算法与系统内部逻辑的人，有没有可能走出封闭的职业小圈子，去看见并接触那些长期被挡在“系统模型之外”的劳动者？\n\n"
            "两百多年前，卢德运动在后来被现代工业体制压制掉的最宝贵的东西，并不是对机器的敌意，而是拒绝把技术演进当成不容置疑的自然律——机器如何引入、劳动如何组织、代价由谁承担，本就是可以公开争夺的政治与社会问题。当技术行业过去那段置身事外的时期逐渐结束，我们手里的专业知识与协作能力，究竟是用来把脚下的行业门槛垫得更高，还是用来参与搭建新的社会连结与结构，这个问题已经摆在眼前了。"
        ),
    )

    prs.save(out_path)
    print(f"Saved {len(prs.slides)} slides to {out_path}")


if __name__ == "__main__":
    out_file = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "卢德运动与新卢德主义_v7_白底极简版.pptx",
    )
    build_deck(out_file)
