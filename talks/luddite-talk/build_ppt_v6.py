# -*- coding: utf-8 -*-
"""
生成《卢德运动与新卢德主义》白底黑字混排 PPT（基于 17_终版讲稿_v6.md）
规范：
- 白底黑字（#FFFFFF 背景 / #111111 正文 / #000000 标题与加粗 / #555555 副标题与辅助信息）
- 16:9 宽屏（13.333 x 7.5 in），Microsoft YaHei
- 版式节奏：保留核心叙事与一手文献“文字墙”，穿插清晰“分点排列”与少量“双栏对照”，无花哨卡片与装饰图标
"""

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
INK = RGBColor(0x14, 0x14, 0x14)
MUTED = RGBColor(0x59, 0x59, 0x59)
RULE_GRAY = RGBColor(0xD6, 0xD6, 0xD6)
QUOTE_BAR = RGBColor(0x26, 0x26, 0x26)
FONT_NAME = "Microsoft YaHei"


def set_slide_white(slide):
    bg = slide.background
    fill = bg.fill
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
    run.font.color.rgb = BLACK if bold and color == INK else color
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
    size_pt=17.5,
    color=INK,
    line_spacing=1.35,
    space_after_pt=12,
    left_indent_in=0.0,
    hanging_in=0.0,
):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    disable_bullet(p)
    p.alignment = PP_ALIGN.LEFT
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
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = notes_text


def add_header(slide, title):
    tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.42), Inches(11.73), Inches(0.78))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.BOTTOM
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = title
    style_run(r, size_pt=26, bold=True, color=BLACK)
    add_line_rule(slide, 0.8, 1.30, 11.73, height_pt=0.75, color=RULE_GRAY)


def add_cover_slide(prs, title, subtitle, notes=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_white(slide)
    remove_placeholders(slide)

    tb = slide.shapes.add_textbox(Inches(0.95), Inches(2.25), Inches(11.4), Inches(1.4))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = title
    style_run(r, size_pt=46, bold=True, color=BLACK)

    add_line_rule(slide, 0.95, 3.72, 2.4, height_pt=2.0, color=BLACK)

    sb = slide.shapes.add_textbox(Inches(0.95), Inches(3.98), Inches(11.4), Inches(1.0))
    stf = sb.text_frame
    stf.word_wrap = True
    stf.margin_left = stf.margin_right = stf.margin_top = stf.margin_bottom = 0
    sp = stf.paragraphs[0]
    sr = sp.add_run()
    sr.text = subtitle
    style_run(sr, size_pt=22, bold=False, color=MUTED)

    set_notes(slide, notes)
    return slide


def add_section_slide(prs, section_title, section_sub, notes=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_white(slide)
    remove_placeholders(slide)

    tb = slide.shapes.add_textbox(Inches(0.95), Inches(2.45), Inches(11.4), Inches(1.2))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = section_title
    style_run(r, size_pt=38, bold=True, color=BLACK)

    add_line_rule(slide, 0.95, 3.72, 1.8, height_pt=1.5, color=BLACK)

    sb = slide.shapes.add_textbox(Inches(0.95), Inches(3.95), Inches(11.4), Inches(1.0))
    stf = sb.text_frame
    stf.word_wrap = True
    stf.margin_left = stf.margin_right = stf.margin_top = stf.margin_bottom = 0
    sp = stf.paragraphs[0]
    sr = sp.add_run()
    sr.text = section_sub
    style_run(sr, size_pt=21, bold=False, color=MUTED)

    set_notes(slide, notes)
    return slide


def add_text_wall_slide(prs, title, paragraphs, font_size=18, line_spacing=1.38, space_after=14, notes=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_white(slide)
    remove_placeholders(slide)
    add_header(slide, title)

    body = slide.shapes.add_textbox(Inches(0.8), Inches(1.55), Inches(11.73), Inches(5.45))
    btf = body.text_frame
    btf.word_wrap = True
    btf.margin_left = btf.margin_right = btf.margin_top = btf.margin_bottom = 0
    btf.vertical_anchor = MSO_ANCHOR.TOP

    for i, item in enumerate(paragraphs):
        if isinstance(item, dict):
            add_rich_paragraph(
                btf,
                item["text"],
                first=(i == 0),
                size_pt=item.get("size", font_size),
                color=item.get("color", INK),
                line_spacing=item.get("line_spacing", line_spacing),
                space_after_pt=item.get("space_after", space_after),
                left_indent_in=item.get("indent", 0.0),
            )
        else:
            add_rich_paragraph(
                btf,
                item,
                first=(i == 0),
                size_pt=font_size,
                color=INK,
                line_spacing=line_spacing,
                space_after_pt=space_after,
            )
    set_notes(slide, notes)
    return slide


def add_quote_wall_slide(
    prs,
    title,
    lead_text,
    quote_text,
    quote_source,
    commentary_paragraphs,
    quote_size=18,
    body_size=17.5,
    quote_box_height=2.25,
    notes="",
):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_white(slide)
    remove_placeholders(slide)
    add_header(slide, title)

    cur_top = 1.52
    if lead_text:
        plain_lead = lead_text.replace("**", "")
        lead_h = 0.96 if len(plain_lead) > 42 else 0.62
        lb = slide.shapes.add_textbox(Inches(0.8), Inches(cur_top), Inches(11.73), Inches(lead_h))
        ltf = lb.text_frame
        ltf.word_wrap = True
        ltf.margin_left = ltf.margin_right = ltf.margin_top = ltf.margin_bottom = 0
        add_rich_paragraph(ltf, lead_text, first=True, size_pt=body_size, color=INK, line_spacing=1.34, space_after_pt=4)
        cur_top += lead_h + 0.14

    add_vert_rule(slide, 0.88, cur_top + 0.04, quote_box_height - 0.08, width_pt=2.5, color=QUOTE_BAR)
    qb = slide.shapes.add_textbox(Inches(1.12), Inches(cur_top), Inches(11.35), Inches(quote_box_height))
    qtf = qb.text_frame
    qtf.word_wrap = True
    qtf.margin_left = qtf.margin_right = qtf.margin_top = qtf.margin_bottom = 0
    add_rich_paragraph(qtf, quote_text, first=True, size_pt=quote_size, color=BLACK, line_spacing=1.38, space_after_pt=8)
    if quote_source:
        add_rich_paragraph(qtf, quote_source, first=False, size_pt=14.5, color=MUTED, line_spacing=1.2, space_after_pt=0)

    cur_top += quote_box_height + 0.22
    if commentary_paragraphs:
        cb = slide.shapes.add_textbox(Inches(0.8), Inches(cur_top), Inches(11.73), Inches(7.05 - cur_top))
        ctf = cb.text_frame
        ctf.word_wrap = True
        ctf.margin_left = ctf.margin_right = ctf.margin_top = ctf.margin_bottom = 0
        for i, para in enumerate(commentary_paragraphs):
            add_rich_paragraph(ctf, para, first=(i == 0), size_pt=body_size, color=INK, line_spacing=1.35, space_after_pt=10)

    set_notes(slide, notes)
    return slide


def add_bullet_slide(
    prs,
    title,
    items,
    lead_text=None,
    footer_text=None,
    font_size=17.5,
    line_spacing=1.34,
    space_after=13,
    numbered=False,
    notes="",
):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_white(slide)
    remove_placeholders(slide)
    add_header(slide, title)

    body = slide.shapes.add_textbox(Inches(0.8), Inches(1.55), Inches(11.73), Inches(5.45))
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
            size_pt=font_size,
            color=INK,
            line_spacing=line_spacing,
            space_after_pt=space_after + 2,
        )
        first_para = False

    for idx, item in enumerate(items, 1):
        prefix = f"**{idx}.**  " if numbered else "•  "
        add_rich_paragraph(
            btf,
            prefix + item,
            first=first_para,
            size_pt=font_size,
            color=INK,
            line_spacing=line_spacing,
            space_after_pt=space_after,
            left_indent_in=0.34,
            hanging_in=0.34,
        )
        first_para = False

    if footer_text:
        add_rich_paragraph(
            btf,
            footer_text,
            first=False,
            size_pt=font_size,
            color=INK,
            line_spacing=line_spacing,
            space_after_pt=6,
        )

    set_notes(slide, notes)
    return slide


def add_two_col_slide(
    prs,
    title,
    lead_text,
    left_heading,
    left_items,
    right_heading,
    right_items,
    font_size=16.5,
    line_spacing=1.32,
    space_after=11,
    notes="",
):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_white(slide)
    remove_placeholders(slide)
    add_header(slide, title)

    col_top = 1.55
    if lead_text:
        lb = slide.shapes.add_textbox(Inches(0.8), Inches(1.50), Inches(11.73), Inches(0.82))
        ltf = lb.text_frame
        ltf.word_wrap = True
        ltf.margin_left = ltf.margin_right = ltf.margin_top = ltf.margin_bottom = 0
        add_rich_paragraph(ltf, lead_text, first=True, size_pt=17, color=INK, line_spacing=1.32, space_after_pt=4)
        col_top = 2.42

    col_h = 6.95 - col_top
    add_vert_rule(slide, 6.66, col_top + 0.05, col_h - 0.1, width_pt=0.75, color=RULE_GRAY)

    for x_left, heading, col_items in (
        (0.80, left_heading, left_items),
        (6.92, right_heading, right_items),
    ):
        tb = slide.shapes.add_textbox(Inches(x_left), Inches(col_top), Inches(5.55), Inches(col_h))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        add_rich_paragraph(
            tf,
            f"**{heading}**",
            first=True,
            size_pt=font_size + 1.5,
            color=BLACK,
            line_spacing=1.25,
            space_after_pt=12,
        )
        for item in col_items:
            add_rich_paragraph(
                tf,
                "•  " + item,
                first=False,
                size_pt=font_size,
                color=INK,
                line_spacing=line_spacing,
                space_after_pt=space_after,
                left_indent_in=0.28,
                hanging_in=0.28,
            )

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
        "从 19 世纪英国工匠抗争到人工智能时代的阶级分化",
    )

    # ==================== 第一部分 ====================
    add_section_slide(
        prs,
        "一、两百年的词史",
        "“卢德”怎样一路走到今天",
    )

    # P03 文字墙
    add_text_wall_slide(
        prs,
        "词典里的“卢德”，与 2026 年的发问",
        [
            "卢德运动，是发生于 **1811 至 1817 年间、英格兰中部与北部地区**的一场以砸毁机器为标志的历史事件，“卢德主义”的说法便由此衍生。按照词典的常见释义，这个词常用来指代怀旧、田园式的观念，或者泛指各种反对新技术的行动。",
            "2026 年的今天，人工智能正把人们卷入新一轮剧烈的技术变动，不少人称之为“第四次工业革命”。在这个节点回顾卢德运动和卢德主义，究竟有什么意义？",
            "如果借卢德主义者的视角反过来看两百年的技术进步史，我们又能看到什么？要回答这些问题，势必得重新走入当年那批手工业者的世界，理解他们的生活与劳动，追溯他们的动机与行动。",
            "但在此之前，不妨先从现代人的角度，谈一谈“卢德主义”这个已经写进词典的词在两百年里的语境变化。",
        ],
        font_size=18.5,
        line_spacing=1.4,
        space_after=15,
    )

    # P04 分点排列
    add_bullet_slide(
        prs,
        "19 世纪至 20 世纪初：从官方污名到工运内部的分化",
        [
            "**19 世纪上半叶的治安污名**：报刊与官员或指责手工业者固守旧技、侵犯厂主私产，或将其描绘成饥饿驱使的盲目暴徒；整个 19 世纪，砸毁脱粒机或拔炉塞罢工等涉及机器的抗争都被冠以“卢德”之名。",
            "**激进劳工传统的策略化采纳**：19 世纪末至 20 世纪初，法国工团主义者埃米尔·普热等人在《怠工》中，将工厂内的怠工与破坏提炼为正式可用的斗争策略。",
            "**来自左翼政党的约束**：主流社会主义政党遵从无产阶级应当掌握先进生产力的理论模型，不提倡草根自发毁机，主张争取劳动权利乃至夺取生产支配权与国家政权；背负国民经济与外部危机压力时，自下而上的破坏往往被压制。",
            "**来自右翼工会的约束**：体面熟练技工工会与实用主义改良派领导层强调劳资合作、工作伦理与职业秩序，同样反对毁坏机器与抵触技术进步。",
        ],
        font_size=17,
        line_spacing=1.34,
        space_after=13,
    )

    # P05 文字墙
    add_text_wall_slide(
        prs,
        "二战之后：斯诺的“两种文化”与意大利工人主义",
        [
            "英国物理学家出身的作家兼技术官僚 **C. P. 斯诺**在 1959 年剑桥演讲《两种文化与科学革命》中，把人文知识分子称为**“天生的卢德分子”**，批评他们既不愿理解技术、更不愿接纳工业化，并断言穷人只要有机会，就会“以工厂所能接纳的最快速度，从土地上走向了工厂”。",
            "几乎同时，面对核能、化工、生物技术的无序扩张，“新卢德主义”思潮开始出现，主张通过抵制技术、保卫规范来调节技术与人的关系。",
            "而在战后发达国家工人运动普遍走入法律和劳资协调框架的背景下，少数绕开正规工会的自发行动反而格外突出——最具代表性的是 **1960 年代的意大利工人主义**：战后高速工业化把大量南方农业青年卷入北方大厂，在与原有工会力量和成熟产业工人的碰撞中激发出极强的斗争性，提出**“拒绝工作”**的口号，重新强调工业破坏对工人运动的策略意义。",
        ],
        font_size=18,
        line_spacing=1.38,
        space_after=15,
    )

    # P06 分点排列
    add_bullet_slide(
        prs,
        "1990 年代的泛化，与词史背后的两种意识",
        [
            "**1990 年代以来的概念泛化**：从工作场所抗争滑向回归田园、戒断社交媒体、“数字排毒”等宽泛议程；虽常成褒义词，但把抽象科技当作靶子，与 1811 年工匠对技术的理解根本不同。",
            "**AI 时代重回工作场所**：近年技术冲击从传统工业无产阶级转向白领与知识劳动者，新的卢德式抗议再次出现并被参与者主动认领。",
            "**意识之一（公共监管意识）**：人类共同体面对技术冲击，推动技术的公共监管、合理社会化与民主化，要求掌握技术的集团承担责任。",
            "**意识之二（阶级攻防意识）**：掌握生产资料的有产者借技术扩张学习、替代、重构人类劳动，向不掌握生产资料、缺乏制度性权力的**无产阶级**发起进攻（压低收入、打击团结、制造同意、驯化意识），迫使无产阶级一次次尝试重新团结。",
        ],
        font_size=16.8,
        line_spacing=1.33,
        space_after=12,
    )

    # P07 文字墙（追问页）
    add_text_wall_slide(
        prs,
        "回到 1811 年之前的一组追问",
        [
            "顺着这个逻辑，我们很容易想象卢德运动正是这种阶级反抗的最早尝试。但问题是，卢德运动真的有这么简单吗？",
            "有没有可能，这只是在用 **19 世纪下半叶到 20 世纪初成型的阶级政治图景**，去想象一场 19 世纪初手工业者的骚乱？",
            "卢德运动和后来的“阶级—技术”议程究竟有什么区别？它是这种议程的直接先祖吗？还是说在历史进程中，卢德运动身上的一些特质消失了，或者说被压制了？",
            "如果是这样，这些特质对我们今天重新思考人与技术的关系、社会与技术的关系、无产阶级与技术的关系，又有什么额外的启发？",
            "**让我们回到 19 世纪初的英格兰。**",
        ],
        font_size=19,
        line_spacing=1.4,
        space_after=14,
    )

    # ==================== 第二部分 ====================
    add_section_slide(
        prs,
        "二、1811 年的英格兰",
        "工匠的世界与三个现场",
    )

    # P09 分点排列
    add_bullet_slide(
        prs,
        "骚动爆发前的英格兰（一）：工业格局、战争与乡村生计",
        [
            "**外作制与工厂制长期并存**：绝大多数纺织人口仍分散在家庭作坊和乡村小屋里，向商人领料、按件取酬；集中厂房、统一动力和钟点规训的工厂仍在扩张途中。",
            "**拿破仑战争的宏观挤压**：长达二十余年的大陆封锁、对美贸易禁令与连续歉收造成出口剧烈震荡、粮价飞涨，军工订单与征召、退伍潮不断搅动劳动力供给，技术变动与生存危机绑在一起。",
            "**半乡村混合生计与圈地断路**：大批工匠一边在家织袜织布，一边靠村庄公地拾柴、放牧补贴家用；议会圈地往往滞后十到二十年才显现恶果，慢慢断掉副业退路，把家庭困在贬值的计件活里。",
            "**家庭作坊内的父权与家长制**：手艺师傅既是生产带头人，也是家庭与学徒的权威；这套秩序既有保守压抑的一面，也是当时底层社会日常伦理的重要依托。",
        ],
        font_size=17,
        line_spacing=1.34,
        space_after=13,
    )

    # P10 分点排列
    add_bullet_slide(
        prs,
        "骚动爆发前的英格兰（二）：劳动防线、技术态度与组织经验",
        [
            "**处在无产阶级化边缘的熟练工匠**：卢德派并不是社会最底层的无技能杂役；当时师傅、帮工、家庭外作工与小雇主界线滑动，同行业不同工种议价能力悬殊。",
            "**劳动力市场规制的双重性质**：延续自都铎时代的七年学徒制与行规，既用来控制入行人数、维持工价以抵御雇主压价，客观上也把妇女、儿童与非熟练劳动者挡在行会门外。",
            "**反抗具体应用方式，而非反发明**：工匠反对的是雇主借机器偷工减料、拆解工序、夺走质量与过程控制权（如 1779 年兰开夏砸毁 24 锭以上工厂大珍妮机，却保留 24 锭以下家用小珍妮机）。",
            "**传统网络与激进启蒙交织**：一头连着行会、特许状与友爱社，另一头连着非国教主日学校的识字训练与潘恩的平等思想；遇冲突先走诉讼、请愿、仲裁，走不通才动用“以骚乱进行的集体谈判”。",
        ],
        font_size=16.8,
        line_spacing=1.33,
        space_after=12,
    )

    # P11 文字墙
    add_text_wall_slide(
        prs,
        "国家的转向：关闭的合法渠道与“内德·卢德”旗号",
        [
            "当时的英国还没有现代职业警察，地方秩序依赖土地乡绅与治安官维持。在 1834 年《新济贫法》改革前，机器造成失业会直接推高本地教区济贫税，许多传统乡绅和治安官对大厂主引进机器心存戒备，统治阶级内部并非铁板一块。",
            "但中央议会在战争财政压力下已开始强推自由放任——先是 **1799 与 1800 年的通用《反结社法》**。旧传统里隐含着一项交换：禁止工人结社的同时，由国家和治安官出面核定公道工资。1799—1800 年立法有意识地砍掉了工资仲裁条款，只保留个体雇佣合同，把身份保护推向赤裸的个体契约，同时完整保留了惩罚工人的刑事条款。",
            "就在旧保护松动、战争危机压顶的 1811 年，**“内德·卢德”**的名字传开了：相传几十年前莱斯特郡学徒内德·卢德因不满师傅责罚怒砸织袜机，这一传说被各地行动者加工成“内德·卢德将军”。官方密探一度惊恐报告存在全国统一的地下司令部，实际上“内德·卢德”只是各地工人在不同处境下借用、呼应的共享旗号。",
        ],
        font_size=17.5,
        line_spacing=1.36,
        space_after=14,
    )

    # P12 分点排列
    add_bullet_slide(
        prs,
        "现场一 · 诺丁汉郡：“剪裁袜”、友爱社矛盾与乡村聚集",
        [
            "**旧机器的新用法**：织袜机原理 1589 年已出现，宽幅机也已沿用数十年；工人们反对的是雇主用宽幅机织整匹布、剪开缝制粗糙易破的**“剪裁袜”**低价倾销，同时压低工价、收高额机租乃至以物代薪。",
            "**友爱社的内在矛盾**：在诺丁汉郡几个核心针织村镇，原本作为工人互助组织的友爱社把部分会费拿去买下织袜机出租收租；当针织工抗议机租盘剥时，自己的互助社在财务上反而站到了对立面。",
            "**高度扎根乡村**：两轮高峰期 **123 起**独立毁机事件中，市区仅占 **13%**，近九成分布在周边小村镇——正是此前二十多年累计圈地八万四千多英亩、失去农副退路的针织工聚居地。",
            "**有选择的打击**：1811 年 3 月 11 日织袜工集会后前往阿诺德，专门砸毁违规压价袜商名下六十余台织机，按行规付薪的雇主大多安然无恙。",
        ],
        font_size=16.8,
        line_spacing=1.33,
        space_after=12,
    )

    # P13 原典引文墙
    add_quote_wall_slide(
        prs,
        "1812 年元旦拉德福德宣言：“替行业执法”的姿态",
        "1812 年 1 月 1 日，一份落款“舍伍德森林，内德·卢德办公室”的《框架针织工宣言》贴上拉德福德街头：",
        "“鉴于蒙上帝恩典的大不列颠、法兰西和爱尔兰先王查理二世颁赐的特许状，框架针织工获授权砸毁一切以欺诈手段制造劣质物品的织机与器械，并销毁由此制造的一切针织货物……我们框架针织工特此宣告前述法令（指 1788 年将毁机定为重罪的议会法案）在一切意图与目的上均属无效。”",
        "——《框架针织工宣言》（1812 年 1 月 1 日，诺丁汉拉德福德）",
        [
            "文书刻意模仿王室令状格式，搬出 **1663 年查理二世颁给框架针织工公司的皇家特许状**，摆出的是一种“替行业执法”的姿态：违背规矩的是粗制滥造的雇主，工匠砸机则是在恢复行业秩序。",
        ],
        quote_size=18,
        body_size=17.5,
        quote_box_height=1.82,
    )

    # P14 双栏对照
    add_two_col_slide(
        prs,
        "现场二 · 约克郡西区：替代性新机器与暴力地理",
        "呢绒剪绒工（三千至五千人）操作四五十磅剪绒剪刀，高薪、强行会与父权认同；先依托“布里夫协会”请愿诉讼十年，直到 **1809 年议会废除全套毛纺旧法**后夜袭才爆发（1812 年赫克蒙德怀克教区一年四征高额济贫税）：",
        "利兹｜正规工会集中区",
        [
            "“布里夫协会”组织力量强大，实行封闭工场管理。",
            "雇主顾忌工会威慑，不敢贸然大规模引进水力起绒机与剪绒机架。",
            "1812 年动荡期间，利兹几乎没有发生毁机暴力。",
        ],
        "哈德斯菲尔德与斯彭谷地｜分散作坊区",
        [
            "作坊分散、正规工会薄弱，强硬厂主率先大规模引机。",
            "依托小作坊与客栈秘密聚会组建突击队，用伊诺克铁铺锻造的大铁锤砸同一铁铺造出的剪绒机架。",
            "因本行业成文法被废，传单中甚至虚构“诺丁汉卢德法庭”借用法权名义。",
        ],
        font_size=16.5,
        line_spacing=1.34,
        space_after=12,
    )

    # P15 原典引文墙
    add_quote_wall_slide(
        prs,
        "1812 年约克郡传单：反对资本不受约束的支配权",
        "针对报刊指责他们侵犯私有财产，约克郡治安官档案中保存的 1812 年传单《致棉织工及其他人士书》反驳道：",
        "“即便你出于宽容，承认一个人所占有的一切都归他所有，你很快也会明白，他无权对其财产为所欲为——前提是不得伤害任何生灵。一旦能够证明他的行径有害于社会，那么社会便拥有毋庸置疑的权利，立即制止他卑劣的行径。”",
        "——《致棉织工及其他人士书》（1812 年，约克郡西区档案）",
        [
            "在 1812 年这批纺织工人眼里，问题在于**资本家对生产工具不受约束的绝对支配权**——只要机器的使用危害共同体生存，社会就有权介入制止。",
        ],
        quote_size=18.5,
        body_size=18,
        quote_box_height=1.78,
    )

    # P16 分点排列
    add_bullet_slide(
        prs,
        "现场三 · 兰开夏郡：战争危机、动力织机与跨工种合流",
        [
            "**迫近的机器威胁与眼前的生存绝境**：1813 年全英蒸汽动力织机约 **2,400 台**，棉业手织工仍有 **20 万人**；除动力织机的直接替代威胁外，战争封锁与歉收使 1806—1820 年棉纺业实际周薪几乎减半。",
            "**正式组织分裂后的邻里动员**：1812 年 4 月米德尔顿与西霍顿动力织机厂攻防战，发生在各地织工代表委员会分裂之后；地方邻里纽带把带着矿镐的煤矿工、帽匠与木匠拉进了同一现场。",
            "**外来符号的跨群体凝聚**：缺乏古老行会传统的新兴棉纺区借用“内德·卢德”凝聚移民工人、矿工与改革派，甚至出现**“伊丽莎·卢德”**等女性署名。",
            "**经济诉求与激进政治合流**：同年被捕的曼彻斯特青年工匠，在请愿书中已将普选权、反常备军与最低工资、废除《反结社法》写进同一份文本。",
        ],
        font_size=16.8,
        line_spacing=1.33,
        space_after=12,
    )

    # P17 分点排列
    add_bullet_slide(
        prs,
        "双重清算：重兵死刑与 1813—1814 年废除《工匠法》",
        [
            "**军事与死刑镇压**：政府向北方调派上万名驻军；1812 年 3 月议会顶着拜伦反对通过《破坏织机法》将毁机定为死罪，1813 年初约克特别法庭绞决 17 人。",
            "**立法的最终清算**：议会在 **1813—1814 年分两步废除 1563 年伊丽莎白《工匠法》**——1813 年废除治安官核定工资条款，1814 年无视全英工匠逾 **30 万人**签名请愿，废除强制七年学徒期条款。",
            "**极不对称的“贸易自由”**：议会拆掉了《工匠法》中保护工人的定薪与学徒规定，却把惩罚工人的**《主仆法》刑事处分**（未完工擅自离职即属犯罪）完整保留下来，并在 1823 年进一步加重。",
        ],
        footer_text="随着重兵压制、旧法废除及 1812 年夏对美禁令撤销后经济暂缓，运动在 1814—1816 年几度复发后，于 1817 年落幕。",
        font_size=17,
        line_spacing=1.35,
        space_after=13,
    )

    # P18 原典引文墙
    add_quote_wall_slide(
        prs,
        "1811—1813：汤普森笔下的历史分水岭",
        "E. P. 汤普森在《英国工人阶级的形成》第十四章中这样概括这一历史关口：",
        "“应当这样来看待卢德运动：它起于家长式立法消失的关头，起于把自由放任的政治经济学强加给工人、而不顾其愿望和心意的时刻。……这样我们应当把 1811 至 1813 这几年视为分水岭，它的水一股流回都铎时期，另一股则向前流，流向以后一百年的工厂立法。卢德派有几分像最后一批行会分子，但同时又有几分像最早进行鼓动而导致十小时工作日运动的人。”",
        "——E. P. 汤普森《英国工人阶级的形成》（1963）",
        [
            "卢德运动处在旧规范瓦解、新阶级尚未成型的过渡地带，内部同时交织着行业自卫、乡村生计、战争危机与早期政治动员。",
        ],
        quote_size=18,
        body_size=17.5,
        quote_box_height=2.12,
    )

    # ==================== 第三部分 ====================
    add_section_slide(
        prs,
        "三、卢德之后（1815–1889）",
        "19 世纪英国工人阶级的分化与重组",
    )

    # P20 原典引文墙
    add_quote_wall_slide(
        prs,
        "国家集权与抗争的“全国化、议会化”",
        "查尔斯·蒂利对英国抗争史的研究指出，拿破仑战争时期的军事动员与财政汲取，把决定民生命运的权力迅速收拢到了中央议会：",
        "“随着战争扩张、税收增加、军事动员、议会权力膨胀以及选举重要性上升……我们完全可以称之为抗争的‘全国化’与‘议会化’。议会和全国性官员成了远比 1750 年代更为显赫的诉求对象，抗争本身的节奏也因此越来越直接地紧贴政府的重大行动与议会辩论的节拍。”",
        "——查尔斯·蒂利《1758—1834 年大不列颠的大众抗争》（1995）",
        [
            "当废除毛纺旧法、死刑法和废除《工匠法》全由威斯敏斯特拍板时，夜间砸毁本地雇主的织机已无法扭转全国性立法变更，抗争不可避免地转向跨郡联合、全国请愿与议会政治。",
        ],
        quote_size=18,
        body_size=17.5,
        quote_box_height=1.82,
    )

    # P21 原典引文墙
    add_quote_wall_slide(
        prs,
        "1824—1825 年的制度边界：剥离“技术否决权”",
        "1824 年废除《反结社法》引发罢工潮后，1825 年议会迅速修法，将合法结社严格限制在工资与工时协商范围内。议会特别委员会报告写明了底线，它斥责的正是：",
        "“工人在任何商业或制造业经营中企图篡夺控制权的做法——这种做法与出资并承担风险的雇主所必需的权威完全不相容。”",
        "——英国议会特别委员会报告（1825 年）",
        [
            "现代工业关系的基本格局就此成型：**工会被允许坐下来谈工资和工时，至于引进什么机器、怎样切分工序、如何组织生产，则被划为雇主专属的经营管理权。**",
        ],
        quote_size=19,
        body_size=18,
        quote_box_height=1.42,
    )

    # P22 文字墙
    add_text_wall_slide(
        prs,
        "李嘉图的修正、马克思的判断与“进步观”的收编",
        [
            "古典政治经济学代表人物**大卫·李嘉图**在目睹手织工工资崩塌和 1819 年彼得卢惨案后，于 1821 年《政治经济学及赋税原理》第三版专门增写《论机器》一章，罕见地修正早年看法，承认机器替代人力常常会损害劳动阶级的利益。",
            "**马克思**在 1867 年《资本论》第一卷第十三章中说得更直白：“**可以写出整整一部历史，说明 1830 年以来的许多发明，都只是作为资本对付工人暴动的武器而出现的。**”",
            "尽管如此，随着现代工运沿着 1825 年划定的合法轨道逐步定型，一种默认技术创新本身不受质疑的进步观，还是同时影响了资本阵营与相当一部分社会主义左翼。过去被叙述为不可逆转的经济规律，未来被许诺为终将惠及全社会的进步，无产阶级在工作现场直接质疑具体技术的空间，被一步步挤掉了。",
        ],
        font_size=18,
        line_spacing=1.38,
        space_after=15,
    )

    # P23 双栏对照
    add_two_col_slide(
        prs,
        "高技能劳动者的两次分岔：激进工匠 vs “工人贵族”",
        "同样是熟练技术劳动者，在 19 世纪上半叶与中叶走出了截然相反的政治方向：",
        "1815—1842｜激进工匠与宪章运动",
        [
            "**局部妥协出路被堵死**：旧保护被废，1832 年《改革法案》纳入工业中等阶级却将工人挡在门外。",
            "**跨行业政治骨干**：鞋匠哈代、裁缝普雷斯、织袜工亨森等熟练工匠借助潘恩式民主思想走向全国动员。",
            "**普选权的真实含义**：并非温和的自由主义启蒙，而是试图借“一人一票”实现跨行业联合乃至夺取政权的政治尝试。",
            "**1842 年拔锅炉塞大罢工**：拔塞放水瘫痪全城动力，将工资罢工与人民宪章诉求合流。",
        ],
        "1850—1860s｜新模范工会与“工人贵族”",
        [
            "**妥协空间打开**：维多利亚工业垄断与殖民扩张带来厚利，体制向顶层熟练技工让渡局部利益。",
            "**机械工联合会（ASE）模式**：接受机器生产既成事实，靠高会费、严控学徒名额与互助金垄断熟练工供给，摆脱“饥饿驱动”获得稳定存续。",
            "**组织能力的双刃剑**：抵御资本的组织力反过来被用于维持行业门槛、排斥非熟练工与女性劳动者；叠加英爱族群摩擦，形成强“团体意识”而缺“霸权意识”。",
        ],
        font_size=15.8,
        line_spacing=1.3,
        space_after=10,
    )

    # P24 分点排列
    add_bullet_slide(
        prs,
        "1880 年代新工会主义，与“创造结构”的历史规律",
        [
            "**门槛之外的新力量（1888—1889）**：周期性萧条松动英国工业垄断后，被新模范工会排斥的非熟练工与女工（伦敦火柴女工、码头工、煤气工）不靠手艺垄断，而是卡住港口航运与城市燃气节点，以跨行业声援建起不设手艺门槛的新产业工会。",
            "**核心规律——能动性只有通过创造结构来改变结构**：从传统行会共同体，到宪章派全国请愿网络、新模范工会互助体制，再到新工会主义的节点动员，每一次实质推进都在于创造出承接集体行动的新组织结构；同时，每种结构也会划出新的边界。",
            "**决定高技能群体走向的三个具体条件**：① 局部妥协与个人退出的通道是否畅通；② 存不存在能够贯通不同群体的共同政治议题；③ 有没有建立起相应的组织结构。",
        ],
        font_size=17,
        line_spacing=1.35,
        space_after=14,
    )

    # ==================== 第四部分 ====================
    add_section_slide(
        prs,
        "四、重返 2026",
        "AI 冲击、脑力劳动者的分化与当代困境",
    )

    # P26 分点排列
    add_bullet_slide(
        prs,
        "平实看清 AI 此刻在改变什么",
        [
            "**复杂工程的现实边界**：在后端系统开发、陈旧遗留代码维护与跨模块排错中，大模型离“全面取代熟练工程师”还很远，仍需资深工程师拆解、把关与兜底；顶尖模型的算力与推理开销也构成硬约束，并未在所有场景都比雇人划算。",
            "**“凑合能用”的降质替代**：基础客服、初级编码、常规文案与翻译已大规模缩减；迟钝的 AI 客服虽令体验明显变差，却照样顶掉人工。只要足够廉价、“凑合能用”，就足以压低行业定价——与 1811 年诺丁汉“剪裁袜”同构。",
            "**改写议价筹码与收缩招聘入口**：舆论渲染“取代数亿岗位”替资方财务决策打了掩护；实际追踪数据显示资深员工存量暂稳，应届新人录用与外包团队率先显著收缩。",
        ],
        font_size=17,
        line_spacing=1.35,
        space_after=14,
    )

    # P27 文字墙
    add_text_wall_slide(
        prs,
        "程序员与脑力劳动者的位置变化",
        [
            "在生成式 AI 普及之前，不少软件工程师习惯把日常工作看作单纯解决效率问题的中性开发。但回看过去十几年企业软件干了什么——外卖与网约车的派单压缩算法、物流仓的秒级动作监控、把基层文员和客服切碎成标准化脚本的后台系统——成千上万的骑手、分拣工与基层白领，早已处在软件推动的去技能化与严密规训之中。程序员过去觉得技术进步温和，很大程度上是因为作为规则编写者处在上游，就像 19 世纪中叶旁观非熟练工被替代的熟练技工。",
            "支撑这种平静心态的，还有过去二三十年行业扩张期带来的一种**隐含的期许和承诺**：雇佣关系虽缺乏长期保障，但只要个人保持技术更新，市场上总能找到下一份甚至待遇更好的职位。面对工作危机无非**退出、忍受、抗争**三条路；只要个人跳槽这条“退出”通道顺畅，个体跳槽自然会压倒集体发声。",
            "眼下许多中国程序员与白领正处在这种期许开始落空的阶段：退路还没有彻底断绝，但招聘市场已变得扑朔迷离。“技术越发展、懂技术的人越稀缺值钱”的行业信念开始动摇。",
        ],
        font_size=17,
        line_spacing=1.34,
        space_after=13,
    )

    # P28 分点排列（编号）
    add_bullet_slide(
        prs,
        "与 1811 年相比，今天的三个结构性困难",
        [
            "**控制与治理手段悬殊**：1811 年英格兰尚无现代职业警察，工场监管粗疏；当代社会既有完备的国家行政治理，每个大型企业内部也运转着细密的数字留痕、量化绩效指标与同辈竞争机制。",
            "**空间、组织与认知方式上的隔绝**：工匠与学徒曾同处一片作坊和街区；今天的脑力劳动者不仅物理上分散在格子间与屏幕后，日常职能更是把复杂现实抽象为边界清晰的局部模型做优化——外包程序员、低薪标注员、骑手与物流工人在这套视角里只表现为接口外的参数、延迟指标或成本项，彼此互不可见。",
            "**既有制度与传统资源匮乏**：2023 年美国编剧工会（WGA）能将限制 AI 写进合同，靠的是影视工业近百年的工会架构与准入壁垒，无法简单平移；本土新兴行业短期流动频繁，既无古老特许状与熟人社区，也缺少稳定沉淀的行业组织。",
        ],
        numbered=True,
        font_size=16.5,
        line_spacing=1.33,
        space_after=12,
    )

    # P29 双栏对照
    add_two_col_slide(
        prs,
        "脑力劳动者的内部分化：超越非黑即白的猜测",
        "放回英国“工人贵族”的比较视野，不必抽象争论今天的脑力劳动者整体会充当“带头人”还是“抱团自保”——更现实的判断是**这一群体内部本身将发生剧烈分化**：",
        "新一代封闭的“劳动者贵族”",
        [
            "少部分掌握 AI 工具主导权、核心算力与业务决策权的高阶从业者。",
            "在缺乏跨阶层连结条件时，大概率利用手头的技术优势与资历加固自身行业门槛。",
            "将降本增效的挤压转嫁给初级岗位、外包团队与底层数据劳工。",
        ],
        "被迫直面连结难题的普通从业者",
        [
            "另一大批被挤出高薪圈层、发现跳槽退路越走越窄的普通脑力劳动者。",
            "在反复的现实挤压中，过去的精英职业幻觉逐步瓦解。",
            "被迫面对能否跨出职业小圈子，与其他劳动群体建立**“跨阶层、但不跨阶级”**连结的考题。",
        ],
        font_size=16.8,
        line_spacing=1.35,
        space_after=12,
    )

    # ==================== 第五部分 ====================
    add_section_slide(
        prs,
        "五、结语",
        "两件底线事实与摆在眼前的问题",
    )

    # P31 分点排列（编号）
    add_bullet_slide(
        prs,
        "两百年历史挑明的两件事实",
        [
            "**在更广泛的社会权力格局发生改变之前，很难想象无产阶级能够单独获得对技术的支配权。**\n无论是期待科技巨头或雇主出于道德自觉主动研发“以人为本的 AI”，还是把结构性的工作场所问题退缩成个人戒断屏幕、“数字排毒”，都绕开了生产资料与技术决定权归谁所有的问题。",
            "**能动性只有通过创造结构来改变结构。**\n既不能消极等待全面危机降临后个体自动觉醒团结，也不能满足于脱离现实土壤的口号与道德呼吁。19 世纪英国工人的历史反复证明，冲击不会自动转化为力量；旧结构失灵之后，新结构从来不会自己长出来。",
        ],
        numbered=True,
        font_size=18.5,
        line_spacing=1.4,
        space_after=20,
    )

    # P32 文字墙（收尾页）
    add_text_wall_slide(
        prs,
        "过渡期的积累，与摆在眼前的问题",
        [
            "在普遍危机尚未真正改写全局、个人退路也还没有完全关闭的当下，现实中能做的事情无疑非常有限。不过回看历史，1811 年的工匠并不是在拿起铁锤的那一刻才突然具备组织能力的；在此前几十年里，主日学校的识字教育、友爱社的互助账目、小酒馆里的读报与传单讨论，已经先一步铺下了人与人之间的连结。",
            "放在今天这样一个高度原子化的过渡期里，值得留意的或许也只是一些低限度的变化：在一轮轮裁员、工时争议、版权与训练数据纠纷过去之后，留下的究竟只有各自散去后的沉默，还是能在单一公司的围墙之外，慢慢攒下一点可以复用的行业透明信息、互助经验与公共讨论？当技术精英的光环变淡之后，最熟悉算法与系统内部逻辑的人，有没有可能走出封闭的职业小圈子，去看见并接触那些长期被挡在“系统模型之外”的劳动者？",
            "两百多年前，卢德运动被现代工业体制压制掉的最宝贵的东西，并不是对机器的敌意，而是**拒绝把技术演进当成不容置疑的自然律**。当技术行业过去那段置身事外的时期逐渐结束，我们手里的专业知识与协作能力，究竟是用来把脚下的行业门槛垫得更高，还是用来参与搭建新的社会连结与结构，这个问题已经摆在眼前了。",
        ],
        font_size=17,
        line_spacing=1.35,
        space_after=13,
    )

    prs.save(out_path)
    print(f"Saved {len(prs.slides)} slides to {out_path}")


if __name__ == "__main__":
    out_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "卢德运动与新卢德主义_v6_白底混排.pptx")
    build_deck(out_file)
