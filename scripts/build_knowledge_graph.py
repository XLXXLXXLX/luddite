#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compile the Luddism & Neo-Luddism Knowledge Base (1750-2030) into a
self-contained, multi-scale interactive HTML knowledge graph.

Usage:
    .venv/Scripts/python scripts/build_knowledge_graph.py
"""

from __future__ import annotations

import collections
_ID_TITLE_MAP: dict[str, str] = {}
import glob
import json
import math
import os
import re
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
OUT_HTML = ROOT / "graph" / "knowledge_graph.html"

# ---------------------------------------------------------------------------
# Taxonomies & Chinese Mappings
# ---------------------------------------------------------------------------

TYPE_ZH = {
    "concept": "概念",
    "theory": "理论模型",
    "event": "历史事件",
    "case": "比较案例",
    "person": "历史人物",
    "policy": "法律与政策",
    "location": "地区",
    "institution": "国家机构",
    "organization": "劳工组织",
    "debate": "学术争鸣",
    "era": "历史分期",
    "timeline": "编年事件",
    "scholar": "学者 / 档案源",
    "claim": "学者论断",
    "genealogy": "概念谱系",
    "dataset": "定量数据",
    "reading_note": "精读札记",
}

PERSPECTIVE_ZH = {
    "marxist-labor-process": "马克思主义与劳动过程派",
    "moral-economy-labor-history": "道德经济与劳工社会史",
    "weberian-institutional": "韦伯式与历史制度主义",
    "contentious-politics": "抗争政治与社会运动派",
    "sts-technopolitics": "STS 与技术政治派",
    "neo-luddite-ecological": "新卢德与生态技术批判",
    "structural-functionalist": "结构功能主义视角",
    "bourdieusian-field": "布迪厄场域与习惯视角",
    "ethnographic-micro": "微观民族志与田野视角",
    "quantitative-cliometric": "计量经济史与实证经济学",
    "historical-comparative": "比较历史社会学",
    "classical-political-economy": "古典政治经济学",
    "digital-labor-economics": "数字劳动经济学",
    "ai-productivity-empirics": "AI 生产率实证研究",
    "quasi-experimental-economics": "准实验计量经济学",
    "evolutionary-tech-critique": "演化技术批判",
    "cultural-criticism": "文化批判与接受史",
    "neo-luddism": "新卢德研究",
    "workerist-inquiry": "工人主义与阶级构成调查",
    "platform-labor-studies": "平台劳动研究",
    "feminist-sts": "女性主义科学技术研究",
    "technology-history": "技术史",
    "critical-media-studies": "批判媒介研究",
    "critical-tech-commentary": "批判技术评论",
    "platform-political-economy": "平台政治经济学",
    "labor-process-theory": "劳动过程理论",
    "critical-legal-studies": "批判法学与劳工法研究",
    "marxist-political-economy": "马克思主义政治经济学",
    "classical-social-investigation": "经典社会调查",
    "primary-statutory-archive": "一手制定法档案",
    "labor-law-regulation": "劳动法与平台规制",
    "marxist-feminism": "马克思主义女性主义",
    "autonomist-marxism": "自治主义马克思主义",
    "syndicalism-iww": "工团主义原典",
    "international-labor-economics": "国际劳工经济学",
    "ilo-policy-research": "国际劳工组织政策研究",
    "task-exposure-methodology": "AI 任务暴露方法论",
    "british-social-history": "英国社会史",
    "archival-empiricism": "档案实证主义",
    "critical-geography": "批判地理学",
    "cultural-history": "社会文化史",
    "anti-work-socialism": "反工作社会主义",
    "historical-materialism": "历史唯物主义",
    "liberal-social-philosophy": "自由主义社会哲学",
    "machinery-question": "机器问题思想史",
    "arts-and-crafts-socialism": "工艺美术社会主义",
    "institutional-political-economy": "制度政治经济学",
    "economic-history": "经济史",
    "intellectual-history": "思想史",
    "world-systems-analysis": "世界体系分析",
    "scottish-enlightenment": "苏格兰启蒙政治经济学",
    "linguistic-turn-historiography": "语言学转向史学",
    "scientific-management": "科学管理原典",
    "industrial-engineering": "工业工程",
    "labor-process-origin": "劳动过程源流",
    "primary-state-archive": "一手国家档案",
    "magistrate-correspondence": "治安官通信档案",
    "luddite-primary-sources": "卢德一手文告档案",
    "primary-parliamentary-archive": "一手议会辩论档案",
    "legal-history": "法制史",
    "labor-law-history": "劳工法史",
    "state-formation": "国家建构研究",
    "union-collective-bargaining": "工会集体谈判",
    "archival-micro": "微观档案研究",
    "archival-social-history": "档案社会史",
    "class-formation": "阶级形成研究",
    "collective-bargaining": "集体谈判研究",
    "comparative-gender-history": "比较性别史",
    "conflict-critical": "冲突与批判视角",
    "contract-text": "合同文本档案",
    "iconographic": "图像史研究",
    "institutional": "制度分析",
    "labor-history": "劳工史",
    "labor-press": "工人报刊研究",
    "labor-process": "劳动过程研究",
    "oral-history": "口述史",
    "public-commentary": "公共评论",
    "quantitative-economic-history": "计量经济史",
    "rhetorical-cultural": "修辞与文化史",
    "spatial-rural": "乡村与空间社会史",
}

RELATION_ZH = {
    "manifested-in": "历史体现为",
    "eponym-symbol": "名称来源",
    "core-tactic": "主要手段",
    "normative-frame": "正当性框架",
    "spatial-grounding": "空间与社会基础",
    "reception-divergence": "后世接受分流",
    "institutional-catalyst": "制度诱因",
    "state-repression": "国家镇压",
    "defining-practice": "典型实践",
    "functional-role": "功能作用",
    "moral-constraint": "道德经济约束",
    "structural-trigger": "结构诱因",
    "ancillary-continuum": "辅助抗争连续谱",
    "amplifying-condition": "放大条件",
    "tactical-shift-site": "手段转型地",
    "criminalization": "重刑定罪",
    "tactical-turning-point": "策略转折点",
    "legitimacy-core": "合法性核心",
    "normative-restraint": "规范克制",
    "theoretical-tension": "理论张力",
    "spatial-counterpart": "空间对应物",
    "institutional-rupture": "制度断裂",
    "legal-collision": "法权碰撞",
    "charter-anchor": "特许状法权依据",
    "back-formation-or-lineage": "逆向构词或谱系延续",
    "mirror-or-critique": "镜像或批判",
    "contemporary-target": "当代抗争对象",
    "structural-driver": "结构驱动力",
    "tactical-translation": "手段转译",
    "spatial-social-matrix": "空间与社会基础",
    "exogenous-squeeze": "外部挤压",
    "ancillary-embedding": "嵌入辅助抗争",
    "temporal-enclosure": "时间规训",
    "use-value-ally": "使用价值同盟",
    "pennine-exemplar": "奔宁山区样本",
    "makeshift-exemplar": "权宜生计样本",
    "cross-regional-echo": "跨区呼应",
    "stigmatizing-frame": "污名化框架",
    "inverted-mirror": "倒置镜像",
    "critical-refutation": "批判反驳",
    "classical-critique": "古典经济学批判",
    "contemporary-testbed": "当代检验案例",
    "political-construction": "政治建构",
    "regional-arena": "主要发生地区",
    "constrained-by": "受制于",
    "institutional-precondition": "制度前提",
    "criminalized-by": "被其入罪",
    "monitored-and-prosecuted-by": "受其监控与起诉",
    "suppressed-by": "遭其镇压",
    "petition-route": "请愿路线",
    "symbolic-coordination": "符号协调",
    "includes-turning-point": "包含转折点",
    "judicial-aftermath": "司法善后",
    "later-reappropriation": "后世挪用",
    "part-of": "隶属于",
    "historical-comparison": "历史比较",
    "structural-contrast": "结构对照",
    "typological-contrast": "类型学对照",
    "comparative-instance": "比较个案",
    "cross-national-comparison": "跨国比较",
    "contested-frame": "争鸣框架",
    "repression-contrast": "镇压路径对照",
    "covert-variant": "隐蔽变体",
    "broken-reciprocity": "互惠断裂",
    "failed-precondition": "前提条件失效",
    "displacement-not-deskilling": "直接置换而非去技能化",
    "analytical-bridge": "分析桥梁",
    "outsourced-extension": "外包延伸",
    "microtask-fragmentation": "微任务碎片化",
    "contemporary-application": "当代应用",
    "low-quality-reinstatement": "低质量复归",
    "jurisdictional-boundary": "管辖权边界",
    "label-boundary": "命名边界",
    "structural-continuity": "结构连续性",
    "resistance-catalyst": "反抗催化剂",
    "ideological-mask": "意识形态掩饰",
    "historical-analogy": "历史类比",
    "tactical-counterpart": "手段对应",
    "functional-interpretation": "功能解释",
    "explanatory-model": "解释模型",
    "conceptual-complement": "概念互补",
    "empirical-test-case": "经验检验样本",
    "tactical-contrast": "手段对照",
    "structural-cause": "结构动因",
    "resistance-trigger": "反抗触发",
    "theoretical-antonym": "理论反义",
    "digital-extension": "数字延伸",
    "economic-complement": "经济学互补",
    "empirical-crucible": "经验检验场",
    "comparative-case": "比较案例",
    "core-mechanism": "核心机制",
    "counter-argument": "反论据",
    "contemporaneous-political-economy": "同期政治经济学",
    "analytical-complement": "分析互补",
    "comparative-repertoire": "比较抗争剧目",
    "theater-of": "主要发生地",
    "regional-asymmetry": "区域不对称",
    "regulatory-pincer": "双重规制挤压",
    "reinterpretation": "重新阐释",
    "convergent-claim": "汇流命题",
    "site-of": "发生地点",
    "located-in": "位于",
    "triggered-by": "由其触发",
    "prosecuted-in": "在此受审",
    "enacted-against": "针对立法",
    "garrisoned": "派兵驻防",
    "garrisoned-by": "由其驻防",
    "orchestrated-by": "统筹协调",
    "targeted-by": "成为针对目标",
    "targeted-employer": "受袭厂主",
    "defended-against-attack": "防御袭击",
    "constitutional-advocate": "宪政请愿倡导",
    "opposed-via-petition": "请愿反对",
    "dismantled-legal-shield": "废除法律保护",
    "enclosure-assault": "圈地侵蚀",
    "economic-vindication": "经济学平反",
    "qualifies": "限定边界",
    "contests": "提出质疑",
    "embodies": "具体体现",
    "documented-by": "档案记录",
    "design-politics": "设计政治",
    "task-unit-lineage": "任务单元谱系",
    "intellectual-ancestor": "思想先驱",
    "intellectual-resource": "理论资源",
    "adjudicated-at": "审判地点",
    "adversary-of": "对立阵营",
    "ai-application": "AI 场景应用",
    "armed-protection-context": "武装护厂情境",
    "asymmetric-enforcement": "不对称执法",
    "bargaining-disempowerment": "削弱议价权",
    "boundary-dispute": "边界争议",
    "capital-framework": "资本分析框架",
    "challenged-and-targeted": "受到挑战与针对",
    "civil-authority-over": "文官统辖",
    "co-constructed-myth": "共同建构神话",
    "collective-governance": "集体治理",
    "command-and-reporting": "指挥与汇报",
    "command-theater": "驻防区",
    "commanded-by": "受其指挥",
    "commander-of": "统率指挥",
    "complementary-constraint": "互补约束",
    "constitutional-counterpart": "宪政对照路径",
    "contemporary-instance": "当代例证",
    "contemporary-reappropriation": "当代话语挪用",
    "contrasting-case": "对比个案",
    "counter-insurgency": "反叛乱镇压",
    "craft-resistance": "工匠技艺反抗",
    "cross-national-contrast": "跨国对照",
    "customary-erosion": "习惯法权侵蚀",
    "decapitated-at": "骨干受刑地",
    "defendants-and-case-origins": "被告与案源",
    "defended-space": "防卫空间",
    "defender-of": "防卫者",
    "deployed-by": "部署调动",
    "dialogue-breaker": "终结失序对话",
    "elite-realignment": "精英阵营重组",
    "empirical-basis": "经验基础",
    "empirical-catalyst": "经验催化",
    "enforcement-background": "执法背景",
    "enforcer-persona": "执法化身",
    "entry-barrier-removal": "拆除准入壁垒",
    "epicenter-of": "主要爆发地",
    "eponymous-core": "命名来源",
    "escalated-repression": "镇压升级",
    "failed-attempt": "受挫尝试",
    "field-assessment": "实地评估",
    "flashpoint-actor": "冲突关键人物",
    "flashpoint-owner": "冲突厂主",
    "forced-underground": "迫入地下",
    "heavy-garrison": "重兵驻防",
    "heavy-occupation": "重兵占领",
    "historical-precedent": "历史先例",
    "hybrid-repertoire": "混合抗争剧目",
    "institutional-background": "制度背景",
    "institutional-end": "制度终结",
    "institutional-trigger": "制度触发",
    "institutionalized-demand": "制度化诉求",
    "intelligence-coordinator": "情报协调机构",
    "judicial-suppression-of": "司法镇压",
    "key-prosecution-symbol": "核心起诉象征",
    "labor-entrapment": "劳工诱陷",
    "labor-process-comparison": "劳动过程比较",
    "legal-shock": "法律冲击",
    "legislative-instrument": "立法工具",
    "legitimacy-clash": "合法性冲突",
    "legitimacy-erosion": "合法性侵蚀",
    "limits-downgrading": "限制降级",
    "long-run-contrast": "长时段对照",
    "magistracy-split": "治安官分化",
    "measurement-bridge": "测度桥梁",
    "metonymic-adoption": "转喻借用",
    "metonymic-bridge": "转喻桥梁",
    "military-collaboration": "军警协同",
    "military-containment": "军事遏制",
    "minimum-rate-claims": "最低工资诉求",
    "modern-extension": "现代延伸",
    "monitored-and-jailed-by": "监控与收押",
    "official-assessment-context": "官方评估情境",
    "operational-base": "行动基地",
    "origin-of": "起源地",
    "originated-in": "发端于",
    "pacification-theater": "镇压驻防区",
    "parallel-legislative-response": "平行立法回应",
    "partial-check": "局部制衡",
    "partial-precursor": "部分先声",
    "post-trial-rhetorical-continuation": "审后修辞延续",
    "precursor-pacification": "早期镇压先声",
    "prior-institutional-change": "前置制度变革",
    "prosecution-coordination-context": "起诉协调情境",
    "provocateur-and-repression": "密探挑唆与镇压",
    "pushed-underground": "压入地下",
    "qualified-critique": "限定性批判",
    "qualifies-continuity": "限定连续性",
    "radicalization-driver": "激进化动因",
    "regional-spread": "跨区扩散",
    "repertoire-fusion": "抗争剧目融合",
    "repressive-counterpart": "镇压对照",
    "retroactive-totem": "事后追溯象征",
    "rhetorical-adoption": "修辞借用",
    "rhetorical-catalyst": "修辞催化",
    "rhetorical-charter": "修辞法权",
    "rural-ecology": "乡村生态",
    "sectoral-precedent": "行业先例",
    "spatial-conflict": "空间冲突",
    "spatial-context": "空间情境",
    "spatial-privatization": "空间私有化",
    "sponsored-by": "受其资助",
    "spy-distortion-zone": "密探报告失真区",
    "state-repudiation": "国家废止契约",
    "statutory-regulation": "制定法管制",
    "stripped-by": "被其废除",
    "structural-background": "结构背景",
    "structural-catalyst": "结构诱因",
    "structural-laboratory": "典型结构样本",
    "subsistence-claims": "生计诉求",
    "subsistence-shock": "生计冲击",
    "subsistence-squeeze": "生计挤压",
    "suppression-hub": "镇压中心",
    "suppressor-and-analyst": "镇压与研判者",
    "surveilled-and-blocked": "监控与阻断",
    "symbolic-unifier": "共同象征",
    "tactical-distance": "策略距离",
    "tactical-participation": "策略参与",
    "tactical-transformation": "手段转型",
    "targeted-tactic": "定向手段",
    "theoretical-rebuttal": "理论反驳",
    "tried-attack-cases": "涉袭审理案",
    "underground-catalyst": "地下催化因素",
    "unrest-amplifier": "加剧动荡",
    "urban-leader-of": "城市请愿领袖",
    "urban-rural-tension": "城乡张力",
    "violator-in-discourse": "话语违宪者",
    "bottom-up-catalyst": "自下而上推动",
    "coalition-divergence": "联盟分化",
    "commodity-chain-counterpart": "产业链对照",
    "contested-by": "受到质疑",
    "ecological-frontier": "生态与资源延伸",
    "empirical-exemplar": "经验样本",
    "flagship-local-arenas": "代表性地方案例",
    "flagship-local-cases": "代表性地方案例",
    "global-value-chain-parallel": "全球价值链对照",
    "governance-contestation": "治理博弈",
    "ideological-cover": "意识形态遮蔽",
    "infrastructural-substrate": "基础设施底座",
    "infrastructural-turn": "转向基础设施",
    "institutional-arena": "制度博弈场",
    "institutional-selection": "制度筛选",
    "institutionalizes-contest": "制度化博弈",
    "labor-extraction-twin": "劳工与资源并存",
    "legislative-translation": "立法转化",
    "material-flashpoint": "物质冲突焦点",
    "material-trigger": "物质诱因",
    "multi-level-interaction": "多层级互动",
    "regulatory-contrast": "规制对照",
    "regulatory-response": "规制回应",
    "sectoral-extension": "跨行业延伸",
    "spatial-manifestation": "地方具体表现",
    "tactical-evolution": "手段演变",
    "transatlantic-contrast": "欧美规制对照",
    # Wave 17 added relation types (107)
    "agrarian-grievance": "土地剥夺诉求",
    "ai-and-pension-bargaining": "AI 与养老金谈判",
    "ai-and-pension-restructuring": "AI 边界与养老金重组",
    "armed-adversary": "武装交锋对手",
    "banned-and-redirected": "取缔与地下合流",
    "bargained-deployment": "协议约束技术部署",
    "biometric-and-voice-guardrail": "生物特征与声音护栏",
    "bodily-integrity-and-exclusion": "身体同意与内部分层",
    "co-striker": "并肩罢工方",
    "coercive-containment": "武力遏制",
    "collective-bargaining-adversary": "集体谈判对手",
    "comparative-typology": "比较类型界定",
    "conceptual-bridge": "概念先声与桥梁",
    "constitutional-organizer": "宪政请愿组织者",
    "contested-doctrine-in": "学说争夺场域",
    "contractual-ai-compromise": "契约 AI 妥协边界",
    "contractual-ai-regulation": "契约 AI 规制",
    "contractual-governance-model": "集体契约治理模式",
    "convergent-diagnosis": "会聚诊断",
    "coordinated-by": "跨区协调组织",
    "coordinated-with": "军政密谋协同",
    "corporate-innovation-rhetoric": "商业创新修辞",
    "craft-autonomy-defense": "技艺自主防御",
    "craft-resistance-against": "工匠技艺抵制",
    "critical-qualification": "批判性边界限定",
    "cross-union-coalition": "跨工会联盟",
    "data-opacity-and-synthetic-use": "数据黑箱与合成替身",
    "deployed-against": "派兵弹压",
    "digital-and-star-leverage": "明星与数字动员杠杆",
    "digital-voice-commodification": "数字语音商品化",
    "direct-precursor-to": "直接先声",
    "dual-track-repertoire": "双轨交替抗争剧目",
    "employed-by": "秘密雇用",
    "employer-coalition-party": "资方谈判联盟方",
    "employer-counterparty": "资方谈判对手",
    "epistemic-forerunner": "认识论先驱",
    "exhaustion-of-legal-redress": "合法救济穷尽",
    "exposed-in": "身份败露地",
    "foundational-prototype": "管理原型先声",
    "guarded-ai-negotiation": "分项护栏式 AI 谈判",
    "guild-honor-and-closure": "行会名誉与行业闭合",
    "historical-lineage": "历史谱系延续",
    "historical-lineage-and-rupture": "谱系延续与断裂之争",
    "ideological-arena-for": "意识形态传播场域",
    "ideological-counter-to": "意识形态反制",
    "ideological-interplay": "意识形态互动",
    "ideological-reconfiguration": "意识形态重构",
    "ima-strike-leader": "游戏互动媒体罢工主导方",
    "institutional-precursor": "制度变革先声",
    "institutional-threshold": "制度门槛切换",
    "intellectual-affinity": "思想共鸣",
    "internal-critique": "学科内部批判",
    "intervened-in": "跨区司法介入",
    "judgment-displacement-warning": "判断力取代预警",
    "key-figure-in": "关键转折人物",
    "authority-abolished-by": "法定权限废除",
    "campaign-repertoire": "游说与动员剧目",
    "contested-attribution": "归因争议",
    "cost-of-living-amplification": "生活成本放大效应",
    "cotton-bottleneck-epicenter": "棉纺瓶颈震中",
    "diffusion-conflict-lag": "扩散时滞与冲突窗口",
    "empirical-counterevidence": "经验反证",
    "empirical-refutation": "实证反驳",
    "enforced-via": "执法依托",
    "first-industrial-testbed": "工业化首发试验场",
    "historical-crucible": "历史检验场",
    "historical-sequence-anchor": "历史时序锚点",
    "institutional-fulcrum": "制度支点",
    "liberal-redefinition": "自由派语义重塑",
    "manufacture-to-machinery-bridge": "分工至机器桥梁",
    "market-utopia-triad": "自由市场三支柱",
    "mechanization-sequence": "机械化演进序列",
    "mobilization-epicenter": "动员核心地",
    "old-machine-adaptation-case": "旧式机器改制样本",
    "postwar-grievance-nexus": "战后诉求交汇点",
    "regional-timing-differentiation": "区域时序分化",
    "regulatory-erosion": "规制体系侵蚀",
    "requisitioned-by": "地方征调兵力",
    "selective-absorption-and-rupture": "选择吸纳与冲突断裂",
    "strategic-cleavage": "战略路线分歧",
    "subordinated-to": "层级从属与统筹",
    "temporal-calibration": "时序校准",
    "theoretical-assault": "理论抨击",
    "theoretical-turning-point": "理论转折点",
    "triggered-by-retreat": "制度退场诱发",
    "labor-cost-and-flexibility": "用工成本与灵活用工压缩",
    "labor-guardrail-comparison": "劳动护栏比较样本",
    "lead-striker-bargainer": "首轮罢工与谈判主导方",
    "led-assault": "率众夜袭",
    "legal-loophole-and-constraint": "法律夹缝与庇护",
    "licensing-and-data-counter": "许可通知与数据披露反制",
    "local-commander-in": "地方网络组织者",
    "mass-mobilization-vehicle": "大众动员载体",
    "militant-offshoot-of": "激进地方分支",
    "mobilization-and-defeat": "规模动员与议会受挫",
    "mobilization-nexus": "动员交汇枢纽",
    "modular-strike-repertoire": "模块化现代罢工剧目",
    "negotiates-ima-strike": "主导游戏媒体谈判",
    "oathing-and-reform-corridor": "宣誓与改革走廊",
    "occupational-homology": "职业构成同源",
    "office-extension": "白领办公分工延伸",
    "organizational-incubator": "组织孵化器",
    "parallel-craft-network": "并行工匠与政治网络",
    "parallel-sectoral-strike": "平行行业赛道罢工",
    "plebeian-stronghold": "平民改革基地",
    "political-ideology": "政治纲领与路线张力",
    "politicization-boundary": "政治化连续性边界",
    "politicization-feedback": "请愿受挫催化政治化",
    "post-luddite-aftermath": "后卢德激进余波",
    "post-repeal-context": "废法后制度重组语境",
    "postwar-precursor": "战后技术批判先驱",
    "precarious-performer-protection": "零工演员与声优保护",
    "primary-initiator": "首要罢工发起方",
    "provoked-rising-in": "诱发武装起义地区",
    "pursued-by": "遭其追捕",
    "rebuffed-in": "遭冷淡抵制地区",
    "reform-and-insurrection-turn": "请愿平息与禁会后起义转向",
    "regional-split-in": "地方路线分裂",
    "regional-stronghold": "主要区域依托",
    "relational-dialogue": "跨派理论对话",
    "repertoire-reclassification": "抗争剧目重分类",
    "repertoire-transition": "抗争剧目转型",
    "repression-shift": "镇压体制转换",
    "revised-concept-via": "概念边界修正",
    "sectoral-continuation": "跨赛道规则延续",
    "stratified-labor-for": "工人分层与纪律筛选",
    "structural-positioning": "结构定位与量化边界",
    "suppressed-via": "援引该法镇压",
    "surveilled-and-prosecuted": "监控与司法检控",
    "tactical-alternation-case": "策略反相交替样本",
    "tactical-mutation": "隐蔽抗争形态演变",
    "tested-boundary-of": "检验道德经济红线",
    "theoretical-ally-of": "理论呼应",
    "transitional-interstice": "剧目过渡夹层",
    "tried-and-executed-at": "受审并伏法",
    "underground-bridge": "地下延续桥梁",
    "voice-synthesis-governance": "合成语音与提示词规制",
}

ERA_TITLES = {
    "E00": "前史：行会特许状时期",
    "E01": "前史与制度断裂期",
    "E02": "经典卢德运动高峰期",
    "E03": "机器问题与后卢德转型",
    "E04": "泰罗制、去技能与污名固化",
    "E05": "新卢德主义与史学重估",
    "E06": "平台算法、生成式 AI 与新抗争",
}

# ---------------------------------------------------------------------------
# Text Cleaning & Helpers
# ---------------------------------------------------------------------------


def parse_fm_and_body(path: Path) -> tuple[dict[str, Any], str]:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\r?\n(.*?)\r?\n---", text, re.S)
    if m:
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except Exception:
            fm = {}
        body = text[m.end() :]
    else:
        fm = {}
        body = text
    return fm, body


_LATEX_EXACT = (
    (r"$\hat{\rho}=0.35$", "ρ̂ = 0.35"),
    (r"$\pi=30\%$", "π = 30%"),
    (r"$\rho=20\%$", "ρ = 20%"),
    (r"$\rho=35\%$", "ρ = 35%"),
    (r"$\rho=50\%$", "ρ = 50%"),
    (r"$\rho=0.8124^{***}$", "ρ = 0.8124***"),
    (r"$\rho$", "ρ"),
    (r"$\le 3$", "≤ 3"),
    (r"$R^2 = 0.45\text{–}0.46$", "R² = 0.45–0.46"),
    (r"$R^2=0.45\text{–}0.46$", "R² = 0.45–0.46"),
    (r"$\Gamma(I,N)$", "Γ(I, N)"),
    (r"$Y=F(A_K K, A_L L)$", "Y = F(A_K·K, A_L·L)"),
    (r"$Y = F(A_K K, A_L L)$", "Y = F(A_K·K, A_L·L)"),
    (r"$\Delta O - \Delta P = \Delta E$", "ΔO − ΔP = ΔE"),
    (r"$\mu_{gx} \ge 1$", "μ_gx ≥ 1"),
    (r"$\mu_{gx}$", "μ_gx"),
    (r"$\zeta_{gx}$", "ζ_gx"),
    (r"$\sigma < 1$", "σ < 1"),
    (r"$\sigma<1$", "σ < 1"),
    (r"$\sigma$", "σ"),
    (r"$F=15.9\text{–}17.7$", "F = 15.9–17.7"),
    (r"$F=2.3/2.6$", "F = 2.3/2.6"),
    (r"$F=2.3$", "F = 2.3"),
    (r"$F=2.6$", "F = 2.6"),
    (r"$K/L$", "K/L"),
    (r"$N$", "N"),
    (r"$353+48+101+55+13+2+3=575$", "353+48+101+55+13+2+3=575"),
)


def clean_inline_latex(s: str) -> str:
    for pat, rep in _LATEX_EXACT:
        if pat in s:
            s = s.replace(pat, rep)
    return s


def _replace_inline_entity_id(m: re.Match[str]) -> str:
    eid = m.group(0)
    return _ID_TITLE_MAP.get(eid, "")


def clean_prose(text: str) -> str:
    if not text:
        return ""
    s = clean_inline_latex(text.strip())
    # Strip markdown links like [label](../../reading-notes/...md) keeping label
    s = re.sub(r"\[([^\]]+)\]\([^)]+\.md(?:#[^)]*)?\)", r"\1", s)
    s = re.sub(r"`([^`]*)`", r"\1", s)
    # Non-greedy across bold so nested *italic* inside **bold** never leaves orphan **
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s, flags=re.S)
    s = re.sub(r"\*\*", "", s)
    s = re.sub(r"(?<!\w)\*([^*\n]+)\*(?!\w)", r"\1", s)
    # Remove trailing local file line citations, html/pdf path fragments, and internal KB scaffolding
    s = re.sub(r"\s*\[[^\]]*\.(?:md|html)(?:#L[^\]]*)?\]", "", s)
    s = re.sub(r"[（(]\s*(?:ch\d+[^）)]*#L\d+|#L\d+)[^）)]*[)）]", "", s)
    s = re.sub(r"\s*[a-zA-Z0-9_/-]+\.(?:html|md)(?:#L\d+(?:-L?\d+)?)?,?", "", s)
    s = re.sub(r"\s*(?:ch\d+[^\s；;。，,）)]*|p+\.\s*\d+)\s*#L\d+(?:-L?\d+)?(?:,\s*L\d+(?:-L?\d+)?)?", "", s)
    s = re.sub(r"\s*#L\d+(?:-L?\d+)?", "", s)
    s = re.sub(r"\[offset\s*-?\d+\]", "", s)
    s = re.sub(r"\bsagaftra_2026_moa/?", "", s)
    s = re.sub(r"\s*（?sources/[^）\s\n]+）?", "", s)
    # Remove WB/RN parenthetical citations and internal brief markers
    s = re.sub(
        r"[（(]\s*(?:源自外网简报|源自|见|参见|详参|配参|外网|本地)?\s*(?:WB|RN)-[A-Za-z0-9.-]+(?:[^）)]*?)[)）]",
        "",
        s,
    )
    s = re.sub(r"[（(]WB-[A-Z](?:\s*[^）)]*)?[)）]", "", s)
    s = re.sub(r"\b(?:WB|RN)-[A-Za-z0-9.-]+(?:\.md)?\b", "", s)
    # Strip parenthetical KB ID citation lists cleanly before grammatical ID substitution
    _ID_PAT = r"(?:CLM|DEB|CON|EVT|POL|PER|ORG|INS|LOC|CAS|THE|RN|SCH)-[a-z0-9-]+"
    s = re.sub(
        rf"[（(]\s*(?:参见|详参|见|参|出自|对比|见卡|参照)?\s*{_ID_PAT}(?:\s*[、,，；;与和及或]\s*{_ID_PAT})*\s*[)）]",
        "",
        s,
    )
    s = re.sub(rf"(?:[；;,，]\s*)+{_ID_PAT}(?:\s*[、,，；;]\s*{_ID_PAT})*(?=\s*[)）])", "", s)
    s = re.sub(rf"[（(]\s*{_ID_PAT}(?:\s*[、,，]\s*{_ID_PAT})*\s*[)）]", "", s)
    s = re.sub(rf"^(?:参见|详参)\s*{_ID_PAT}(?:\s*[、,，]\s*{_ID_PAT})*", "", s)
    s = re.sub(r"[（(]\s*(?:完整|全量)?\s*(?:CLM|DEB|CON|EVT|POL|PER|ORG|INS|LOC|CAS|THE|RN|SCH)-\*[^）)]*[）)]?", "", s)
    s = re.sub(r"[（(]\s*[、,，]\s*全量\s*CLM-\*\s*[：:][^）)]*[）)]", "", s)
    s = re.sub(r"(?:、|，|及|与)?\s*(?:完整|全量)?\s*CLM-\*\s*(?:挂载|与细节)?", "", s)
    s = re.sub(r"[（(]?(?:见|详见|详参|参见)\s*(?:2\.2\s*(?:与|和)?\s*)?\[?T[123]\]?[)）]?", "", s)
    s = re.sub(r"及全量\s*CLM-\*\s*见\s*2\.2\s*与\s*\[?T3\]?", "", s)
    s = re.sub(r"见\s*2\.2\s*与\s*\[?T3\]?", "", s)
    s = re.sub(r"\[?T[123]\]?", "", s)
    # Strip remaining CLM IDs and resolve grammatical entity/scholar IDs to readable Chinese titles
    s = re.sub(r"\bCLM-[a-z0-9-]+", "", s)
    s = re.sub(r"\b(?:DEB|CON|EVT|POL|PER|ORG|INS|LOC|CAS|THE|SCH)-[a-z0-9-]+", _replace_inline_entity_id, s)
    s = re.sub(r"(?<![A-Za-z])Wave\s*\d+[A-Z]?(?:[–-]\d+[A-Z]?)?\s*", "", s)
    s = re.sub(r"量化微序列", "定量数据", s)
    s = re.sub(r"微序列", "定量序列", s)
    s = re.sub(r"库内未收录", "目前暂未直接收录", s)
    # Clean dangling punctuation left by removed citations without corrupting words like 可见/意见
    for _ in range(3):
        s = re.sub(r"([（(])\s*(?:[、,，；;\s]|and)+", r"\1", s)
        s = re.sub(r"(?:[、,，；;\s]|and)+([)）])", r"\1", s)
        s = re.sub(r"[（(]\s*(?:[、,，；;.\s]|与|和|及|或)*\s*[)）]", "", s)
        s = re.sub(r"(?:^|(?<=[。；;，,（(\s]))(?:参见|详参|详见|参)\s*(?:[、,，；;\s]|与|和|及|或)*(?=[。；;，,）)\n]|$)", "", s)
    s = re.sub(r"[（(][、,，；;\s]*[：:]", "：", s)
    s = re.sub(r"^>\s*", "", s, flags=re.M)
    s = re.sub(r"(?:[、,，；;]\s*)+([。；;])", r"\1", s)
    s = re.sub(r"([、,，；;])(?:\s*\1)+", r"\1", s)
    s = re.sub(r"\s+([）)。；;，,])", r"\1", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def extract_year(date_str: Any) -> int | None:
    if not date_str:
        return None
    m = re.search(r"(\d{4})", str(date_str))
    return int(m.group(1)) if m else None


def format_date_by_precision(date_ns: str, precision: str) -> str:
    if not date_ns:
        return ""
    m = re.match(r"^(\d{4})(?:-(\d{2})(?:-(\d{2}))?)?", str(date_ns).strip())
    if not m:
        return str(date_ns)
    yr, mo, dy = m.group(1), m.group(2), m.group(3)
    if precision == "year":
        return f"{yr}年"
    if precision == "month" and mo:
        return f"{yr}年{int(mo)}月"
    if precision == "day" and mo and dy:
        return f"{yr}-{mo}-{dy}"
    return str(date_ns)


def map_eras_for_span(sy: int | None, ey: int | None) -> list[str]:
    if sy is None and ey is None:
        return []
    if sy is None:
        sy = ey
    if ey is None:
        ey = sy
    ranges = [
        ("E00", 1600, 1749),
        ("E01", 1750, 1810),
        ("E02", 1811, 1817),
        ("E03", 1818, 1848),
        ("E04", 1849, 1960),
        ("E05", 1961, 2005),
        ("E06", 2006, 2030),
    ]
    return [eid for eid, a, b in ranges if sy <= b and ey >= a]


def rel_to_zh(rel: str) -> str:
    if rel in RELATION_ZH:
        return RELATION_ZH[rel]
    return rel.replace("-", " ")


def rel_group(rel: str) -> str:
    r = rel.lower()
    if any(
        k in r
        for k in (
            "contrast",
            "comparison",
            "antonym",
            "rebut",
            "contest",
            "collision",
            "mirror",
            "tension",
            "rupture",
            "diverg",
            "adversary",
            "counter",
            "critique",
            "qualification",
            "split",
            "exclusion",
            "refut",
            "cleavage",
            "theoretical-assault",
        )
    ):
        return "contrast"
    if any(
        k in r
        for k in (
            "repress",
            "suppress",
            "garrison",
            "criminal",
            "prosecut",
            "monitor",
            "jail",
            "spy",
            "assault",
            "enclosure",
            "squeeze",
            "banned",
            "coercive",
            "deployed",
            "pursued",
            "provok",
            "executed",
            "tried-and",
            "enforced",
            "requisition",
            "subordinat",
        )
    ):
        return "repression"
    if any(
        k in r
        for k in (
            "theory",
            "theor",
            "analyt",
            "model",
            "complement",
            "mechanism",
            "vindication",
            "interpret",
            "determin",
            "typology",
            "conceptual",
            "diagnosis",
            "epistemic",
            "doctrine",
            "rhetoric",
            "prototype",
            "calibration",
            "redefinition",
            "crucible",
        )
    ):
        return "theory"
    if any(
        k in r
        for k in (
            "institut",
            "policy",
            "legal",
            "charter",
            "petition",
            "regul",
            "statut",
            "jurisdict",
            "bargain",
            "contractual",
            "governance",
            "guardrail",
            "licensing",
            "repeal",
            "redress",
            "authority",
            "campaign",
            "market-utopia",
            "retreat",
        )
    ):
        return "institution"
    if any(
        k in r
        for k in (
            "spatial",
            "arena",
            "site",
            "located",
            "theater",
            "pennine",
            "rural",
            "regional",
            "stronghold",
            "corridor",
            "exposed-in",
            "epicenter",
            "testbed",
        )
    ):
        return "space"
    return "lineage"


# ---------------------------------------------------------------------------
# 1. Macro Epochs (L0)
# ---------------------------------------------------------------------------


def parse_eras() -> list[dict[str, Any]]:
    path = ROOT / "timeline" / "L0_macro_epochs.md"
    txt = path.read_text(encoding="utf-8")
    eras: list[dict[str, Any]] = [
        {
            "id": "E00",
            "span": "1663",
            "start_year": 1663,
            "end_year": 1749,
            "title": ERA_TITLES["E00"],
            "anchors": "1663 年查理二世授予针织工公司皇家特许状，赋予其行业稽查与处理劣质品的权力；1812 年卢德宣言再次援引这份特许状。",
            "boundary": "作为 1750 年前的制度背景单列，不计入主研究分期。",
            "is_prehistory": True,
        }
    ]
    for line in txt.splitlines():
        if not line.startswith("| E"):
            continue
        parts = [p.strip() for p in line.strip("|").split("|")]
        if len(parts) < 4:
            continue
        eid, span, anchors, boundary = parts[0], parts[1], parts[2], parts[3]
        yrs = re.findall(r"\d{4}", span)
        sy = int(yrs[0]) if yrs else 1750
        ey = int(yrs[-1]) if len(yrs) > 1 else sy
        eras.append(
            {
                "id": eid,
                "span": span,
                "start_year": sy,
                "end_year": ey,
                "title": ERA_TITLES.get(eid, eid),
                "anchors": clean_prose(anchors),
                "boundary": clean_prose(boundary),
                "is_prehistory": False,
            }
        )
    return eras


# ---------------------------------------------------------------------------
# 2. Debates (5 Primary + Extended Special Topics)
# ---------------------------------------------------------------------------

PRIMARY_DEBATE_ORDER = [
    "DEB-automation-productivity-bandwagon",
    "DEB-luddism-economic-vs-political",
    "DEB-luddism-to-neo-luddism-continuity",
    "DEB-luddite-ideology-and-rhetoric",
    "DEB-rural-vs-industrial-luddism",
]
SUBDEBATE_IDS = {"DEB-chartism-property-socialism-and-suffrage"}


def parse_debates() -> list[dict[str, Any]]:
    debates = []
    for f in sorted((ROOT / "historiography" / "debates").glob("DEB-*.md")):
        fm, body = parse_fm_and_body(f)
        m_t1 = re.search(r"##\s*\[T1\][^\n]*\n+(.*?)(?=\n##\s|\Z)", body, re.S)
        t1 = clean_prose(m_t1.group(1)) if m_t1 else ""

        m_t2 = re.search(r"##\s*\[T2\][^\n]*\n+(.*?)(?=\n##\s|\Z)", body, re.S)
        positions = []
        if m_t2:
            for line in m_t2.group(1).splitlines():
                if not line.startswith("|"):
                    continue
                if line.startswith("| 学派") or line.startswith("| :---"):
                    continue
                cols = [c.strip() for c in line.strip("|").split("|")]
                if len(cols) >= 5:
                    clms = re.findall(r"CLM-[a-z0-9-]+", cols[3])
                    positions.append(
                        {
                            "school": clean_prose(cols[0]),
                            "representative": clean_prose(cols[1]),
                            "summary": clean_prose(cols[2]),
                            "claims": clms,
                            "blindspots": clean_prose(cols[4]),
                        }
                    )

        did = str(fm.get("id", f.stem))
        era_str = str(fm.get("era", "1811-2030"))
        yrs = re.findall(r"\d{4}", era_str)
        sy = int(yrs[0]) if yrs else 1811
        ey = int(yrs[-1]) if yrs else 2030
        debates.append(
            {
                "id": did,
                "title": clean_prose(str(fm.get("title", f.stem))),
                "era": era_str,
                "start_year": sy,
                "end_year": ey,
                "eras": map_eras_for_span(sy, ey),
                "is_subdebate": did in SUBDEBATE_IDS,
                "core_cards": fm.get("core_cards", []),
                "perspectives": fm.get("perspectives_present", []),
                "t1": t1,
                "positions": positions,
            }
        )

    order_map = {did: idx for idx, did in enumerate(PRIMARY_DEBATE_ORDER)}
    debates.sort(
        key=lambda d: (
            1 if d["is_subdebate"] else 0,
            order_map.get(d["id"], 99),
            d["id"],
        )
    )
    return debates


# ---------------------------------------------------------------------------
# 3. Cards (Core + Extended Granular Topics) + Aliases
# ---------------------------------------------------------------------------

EXTENDED_CARD_IDS = {
    "ORG-wga",
    "ORG-sag-aftra",
    "ORG-amptp",
    "EVT-2024-2025-sag-aftra-video-game-strike",
    "CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue",
    "PER-oliver-the-spy",
    "ORG-mechanics-institutes",
    "CON-mass-petitioning-and-subscriptional-culture",
}


def parse_aliases() -> dict[str, Any]:
    path = ROOT / "graph" / "aliases.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return data.get("entities", {})


FLAGSHIP_CARD_EXPANSIONS: dict[str, dict[str, list[str]]] = {
    "CON-luddism": {
        "t21": [
            "词源首发与三战区爆发（1811–1817）：Luddites 一词据《诺丁汉评论》于 1811 年 11–12 月布尔韦尔森林集会前后首见报端，现存最早署名恐吓信寄于 1811 年 11 月 8 日。1811 年 3 月诺丁汉阿诺德率先毁机，1812 年扩至约克郡西区与兰开夏，司法追诉与拉夫堡案件余波延至 1817 年。",
            "三地冲突机制分化与内政部档案实证：英国国家档案馆 HO 42/119 f.135（1812-01-25）记录受害袜商公布在职工匠“足价”清单自证清白，HO 42/120 f.3-4（1812-02-06）治安官 Baker 确认核心动因为低价袜商压价且追查外地组织唆使“查无实据”。东米德兰兹反击用老旧宽幅袜机制作低价裁片袜（cut-ups）并援引 1663 年皇家特许状；约克西区在 1809 年毛纺保护法被废后反对起绒机与剪切机；兰开夏则与手织工贫困、粮价上涨及议会改革并流。",
            "高国家能力镇压、地下结社与 1850 年结构转型：1812 年《破坏织机法》将特定毁坏列为死罪并部署约 12,000 名正规军进驻工业区。钱乘旦统计曼彻斯特 38 人案含手织工 12 人、约克受审 66 人中剪毛工占 29 人，并据棉纺厂数（1787 年 143 家增至 1850 年 1,407 家）与手织工缩减（1820 年代约 24 万至 1862 年不足 3,000 人）论证 1850 年后手工激进派向工厂工会转型。",
            "词义演变与当代再政治化（19 世纪末–2030）：19 世纪后期起“卢德分子”逐渐被固着为“盲目反对新技术”的贬义标签；20 世纪后期至 2020 年代，生态批评、劳动过程理论、自由软件与生成式 AI 劳工谈判重新将其转化为追问技术控制权与分配规则的分析参照。",
        ],
        "t23": [
            "社会史与社区抗争派（E. P. Thompson 1963; Craig Calhoun 1982）：汤普森将其定性为夹在旧行会传统与现代工会之间的“半造反运动”；卡尔霍恩以“反应性激进主义”解释手工业者如何依托紧密社区网络与日常惯习动员反资本主义抗争，并强调需区分其集体行会防御意识与后世政治右翼保守主义。",
            "实证修正与比较工业史派（Malcolm I. Thomis 1970; Adrian Randall 1991/1995; Matthew Roberts 2017）：汤米斯反驳全国革命阴谋说，视毁机为战时商业危机与合法申诉受阻下的理性施压政策；兰德尔指出“抗议源于机器应用方式而非发明本身”；罗伯茨量化东米德兰兹 123 起独立毁机多发于农业—手工业混杂乡村（市区仅 16 起）。",
            "国家能力、社会运动与阶级形成界线（Charles Tilly 1995/2004; Ira Katznelson 1986; Perry Anderson 1964）：蒂利指出 1811–1816 夜间隐蔽毁机尚未合体为 1818–1834 年全国化、模块化的 WUNC 社会运动；卡茨内尔森提醒无产阶级化不能自动推导出集体革命行动；安德森以葛兰西式行会防御意识概括其历史局限。",
            "长期经济史与当代符号对照（Carl Benedikt Frey 2019; Steven E. Jones 2006; Paul Donovan 2020）：弗雷以 1780–1840 年人均产出增 46% 而周薪仅增 12%、工时增 20% 的“恩格斯停顿”承认“卢德分子在当时经济处境上是正确的”，但指出现代选民可通过选票介入；琼斯强调新旧卢德的媒介断裂，多诺万则将“现代卢德”界定为阻碍人力资本配置的市场偏见（须与工匠原初抗争区分）。",
        ],
    },
    "CON-deskilling-labor-process": {
        "t21": [
            "工业革命期童工替换与利润挤压（1784–1835）：1812 年 3 月曼彻斯特传单《致织工同胞！》在论证机械化扩大雇佣四倍时坦言儿童借机器可自食其力；一磅细纱售价与原棉差价由 1784 年 8s11d 降至 1812 年 1s、1832 年 4d，博尔顿手织工周薪从 1795 年 33s 降至 1815 年 14s、1829–1834 年 5s6d（净 4s1.5d）。兰德尔汇总毛纺各工序机械置换约四分之三相关用工，1834 年纺织厂成年劳力中女工（102,812 人）多于男工（88,859 人）。",
            "手工工场与垄断时期的管理演进（1832–1979）：从巴贝奇按子工序最低技能购买劳力的拆分原则、泰罗科学管理将构想集中进计划室，到战后数控机床兴起。布雷弗曼引密歇根大学调查指常规机工（4 年）与数控操作工（4 个月）培训成本比为 12:1，布赖特考察 13 家先进厂证实自动化过第 5 级后技艺需求回落；同时白领周薪中位数（1971 年 5 月 115 美元）已低于非农普通工（117 美元）与机械操作工（120 美元）。",
            "车间同意机制与数控路线政治选择（1944–1984）：布若威重访 1944–45 同车间揭示工人与工头在 140% 封顶的“赶工游戏”中建立“内部劳动力市场”（扩至 12 岗级配 SUB 失业金）与申诉程序，将冲突留在单个企业内部。诺布尔追踪录放式（R/P）机床虽契合占金属加工超 90% 的小批量作业，却被空军逾 6,000 万美元资助 MIT 研发数控（NC）的路线取代；GE 林恩厂试点撤走工头并录得 19 万美元净节约，仍在 1975-04-07 被总部中止以收回管理权限。",
            "后工业控制升级与 AI 租金消散争议（1988–2030）：数字监控延伸至平台派单、仓库实时采集与生成式 AI。阿西莫格鲁与雷斯特雷波（2024/2025）测算 1980–2016 年美国自动化倾向替代支付约 35% 租金溢价的高薪工种（70–90 分位受损最重），解释了组间工资不平等扩大的 52% 与非大学学历男性实际工资下跌 8.0%，而配置效率恶化抵消了 60%–90% 的成本节约增益。",
        ],
        "t23": [
            "劳动过程正统派与等级规训优先论（Karl Marx 1867; Stephen A. Marglin 1974; Harry Braverman 1974）：马克思阐明大工业以自动体系吸纳与贬低活劳动技艺；马格林以 1814–21 年制针厂无工序薪差、矿井复合长壁法自治增产 20% 与早期无动力工厂证明集中与层级首先出于劳动规训与防盗，而非单纯技术效率；布雷弗曼奠定去技能化与“构想—执行分离”核心范畴。",
            "车间同意与工业管理特权（Michael Burawoy 1979; David F. Noble 1984/1995）：布若威修正布雷弗曼单向强制观，指出垄断期厂方在收紧规则边界的同时扩大有限自主选择以制造同意；诺布尔则以 GE 林恩试点被强行中止（尽管 1969 年主管代行曾致 25 万美元返工废品）证明当车间自治威胁管理权威时，权力考量高于直接产量。",
            "后布雷弗曼修正与性别建构批判（Paul Thompson 1989; Shoshana Zuboff 1988）：保罗·汤普森打破“手艺黄金时代”与单线去技能化假设，以考文垂按章作业、莱斯特亚裔女工罢工及计算机编程随岗位地位升降发生性别再贴标证明技能评估具有社会与性别建构性；祖博夫则区分抽空技能的“自动化”与依赖智力阐释的“信息化”双重潜能。",
            "任务经济学模型与集体规制路径（Daron Acemoglu & Pascual Restrepo 2024/2025; EU Directive 2024/2831）：经济学者在实证自动化引发高租金岗位替代与工资压缩的同时，仍将工人租金视作扭曲市场雇佣边际的楔子；批判劳动史与欧盟指令等制度路径则着力以协商与监督规则制约技术替代边界。",
        ],
    },
    "CON-algorithmic-management": {
        "t21": [
            "制度原型与数字游戏化控制（1832–2018）：溯源于巴贝奇分工原则、泰罗计划室拆解（1911）与 GE CommanDir 中央数控追踪，至网约车与外包平台演变为盲派单、前置定价与星级评分自动封号。Rosenblat（2018）2014–2018 年美加 25 城田野（400 余次观察与 125 份访谈）揭示平台以“软件终端用户”定义规避雇主责任；Wood 等（2019）东南亚与非洲六国样本（107 访谈、679 问卷）显示表面高自主性与周均 16 小时无酬找活并存。",
            "伪自动化、幽灵劳工与跨国内容审核链（2014–2023）：Huws（2014）概括数字泰罗制五重控制与商品化循环；Gray & Suri（2019）与 Phil Jones（2021）指出众多“自主算法”背后是依赖保密协议与计件平台隐藏的幽灵劳工及微工作（MTurk 约 90% 任务低于 0.10 美元）；Sarah T. Roberts（2019）追踪马尼拉外包网络如何承接商业内容审核与心理创伤。",
            "算法工资歧视与行业集体谈判对抗（2019–2026）：Dubal（2023）依据加州 8 年民族志指出个性化动态定价打破传统同工同酬底线（加州 Prop 22 斥资 2 亿美元巩固独立承包商身份并设 7/8 修法门槛）；工人端则发展出众包反审计、物理等候区与加密群聊联动（Cant 2019）、布鲁塞尔 12 国骑手联盟（Woodcock 2021）、2022 年亚马逊 JFK8 建会及好莱坞 2023/2026 数字替身协议。",
            "法定硬法禁区与 AI 经济争议边界（2023–2026）：2024 年 10 月欧盟签署《平台工作指令》（2026-12-02 转换截止），第 7 条设立六项数据处理禁区、第 10(5) 条禁纯自动化解雇并要求带覆写权的人工复核，但未禁止单次任务动态计价；同期 Brynjolfsson 等（2024）以 5,172 名客服实证生成式 AI 提效 15.2% 并压缩新手技能差距，Acemoglu（2024）依 Hulten 定理测算 10 年 TFP 增幅不超过 0.53%–0.66%。",
        ],
        "t23": [
            "劳动过程数字化延续与数据禁令路径（Harry Braverman 1974 延续; David F. Noble 1984; Veena Dubal 2023; Jamie Woodcock 2021/2026）：将算法视为构想—执行分离与数控锁权的数字化延续。杜巴尔论证仅靠 GDPR 透明披露不足以纠正薪资算法黑箱，主张以法定绝对禁令确立工资下限；伍德科克从技术构成与社会构成向政治构成“跃迁”解释城市骑手登出停工。",
            "自主—控制悖论与职场抵抗光谱（Alex Wood et al. 2019; Alex Rosenblat 2018; Callum Cant 2019; Cory Doctorow 2025）：伍德等引入象征权力解释声誉评分如何在缺乏打卡监控时仍驱动自我加速；罗森布拉特与坎特分别记录司机论坛与骑手线下等候区的隐形组织，同时指出纯线上群体更难稳定转化为工会；多克托罗以“逆向半人马”区分被算法驱动的人与辅助人的工具。",
            "任务互补性与自动化极限论（David H. Autor 2015/2024; Aaron Benanav 2020; Daron Acemoglu & Simon Johnson 2023）：奥托以波兰尼悖论证伪万物全自动取代，归因于常规岗萎缩导致美国四大中层岗占比由 60% 降至 46%；贝纳纳夫以产能过剩而非自动化解释制造用工萎缩；阿西莫格鲁等界定缺乏增效却压低报酬的监控属“租金转移”与“平庸自动化”。",
            "行星资源外化与制度规制调适（Kate Crawford 2021; EU Directive 2024/2831）：克劳福德将算法管理还原为锂矿开采、高耗水电算力基地与国防警务系统共同构成的物质链条；欧盟与 ILO 政策研究则探索以暴露评估、人类监督、工时保护与工会参与权约束算法不对称。",
        ],
    },
    "CON-machine-breaking": {
        "t21": [
            "前卢德选择性抗争与行会约束（1675–1810）：17–18 世纪英格兰手工业者在合法工会缺失时期将针对性破坏机器或剪布作为经济谈判与防工贼手段。典型选择性体现在 1778–1780 年兰开夏民众摧毁水力大型厂房却放过 24 锭以下家用珍妮机，以及 1802 年威尔特郡与约克西区仅针对起绒机与剪切机而不破坏其余厂产。",
            "1811–1826 年工业区毁机高峰与三郡差异：1811–1812 年东米德兰兹摧毁约 1,000 台针织机（专打降薪与违规制作裁片袜的系统行为，而非新发明）；1812 年约克西区毛呢剪绒工使用“大伊诺克”重锤定向砸毁 10 把大剪与起绒设备，4 月罗福尔兹夜袭遇挫后转为夺枪；兰开夏 1812 交织焚厂与粮荒抗议，1826 年 Bury 织工砸动力织机时明确要求“别碰窗户”。",
            "乡村脱粒机风潮与海外比较序列（1812–1978）：1812 年霍伯里圈地与约克西区脱粒机纵火体现城乡抗争联动；1830 年斯温暴动在 22 郡摧毁至少 387 台脱粒机（19 人处决、481 人流放），农场主在麦价压力与动荡下自拆机器（auto-Luddism），令南部脱粒机退场近二十年；1970–1978 年马来西亚塞达卡稻农夜间拆卸联合收割机零件并倾倒砂石，却因跨村雇工流动未能阻挡机械化。",
            "非毁损停工转型与现代工业怠工桥梁（1831–2020s）：蒂利统计 1831–1834 年全英 4,484 起公开抗争性集会中毁机已降至仅 5 起（0.11%）。1842 年“拔塞停摆”转以拔锅炉塞、扒炉火停止动力却保全机器本体；20 世纪 IWW 弗林（1917）将怠工系统化为慢干、按章怠工与拆除关键零件，与当代骑手登出罢工及科技从业者拒绝建设监控项目构成跨世纪比较坐标。",
        ],
        "t23": [
            "工具理性谈判 vs 政治激进前奏（Eric Hobsbawm 1952; E. P. Thompson 1963; Adrian Randall 1995）：霍布斯鲍姆区分两类毁机，论证其系无正规工会时的功能性“以暴动行集体谈判”；汤普森揭示部分区段与反战、议会改革及地下宣誓的政治融合；兰德尔指出“抗议源于机器应用方式而非发明本身”，局部毁机曾将部分地区机械化推迟数年至数十年。",
            "国家镇压、剧目转型与地理缓冲（Malcolm I. Thomis 1970; Charles Tilly 1995; Bruno Caprettini & Hans-Joachim Voth 2020）：汤米斯与英国国家档案（如 Lenton 五台足价袜机悬赏及 Clifton 归还布匹记录）说明行动受局部行业规则与社区限度约束；蒂利借 8,088 起抗争性集会统计展示 1830 后公开游行、请愿逐步取代毁机；卡普雷蒂尼与福特在 9,674 教区发现靠近制造业中心的教区脱粒机骚乱系数降至远离区的三分之一。",
            "古典经济学平反与劳动过程重估（David Ricardo 1821; Karl Marx 1844/1867; F. W. Taylor 1911; Elizabeth Gurley Flynn 1917）：李嘉图在第 31 章承认工人抵制损害自身的机械化“符合政治经济学正确原则”；青年马克思肯定 1844 年西里西亚织工既毁机器又焚账簿，《资本论》则主张区分“机器本身”与“资本主义应用”；泰罗所称“系统怠工”与 IWW“有意识撤回效率”在管理学与工运史上构成对称定义。",
        ],
    },
    "CON-neo-luddism": {
        "t21": [
            "概念先声与 1990 年代生态批判纲领（1863–1995）：早在 19 世纪，塞缪尔·巴特勒（1863）以进化论反讽机器支配，威廉·莫里斯（1884）则区分改善苦役的机器公用与节制机械以保全工艺愉悦。1990 年代 Chellis Glendinning 与 Kirkpatrick Sale 正式提出“新卢德主义”纲领，反对技术中性论并倡议地方社区尺度限制（Sale 亦自承支持者多属生计未直接受机械替代的生态与知识分子群体）。",
            "“当下时态”车间劳工路线（1975–1999）：大卫·诺布尔（1993/1995）反对把卢德主义博物馆化，提出聚焦制造业与办公自动化一线的“当下时态卢德主义”，举例 1975 年印刷工抵制、挪威与丹麦的技术否决权法案及卢卡斯航空替代生产计划；Robins & Webster（1999）早于 Jones 批驳封闭社区怀旧，倡以都市集体力量重占信息使用价值。",
            "平台零工、自由软件与政治减速主义（2003–2021）：Silver（2003）从 1870–1996 年 168 国数据区分防御性反噬与新阶级建构；Phil Jones（2021）认为云端分发微工作难以物理“砸机”，2020 年圣保罗骑手实体封锁与 Woodcock 所记登出罢工才是有效停工点；Gavin Mueller（2021）整合自由软件、维修权与科技雇员拒绝，提出争夺发展方向控制权的“政治减速主义”。",
            "生成式 AI 再政治化与制度博弈（2023–2026）：Brian Merchant（2023）与 Jathan Sadowski（2024–2025）记录创意劳工拒斥生成式 AI 替代及 Z 世代存手机俱乐部并置的公共回潮；制度端则在欧盟《平台工作指令》数据禁令、WGA 2023/2026 商业训练通知权、SAG-AFTRA 数字替身护栏与美各州数据中心暂停令间持续拉锯。",
        ],
        "t23": [
            "生态道德反叛 vs 阶级劳动过程路线（Kirkpatrick Sale 1995 vs David F. Noble 1995, Gavin Mueller 2021, Kevin Robins & Frank Webster 1999）：生态新卢德从文明生态极限批判现代工业体系，却易滑向将技术视作独立恶魔的逆向决定论与田园怀旧；车间与阶级派坚持“并不存在抽象的‘技术’，只存在特定权力布局下的具体设备”，严分学术制度批判与个人暴力事件。",
            "历史延续性断裂论 vs 公共史与数字构成延续（Steven E. Jones 2006 vs Brian Merchant 2023, Jamie Woodcock 2026）：琼斯论证“新卢德”经浪漫主义小说化与 1950 年代“两种文化”论战重构，是 20 世纪的逆向构词而非 1811 年工匠组织的直接延续；麦钱特与伍德科克则从成本转嫁决策和平台阶级构成视角指出两代抗争在剥夺职场决策权方面具同源结构冲突。",
            "市场偏见重译与数字排毒边界（Paul Donovan 2020 vs Veena Dubal 2023, Cory Doctorow 2025）：多诺万代表自由市场话语，将抵制人力资本流动与歧视性排斥贴上“21 世纪卢德”贬义标签；杜巴尔与多克托罗则强调当代反制的核心不是个人戒断屏幕，而是通过立法禁令与行业集体谈判拆除算法工资压低与 AI 责任黑洞。",
        ],
    },
    "EVT-1811-1816-luddite-risings": {
        "t21": [
            "制度背景与阿诺德首发（1799–1811-12）：1799–1800 年《反结社法》压制合法工会，1809 年毛纺业保护法废除关闭议会申诉路径，叠加对法战争封锁导致的出口积压与高粮价，引发冲突。1811 年 3 月 11 日诺丁汉阿诺德率先发生大规模毁机（文献并存 60 与 80 台口径）；11 月布尔韦尔集会与“内德·卢德”署名信将冲突推向系统化，年末政府启动重兵调防。",
            "三战区同步高潮与议会立法镇压（1812）：诺丁汉春季以游击夜袭打击减薪宽幅袜机与裁片袜，3 月 20 日议会御准《破坏织机法》将特定毁坏定为死罪，骚乱各郡部署兵力约 12,000 人。4 月起约克郡西区与兰开夏接续爆发，4 月 11 日夜约 150 名袭击者攻打武装设防的罗福尔兹磨坊失利并致 2 人伤重身亡，28 日厂主霍斯福尔遇袭（后身亡），西莱丁遂转为夜间夺枪；同期兰开夏爆发厂房焚烧、粮暴与“曼彻斯特 38 人案”。",
            "约克特别法庭整肃与后期复燃（1813–1817）：1813 年 1 月约克特别法庭分两批处决 17 人（8 日因谋杀霍斯福尔绞死 3 人，16 日因攻厂与抢枪劫掠绞死 14 人），暂缓北方暴力。此后诺丁汉与莱斯特一带于 1814 年与 1816 年因经济低迷复燃，6 月拉夫堡 Heathcoat 蕾丝厂遭毁导致 Towle 于 1816 年受绞，1817 年另有 6 人被处决（合 7 人）；同年 6 月彭特里奇起义属战后议会改革镇压余波，不应直接等同狭义卢德。",
            "统计边界与一手档案核对：罗伯茨考订 1811–1812 年东米德兰兹 151 起报告事件与 123 起诺丁汉郡独立毁机属不同统计口径（后者仅 16 起发生于市区）；英国国家档案馆原卷亦揭示部分教案二手综述存在数量简化（如 Lenton HO 42/119 实毁五台足价袜机）或档号误植，需回溯原件核对。",
        ],
        "t23": [
            "半造反地下政治论 vs 分散经济保卫论（E. P. Thompson 1963 vs Malcolm I. Thomis 1970）：汤普森主张毁机表面围绕行会工资，实则与“黑灯照”、秘密宣誓及反专制地下激进传统汇流并游走于准起义边缘；汤米斯逐案清点后指出不存在跨郡全国司令部，多数行动属低协作度的地方经济自卫，后期抢枪掺杂刑事劫掠。",
            "前卢德工业延续与乡村结构缓冲（Adrian Randall 1995; Matthew Roberts 2017; Katrina Navickas 2011）：兰德尔将该时期放回 1776 年以来的反机械化连续谱；纳维茨卡斯与罗伯茨分别从西莱丁半乡村脱粒机—圈地联动与诺丁汉散村地形及权宜生计萎缩，解释了国家驻军为何难以遏制乡村夜袭。",
            "法治意识形态、议会反对与早期马克思定标（Historic Hansard 1812; J. L. & B. Hammond 1919; E. P. Thompson 1975; Karl Marx 1844/1867）：1812 年上下院档案保存了拜伦与霍兰德勋爵从宪政比例原则与反战立场反对死刑法的辩论（同时并不认同工匠特许状主张）；哈蒙德揭露密探挑唆体制；青年马克思肯定 1844 年西里西亚既毁机器又焚账簿，《资本论》则将 1811–1816 年归为学会分辨机器资本主义应用的前阶段。",
        ],
    },
    "INS-home-office": {
        "t21": [
            "机构职权与中央—地方联动机制（1811–1817）：现代专业警察体系建立之前，内政部（1811–1812 年 6 月由 Richard Ryder 主持，随后由 Lord Sidmouth 执掌，财政部律师 Henry Hobhouse 负责法律协调）直接充当镇压卢德运动的中央统筹机关。部内依靠郡守（如西区 Fitzwilliam 伯爵）、地方治安官（如 Radcliffe、Fletcher）并派遣鲍街警官 Conant 与 Baker 赴中部办案。",
            "兵力调派、地方僵局与约克法庭分诊（1811–1813）：内政部统筹在各骚乱郡累计部署约 12,000 名正规军以弥补警力不足。但在诺丁汉郡散村地带，治安官频遭匿名威胁且“值守与巡防”制在约克西区仅两镇区落地；为此，1813 年 1 月约克特别法庭有意避开举证艰难的叛国罪，专攻谋杀与抢枪重罪立威后随大赦收束追捕。",
            "HO 40/42 档案形成与原卷校准：HO 40/42 既保存了密探的跨界猜测与地方恐慌警报，也意外原样留存了拉德福德宣言与袜商自证“足价”清单。近来对 TNA HO 42/119 f.135（Lenton 实毁五台足价袜机且私商悬赏占 62.5%）、HO 42/120 f.3-4（1812-02-06 查无外地组织唆使证据并记录 Clifton 次日归还布匹）与 HO 40/1/1 f.108（曼彻斯特拥机传单）的核对，有效纠正了部分二手教案误读。",
        ],
        "t23": [
            "密探偏斜与档案批判学（J. L. & B. Hammond 1919 vs E. P. Thompson 1963/1968 vs Malcolm I. Thomis 1970）：哈蒙德首开挖掘 HO 40/42 与密探体制先河；汤普森警示密探为换取报酬而放大阴谋并扭曲视听，主张结合民间口述传统（Frank Peel）与 Radcliffe MSS 复原实情；汤米斯则以梅特兰将军务实研判为核心，论证内政部总体呈实用主义危机处置，并非持续的意识形态恐慌。",
            "法律双重性与镇压边界（Historic Hansard 1812; E. P. Thompson 1975; Eric Hobsbawm 1959）：议会档案证实在未依 1788 旧法定罪一人且拒绝经济调查下，内阁仓促推出死刑与强制报案条款；但汤普森（1975）“法治双重性”亦说明独立陪审团（如曼彻斯特 38 人案无罪开释）对政府起诉构成实际制衡；霍布斯鲍姆则指出官方将传统行会盟誓视作必然政治颠覆属认知误读。",
            "反工会国家建构视角（J. L. & B. Hammond 1917; Charles Tilly 2004）：哈蒙德夫妇指出国家借《反结社法》、155 座国内兵营与倾向雇主的地方治安官实行对工会的制度压制（须与地方治安官内部分化史料互校）；蒂利从长时段国家能力角度强调英国内政部依赖常规军队与特设巡回法庭维持高强制力并塑形了抗争者的信任网络策略。",
        ],
    },
    "LOC-nottinghamshire": {
        "t21": [
            "行业危机与“裁剪品（cut-ups）”劳资冲突（1811 前夕）：威廉·李（1589）发明的织袜机在当地已沿用两个世纪，1811–1812 年抗争并非针对新发明，而是针对拿破仑战争出口阻塞、五分之一工匠失业下部分袜商强扣机租并改用宽幅老机生产劣质低价裁片袜及压低计件工价的商业行为。",
            "乡村空间爆发与“内德·卢德”发源（1811-03–1812-03）：2 月至 3 月间东米德兰兹累计发生 151 起独立报告事件，诺丁汉郡占 123 起独立毁机（其中仅 16 起位于诺丁汉市区，涉案 23 处核实地点中位人口仅 1,160，三大村农业户占 27.7%）。1811 年 11 月布尔韦尔集会后，“内德·卢德办公室”援引 1663 年查理二世皇家特许状自命合法执法；尽管内政部急调 1,800–1,900 名骑步兵驻扎，散村地形与底楼工坊仍令防堵极难。",
            "圈地剥夺与权宜生计退路收缩（1787–1813）：全郡 1787–1810 年累计圈地 84,475 英亩（巴斯福德近 1,500 英亩公地未留公用），失去拾柴权令冬季燃料花费骤增；加之 Broxtowe 百户区教区济贫苛刻（1813 年三核心村受救济仅 554 人，远低于互助会会员 1,397 人），乡村针织工家庭预算陷入绝境（1811 年 12 月德比袜工周薪仅 10s6d 而硬性开支达 11s6d），推高了 17 起夜间辅助纵火案。",
            "市区请愿分流与 1816–1817 年拉夫堡收尾：1812 年 2–7 月亨森领导针织工联合委员会发起跨郡请愿并在诺丁汉市区收获 2,629 签名（终在上院遭否），乡村工匠则相对冷淡并保留直接行动。死刑立法与驻军压力平息首轮高潮后，1814 及 1816 年拉夫堡 Heathcoat 蕾丝厂遇袭再度激发追捕，共导致 Towle（1816）及 1817 年 6 名同案者合计 7 人受绞。",
        ],
        "t23": [
            "行会合法性与非新发明共识（J. L. & B. Hammond 1919; Kevin Binfield 2004; E. P. Thompson 1963）：哈蒙德夫妇最早破除“诺丁汉捣毁新发明”误读，点明目标系违例生产裁片袜的旧式宽幅机；宾菲尔德借助 M10 宣言等文告论证诺丁汉工匠建立了一套立足 1663 年皇家特许状法权与同业协定的“道德-经济政体”；汤普森补充了地下民主政治话语。",
            "乡村“粗糙文化”与城乡策略分裂（Matthew Roberts 2017; Malcolm I. Thomis 1970）：罗伯茨凭 123 起仅 16 起在市区的定量分布修正了既往聚焦城区请愿派的偏颇，强调散村邻里忠诚、生计脆弱与暴力抗争在特定生命周期下的理性逻辑；汤米斯则聚焦后期个别行动向普通索财的滑坡及商业萧条归因。",
            "一手议会与国家档案精校（Historic Hansard 1812; TNA OGL 1812）：议会辩论记录（含拜伦勋爵上院演说）呈现了城市工商业对“蜘蛛网货”破坏信誉的担忧与重刑分歧；TNA HO 42/119 f.135 与 HO 42/120 f.3-4 实证诺丁汉行动者在 1812 年初确以维持足价表为核心诉求，且地方治安记录未证实外地统筹唆使。",
        ],
    },
    "POL-1812-frame-breaking-act": {
        "t21": [
            "仓促提案与议会辩论分歧（1812-02）：尽管 1788 年《保护织袜机法》（28 Geo. 3 c. 55）流放惩罚条款此前从未获成功定罪适用，且内阁拒绝设立事实调查委员会核查诺丁汉薪资与实物抵薪苦难，政府仍于 1812 年 2 月 14 日提出将破坏织袜或蕾丝机及相关设备升格死罪的法案。2 月 27 日拜伦勋爵在上院发表处女演说痛斥政府对穷苦劳工与长期战争致贫的漠视，霍兰德、格伦维尔与格雷等人提出抗议仍以 17:32 败北。",
            "法条效力与强制报案机制（1812-03-20）：该法（52 Geo. III c. 16）于 1812 年 3 月 20 日获御准生效，除剥夺涉案特定织机、器具毁坏者的教士免死特权并处死罪外，还要求机主于 48 小时内向治安官报案（否则构成轻罪）。同年 3 月 17 日（法效日前涉案者）诺丁汉春季巡回法庭由 Bailey 主审，已判处多名青年织袜工（Thomis 录 5 名 16–21 岁者，Roberts 另记 7 人流放口径）7–14 年流放。",
            "联动《禁止非法宣誓法》与请愿案受挫（1812-07）：继 5 月北方暗杀与骚乱升级后，议会于 7 月 9 日通过 52 Geo. III c. 104 严惩主持或参与叛乱或重罪宣誓者；同月，亨森推动的针织业规制与禁止劣质品法案先在下院被删去核心管制条款，复于 7 月 25 日在上院彻底遭否决，封闭了中部工匠的温和救济渠道。",
            "暂行期届满与 1813 年替代废止：原定有效期至 1814 年的死刑条款随着北方局势表面趋稳，于 1813 年 12 月 20 日由 54 Geo. III c. 42 废止，改回加重流放刑期（保留对既遂先前行为的追诉效力），但其短期强硬立法已在工匠记忆中深刻刻印了国家偏袒资方的角色形象。",
        ],
        "t23": [
            "国家镇压逻辑与反效果评估（Malcolm I. Thomis 1970 vs Historic Hansard 1812）：汤米斯认为该法体现当局务实恐吓，但极端死刑威胁在实践中反而抑制了社区知情者的告密意愿，使取证定罪率极低（且政府并未借此全面中止《人身保护令》）；议会辩论原始档案揭示利物浦等大臣承认照抄非死刑法宽泛措辞、否决被告委托律师修订，而拜伦等辉格贵族虽批驳死刑过度仍共享古典机械进步教条。",
            "请愿落空与北方地下宣誓催化（E. P. Thompson 1963/1975; Kevin Binfield 2004）：汤普森主张死刑法案与亨森规范案同年破产共同刺激工匠由公开申诉转向地下宣誓与激烈抵制（同时也以其 1975 年“法治双重性”说明陪审团无罪判决仍具独立制衡）；宾菲尔德通过校勘约克郡 Y5 信原件（撤回后世补字 till），审慎保留了写信者是否已彻底绝望于议会的文本解释边界。",
            "社会史与密探构陷互参（J. L. & B. Hammond 1919）：哈蒙德夫妇将该法案与秘密委员会报告并置，阐明摄政内阁在缺乏社会政策工具下以刑罚严峻性掩盖信息恐慌与治安失能，并与诺丁汉卢德《宣言》相互引用形成针锋相对的主权法权话语对抗。",
        ],
    },
}


def _clean_block_item(raw: str, drop_scaff: bool) -> str:
    s = raw
    if drop_scaff and ("[T3]" in s or "CLM-*" in s):
        s = re.sub(r"[；;]?[^；;。]*(?:CLM-\*|2\.2|\[T3\])[^。]*", "", s)
    return clean_prose(s)


def _parse_section_blocks(raw_sec: str, drop_scaff: bool = False) -> list[str]:
    """Parse top-level (- or 1.) and indented child sub-items without orphans or truncation."""
    items: list[dict[str, Any]] = []
    in_child = False
    for ln in raw_sec.splitlines():
        if not ln.strip():
            continue
        m_sub = re.match(r"^\s{2,}(?:-|•|\*|\d+\.)\s+(.+)$", ln)
        m_top = re.match(r"^(?:-|•|\*|\d+\.)\s+(.+)$", ln)
        if m_sub and items:
            c = _clean_block_item(m_sub.group(1), drop_scaff)
            if len(c) > 4:
                items[-1]["children"].append(c)
                in_child = True
        elif m_top:
            h = _clean_block_item(m_top.group(1), drop_scaff)
            if len(h) > 4:
                items.append({"head": h, "children": []})
                in_child = False
        elif ln.startswith("  ") and items:
            c = _clean_block_item(ln.strip(), drop_scaff)
            if len(c) > 4:
                if in_child and items[-1]["children"]:
                    items[-1]["children"][-1] = items[-1]["children"][-1] + " " + c
                else:
                    items[-1]["head"] = (items[-1]["head"] + " " + c).strip()
    out: list[str] = []
    for it in items:
        if it["children"]:
            out.append(it["head"] + "\n" + "\n".join(it["children"]))
        else:
            out.append(it["head"])
    if not out and raw_sec.strip():
        cleaned = clean_prose(raw_sec)
        if len(cleaned) > 6:
            out.append(cleaned)
    return out


def parse_cards(aliases_map: dict[str, Any]) -> list[dict[str, Any]]:
    cards = []
    for f in sorted((ROOT / "cards").glob("*/*.md")):
        fm, body = parse_fm_and_body(f)
        cid = fm.get("id", f.stem)
        ctype = fm.get("type", f.parent.name.rstrip("s"))
        title = str(fm.get("title", cid))
        names = fm.get("names") or {}
        alias_entry = aliases_map.get(cid, {})
        en = names.get("en") or alias_entry.get("en") or ""
        aliases = list(dict.fromkeys((names.get("aliases") or []) + (alias_entry.get("aliases") or [])))

        dates = fm.get("dates") or {}
        start_ns = str(dates.get("start_ns") or "")
        end_ns = str(dates.get("end_ns") or "")
        sy = extract_year(start_ns)
        ey = extract_year(end_ns)

        m_t1 = re.search(r"##\s*\[T1\][^\n]*\n+(.*?)(?=\n##\s|\Z)", body, re.S)
        t1 = clean_prose(m_t1.group(1)) if m_t1 else ""

        m_21 = re.search(r"###\s*2\.1[^\n]*\n+(.*?)(?=\n###\s|\n##\s|\Z)", body, re.S)
        t21_bullets = _parse_section_blocks(m_21.group(1), drop_scaff=False) if m_21 else []

        m_23 = re.search(r"###\s*2\.3[^\n]*\n+(.*?)(?=\n##\s|\Z)", body, re.S)
        t23_bullets = _parse_section_blocks(m_23.group(1), drop_scaff=True) if m_23 else []

        if cid in FLAGSHIP_CARD_EXPANSIONS:
            exp = FLAGSHIP_CARD_EXPANSIONS[cid]
            t21_bullets = [clean_prose(x) for x in exp.get("t21", t21_bullets)]
            t23_bullets = [clean_prose(x) for x in exp.get("t23", t23_bullets)]

        claims_ref = sorted(set(re.findall(r"CLM-[a-z0-9-]+", body)))
        debates_ref = sorted(
            set(fm.get("related_debates") or []) | set(re.findall(r"DEB-[a-z0-9-]+", body))
        )

        cards.append(
            {
                "id": cid,
                "type": ctype,
                "type_zh": TYPE_ZH.get(ctype, ctype),
                "title": title,
                "en": en,
                "aliases": aliases,
                "path": str(f.relative_to(ROOT)).replace("\\", "/"),
                "start_ns": start_ns,
                "end_ns": end_ns,
                "start_year": sy,
                "end_year": ey,
                "eras": map_eras_for_span(sy, ey),
                "display_tier": "extended" if cid in EXTENDED_CARD_IDS else "core",
                "perspectives": fm.get("perspectives_present") or [],
                "t1": t1,
                "t21": t21_bullets,
                "t23": t23_bullets,
                "claims_ref": claims_ref,
                "debates_ref": debates_ref,
            }
        )
    return cards


# ---------------------------------------------------------------------------
# 4. Graph Edges (273 directed -> 190 undirected pairs, preserving direction)
# ---------------------------------------------------------------------------


def parse_edges() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    path = ROOT / "graph" / "edges.jsonl"
    directed = []
    pair_map: dict[tuple[str, str], list[dict[str, Any]]] = collections.defaultdict(list)
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            obj = json.loads(line)
            item = {
                "source": obj["source"],
                "target": obj["target"],
                "relation": obj["relation"],
                "relation_zh": rel_to_zh(obj["relation"]),
                "rel_group": rel_group(obj["relation"]),
                "period": str(obj.get("period") or ""),
                "digest": clean_prose(str(obj.get("digest") or "")),
                "evidence": obj.get("evidence") or [],
            }
            directed.append(item)
            pair = tuple(sorted((obj["source"], obj["target"])))
            pair_map[pair].append(item)

    pairs = []
    for (u, v), items in sorted(pair_map.items()):
        has_uv = any(x["source"] == u and x["target"] == v for x in items)
        has_vu = any(x["source"] == v and x["target"] == u for x in items)
        primary = items[0]
        if len(items) == 1:
            src, tgt = primary["source"], primary["target"]
            bidir = False
            multi = False
            label = primary["relation_zh"]
        else:
            src, tgt = u, v
            bidir = has_uv and has_vu
            multi = True
            if not bidir and has_vu and not has_uv:
                src, tgt = v, u
            label = f"{'双向' if bidir else '多项'}关系({len(items)})"
        pairs.append(
            {
                "u": src,
                "v": tgt,
                "bidirectional": bidir,
                "multi": multi,
                "rel_group": primary["rel_group"],
                "label": label,
                "items": items,
            }
        )
    return directed, pairs


# ---------------------------------------------------------------------------
# 5. Timeline Ledger (with cross-era display equilibrium overrides)
# ---------------------------------------------------------------------------

TIMELINE_ERA_OVERRIDES = {
    "TL-1819-08-16-peterloo-massacre": "E03",
}

DEMOTE_TL_L1_TO_L2 = {
    "TL-1933-04-06-swg-union-reorganized",
    "TL-1933-07-12-sag-incorporated",
    "TL-1937-05-08-sag-first-studio-contract",
    "TL-1941-06-swg-first-mba",
    "TL-1954-11-wga-east-west-confederation",
    "TL-1982-02-amptp-unified",
    "TL-2012-03-30-sag-aftra-merger",
    "TL-2016-10-21-sagaftra-first-ima-strike",
    "TL-2023-09-25-wga-tentative",
    "TL-2023-09-27-wga-strike-ends",
    "TL-2023-11-09-sag-aftra-film-tv-strike-suspended",
    "TL-2026-06-04-sagaftra-2026-tvth-ratified",
    "TL-2026-11-13-wga-mba-notice",
    "TL-2025-11-04-utility-bill-elections-va-nj-ga",
    "TL-2026-09-21-ca-sb886-sb887-cost-allocation",
    "TL-2026-10-30-southaven-xai-motion-denied",
}

PROMOTE_TL_L2_TO_L1 = {
    "TL-1792-01-25-london-corresponding-society",
    "TL-1802-07-22-wiltshire-shearmen-outrages",
    "TL-1817-06-09-pentrich-rising-and-oliver-exposure",
    "TL-1819-08-16-peterloo-massacre",
    "TL-1826-04-24-lancashire-powerloom-rising",
    "TL-1832-06-07-great-reform-act-and-betrayal",
    "TL-1949-08-13-wiener-letter-to-reuther",
}


def parse_source_ref(raw: str) -> dict[str, Any]:
    raw_s = str(raw or "").strip()
    m_clm = re.search(r"(CLM-[a-z0-9-]+)", raw_s)
    m_rn = re.search(r"((?:RN|WB)-[a-z0-9-]+)", raw_s)
    if m_clm:
        kind = "claim"
    elif m_rn:
        kind = "reading-note"
    elif "sources/" in raw_s:
        kind = "source"
    else:
        kind = "other"
    return {
        "raw": raw_s,
        "kind": kind,
        "ref_id": m_clm.group(1) if m_clm else "",
        "rn_id": m_rn.group(1) if m_rn else "",
    }


def parse_timeline() -> list[dict[str, Any]]:
    path = ROOT / "timeline" / "events_ledger.jsonl"
    items = []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            obj = json.loads(line)
            tid = obj["id"]
            date_ns = obj.get("date_ns", "")
            prec = obj.get("precision", "year")
            sy = extract_year(date_ns)
            lvl = int(obj.get("level", 1))
            if tid in DEMOTE_TL_L1_TO_L2:
                disp_lvl = 2
            elif tid in PROMOTE_TL_L2_TO_L1:
                disp_lvl = 1
            else:
                disp_lvl = lvl
            era_val = TIMELINE_ERA_OVERRIDES.get(tid, obj.get("era", "E02"))
            items.append(
                {
                    "id": tid,
                    "date_ns": date_ns,
                    "display_date": format_date_by_precision(date_ns, prec),
                    "year": sy,
                    "precision": prec,
                    "level": lvl,
                    "display_level": disp_lvl,
                    "era": era_val,
                    "title": clean_prose(obj.get("title", "")),
                    "summary": clean_prose(obj.get("summary", "")),
                    "actors": obj.get("actors") or [],
                    "cards": obj.get("cards") or [],
                    "debates": obj.get("debates") or [],
                    "sources": [parse_source_ref(s) for s in (obj.get("sources") or []) if str(s).strip()],
                }
            )
    return items


# ---------------------------------------------------------------------------
# 6. Scholars
# ---------------------------------------------------------------------------


def parse_scholars() -> list[dict[str, Any]]:
    scholars = []
    for f in sorted((ROOT / "historiography" / "scholars").glob("SCH-*.md")):
        fm, body = parse_fm_and_body(f)
        sid = fm.get("id", f.stem)
        names = fm.get("names") or {}
        trads = fm.get("tradition") or []
        if isinstance(trads, str):
            trads = [trads]
        m_t1 = re.search(r"##\s*\[T1\][^\n]*\n+(.*?)(?=\n##\s|\Z)", body, re.S)
        t1 = clean_prose(m_t1.group(1)) if m_t1 else ""
        related_clm = list(dict.fromkeys(re.findall(r"CLM-[a-z0-9-]+", body)))
        related_rn = list(dict.fromkeys(re.findall(r"(?:RN|WB)-[a-z0-9-]+", body)))
        scholars.append(
            {
                "id": sid,
                "title": str(fm.get("title", sid)),
                "en": str(names.get("en", "")),
                "aliases": names.get("aliases") or [],
                "traditions": trads,
                "traditions_zh": [PERSPECTIVE_ZH.get(t, t) for t in trads],
                "t1": t1,
                "claims": [],
                "related_claims": related_clm,
                "reading_notes": [],
                "related_notes": related_rn,
                "top_cards": [],
                "debates": [],
            }
        )
    return scholars


# ---------------------------------------------------------------------------
# 7. Claims
# ---------------------------------------------------------------------------

CLAIM_YEAR_OVERRIDES = {
    "CLM-banks-fisk-wga-foundations-credits-and-separated-rights": 2021,
    "CLM-fisk-wga-work-for-hire-governance-and-working-rules": 2016,
    "CLM-fortmueller-working-actors-precarity-and-2012-sag-aftra-merger": 2021,
    "CLM-prindle-segrave-horne-sag-origins-democracy-and-cold-war": 2009,
    "CLM-sagaftra-2023-2026-primary-moa-replicas-synthetics-and-pensions": 2026,
    "CLM-svelch-sagaftra-2016-2025-video-game-strikes-and-voice-ai": 2025,
    "CLM-wga-2007-2008-new-media-strike-and-solidarity-networks": 2021,
    "CLM-wga-2023-2026-primary-moa-ai-guardrails-and-licensing": 2026,
}


def _clean_evidence_fallback(raw: str) -> str:
    lines_out: list[str] = []
    for raw_ln in raw.splitlines():
        ln = raw_ln.strip()
        if not ln or ln.startswith("### "):
            continue
        if ln.startswith("|"):
            if re.match(r"^\|\s*:?---", ln):
                continue
            cols = [c.strip() for c in ln.strip("|").split("|")]
            if cols and cols[0] in ("维度", "指标", "类别", "方面"):
                continue
            c0 = clean_prose(cols[0]) if len(cols) > 0 else ""
            c1 = clean_prose(cols[1]) if len(cols) > 1 else ""
            if c0 and c1:
                lines_out.append(f"{c0}：{c1}")
            elif c0 or c1:
                lines_out.append(c0 or c1)
        else:
            s = re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", ln)
            s = re.sub(r"[（(]\s*(?:ch\d+|OPS/|[A-Za-z0-9_-]+\.md#L)[^）)]*[)）]", "", s)
            s = re.sub(r"\s*见\s*`?[A-Za-z0-9_.-]+\.md(?:#L[^\s`）)]*)?`?\.?", "", s)
            s = re.sub(r"\s*\[PDF\s*pp?\.\s*[^]]+\]", "", s)
            s = clean_prose(s)
            if s:
                lines_out.append(s)
    joined = "；".join(lines_out)
    joined = re.sub(r"；\s*；", "；", joined)
    if len(joined) > 420:
        joined = joined[:417] + "…"
    return joined


def make_short_title(h1_text: str | None, thesis: str, fallback: str) -> str:
    if h1_text:
        t = re.sub(r"^核心论断[：:]\s*", "", h1_text).strip()
        if t:
            return t[:34] + ("…" if len(t) > 34 else "")
    if thesis:
        first = re.split(r"[。；;！!\n]", thesis)[0].strip()
        if len(first) > 32:
            sub = re.split(r"[，,：:]", first)[0].strip()
            if 10 <= len(sub) <= 32:
                return sub
            return first[:30] + "…"
        return first or fallback
    return fallback


def parse_claims() -> tuple[list[dict[str, Any]], int, int]:
    claims = []
    miss_thesis = 0
    miss_quote = 0
    for f in sorted((ROOT / "historiography" / "claims").glob("CLM-*.md")):
        fm, body = parse_fm_and_body(f)
        cid = fm.get("id", f.stem)
        m_h1 = re.search(r"^#\s+(.+)$", body, re.M)
        h1 = clean_prose(m_h1.group(1)) if m_h1 else clean_prose(str(fm.get("title") or ""))

        m_t = re.search(
            r"##\s*(?:[一二三四五]、\s*|\d+\.\s*)?(?:核心论断(?:命题)?|命题陈述)[^\n]*\n+(.*?)(?=\n##\s|\Z)",
            body,
            re.S,
        )
        m_q = re.search(
            r"##\s*(?:\d+\.\s*)?原文直引[^\n]*\n+(.*?)(?=\n##\s|\Z)",
            body,
            re.S,
        )
        thesis = clean_prose(m_t.group(1)) if m_t else ""
        quote_kind = "quote"
        quote_raw = m_q.group(1).strip() if m_q else ""
        if quote_raw:
            quote_paras = [clean_prose(p) for p in re.split(r"\n\s*\n", quote_raw) if clean_prose(p)]
            quote = " / ".join(quote_paras[:2])
            if len(quote) > 420:
                quote = quote[:417] + "…"
        else:
            m_ev = re.search(
                r"##\s*(?:[一二三四五]、\s*|\d+\.\s*)?(?:本地卷宗摘要|经验依据与一手/二手锚点|论证链条与经验依据[^\n]*)[^\n]*\n+(.*?)(?=\n##\s|\Z)",
                body,
                re.S,
            )
            quote = _clean_evidence_fallback(m_ev.group(1)) if m_ev else ""
            if quote:
                quote_kind = "evidence"

        if not thesis:
            miss_thesis += 1
        if not quote:
            miss_quote += 1

        persp = fm.get("perspectives") or fm.get("perspective") or []
        if isinstance(persp, str):
            persp = [persp]
        deb = fm.get("debate") or ""
        if isinstance(deb, list):
            deb = deb[0] if deb else ""

        work_raw = str(fm.get("work_title") or fm.get("source_work") or "")
        pub_year = fm.get("publication_year")
        if cid in CLAIM_YEAR_OVERRIDES:
            year_int = CLAIM_YEAR_OVERRIDES[cid]
        elif pub_year is not None:
            try:
                year_int = int(str(pub_year)[:4])
            except Exception:
                year_int = 1900
        else:
            yrs = [int(y) for y in re.findall(r"\b(1[6-9]\d{2}|20[0-2]\d)\b", work_raw)]
            year_int = max(yrs) if yrs else 2026

        tier_raw = fm.get("source_tier")
        if tier_raw:
            tier = str(tier_raw)
        elif cid.startswith(("CLM-wga-2023-2026-primary-moa", "CLM-sagaftra-2023-2026-primary-moa")) or "S-tier" in work_raw:
            tier = "S"
        else:
            tier = "A"

        local_src = str(fm.get("local_source_path") or fm.get("reading_note") or "").strip()

        claims.append(
            {
                "id": cid,
                "scholar": fm.get("scholar", ""),
                "work": clean_prose(work_raw),
                "year": year_int,
                "pub_eras": map_eras_for_span(year_int, year_int),
                "tier": tier,
                "pages": str(fm.get("original_pages", "")).strip(),
                "local_source_path": local_src,
                "path": str(f.relative_to(ROOT)).replace("\\", "/"),
                "debate": deb,
                "perspectives": persp,
                "targets": fm.get("targets_cards") or [],
                "supports": fm.get("supports") or [],
                "rebuts": fm.get("rebuts") or [],
                "qualifies": fm.get("qualifies") or [],
                "short_title": make_short_title(h1, thesis, cid),
                "thesis": thesis,
                "quote": quote,
                "quote_kind": quote_kind,
            }
        )
    return claims, miss_thesis, miss_quote


# ---------------------------------------------------------------------------
# 8. Concept Genealogy (82 rows + 77 drift rows)
# ---------------------------------------------------------------------------


def split_drift_cell(txt: str, fallback_label: str) -> dict[str, str]:
    m = re.match(r"^([^：:]{2,42})[：:]\s*(.+)$", txt)
    if m:
        return {"label": m.group(1).strip(), "body": m.group(2).strip()}
    return {"label": fallback_label, "body": txt}


GENEALOGY_DRIFT_CURATED: dict[int, dict[str, Any]] = {
    4: {
        "drift_items": [
            {"label": "霍布斯鲍姆早期命题（1952）", "body": "在合法工会与全国罢工基金建立之前，18 至 19 世纪初英国工匠以选择性破坏机器或剪布向作坊主施加经济压力的功能性谈判机制。"},
            {"label": "汤普森与兰德尔语境拓展", "body": "将该策略置于 18 世纪道德经济、“通过失序进行的对话”与 1776 年后护法请愿—罢工—直接行动连续谱之中，拒绝视之为封闭单一手段。"},
            {"label": "跨时代形态演变", "body": "与 1842 年不毁损蒸汽设备的“拔塞停摆”、20 世纪初 IWW 工业怠工及当代骑手登出罢工共同构成产业施压工具谱系。"},
        ],
        "pitfall": "严禁将“以暴动行集体谈判”等同于无诉求骚乱或反工业主义；亦需注意其立足合法谈判权缺席的特定历史前提，不能不加制度限定地平移至已建构集体谈判法的现代行业。",
    },
    5: {
        "drift_items": [
            {"label": "古典分工与劳动过程正统（Marx 1867 / Braverman 1974）", "body": "依巴贝奇原理与泰罗制“构想—执行分离”，揭示生产知识被从工匠手脑抽离并固化入机器与管理层，压低劳动力单价并增强资方控制。"},
            {"label": "车间霸权、管理特权与性别建构（Burawoy 1979 / Noble 1984 / Paul Thompson 1989）", "body": "布若威揭示“赶工游戏”如何在窄边界内制造同意；诺布尔证实总部为保控制宁弃高效自治试点；保罗·汤普森驳单线去技能论并指出“技能”含性别建构。"},
            {"label": "当代 AI 租金消散与技能压缩（Acemoglu & Restrepo 2024 / Brynjolfsson 2024）", "body": "任务经济学计量证明自动化优先替代高租金岗位并扩大工资极化，而生成式 AI 实证显示在压缩低阶与高阶员工效率差的同时亦可能引发原创与流转问题。"},
        ],
        "pitfall": "严禁把“去技能化”误读为全球工人技能绝对单向下降的宿命规律，或把“实质吸纳”等同于消除一切车间自主性与抵抗空间；必须并置同意制造与多重控制机制。",
    },
    6: {
        "drift_items": [
            {"label": "乐观与悲观两极技术决定论", "body": "共同假定技术发展遵循独立于人类选择的自主轨道，据此推导出“自动化必带来全面共享繁荣”或“机器必摧毁劳动自主与生态”两条对立宿命论。"},
            {"label": "技术的社会形成批判（MacKenzie & Wajcman 1999 / Noble 1984）", "body": "证明决定论忽视了军事采购、资本成本计算规则、工会议价力量与管理权博弈对设备选型（如数控排挤录放机路线）的制度塑形。"},
            {"label": "“液体技术”与当下反思（Winner 1986 / Merchant 2023）", "body": "揭示人造物设计前即内嵌政治选择，批判自由创新话语把企业与政治决策伪装成“不可阻挡的技术浪潮”。"},
        ],
        "pitfall": "严禁反过来滑入“反向技术决定论”（把特定设备当成脱离社会关系的恶源）或否认物理与热力学约束的纯观念论建构；关键在于识别具体路线背后的利益、成本阈值与制度授权。",
    },
    8: {
        "drift_items": [
            {"label": "平台算法老板与工资歧视（Rosenblat 2018 / Wood 2019 / Dubal 2023）", "body": "以盲派单、动态黑箱计价、五星评分自动封号与“独立承包商”法律身份抽空传统雇佣保障与计算公平。"},
            {"label": "信息化、波将金 AI 与后台人工链（Zuboff 1988 / Gray & Suri 2019 / Roberts 2019 / Jones 2021）", "body": "区分“信息化”赋权潜能与全景监控；揭露所谓“全自动 AI”高度依赖海外保密协议下低薪数据标注与内容审核劳工维持接口运转。"},
            {"label": "欧盟硬法禁区与劳工反制（EU 2024/2831 / Cant 2019 / WGA 2026）", "body": "欧盟新规禁止纯自动化解雇与敏感特征收集并确立人工覆写权（未禁单次任务动态计价）；工人则借线下等候区、论坛互助与行业合同护栏展开约束。"},
        ],
        "pitfall": "严禁将算法管理混同于全自主无人生产；须区分算法控制原型研究与欧盟等法域已生效的合规边界，并注意孤立云微工与具线下聚集节点的城市骑手组织能力差异。",
    },
    10: {
        "drift_items": [
            {"label": "权宜生计与贫困生命周期（Roberts 2017）", "body": "1811–1817 年诺丁汉乡村针织工并不仅凭计件工资生存，而依赖公地拾柴、园圃种植、季节散工与教区济贫拼凑家庭最低收入安全网。"},
            {"label": "圈地收缩、吝啬济贫与空间阻力", "body": "1787–1810 年全郡 84,475 英亩圈地压缩公地退路，加之教区济贫吝啬引发家庭财政绝境；同时林地丘陵与底楼工坊“地形阻力”阻滞千余骑步兵实时布防。"},
            {"label": "粗糙文化与城乡分化", "body": "与诺丁汉市区 2,629 签名宪政请愿形成对照，乡村散村依赖社区内部沉默、威胁与局部直接暴力维系同行自律并惩戒破价行为。"},
        ],
        "pitfall": "严禁将“粗糙文化”或“地形阻力”简化为地理决定论或非理性暴民天性；它反映圈地挤压公地生计与合法救济缺席条件下，半乡村劳工利用邻里空间开展冲突的生态约束。",
    },
}

_GENEALOGY_STOPWORDS = {
    "and", "or", "vs", "the", "of", "in", "to", "for", "on", "as", "by", "from", "with", "into",
    "ai", "labor", "labour", "work", "worker", "workers", "class", "social", "political", "economic",
    "technology", "technological", "management", "new", "system", "model", "models", "rights", "control",
    "movement", "movements", "history", "culture", "theory", "critique", "machinery", "machine", "machines",
}


def parse_genealogy() -> list[dict[str, Any]]:
    path = ROOT / "glossary" / "CONCEPT_GENEALOGY_INDEX.md"
    txt = path.read_text(encoding="utf-8")

    # Section 1: 85 concepts (preserve table row order)
    s1 = txt.split("## 二、", 1)[0]
    entries = []
    for m in re.finditer(r"^\|\s*(\d+)\s*\|(.+?)\|(.+?)\|(.+?)\|(.+?)\|$", s1, re.M):
        num = int(m.group(1))
        en = clean_prose(m.group(2))
        zh = clean_prose(m.group(3))
        cards = list(dict.fromkeys(re.findall(r"(?:CON|PER|ORG|INS|LOC|POL|EVT|CAS|THE)-[a-z0-9-]+", m.group(4))))
        debates = list(dict.fromkeys(re.findall(r"DEB-[a-z0-9-]+", m.group(5))))
        entries.append(
            {
                "id": f"GEN-{num:02d}",
                "num": num,
                "en": en,
                "zh": zh,
                "cards": cards,
                "debates": debates,
                "drift_items": [],
                "pitfall": "",
            }
        )

    # First apply exact curated overrides for S1 entries missing/merged in Section 2
    for ent in entries:
        cur = GENEALOGY_DRIFT_CURATED.get(ent["num"])
        if cur:
            ent["drift_items"] = [dict(x) for x in cur["drift_items"]]
            ent["pitfall"] = clean_prose(cur["pitfall"])

    # Section 2: match remaining entries strictly without generic stopword contamination
    s2 = txt.split("## 二、", 1)[1] if "## 二、" in txt else ""
    s2_rows = []
    for line in s2.splitlines():
        if not line.startswith("|") or line.startswith("| 概念") or line.startswith("| :---"):
            continue
        cols = [c.strip() for c in line.strip("|").split("|")]
        if len(cols) >= 5:
            concept_cell = cols[0]
            en_head = clean_prose(concept_cell.split("(")[0])
            s2_rows.append(
                {
                    "head_lower": en_head.lower(),
                    "cards": set(re.findall(r"(?:CON|PER|ORG|INS|LOC|POL|EVT|CAS|THE)-[a-z0-9-]+", concept_cell)),
                    "a": clean_prose(cols[1]),
                    "b": clean_prose(cols[2]),
                    "c": clean_prose(cols[3]),
                    "pitfall": clean_prose(cols[4]),
                }
            )

    for row in s2_rows:
        r_head = row["head_lower"]
        r_tokens = {
            t for t in re.findall(r"[a-z0-9]+", r_head)
            if t not in _GENEALOGY_STOPWORDS and len(t) > 1
        }
        best_entry = None
        best_score = 0
        for ent in entries:
            if ent["pitfall"] or ent["num"] in GENEALOGY_DRIFT_CURATED:
                continue
            e_lower = ent["en"].lower()
            e_head = e_lower.split("(")[0].split("；")[0].strip()
            e_first = e_head.split("/")[0].strip()
            e_tokens = {
                t for t in re.findall(r"[a-z0-9]+", e_head)
                if t not in _GENEALOGY_STOPWORDS and len(t) > 1
            }
            overlap = len(r_tokens & e_tokens)
            score = overlap * 15
            if r_head == e_head or r_head == e_first:
                score += 120
            elif len(r_head) >= 8 and len(e_first) >= 8 and (r_head in e_lower or e_first in r_head):
                score += 60
            if overlap >= 1 and (row["cards"] & set(ent["cards"])):
                score += 6
            if score > best_score:
                best_score = score
                best_entry = ent
        if best_entry and best_score >= 25:
            items = []
            if row["a"]:
                items.append(split_drift_cell(row["a"], "语境 / 立场一"))
            if row["b"]:
                items.append(split_drift_cell(row["b"], "语境 / 立场二"))
            if row["c"]:
                items.append(split_drift_cell(row["c"], "语境 / 立场三"))
            best_entry["drift_items"] = items
            best_entry["pitfall"] = re.sub(
                r"^(?:高频误读与)?排雷(?:警示)?[：:]\s*", "", row["pitfall"]
            ).strip()

    return entries


# ---------------------------------------------------------------------------
# 9. Quantitative Datasets (DATA-01, 15 tables with curated metadata)
# ---------------------------------------------------------------------------

DATASET_CURATED_META: dict[int, dict[str, Any]] = {
    1: {
        "obs_period": "1787–1817",
        "pub_years": "2017",
        "eras": ["E01", "E02"],
        "cards": ["LOC-nottinghamshire", "EVT-1811-1816-luddite-risings", "CON-task-scape", "POL-enclosure-acts", "CON-luddism"],
        "debates": ["DEB-rural-vs-industrial-luddism", "DEB-luddism-economic-vs-political"],
    },
    2: {
        "obs_period": "1770–1833",
        "pub_years": "2024",
        "eras": ["E01", "E02", "E03"],
        "cards": ["CON-deskilling-labor-process", "CON-technological-determinism", "PER-ricardo-david", "LOC-lancashire"],
        "debates": ["DEB-automation-productivity-bandwagon"],
    },
    3: {
        "obs_period": "1806–1817",
        "pub_years": "1963 / 1970",
        "eras": ["E01", "E02"],
        "cards": ["LOC-west-riding", "ORG-croppers-institution", "EVT-1811-1816-luddite-risings", "CON-machine-breaking"],
        "debates": ["DEB-luddism-economic-vs-political"],
    },
    4: {
        "obs_period": "1758–1834",
        "pub_years": "1995",
        "eras": ["E01", "E02", "E03"],
        "cards": ["CON-machine-breaking", "CON-collective-bargaining-by-riot", "CON-luddism"],
        "debates": ["DEB-luddism-economic-vs-political", "DEB-rural-vs-industrial-luddism"],
    },
    5: {
        "obs_period": "1850–2017",
        "pub_years": "2019",
        "eras": ["E04", "E05", "E06"],
        "cards": ["THE-task-displacement-and-reinstatement", "CON-technological-determinism", "CON-deskilling-labor-process"],
        "debates": ["DEB-automation-productivity-bandwagon"],
    },
    6: {
        "obs_period": "1784–1848",
        "pub_years": "1962",
        "eras": ["E01", "E02", "E03"],
        "cards": ["LOC-lancashire", "CON-deskilling-labor-process", "CON-luddism"],
        "debates": ["DEB-automation-productivity-bandwagon", "DEB-luddism-economic-vs-political"],
    },
    7: {
        "obs_period": "1980–2016",
        "pub_years": "2024 / 2025",
        "eras": ["E05", "E06"],
        "cards": ["THE-task-displacement-and-reinstatement", "CON-deskilling-labor-process", "CON-technological-determinism"],
        "debates": ["DEB-automation-productivity-bandwagon"],
    },
    8: {
        "obs_period": "1800–1834",
        "pub_years": "1969 / 2020",
        "eras": ["E01", "E02", "E03"],
        "cards": ["EVT-1830-1832-captain-swing-riots", "CON-machine-breaking", "CON-task-scape", "POL-enclosure-acts"],
        "debates": ["DEB-rural-vs-industrial-luddism", "DEB-automation-productivity-bandwagon"],
    },
    9: {
        "obs_period": "1820–2017（跨期独立对照）",
        "pub_years": "1982–2020",
        "eras": ["E03", "E05", "E06"],
        "cards": ["CON-technological-determinism", "CON-deskilling-labor-process", "CON-luddism", "CON-neo-luddism"],
        "debates": ["DEB-automation-productivity-bandwagon", "DEB-luddism-to-neo-luddism-continuity"],
    },
    10: {
        "obs_period": "1790–1919",
        "pub_years": "1832–1986",
        "eras": ["E01", "E02", "E03", "E04"],
        "cards": ["THE-babbage-principle", "CON-deskilling-labor-process", "CON-moral-economy", "POL-1814-statute-of-artificers-repeal", "LOC-lancashire"],
        "debates": ["DEB-automation-productivity-bandwagon", "DEB-luddism-economic-vs-political"],
    },
    11: {
        "obs_period": "2005–2026",
        "pub_years": "2018–2026",
        "eras": ["E05", "E06"],
        "cards": ["CON-algorithmic-management", "EVT-2023-hollywood-wga-sag-aftra-strikes", "CON-neo-luddism", "CON-deskilling-labor-process"],
        "debates": ["DEB-luddism-to-neo-luddism-continuity", "DEB-automation-productivity-bandwagon"],
    },
    12: {
        "obs_period": "1833–2026（多源分列）",
        "pub_years": "1965–2025",
        "eras": ["E03", "E04", "E05", "E06"],
        "cards": ["CON-algorithmic-management", "CAS-2022-2024-nairobi-ai-data-labor-and-moderation", "POL-2024-eu-platform-work-directive", "THE-task-displacement-and-reinstatement", "CON-deskilling-labor-process"],
        "debates": ["DEB-automation-productivity-bandwagon", "DEB-luddism-to-neo-luddism-continuity"],
    },
    13: {
        "obs_period": "1750–2018（多源分列）",
        "pub_years": "1845–2022",
        "eras": ["E01", "E02", "E03", "E04", "E05", "E06"],
        "cards": ["CON-technological-determinism", "CON-deskilling-labor-process", "EVT-1830-1832-captain-swing-riots", "EVT-1831-1834-lyon-canut-revolts", "CON-algorithmic-management", "LOC-lancashire"],
        "debates": ["DEB-automation-productivity-bandwagon", "DEB-luddism-economic-vs-political", "DEB-rural-vs-industrial-luddism"],
    },
    14: {
        "obs_period": "1814–2024（算例与实证分列）",
        "pub_years": "1814–2024",
        "eras": ["E02", "E03", "E04", "E06"],
        "cards": ["PER-ricardo-david", "POL-1814-statute-of-artificers-repeal", "CON-deskilling-labor-process", "THE-task-displacement-and-reinstatement", "CON-algorithmic-management"],
        "debates": ["DEB-automation-productivity-bandwagon", "DEB-luddism-economic-vs-political"],
    },
    15: {
        "obs_period": "1789–2021",
        "pub_years": "2004–2023",
        "eras": ["E01", "E03", "E04", "E05", "E06"],
        "cards": ["EVT-1831-1834-lyon-canut-revolts", "THE-social-shaping-of-technology", "THE-babbage-principle", "CON-algorithmic-management", "CON-deskilling-labor-process"],
        "debates": ["DEB-luddism-economic-vs-political", "DEB-automation-productivity-bandwagon", "DEB-luddism-to-neo-luddism-continuity"],
    },
    16: {
        "obs_period": "2013–2026（多源分列）",
        "pub_years": "2024–2026",
        "eras": ["E06"],
        "cards": [
            "CON-ai-infrastructure-and-resource-extraction",
            "EVT-2024-2026-us-data-center-backlash-and-moratoriums",
            "CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue",
            "POL-2025-2026-us-ai-moratorium-and-ratepayer-acts",
            "CON-neo-luddism",
            "CON-technological-determinism",
        ],
        "debates": ["DEB-automation-productivity-bandwagon", "DEB-luddism-to-neo-luddism-continuity"],
    },
    17: {
        "obs_period": "1926–2026（多源分列）",
        "pub_years": "1988–2026",
        "eras": ["E04", "E05", "E06"],
        "cards": [
            "EVT-2023-hollywood-wga-sag-aftra-strikes",
            "ORG-wga",
            "ORG-sag-aftra",
            "ORG-amptp",
            "EVT-2024-2025-sag-aftra-video-game-strike",
        ],
        "debates": ["DEB-luddism-to-neo-luddism-continuity", "DEB-automation-productivity-bandwagon"],
    },
    18: {
        "obs_period": "1750–2025（多源分列）",
        "pub_years": "1919–2025",
        "eras": ["E01", "E02", "E03", "E04", "E05", "E06"],
        "cards": [
            "EVT-1802-wiltshire-shearmen-outrages",
            "ORG-london-corresponding-society-and-hampden-clubs",
            "THE-contentious-repertoire-and-wunc",
            "ORG-mechanics-institutes",
            "THE-automate-vs-informate",
            "CON-deskilling-labor-process",
            "CON-algorithmic-management",
        ],
        "debates": ["DEB-luddism-economic-vs-political", "DEB-automation-productivity-bandwagon", "DEB-luddite-ideology-and-rhetoric"],
    },
}


def parse_markdown_table(lines: list[str]) -> tuple[list[str], list[list[str]]]:
    headers: list[str] = []
    rows: list[list[str]] = []
    for idx, ln in enumerate(lines):
        if not ln.startswith("|"):
            continue
        cells = [clean_prose(c) for c in ln.strip("|").split("|")]
        if not headers:
            headers = cells
        elif re.match(r"^\|\s*:?---", ln):
            continue
        else:
            rows.append(cells)
    return headers, rows


def clean_dataset_title(raw_title: str) -> str:
    s = clean_prose(raw_title)
    s = re.sub(r"\s*Wave\s*\d+[A-Z]?(?:[–-]\d+[A-Z]?)?\s*", "", s)
    s = re.sub(r"（严格分母隔离）", "", s)
    s = s.replace("反数据中心项目阻击", "反数据中心项目抵制").replace("立法刀口", "立法门槛")
    s = re.sub(r"量化微序列", "定量数据", s)
    s = re.sub(r"精拆微序列", "精拆数据", s)
    s = re.sub(r"微序列", "数据", s)
    s = re.sub(r"(?<=[\u4e00-\u9fff])\s+(?=[\u4e00-\u9fff])", "", s)
    return re.sub(r"\s+", " ", s).strip()


def clean_dataset_cell(cell: str) -> str:
    s = re.sub(r"量化微序列", "定量数据", cell)
    s = re.sub(r"微序列", "定量序列", s)
    s = re.sub(r"\s*\(ch\d{2}[^)]*#L\d+[^)]*\)", "", s)
    s = re.sub(r"\s*\(ch\d{2}(?:[–-]\s*ch\d{2}|,\s*ch\d{2})+\)", "", s)
    s = re.sub(r"[（(]\s*(?:ch\d+(?:_\d+)?|Book\s*pp?\.[^）)]*#L\d+[^）)]*)[)）]", "", s)
    s = re.sub(r"\bch\d+(?:_[a-z0-9_]+)?#L\d+(?:-L?\d+)?\b", "", s)
    s = re.sub(r"[（(]\s*#L\d+[^）)]*[)）]", "", s)
    s = re.sub(r"[；;]\s*(?:精读)?札记\s*RN-[^；;。]+", "", s)
    s = re.sub(r"\s*RN-[a-z0-9*-]+(?:\.md)?", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def clean_dataset_note(raw_lines: list[str]) -> str:
    cleaned = []
    for raw in raw_lines:
        ln = re.sub(r"^\s*-\s+", "", raw.strip())
        s = clean_prose(ln)
        s = re.sub(r"[（(]\s*(?:本地(?:规整|中译)[^）)]*|札记\s*RN-[^）)]*)[)）]", "", s)
        s = re.sub(r"；\s*(?:本地(?:规整|中译)|全经济四组涨幅另见|札记\s*RN-)[^）)]*(?=[)）])", "", s)
        s = re.sub(r"本表(?:是|在)文末(?:顺延编号)?(?:干净)?追加（[^）]*）[。；;]?\s*", "", s)
        s = re.sub(
            r"本表(?:是|在)文末(?:顺延编号)?(?:干净)?追加[^。；;]*[。；;]?\s*表\s*1[–-]表\s*\d+\s*的(?:全部)?(?:既有)?(?:文本、|字节、)?(?:数字|数值)与(?:分母|口径)(?:维持(?:原样、)?)?(?:零改动|不在这里改写)(?:（[^）]*SHA256[^）]*）)?(?:，也不能与下面任何一行首尾拼接)?[。；;]?\s*",
            "",
            s,
        )
        s = re.sub(r"\s*Wave\s*\d+[A-Z]?(?:[–-]\d+[A-Z]?)?\s*全文精读核准的\s*", "", s)
        s = re.sub(r"量化微序列", "定量数据", s)
        s = re.sub(r"精拆微序列", "精拆数据", s)
        s = re.sub(r"微序列", "数据", s)
        s = re.sub(r"[（(]\s*[)）]", "", s)
        s = re.sub(r"\s+([）)])", r"\1", s)
        s = re.sub(r"；\s*([。)])", r"\1", s)
        s = re.sub(r"(?<=[\u4e00-\u9fff])\s+(?=[\u4e00-\u9fff])", "", s)
        s = re.sub(r"\s+", " ", s).strip()
        if s:
            cleaned.append(s)
    return " ".join(cleaned)


def parse_datasets() -> list[dict[str, Any]]:
    path = ROOT / "data" / "DATA-01-luddism-wages-and-automation-series.md"
    txt = path.read_text(encoding="utf-8")
    sections = re.split(r"(?=^##\s+表\s*\d+)", txt, flags=re.M)
    datasets = []
    for sec in sections:
        m = re.match(r"^##\s+(表\s*(\d+)[：:｜|]\s*([^\n]+))", sec)
        if not m:
            continue
        num = int(m.group(2))
        short_title = clean_dataset_title(m.group(3))

        pre_lines = []
        for ln in sec.splitlines()[1:]:
            if ln.startswith("|") or ln.startswith("### "):
                break
            if ln.strip() and not ln.strip() == "---":
                pre_lines.append(ln)
        note = clean_dataset_note(pre_lines)

        subtables = []
        sub_splits = re.split(r"(?=^###\s+)", sec, flags=re.M)
        if len(sub_splits) > 1:
            for sp in sub_splits:
                sm = re.match(r"^###\s+([^\n]+)", sp)
                if sm:
                    headers, rows = parse_markdown_table(sp.splitlines())
                    if rows:
                        subtables.append(
                            {
                                "subtitle": clean_prose(sm.group(1)),
                                "headers": headers,
                                "rows": [[clean_dataset_cell(c) for c in r] for r in rows],
                            }
                        )
        else:
            headers, rows = parse_markdown_table(sec.splitlines())
            if rows:
                subtables.append({"subtitle": "", "headers": headers, "rows": [[clean_dataset_cell(c) for c in r] for r in rows]})

        meta = DATASET_CURATED_META[num]
        if not note:
            note = f"本表按各自文献、时间地理窗与统计分母独立分列，覆盖 {meta['obs_period']} 观测序列。"
        pub_yrs = [int(y) for y in re.findall(r"\d{4}", meta["pub_years"])]
        pub_eras = map_eras_for_span(min(pub_yrs), max(pub_yrs)) if pub_yrs else []
        total_rows = sum(len(st["rows"]) for st in subtables)
        datasets.append(
            {
                "id": f"DATA-T{num:02d}",
                "num": num,
                "title": f"表 {num}：{short_title}",
                "short_title": re.sub(r"（[^）]+）$", "", short_title).strip(),
                "note": note,
                "obs_period": meta["obs_period"],
                "pub_years": meta["pub_years"],
                "subtables": subtables,
                "row_count": total_rows,
                "cards": meta["cards"],
                "debates": meta["debates"],
                "eras": meta["eras"],
                "pub_eras": pub_eras,
            }
        )
    return datasets


# ---------------------------------------------------------------------------
# 10. Reading Notes & Web Briefs (135)
# ---------------------------------------------------------------------------

RN_SCHOLAR_OVERRIDES = {
    "RN-bauer-1995-reinterpreting-luddism": "SCH-randall-adrian",
    "RN-sag-aftra-foundations-segrave-prindle-horne-fortmueller": "SCH-wga-sagaftra-unions",
}


def parse_reading_notes(scholar_ids: set[str], scholars_by_name: dict[str, str]) -> list[dict[str, Any]]:
    notes = []
    files = sorted((ROOT / "reading-notes").glob("*.md")) + sorted(
        (ROOT / "reading-notes" / "web-briefs").glob("*.md")
    )
    for f in files:
        is_wb = f.parent.name == "web-briefs"
        fm, body = parse_fm_and_body(f)
        rid = str(fm.get("id") or f.stem)
        m_h1 = re.search(r"^#\s+(.+)$", body, re.M)
        h1 = clean_prose(m_h1.group(1)) if m_h1 else f.stem

        title = str(fm.get("work_title") or fm.get("title") or "")
        if not title:
            title = re.sub(r"^(?:精读札记|WB(?:-[A-Z])?)[：:]\s*", "", h1)

        scholar = fm.get("scholar") or RN_SCHOLAR_OVERRIDES.get(rid, "")
        if isinstance(scholar, list):
            scholar = scholar[0] if scholar else ""
        if not scholar and not is_wb:
            stem_parts = f.stem.split("-")
            if len(stem_parts) >= 3:
                key = stem_parts[1].lower()
                scholar = scholars_by_name.get(key, "")

        tier = str(fm.get("source_tier") or "")
        if not tier:
            m_tier = re.search(r"信源等级[：:]\s*([SAB])级?", body)
            if m_tier:
                tier = m_tier.group(1)
            elif is_wb:
                tier = "B"
            else:
                tier = "A"

        year = fm.get("publication_year")
        if not year:
            m_yr = re.search(r"\b(1[789]\d{2}|20[0-2]\d)\b", f.stem + " " + title)
            if not m_yr:
                m_yr = re.search(r"\b(1[789]\d{2}|20[0-2]\d)\b", "\n".join(body.splitlines()[:35]))
            year = m_yr.group(1) if m_yr else ""

        notes.append(
            {
                "id": rid,
                "kind": "web-brief" if is_wb else "reading-note",
                "title": clean_prose(title),
                "scholar": scholar if scholar in scholar_ids else "",
                "year": str(year),
                "tier": tier,
                "path": str(f.relative_to(ROOT)).replace("\\", "/"),
            }
        )
    return notes


# ---------------------------------------------------------------------------
# Assemble & Cross-link Entire Knowledge Graph Payload
# ---------------------------------------------------------------------------



CARD_BRIEF_INTROS: dict[str, str] = {
    "CAS-1844-silesian-weavers-uprising": "1844年普鲁士手织工兼毁机器与账簿的跨国比较样本。",
    "CAS-1970s-sedaka-combine-harvester-sabotage": "马来西亚双季稻区联合收割机普及后贫农隐蔽抵抗田野案。",
    "CAS-2022-2024-nairobi-ai-data-labor-and-moderation": "肯尼亚内罗毕AI数据标注低薪外包与审核员诉讼工会案。",
    "CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue": "2025–2026年美国三地围绕算力发电排放与水权的社区抵制案。",
    "CON-ai-infrastructure-and-resource-extraction": "剖析AI园区如何将电价、淡水与数据审核劳工成本转嫁外部的概念。",
    "CON-algorithmic-management": "平台与数字职场借算法进行派单、计价、绩效监控与奖惩的管理模式。",
    "CON-chartist-radicalism": "1838–1858年英国宪章派串联普选权、劳动财产权与分配公平的政治纲领。",
    "CON-collective-bargaining-by-riot": "霍布斯鲍姆命题：合法工会建立前借选择性破坏实现集体谈判的机制。",
    "CON-deskilling-labor-process": "分析资本如何借分工、机械化与管理拆解将生产技艺抽离并集中控权。",
    "CON-industrial-revolution-machinery-genealogy": "梳理1709–1867年英国各行业机器发明年与规模化商用普及年的时序错位。",
    "CON-luddism": "1811–1816年英格兰三郡纺织工人有组织破坏特定机器的抗争及后世谱系。",
    "CON-machine-breaking": "劳动者通过破坏特定生产设备向雇主或变革施加压力的历史与跨国比较谱系。",
    "CON-mass-petitioning-and-subscriptional-culture": "17世纪至20世纪初英国民众向议会递交集体联署请愿的政治抗争剧目。",
    "CON-moral-economy": "底层群体围绕公平价格、习惯工价与行会法权捍卫正当生计的规范共识。",
    "CON-neo-luddism": "20世纪后期至AI时代重新借用卢德符号反思工业控制、生态与平台劳工的思潮。",
    "CON-task-scape": "融合农工双重生存空间、权宜生计、地形阻力与乡村社群文化的分析框架。",
    "CON-technological-determinism": "假定技术脱离制度选择而自主演化并单向决定社会后果的决定论思潮。",
    "EVT-1802-wiltshire-shearmen-outrages": "1802年英国西英格兰剪绒工依托工会护权、焚厂并引发1803–1806护法战。",
    "EVT-1811-1816-luddite-risings": "发生在诺丁汉、约克郡西区与兰开夏等地的经典卢德毁机事件历史全貌。",
    "EVT-1812-rawfolds-mill": "1812年4月约克郡西区袭击者夜袭武装毛呢磨坊失败、扭转战术走向的事件。",
    "EVT-1813-york-trials": "1813年1月约克特别法庭分两批处决17名卢德涉案者并重创地下网络的审判。",
    "EVT-1830-1832-captain-swing-riots": "1830–1832年英格兰农业雇工抵制脱粒机、争取冬季生计的跨郡抗议浪潮。",
    "EVT-1831-1834-lyon-canut-revolts": "1831与1834年法国里昂丝织工围绕最低计件费率与结社权的起义对照。",
    "EVT-1842-plug-plot-general-strike": "1842年英国工业区以拔锅炉塞停转蒸汽引擎却保全机器的非毁损跨镇大罢工。",
    "EVT-2023-hollywood-wga-sag-aftra-strikes": "2023年好莱坞编剧与演员工会双罢工，将生成式AI与数字替身纳入劳资契约。",
    "EVT-2024-2025-sag-aftra-video-game-strike": "2024–2025年演员工会围绕电子游戏动捕与AI语音合成授权的十个月罢工。",
    "EVT-2024-2026-us-data-center-backlash-and-moratoriums": "2024–2026年美国电网涨价与社区抵制触发的联邦反抢占与州级暂停立法潮。",
    "INS-british-army": "1811–1813年英国调派约1.2万正规军进驻工业区弥补警政缺失的国内驻防网。",
    "INS-home-office": "1811–1817年统筹驻军、治安官与密探情报并留存HO 40/42卷宗的英国中央部委。",
    "INS-local-magistracy": "18世纪握有法定定薪与面包限价权、1795–1814年后转为纯治安压制的英国地方官。",
    "LOC-lancashire": "英格兰西北棉纺核心区，1812与1826年呈现毁机、粮暴与改革抗议高度交织。",
    "LOC-nottinghamshire": "东米德兰兹针织与蕾丝中心，1811卢德运动发源地及皇家特许状法权发祥地。",
    "LOC-west-riding": "英格兰北部毛呢整理核心区，1812年剪绒工抗击起绒与剪切机械化的主战区。",
    "ORG-amptp": "代表好莱坞主要片厂与流媒体统筹跨工会模式谈判与AI权益边界的资方联盟。",
    "ORG-croppers-institution": "约克西区毛呢剪绒工跨区秘密行业组织，通过封闭工场与诉讼抵制机械替代。",
    "ORG-london-corresponding-society-and-hampden-clubs": "1792–1819年吸纳手工业者并推动普选请愿的英国激进议会改革社团网络。",
    "ORG-mechanics-institutes": "1823年兴起于英伦三岛的成人技职讲习所，曾是自由派与工人争夺经济话语阵地。",
    "ORG-sag-aftra": "美国影视、广播与游戏演员工会，通过数字替身知情同意条款规制AI合成表演。",
    "ORG-wga": "美国东西部影视与新闻编剧工会联合体，以署名仲裁、分离权与AI通知条款护权。",
    "PER-cartwright-william": "1812年武装保卫罗福尔兹毛呢磨坊并拒不让步的约克郡强硬工厂主代表。",
    "PER-henson-gravener": "1811–1824年诺丁汉针织工宪政派领袖，主张以行业统计与议会请愿取代毁机。",
    "PER-ludd-ned": "1811–1817年英格兰纺织工人共同署名的虚构领袖符号，用于联络并威慑资方。",
    "PER-maitland-thomas": "1812年统筹英格兰北中部镇压驻军的英国陆军中将，持务实反阴谋研判立场。",
    "PER-mellor-george": "1812年率众夜袭罗福尔兹并伏击厂主霍斯福尔的约克郡青年剪绒工领袖。",
    "PER-oliver-the-spy": "1817年北巡串联激进派并触发彭特里奇起义的内政部著名政治密探。",
    "PER-ricardo-david": "英国古典政治经济学大师，1821年增补《论机器》修正机械必利全体的教条。",
    "PER-wiener-norbert": "控制论奠基人，1947后公开拒军工科研并致信汽车工会预警自动化夺权风险。",
    "POL-1799-1800-combination-acts": "1799–1800年英国全面取缔工人结社罢工的法案，间接将部分行会活动压入地下。",
    "POL-1809-woollen-repeal-act": "1809年一次性废除逾70项毛纺传统管制条例的法案，直接堵死剪绒工合法申诉。",
    "POL-1812-frame-breaking-act": "1812年3月将毁坏特定织袜或蕾丝机器定为可判死罪的摄政内阁紧急刑法。",
    "POL-1814-statute-of-artificers-repeal": "1813–1814年相继废除治安官核定工资权与七年强制学徒制条款的议会法案。",
    "POL-1815-1846-corn-laws": "1815–1846年英国限制外国谷物进口、引发地主、工业资本与宪章派三方博弈的关税法。",
    "POL-2024-eu-platform-work-directive": "2024年欧盟立法，禁止平台纯自动化解雇并设六项数据处理禁区与人工覆写权。",
    "POL-2025-2026-us-ai-moratorium-and-ratepayer-acts": "2025–2026年美国联邦禁抢占、全国AI基建暂停案与蓝州电价分摊立法群。",
    "POL-enclosure-acts": "18–19世纪初剥夺乡村拾柴放牧公地权、叠加旧济贫法压缩贫民生计退路的法令群。",
    "THE-automate-vs-informate": "祖博夫提出：信息技术既可抽空技能“自动化”，也能透明编码“信息化”。",
    "THE-babbage-principle": "巴贝奇于1832年提出：拆分工序按各自所需最低技能购买劳力以压低总工资成本。",
    "THE-contentious-repertoire-and-wunc": "蒂利模型：英国抗争从地方直接破坏走向全国性公开游行、请愿与WUNC展演。",
    "THE-social-shaping-of-technology": "STS核心理论：强调技术路线由利益、制度与权力塑形，非单纯效率自然筛选。",
    "THE-task-displacement-and-reinstatement": "将生产拆为任务单元以分解自动化替代效应、生产率效应与新任务复归效应。",
}

CARD_PREREQ_OVERRIDES: dict[str, list[str]] = {
    "CON-luddism": ["EVT-1811-1816-luddite-risings", "CON-moral-economy", "CON-machine-breaking"],
    "CON-deskilling-labor-process": ["THE-babbage-principle", "CON-luddism", "CON-technological-determinism"],
    "CON-algorithmic-management": ["CON-deskilling-labor-process", "THE-automate-vs-informate", "THE-babbage-principle"],
    "CON-machine-breaking": ["CON-luddism", "CON-collective-bargaining-by-riot", "CON-moral-economy"],
    "CON-neo-luddism": ["CON-luddism", "CON-technological-determinism", "CON-algorithmic-management"],
    "CON-industrial-revolution-machinery-genealogy": ["CON-luddism", "CON-machine-breaking", "CON-deskilling-labor-process"],
    "INS-local-magistracy": ["CON-moral-economy", "POL-1809-woollen-repeal-act", "POL-1814-statute-of-artificers-repeal"],
    "POL-1815-1846-corn-laws": ["CON-chartist-radicalism", "PER-ricardo-david", "LOC-lancashire"],
    "POL-1812-frame-breaking-act": ["EVT-1811-1816-luddite-risings", "LOC-nottinghamshire", "INS-home-office"],
    "INS-home-office": ["EVT-1811-1816-luddite-risings", "INS-british-army", "INS-local-magistracy"],
    "LOC-nottinghamshire": ["EVT-1811-1816-luddite-risings", "CON-moral-economy", "POL-enclosure-acts"],
    "ORG-wga": ["CON-deskilling-labor-process", "EVT-2023-hollywood-wga-sag-aftra-strikes", "ORG-amptp"],
    "ORG-sag-aftra": ["CON-algorithmic-management", "EVT-2023-hollywood-wga-sag-aftra-strikes", "ORG-amptp"],
    "ORG-amptp": ["EVT-2023-hollywood-wga-sag-aftra-strikes", "ORG-wga", "ORG-sag-aftra"],
    "CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue": ["CON-ai-infrastructure-and-resource-extraction", "EVT-2024-2026-us-data-center-backlash-and-moratoriums", "POL-2025-2026-us-ai-moratorium-and-ratepayer-acts"],
    "POL-2025-2026-us-ai-moratorium-and-ratepayer-acts": ["CON-ai-infrastructure-and-resource-extraction", "EVT-2024-2026-us-data-center-backlash-and-moratoriums", "CON-neo-luddism"],
    "CON-ai-infrastructure-and-resource-extraction": ["CON-algorithmic-management", "CON-neo-luddism", "CON-technological-determinism"],
    "EVT-2024-2025-sag-aftra-video-game-strike": ["ORG-sag-aftra", "EVT-2023-hollywood-wga-sag-aftra-strikes", "CON-algorithmic-management"],
    "CAS-1844-silesian-weavers-uprising": ["CON-luddism", "CON-machine-breaking", "CON-deskilling-labor-process"],
    "CAS-1970s-sedaka-combine-harvester-sabotage": ["CON-machine-breaking", "CON-task-scape", "CON-moral-economy"],
    "CAS-2022-2024-nairobi-ai-data-labor-and-moderation": ["CON-algorithmic-management", "CON-ai-infrastructure-and-resource-extraction", "CON-neo-luddism"],
    "CON-chartist-radicalism": ["CON-luddism", "POL-1814-statute-of-artificers-repeal", "ORG-london-corresponding-society-and-hampden-clubs"],
    "CON-mass-petitioning-and-subscriptional-culture": ["THE-contentious-repertoire-and-wunc", "CON-chartist-radicalism", "PER-henson-gravener"],
    "EVT-1842-plug-plot-general-strike": ["CON-chartist-radicalism", "CON-machine-breaking", "LOC-lancashire"],
    "POL-2024-eu-platform-work-directive": ["CON-algorithmic-management", "CON-deskilling-labor-process", "THE-automate-vs-informate"],
    "PER-oliver-the-spy": ["INS-home-office", "ORG-london-corresponding-society-and-hampden-clubs", "EVT-1811-1816-luddite-risings"],
    "THE-task-displacement-and-reinstatement": ["CON-technological-determinism", "CON-deskilling-labor-process", "PER-ricardo-david"],
    "THE-automate-vs-informate": ["CON-deskilling-labor-process", "CON-algorithmic-management", "THE-social-shaping-of-technology"],
    "THE-contentious-repertoire-and-wunc": ["CON-machine-breaking", "CON-collective-bargaining-by-riot", "CON-luddism"],
}

TERM_GLOSSARY: list[tuple[str, str, bool]] = [
    ("1663 年皇家特许状", "英国国王查理二世于 1663 年授予制袜同业公会的行业规范文书，中部针织工借其为打击劣质裁片袜与维护工价的正当法权依据。", False),
    ("特许状", "英王授予行会或地方团体的专营与规制特权文书，1663 年织袜公会特许状常被卢德派援引为毁机护法依据。", False),
    ("裁片袜", "用较宽针织机直接织出整片布料再裁剪缝合成袜（英文 cut-ups）的廉价制法，工序省时但易脱线且严重压低传统织工工价。", False),
    ("cut-ups", "即“裁片袜”，用宽幅旧式织袜机整片织造再缝合而成的廉价低质袜类，是 1811 年诺丁汉毁机的直接针对目标。", True),
    ("起绒机", "英文 gig-mill，水力或蒸汽驱动旋转带刺滚筒以拉出毛呢表面绒毛的机械，自 1551 年曾受禁止，可把该工序耗时由约 88 小时缩至 12 小时。", False),
    ("剪切机", "英文 shearing-frame，用机械大剪自动修剪呢绒表面毛绒的装置，直接替代约克郡熟练剪绒工（croppers）高薪手工工序。", False),
    ("剪毛架", "与“剪切机”同义（shearing-frame），指固定多把机械大剪修整高档呢绒的加工设备，约克西区卢德行动以重锤砸毁此类装置。", False),
    ("大伊诺克", "约克西区卢德行动使用的重型铁锤外号（Great Enoch），因与早期剪切机同出自铁匠伊诺克·泰勒作坊而带有工人黑色幽默意味。", False),
    ("Kaufsystem", "约克西区常见的小独立手工业者家庭生产制：工匠自购羊毛或纱线在家纺织后携成品赴呢绒交易所自售，抗压能力高于大包买制。", True),
    ("Verlagsystem", "西英格兰常见的商人资本外包（包买）制：呢绒商垄断原料发包与成品回收，家庭织工仅领计件工资，面对降薪与装机更易激化冲突。", True),
    ("道德经济", "社会史家 E. P. 汤普森提炼的概念，指底层大众在市场转型前对公平价格、习惯工资与生计保障的传统规范共识，而非纯情绪化暴动。", False),
    ("拔塞停摆", "1842 年英国工业区罢工工人普遍采取的非毁损性战术：拔除蒸汽锅炉木塞并扒出炉火，迫使机器因失压停转而不砸坏厂房与设备。", False),
    ("斯温暴动", "1830–1832 年席卷英格兰农村的农业雇工抗议（以虚构领袖“斯温船长”Captain Swing 署名发信），核心诉求为反对脱粒机与争取冬季生计。", False),
    ("脱粒机", "代替冬季连枷手工打谷脱粒的农业机械（threshing machine），因切断了无地雇工最赖以过冬的工资来源而成为 1830 年斯温抗议核心目标。", False),
    ("圈地", "18–19 世纪英国经议会立法把村社敞田与共有林地/牧场划归私人产权的运动，显著削减了乡村贫困工匠拾柴、放牧等副业退路。", False),
    ("权宜生计经济", "贫困史术语（makeshift economy），指工业贫民在正规工资不足时，拼凑公地拾柴、园圃、零工与救济来维持家庭生计的复合谋生方式。", False),
    ("劳作景观", "空间社会史概念（task-scapes），强调劳动并非孤立发生于工厂车间，而深嵌于城乡交叉的小径、林地、工坊与社区日常互助网络中。", False),
    ("粗糙文化", "社会史指称乡村手工业社区在正式合法工会缺席时，借邻里沉默掩护、口头威胁、匿名信与局部直接行动维持行业团结的非正式文化。", False),
    ("反应性激进主义", "社会学家卡尔霍恩提出的概念，指依靠既有传统社区组织与日常惯习而非现代政党理念动员起来的激进反资本主义抗争（并非指政治右翼）。", False),
    ("巴贝奇原理", "1832 年查尔斯·巴贝奇提出的分工原则：将完整工艺拆成难易有别的独立环节后，雇主可按各道环节所需的最低技能付费，从而大幅压低总人工成本。", False),
    ("构想与执行分离", "泰罗制与现代管理核心机制：把工艺设计、节奏控制与排产从一线工人的脑力手中收归计划室，令车间操作只剩重复执行。", False),
    ("制造同意", "社会学家布若威提出的概念：在现代企业内部，资方在收紧根本规则之余放宽车间有限竞赛与晋升规则，使工人在追逐超额奖金时自愿配合高强度生产。", False),
    ("赶工游戏", "车间工人围绕产量定额自发玩转的微调与超产竞赛（making out），既带来尊严与奖金，也客观把劳资垂直矛盾转化为工友间横向竞争。", False),
    ("内部国家", "指工厂内围绕工会申诉程序、工龄顶岗与福利条款建立起来的半宪制化调解规则，在制约主管专断的同时也将劳资冲突锁闭于单厂框架内。", False),
    ("波兰尼悖论", "源自哲学家迈克尔·波兰尼“我们知道的比我们能说出来的多”：人类许多依靠临场直觉的默会技能难以清晰编码成规则，从而限制了机械与软件替代边界。", False),
    ("任务模型", "当代劳动经济学将“工作”拆分为一系列具体“任务（tasks）”的分析框架，用来分别核算自动化带来的岗位替代、降本扩张需求与新任务创造。", False),
    ("复归效应", "在自动化取代部分既有工序的同时，因技术创造出需要人类从事的新型复杂任务而使劳动在总产值中所占份额重新回升的机制（reinstatement）。", False),
    ("平庸自动化", "学者阿西莫格鲁等所称仅小幅降本或几乎未提高全要素生产率、却显著挤占人类工种与议价份额的低质量自动化替代（so-so automation）。", False),
    ("租金消散", "自动化优先瞄准并取代原本支付超额工资溢价（工人租金）的优质岗位，从而压缩中等技能劳工收入与组内工资结构（rent dissipation）。", False),
    ("Hulten", "经济学定量近似定理（Hulten's Theorem）：一项中间投入或技术提升对宏观全要素生产率（TFP）的贡献上限，约等于其直接影响经济活动占 GDP 比重与成本降幅的乘积。", True),
    ("TFP", "全要素生产率（Total Factor Productivity），剔除资本与劳动数量投入增加后，由技术与组织效率带来的净产出增长率。", True),
    ("O-ring", "来自经济学家的生产链形象模型，指一条链条中多数常规环节须高度配合（即使自动化率达 90%，剩余关键 10% 人工环节的失误仍决定整体成败）。", True),
    ("2SLS", "计量经济学工具变量法“两阶段最小二乘法”（Two-Stage Least Squares），用于在观察数据存在混杂因素时估计更接近因果效应的影响系数。", True),
    ("OLS", "普通最小二乘法（Ordinary Least Squares），经验研究中最基础的线性回归统计估计方法。", True),
    ("IV", "工具变量（Instrumental Variable），经济学用来处理反向因果或遗漏变量偏误的外生辅助变量。", True),
    ("WUNC", "社会学家蒂利总结的现代社会运动展演评分标准：值得尊敬（Worthiness）、团结（Unity）、规模（Numbers）与坚定承诺（Commitment）。", True),
    ("CGs", "抗争性集会（Contentious Gatherings），蒂利在历史社会学统计中对公开聚集提出集体诉求事件的标准化编码单元（如 1758–1834 年共编码 8,088 起）。", True),
    ("抗争剧目", "社会运动理论术语（Repertoire of Contention），指特定历史时期人群在反复试错中熟稔并常例化使用的有限抗议手段集合。", False),
    ("技术的社会形成", "简称 SST（Social Shaping of Technology），反对技术单向决定社会，主张设备参数、采纳速度甚至成本算法本身均由社会权力和制度选择共同塑形。", False),
    ("文化伪晶", "芒福德借用地质学“伪晶（pseudomorph）”喻指 20 世纪电力与新型自动化手段虽已具备分散潜力，却被迫填进早期煤炭—垄断旧制度外壳之中。", False),
    ("信息化", "祖博夫提出的概念（Informating），指信息技术不仅执行动作（自动化），还会同步生成揭示流程全貌的电子文本记录，要求操作者具备分析判断能力。", False),
    ("逆向半人马", "作家科里·多克托罗（2025）提出：在算法监控的仓库或送货车中，不是“人驾驭 AI 工具”，而是软件指挥与催促肉身劳工完成高负荷动作并替系统背负失误责任。", False),
    ("波将金 AI", "看似由先进自主机器学习独立驱动、实则在幕后高度依赖人工后台低薪干预或规则脚本勉强维系的虚假自动化包装（Potemkin AI）。", False),
    ("幽灵劳工", "驱动表面“全自动 AI”产品却被保密协议、多层外包和软件接口刻意隐形于公众视野之外的全球在线微工作、标注与审核劳动者。", False),
    ("AI 蛇油", "计算机学者纳拉亚南与卡普尔用来指称声称能准确预测求职绩效、再犯风险或儿童福祉等复杂社会结果、实则因固有不确定性而失灵的预测型 AI。", False),
    ("TESCREAL", "批评者合并的当代硅谷七种超人类与长期主义意识形态首字母缩写，指出激进末日论派与盲目助推派常共享同套宏大精英技术叙事。", True),
    ("NC", "数值控制机床（Numerical Control），通过穿孔纸带或程序指令由办公室直接锁定加工路径，以取代车间机工自主权为重要研发动因。", True),
    ("R/P", "录放式机床（Record-Playback），由熟练机工先实际加工首件并把操纵运动轨迹录在磁带上供机器复现的替代方案，保留了工人控制权却在冷战被边缘化。", True),
    ("DNC", "直接数控（Direct Numerical Control），利用中央计算机联网向多台机床统一下发指令并采集工时状态，强化管理端对车间监控的体系。", True),
    ("Geo.", "英国制定法按在位君王（如乔治三世 52 Geo. 3 c. 16 指乔治三世在位第 52 年第 16 号法令）记年的标准法典索引形式。", True),
    ("HO 40", "英国国家档案馆内政部（Home Office）骚乱与治安往来卷宗序列，是研究 1811–1817 年卢德行动与地方治安官报告的核心一手史料。", True),
    ("HO 42", "英国国家档案馆内政部国内事务往来主档案序列（1782–1820），包含各地悬赏通告、袜商陈情、治安官密信与卢德原始文告。", True),
    ("TNA", "英国国家档案馆（The National Archives，位于伦敦邱园）的英文简称，卢德运动一手中枢与地方公文主要收藏于此。", True),
    ("OGL", "英国国家档案馆开放政府许可（Open Government Licence），允许合规非商业或公共研究复用的官方电子文本授权协议。", True),
    ("Hansard", "英国上下两院官方议会辩论实录汇刊（Historic Hansard），保存了 1812 年《破坏织机法》与 1824–1825 年《反结社法》辩论原始记录。", True),
    ("PRO", "英国公共档案馆（Public Record Office），即英国国家档案馆（TNA）在 2003 年合并更名前的传统档案简称。", True),
    ("Radcliffe MSS", "约克郡西区强硬治安官约瑟夫·拉德克利夫留存的私人办案手稿档（多藏西约克档案库），记录西莱丁审讯与供词。", True),
    ("JP", "英国地方治安法官（Justice of the Peace），无薪乡绅或市长兼任，18 世纪兼具基层司法与面包/工资监管职能，19 世纪转为治安枢纽。", True),
    ("JPs", "英国地方治安法官复数简称（Justices of the Peace），负责季审法庭裁判、征调军警及向内政部汇报地方治安。", True),
    ("SUB", "即美国汽车业劳资协议中的补充失业救济金（Supplemental Unemployment Benefits），使停工工人可获近原薪 3/4 补助。", True),
    ("斯平汉姆兰", "1795 年英国伯克郡治安官放弃核定最低工资、改为按面包价格发放低薪补贴的济贫制度，延续近四十年。", False),
    ("面包法定价格", "英文 Assize of Bread，18 世纪英国城市治安官根据麦粉市价核定面包重量与最高零售价、限缩面包师利润的传统规制。", False),
    ("滑动税率", "1828 年英国《谷物法》改行税制：取消 80 先令以下绝对进口禁令，改为国内麦价越高则进口关税越低的反向浮动税率。", False),
    ("按章怠工", "即严格照搬雇主每一条烦琐明文规章慢速执行（work-to-rule），以此在不公开违约的情况下使工厂流程迟滞停摆。", False),
    ("实质吸纳", "马克思劳动过程概念：资方不再仅延长传统手艺工时（形式吸纳），而是用机器与管理体系彻底重组劳动过程并抽空工人技艺。", False),
    ("恩格斯停顿", "经济史术语（Engels' Pause），指约 1780–1840 年间英国人均产出显著增长，但工业工人实际工资长期停滞、工时拉长的阶段。", False),
    ("机械化降本规律", "指在市场竞争与劳资博弈下，企业优先投资省工减员设备以压低单位人工成本并削弱工人议价能力的结构趋势。", False),
    ("黑灯照", "约 1800–1802 年活跃于英格兰北部特别是约克郡西区的早期工匠与激进分子地下秘密组织，被汤普森视作卢德地下宣誓的先声。", False),
    ("季审法庭", "英国各郡地方治安法官每季度召开的司法与行政合议庭（Quarter Sessions），传统上曾握有裁定学徒与核定工资权。", False),
    ("IUE", "国际电气工人联合会（International Union of Electrical Workers），曾组织 1965 年 GE 林恩厂夺回数控薪级的大罢工。", True),
    ("IWW", "世界产业工人联合会（Industrial Workers of the World），20 世纪初倡导工业怠工（sabotage）与跨行联合斗争的激进工团。", True),
    ("UAW", "美国汽车工人联合会（United Automobile Workers），二战后在保障高薪福利的同时逐步接纳自动化并以此交换利益分成。", True),
    ("AFL-CIO", "美国劳工联合会-产业工会联合会，美国最主要的全国总工会体系（WGAE 与 SAG-AFTRA 属该联盟，WGAW 保持独立）。", True),
    ("WGA", "美国编剧工会（Writers Guild of America），分洛杉矶总部西部分会（WGAW）与纽约总部东部分会（WGAE），联合谈判全国协议。", True),
    ("WGAW", "美国西部编剧工会（Writers Guild of America West），总部设于洛杉矶、独立于 AFL-CIO 之外的影视编剧核心分会。", True),
    ("WGAE", "美国东部编剧工会（Writers Guild of America East），总部设于纽约、同时覆盖新闻媒体员工并隶属 AFL-CIO 的分支工会。", True),
    ("SAG-AFTRA", "美国演员工会—电视与广播艺人联合会（2012 年由 SAG 与 AFTRA 合并成立），代表影视演员、配音员、主持人与动捕演员。", True),
    ("AMPTP", "美国电影和电视制片人联盟（Alliance of Motion Picture and Television Producers），代表好莱坞主要片厂与流媒体的资方谈判集团。", True),
    ("MBA", "美国编剧工会全国最低基本协议（Minimum Basic Agreement），规定影视与流媒体编剧的最低片酬、署名规则与 AI 使用护栏。", True),
    ("MOA", "劳资谈判达成的备忘录协议（Memorandum of Agreement），经工会会员投票批约后并入正式集体谈判合同条款。", True),
    ("IMA", "美国演员工会面向电子游戏与互动媒体的专项集体谈判协议（Interactive Media Agreement），涵盖动捕、配音与 AI 语音合成。", True),
    ("NLRB", "美国国家劳资关系委员会（National Labor Relations Board），负责认证工会选举及裁决雇主“不公平劳动行为”（ULP）。", True),
    ("雇佣作品", "美国版权法术语（Work Made for Hire）：雇员在受雇期间创作的剧本版权依法自始归片厂而非编剧个人所有，因此 WGA 改以合同“分离权利”等曲线保护。", False),
    ("work-for-hire", "美国版权法“雇佣作品”原则：使影视雇佣编剧丧失作品法定著作权，迫使编剧工会通过行业署名仲裁与回购条款间接争取权属。", True),
    ("分离权利", "编剧工会合同术语（Separated Rights）：允许满足原创资格的影视编剧保留或回购小说出版、舞台剧改编及一定年限内未开发剧本的权利。", False),
    ("残值", "影视行业称重播费（Residuals）：作品在重播、录像或流媒体上线时向原编剧与演员追加支付的递延报酬，并非版权版税。", False),
    ("Working Rule 23", "WGAW 核心会员纪律条款：禁止会员雇佣未与工会签署“最低条款监管协议”的经纪人，借内部约束迫使经纪公司停止抽取制作分成（packaging）。", True),
    ("PJM", "覆盖美国东北部与中大西洋 13 州及华盛顿特区的区域电力批发市场与电网协调机构，2025/26 容量拍卖费用飙升成为抗议触发点。", True),
    ("EO", "美国总统或州长发布的行政命令（Executive Order），如 2025-12-11 联邦 EO 14365 或纽约州 EO 62，效力不同于国会正式成文法。", True),
    ("NDAA", "美国年度《国防授权法案》（National Defense Authorization Act），国会常尝试将跨领域条款（如 AI 州法抢占条款）夹带塞入其中。", True),
    ("SEQRA", "纽约州《环境质量审查法》（State Environmental Quality Review Act），要求大型开发在获得污染与用电许可前完成跨影响评估。", True),
    ("GDPR", "欧盟《通用数据保护条例》（General Data Protection Regulation），传统上侧重个体“知情同意”，被欧盟新《平台工作指令》补充超越。", True),
    ("DPIA", "数据保护影响评估（Data Protection Impact Assessment），欧盟法规要求在上线高风险自动监控或决策算法前强制开展的事先合规评估。", True),
    ("RLHF", "基于人类反馈的强化学习（Reinforcement Learning from Human Feedback），依赖全球低薪数据标注员过滤有毒输出与标注偏好的模型训练步骤。", True),
    ("BPO", "业务流程外包公司（Business Process Outsourcing），如菲律宾与肯尼亚承接美欧科技巨头内容审核与数据清洗任务的第三方转包企业。", True),
    ("CCM", "商业内容审核（Commercial Content Moderation），由全球外包劳工按平台守则人工筛查删减暴力、色情与仇恨内容的隐形幕后劳动。", True),
    ("NAACP", "美国全国有色人种协进会（NAACP），在密西西比 Southaven 起诉 xAI 未取得清洁空气许可即运行数十台燃气轮机。", True),
    ("Prop 22", "2020 年加州公投《第 22 号提案》，网约车平台投入逾 2 亿美元游说通过，将司机界定为“独立承包商”豁免最低工资与工会权利。", True),
    ("LCS", "伦敦通讯会（London Corresponding Society，1792 年建），首个对所有成年男性开放、周费仅一便士的英国工匠激进议会改革团体。", True),
    ("Sabotage", "词源于 19 世纪末法语怠工与 1917 年 IWW 理论化：工人通过慢干、严格按章办事或破坏关键部件有意识撤回生产效率的施压战术。", True),
    ("飞梭", "1733 年约翰·凯伊发明的改良织布机木梭，通过拉绳机械弹射提高布幅与织速逾倍，直接导致 1760 年代“纱荒”并迫使纺纱环节革新。", False),
    ("珍妮机", "1764–1770 年哈格里夫斯创制的多锭手摇纺纱机，早期 12–24 锭机型可在农舍手动操作且曾获部分手工业社区容忍，区别于水力大厂设备。", False),
    ("走锭骡机", "1779 年克朗普顿融合水力纺机与珍妮机发明的精纱纺纱机（Spinning Mule），1825–1830 年理查德·罗伯茨将其改造为反罢工“自动铁人”。", False),
    ("动力织机", "由水力或蒸汽集中驱动的机械织布机（1785 卡特赖特原型，1803 铸铁实用化），迟至 1820s–40s 方大规模普及淘汰英国手织工，非 1811 年卢德爆发主靶。", False),
    ("工作母机", "能够精准车削、刨平并复制金属机械零件的精密机床（如莫兹利移动刀架车床），使工业制造进入“用机器制造机器”阶段。", False),
    ("社会盗匪", "历史学家霍布斯鲍姆界定的概念，指在农牧过渡社会中获基层乡民掩护、带劫富济贫神话文法的武装越轨者（占比极小，不同于手工业者组织）。", False),
    ("自由放任", "主张国家退出工资评定、粮价管制与贸易关税、一切交由价格供需与个体契约解决的古典自由主义经济政策（Laissez-faire）。", False),
]


def _match_term_hints(card: dict[str, Any]) -> list[dict[str, str]]:
    title_l = card["title"].lower()
    hay = "\n".join([card.get("t1", "")] + card.get("t21", []) + card.get("t23", []))
    hints: list[tuple[int, str, str]] = []
    seen_terms: set[str] = set()
    for term, desc, strict_ascii in TERM_GLOSSARY:
        tl = term.lower()
        if tl in title_l or title_l in tl:
            continue
        if strict_ascii:
            pat = r"(?<![A-Za-z0-9/&-])" + re.escape(term) + r"(?![A-Za-z0-9/&-])"
            m = re.search(pat, hay)
            if not m:
                continue
            pos = m.start()
        else:
            pos = hay.find(term)
            if pos < 0:
                continue
        if term in seen_terms:
            continue
        if term == "特许状" and "1663 年皇家特许状" in seen_terms:
            continue
        if term == "cut-ups" and "裁片袜" in seen_terms:
            continue
        if term == "work-for-hire" and "雇佣作品" in seen_terms:
            continue
        if term == "剪毛架" and "剪切机" in seen_terms:
            continue
        seen_terms.add(term)
        hints.append((pos, term, desc))
    hints.sort(key=lambda x: x[0])
    return [{"term": t, "desc": d} for _, t, d in hints[:12]]


def _populate_id_title_map() -> None:
    _ID_TITLE_MAP.clear()
    for pat in ("cards/*/*.md", "historiography/scholars/SCH-*.md", "historiography/debates/DEB-*.md"):
        for f in sorted(ROOT.glob(pat)):
            fm, _ = parse_fm_and_body(f)
            fid = str(fm.get("id") or f.stem)
            ftitle = str(fm.get("title") or fid)
            _ID_TITLE_MAP[fid] = ftitle.split("：")[0] if fid.startswith("SCH-") and "：" in ftitle else ftitle


def build_payload() -> tuple[dict[str, Any], dict[str, int]]:
    _populate_id_title_map()
    eras = parse_eras()
    debates = parse_debates()
    aliases_map = parse_aliases()
    cards = parse_cards(aliases_map)
    directed_edges, edge_pairs = parse_edges()
    timeline = parse_timeline()
    scholars = parse_scholars()
    claims, miss_t, miss_q = parse_claims()
    genealogy = parse_genealogy()
    datasets = parse_datasets()

    scholar_ids = {s["id"] for s in scholars}
    scholars_by_surname: dict[str, str] = {}
    for s in scholars:
        parts = s["id"].split("-")
        if len(parts) >= 2:
            scholars_by_surname.setdefault(parts[1].lower(), s["id"])
    reading_notes = parse_reading_notes(scholar_ids, scholars_by_surname)

    scholar_map = {s["id"]: s for s in scholars}
    card_map = {c["id"]: c for c in cards}
    deb_map = {d["id"]: d for d in debates}
    claim_map = {c["id"]: c for c in claims}
    rn_map = {r["id"]: r for r in reading_notes}

    sch_card_cnt: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    sch_deb_cnt: dict[str, set[str]] = collections.defaultdict(set)
    for clm in claims:
        sid = clm["scholar"]
        if sid in scholar_map:
            scholar_map[sid]["claims"].append(clm["id"])
            for c in clm["targets"]:
                sch_card_cnt[sid][c] += 1
            if clm["debate"]:
                sch_deb_cnt[sid].add(clm["debate"])
    for rn in reading_notes:
        sid = rn["scholar"]
        if sid in scholar_map:
            scholar_map[sid]["reading_notes"].append(rn["id"])

    for sid, s in scholar_map.items():
        s["related_claims"] = [
            cid for cid in s.get("related_claims", []) if cid in claim_map and cid not in s["claims"]
        ]
        s["related_notes"] = [
            rid for rid in s.get("related_notes", []) if rid in rn_map and rid not in s["reading_notes"]
        ]
        basis_claims = s["claims"] or s["related_claims"]
        if not s["claims"] and basis_claims:
            for cid in basis_claims:
                clm = claim_map[cid]
                for tc in clm["targets"]:
                    sch_card_cnt[sid][tc] += 1
                if clm["debate"]:
                    sch_deb_cnt[sid].add(clm["debate"])

        s["top_cards"] = [c for c, _ in sch_card_cnt[sid].most_common(6)]
        s["debates"] = sorted(sch_deb_cnt[sid])
        s_years = [claim_map[cid]["year"] for cid in basis_claims if cid in claim_map and claim_map[cid]["year"]]
        s["claim_count"] = len(s["claims"])
        s["primary_card"] = s["top_cards"][0] if s["top_cards"] else ""
        s["latest_year"] = max(s_years) if s_years else 2000
        # Separate publication eras vs historical object eras
        s["pub_eras"] = sorted({e for yr in s_years for e in map_eras_for_span(yr, yr)})
        obj_eras: set[str] = set()
        for did in s["debates"]:
            if did in deb_map:
                obj_eras.update(deb_map[did]["eras"])
        for cid in s["top_cards"]:
            if cid in card_map:
                obj_eras.update(card_map[cid]["eras"])
        s["eras"] = sorted(obj_eras)

    # Compute card brief_intro, 2-4 prerequisite reading hints, and in-card term glossary
    card_deg: collections.Counter[str] = collections.Counter()
    card_adj: dict[str, list[str]] = collections.defaultdict(list)
    for ep in edge_pairs:
        u, v = ep["u"], ep["v"]
        card_deg[u] += len(ep["items"])
        card_deg[v] += len(ep["items"])
        if u in card_map and v in card_map:
            card_adj[u].append(v)
            card_adj[v].append(u)

    type_prio = {
        "concept": 0, "theory": 1, "event": 2, "policy": 3,
        "institution": 4, "organization": 5, "location": 6, "person": 7, "case": 8,
    }
    for c in cards:
        cid = c["id"]
        c["brief_intro"] = CARD_BRIEF_INTROS.get(
            cid,
            (c["t1"][:52] + "…") if len(c["t1"]) > 53 else c["t1"],
        )
        c["term_hints"] = _match_term_hints(c)

    for c in cards:
        cid = c["id"]
        prereq_ids: list[str] = []
        for pid in CARD_PREREQ_OVERRIDES.get(cid, []):
            if pid in card_map and pid != cid and pid not in prereq_ids:
                prereq_ids.append(pid)
        nbrs = sorted(
            [x for x in dict.fromkeys(card_adj.get(cid, [])) if x in card_map and x != cid and x not in prereq_ids],
            key=lambda x: (type_prio.get(card_map[x]["type"], 9), -card_deg[x], x),
        )
        for pid in nbrs:
            if len(prereq_ids) >= 3:
                break
            prereq_ids.append(pid)
        c["prereqs"] = [
            {
                "id": pid,
                "title": card_map[pid]["title"],
                "type_zh": card_map[pid]["type_zh"],
                "brief_intro": card_map[pid]["brief_intro"],
            }
            for pid in prereq_ids[:4]
        ]

    ct = {}
    for c in cards:
        ct[c["type"]] = ct.get(c["type"], 0) + 1
    gen_drift_cnt = sum(1 for g in genealogy if g.get("pitfall"))

    domains = [
        {
            "id": "DOM-concepts-theories",
            "title": "概念与理论模型",
            "en": "Concepts & Theoretical Models",
            "types": ["concept", "theory"],
            "count_label": f"{ct.get('concept', 0)} 个概念 · {ct.get('theory', 0)} 个模型",
            "summary": f"收录卢德主义、道德经济、暴动集体谈判、去技能化、技术决定论、算法管理、劳作景观、宪章激进主义、大众联署请愿与 AI 算力外部性等 {ct.get('concept', 0)} 个概念，以及巴贝奇原则、技术的社会形成（SST）、自动化与信息化、抗争剧目与 WUNC、任务置换与复归 {ct.get('theory', 0)} 个理论模型。",
        },
        {
            "id": "DOM-events-cases",
            "title": "历史事件与比较案例",
            "en": "Historical Events & Comparative Cases",
            "types": ["event", "case"],
            "count_label": f"{ct.get('event', 0)} 件史事 · {ct.get('case', 0)} 个案例",
            "summary": f"收录 1802 年威尔特郡剪绒工抗机风潮、1811–1816 年经典卢德起义、罗福尔兹夜袭、约克审判、斯温暴动、里昂丝织工起义、1842 年拔塞罢工、2023 年好莱坞双罢工与美国反数据中心抗争等 {ct.get('event', 0)} 件史事，以及西里西亚、马来西亚塞达卡、内罗毕 AI 标注与 Southaven/图森 {ct.get('case', 0)} 个比较案例。",
        },
        {
            "id": "DOM-actors-orgs",
            "title": "人物、组织与国家机构",
            "en": "Actors, Organizations & State Institutions",
            "types": ["person", "organization", "institution"],
            "count_label": f"{ct.get('person', 0)} 位人物 · {ct.get('organization', 0)} 个组织 · {ct.get('institution', 0)} 个机构",
            "summary": f"收录内德·卢德、亨森、梅勒、卡特赖特、梅特兰、奥利弗、李嘉图与维纳 {ct.get('person', 0)} 位人物，剪绒工秘密行会、伦敦通讯会与汉普登俱乐部、技工讲习所、WGA、SAG-AFTRA 与 AMPTP {ct.get('organization', 0)} 个组织，以及英国内政部密探网与英国陆军国内驻防军团。",
        },
        {
            "id": "DOM-policies-locations",
            "title": "法律政策与主要地区",
            "en": "Statutes, Policies & Regional Arenas",
            "types": ["policy", "location"],
            "count_label": f"{ct.get('policy', 0)} 项法规 · {ct.get('location', 0)} 个地区",
            "summary": f"收录《反结社法》、1809 年毛纺保护废除案、《破坏织机法》、废除学徒条款、圈地法、欧盟《平台工作指令》及美国 AI 暂停与电价立法等 {ct.get('policy', 0)} 项法规，以及诺丁汉郡、约克郡西区和兰开夏 {ct.get('location', 0)} 个主要地区。",
        },
        {
            "id": "DOM-scholars-notes",
            "title": "学者、札记与论断",
            "en": "Scholars, Primary Archives & Reading Notes",
            "types": ["scholar"],
            "count_label": f"{len(scholars)} 位学者/档案 · {len(reading_notes)} 篇札记 · {len(claims)} 条论断",
            "summary": f"收录汤普森、霍布斯鲍姆、兰德尔、钱乘旦、蒂利、伯格、布雷弗曼、诺布尔、祖博夫与阿西莫格鲁等 {len(scholars)} 位学者与一手档案源、{len(reading_notes)} 篇读书札记与外网简报，以及 {len(claims)} 条带出处引证的学者论断。",
        },
        {
            "id": "DOM-genealogy-data",
            "title": "概念谱系与定量数据",
            "en": "Concept Genealogy & Quantitative Series",
            "types": ["genealogy", "dataset"],
            "count_label": f"{len(genealogy)} 条词条 · {len(datasets)} 组数据表",
            "summary": f"收录 {len(genealogy)} 组术语的跨期语义演变与常见误读辨析（其中 {gen_drift_cnt} 组附学派对照），以及 {len(datasets)} 组按各自统计口径独立分列的定量数据表（涉及毁机频次、工序替代、实际工资、抗争剧目、自动化份额、工会协商与算力基建外溢效应）。",
        },
    ]

    # Compute macro links cleanly separating real counts vs thematic span links
    era_deb_counts: dict[tuple[str, str], int] = collections.defaultdict(int)
    for tl in timeline:
        if tl["era"] == "E00":
            continue
        for d in tl["debates"]:
            era_deb_counts[(tl["era"], d)] += 1

    raw_macro: list[dict[str, Any]] = []
    for deb in debates:
        for eid in deb["eras"]:
            if eid == "E00":
                continue
            cnt = era_deb_counts.get((eid, deb["id"]), 0)
            if cnt > 0:
                raw_macro.append({
                    "source": eid,
                    "target": deb["id"],
                    "kind": "era-debate",
                    "family": "era-debate",
                    "count": cnt,
                    "is_thematic": False,
                    "metric": math.log1p(cnt),
                    "label": f"{cnt} 条事件",
                })
            else:
                raw_macro.append({
                    "source": eid,
                    "target": deb["id"],
                    "kind": "era-debate",
                    "family": "era-debate-thematic",
                    "count": 0,
                    "is_thematic": True,
                    "metric": 0.0,
                    "label": "主题关联",
                })

        # Debate -> Core Entity Domains (exact core card count per domain)
        dom_card_cnt: dict[str, int] = collections.defaultdict(int)
        for cid in deb["core_cards"]:
            c = card_map.get(cid)
            if not c:
                continue
            for dom in domains:
                if c["type"] in dom["types"]:
                    dom_card_cnt[dom["id"]] += 1
        for dom_id, cnt in sorted(dom_card_cnt.items()):
            raw_macro.append({
                "source": deb["id"],
                "target": dom_id,
                "kind": "debate-domain",
                "family": "core-card",
                "count": cnt,
                "is_thematic": False,
                "metric": math.log1p(cnt),
                "label": f"{cnt} 个条目",
            })

        # Debate -> Scholars & Notes (exact claim count)
        clm_cnt = sum(1 for cl in claims if cl["debate"] == deb["id"])
        raw_macro.append({
            "source": deb["id"],
            "target": "DOM-scholars-notes",
            "kind": "debate-domain",
            "family": "claims",
            "count": clm_cnt,
            "is_thematic": False,
            "metric": math.log1p(clm_cnt),
            "label": f"{clm_cnt} 条论断",
        })

        # Debate -> Genealogy & Datasets (explicit multi-unit label)
        gen_cnt = sum(1 for g in genealogy if deb["id"] in g["debates"])
        ds_cnt = sum(1 for ds in datasets if deb["id"] in ds["debates"])
        raw_macro.append({
            "source": deb["id"],
            "target": "DOM-genealogy-data",
            "kind": "debate-domain",
            "family": "gen-ds",
            "count": gen_cnt + ds_cnt,
            "is_thematic": False,
            "metric": math.log1p(gen_cnt + ds_cnt * 2),
            "label": f"{gen_cnt} 词条·{ds_cnt} 表",
        })

    # Log-normalize visual_weight within each comparable family onto [1.2, 3.0]
    fam_max: dict[str, float] = collections.defaultdict(float)
    for item in raw_macro:
        if not item["is_thematic"] and item["metric"] > fam_max[item["family"]]:
            fam_max[item["family"]] = item["metric"]
    macro_links = []
    for item in raw_macro:
        if item["is_thematic"]:
            vw = 1.0
        else:
            mx = fam_max[item["family"]] or 1.0
            vw = round(1.2 + 1.8 * (item["metric"] / mx), 3)
        macro_links.append({
            "source": item["source"],
            "target": item["target"],
            "kind": item["kind"],
            "count": item["count"],
            "is_thematic": item["is_thematic"],
            "visual_weight": vw,
            "label": item["label"],
        })

    # Compute dataset links per card & debate for quick lookup
    payload = {
        "meta": {
            "project": "卢德运动与卢德主义（1750–2030）知识图谱",
            "time_span": "1750–2030",
            "counts": {
                "eras": len([e for e in eras if not e["is_prehistory"]]),
                "debates": len(debates),
                "cards": len(cards),
                "edges_directed": len(directed_edges),
                "edges_undirected": len(edge_pairs),
                "timeline": len(timeline),
                "scholars": len(scholars),
                "claims": len(claims),
                "genealogy": len(genealogy),
                "datasets": len(datasets),
                "reading_notes": len(reading_notes),
            },
            "type_zh": TYPE_ZH,
            "perspective_zh": PERSPECTIVE_ZH,
        },
        "eras": eras,
        "debates": debates,
        "domains": domains,
        "macro_links": macro_links,
        "cards": cards,
        "edges": directed_edges,
        "edge_pairs": edge_pairs,
        "timeline": timeline,
        "scholars": scholars,
        "claims": claims,
        "genealogy": genealogy,
        "datasets": datasets,
        "reading_notes": reading_notes,
    }
    stats = {
        **payload["meta"]["counts"],
        "cards_core": sum(1 for c in cards if c.get("display_tier") == "core"),
        "cards_extended": sum(1 for c in cards if c.get("display_tier") == "extended"),
        "claims_missing_thesis": miss_t,
        "claims_missing_quote": miss_q,
        "genealogy_with_drift": sum(1 for g in genealogy if g["pitfall"]),
        "timeline_l1": sum(1 for t in timeline if t["level"] == 1),
        "timeline_display_l1": sum(1 for t in timeline if t["display_level"] == 1),
        "timeline_l2": sum(1 for t in timeline if t["level"] == 2),
        "timeline_l3": sum(1 for t in timeline if t["level"] == 3),
        "claims_attack_edges": sum(
            len(c["supports"]) + len(c["rebuts"]) + len(c["qualifies"]) for c in claims
        ),
    }
    return payload, stats


# ---------------------------------------------------------------------------
# Self-Contained HTML Template (Plain Light Scholarly Palette)
# ---------------------------------------------------------------------------

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>卢德运动与卢德主义（1750–2030）· 知识图谱</title>
<style>
  :root {
    --bg-canvas: #FAF9F6;
    --bg-panel: #FFFFFF;
    --bg-subtle: #F4F1EA;
    --bg-hover: #EFECE3;
    --border: #E5E2DC;
    --border-strong: #CFCAC0;
    --text-main: #1F1E1C;
    --text-sub: #5C5953;
    --text-muted: #8A867E;
    --accent: #2E4A62;
    --accent-soft: #EDF2F6;
    --warn: #8C3B2B;
    --warn-soft: #F8EDE9;
    --ok: #3D6346;
    --ok-soft: #ECF3EE;
    --font-serif: "Noto Serif SC", "Source Han Serif SC", "Songti SC", "SimSun", Georgia, serif;
    --font-sans: "PingFang SC", "Microsoft YaHei UI", "Noto Sans SC", system-ui, -apple-system, sans-serif;
    --font-mono: ui-monospace, "Cascadia Mono", Consolas, monospace;
  }
  * { box-sizing: border-box; }
  html, body {
    margin: 0; padding: 0; width: 100%; height: 100%;
    background: var(--bg-canvas); color: var(--text-main);
    font-family: var(--font-sans); font-size: 13px; line-height: 1.5;
    overflow: hidden; user-select: none;
  }
  button, input { font-family: inherit; font-size: inherit; color: inherit; }
  .app { display: flex; flex-direction: column; width: 100%; height: 100%; }

  /* Top Bar */
  .topbar {
    height: 48px; min-height: 48px; background: var(--bg-panel);
    border-bottom: 1px solid var(--border);
    display: flex; align-items: center; justify-content: space-between;
    padding: 0 14px; gap: 12px; z-index: 20;
  }
  .brand { display: flex; align-items: baseline; gap: 8px; min-width: 0; flex-shrink: 0; }
  .brand-title {
    font-family: var(--font-serif); font-size: 16px; font-weight: 700;
    letter-spacing: 0.02em; color: var(--text-main); white-space: nowrap;
  }
  .brand-span {
    font-family: var(--font-mono); font-size: 11px; color: var(--text-muted);
    font-variant-numeric: tabular-nums; white-space: nowrap;
  }
  .brand-stats {
    font-family: var(--font-mono); font-size: 11px; color: var(--text-sub);
    background: var(--bg-subtle); border: 1px solid var(--border);
    padding: 1px 7px; border-radius: 3px; font-variant-numeric: tabular-nums;
    white-space: nowrap;
  }

  /* 4-Level Coarse-to-Fine Switcher */
  .level-tabs {
    display: flex; align-items: center; background: var(--bg-subtle);
    border: 1px solid var(--border); border-radius: 4px; padding: 2px; gap: 2px;
  }
  .level-tab {
    border: none; background: transparent; padding: 4px 10px; border-radius: 3px;
    cursor: pointer; font-size: 12px; color: var(--text-sub);
    display: flex; align-items: center; gap: 5px; white-space: nowrap;
    transition: background 0.12s, color 0.12s;
  }
  .level-tab:hover { background: var(--bg-hover); color: var(--text-main); }
  .level-tab.active {
    background: var(--bg-panel); color: var(--text-main); font-weight: 600;
    box-shadow: 0 1px 2px rgba(31, 30, 28, 0.06);
  }
  .level-num {
    font-family: var(--font-mono); font-size: 10px; color: var(--text-muted);
    border: 1px solid var(--border); border-radius: 2px; padding: 0 4px; line-height: 1.3;
  }
  .level-tab.active .level-num { border-color: var(--accent); color: var(--accent); }

  /* Right Controls */
  .top-actions { display: flex; align-items: center; gap: 6px; position: relative; }
  .search-wrap { position: relative; width: 210px; }
  .search-input {
    width: 100%; height: 30px; padding: 0 26px 0 9px;
    border: 1px solid var(--border); border-radius: 4px;
    background: var(--bg-canvas); font-size: 12px; outline: none;
  }
  .search-input:focus { border-color: var(--accent); background: var(--bg-panel); }
  .search-kbd {
    position: absolute; right: 7px; top: 50%; transform: translateY(-50%);
    font-family: var(--font-mono); font-size: 10px; color: var(--text-muted);
    border: 1px solid var(--border); border-radius: 2px; padding: 0 4px; pointer-events: none;
  }
  .search-dropdown {
    position: absolute; top: 34px; right: 0; width: 380px; max-height: 440px;
    overflow-y: auto; background: var(--bg-panel); border: 1px solid var(--border-strong);
    border-radius: 4px; box-shadow: 0 6px 20px rgba(31, 30, 28, 0.08);
    z-index: 60; display: none; user-select: text;
  }
  .search-dropdown.open { display: block; }
  .search-group-hd {
    padding: 5px 10px; font-size: 11px; font-weight: 600; color: var(--text-muted);
    background: var(--bg-subtle); border-bottom: 1px solid var(--border);
  }
  .search-item {
    padding: 7px 10px; border-bottom: 1px solid var(--border); cursor: pointer;
    display: flex; flex-direction: column; gap: 2px;
  }
  .search-item:hover { background: var(--bg-subtle); }
  .search-item-top { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
  .search-item-title { font-weight: 600; color: var(--text-main); font-size: 12px; }
  .search-item-tag {
    font-size: 10px; color: var(--text-sub); background: var(--bg-subtle);
    border: 1px solid var(--border); padding: 0 5px; border-radius: 2px; white-space: nowrap;
  }
  .search-item-sub { font-size: 11px; color: var(--text-muted); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }

  .btn {
    height: 30px; padding: 0 10px; border: 1px solid var(--border);
    background: var(--bg-panel); border-radius: 4px; cursor: pointer;
    font-size: 12px; color: var(--text-sub); white-space: nowrap;
    display: inline-flex; align-items: center; gap: 4px;
  }
  .btn:hover { background: var(--bg-subtle); color: var(--text-main); border-color: var(--border-strong); }
  .btn.active { background: var(--accent-soft); border-color: var(--accent); color: var(--accent); font-weight: 600; }

  /* Subbar (Layout & Granularity Filters) */
  .subbar {
    height: 36px; min-height: 36px; background: var(--bg-canvas);
    border-bottom: 1px solid var(--border);
    display: flex; align-items: center; justify-content: space-between;
    padding: 0 14px; gap: 12px; overflow-x: auto; z-index: 15;
  }
  .subbar-group { display: flex; align-items: center; gap: 6px; flex-shrink: 0; }
  .subbar-label { font-size: 11px; color: var(--text-muted); margin-right: 2px; white-space: nowrap; flex-shrink: 0; }
  .seg-btn {
    height: 24px; padding: 0 9px; border: 1px solid var(--border);
    background: var(--bg-panel); border-radius: 3px; cursor: pointer;
    font-size: 11.5px; color: var(--text-sub); white-space: nowrap;
  }
  .seg-btn:hover { border-color: var(--border-strong); color: var(--text-main); }
  .seg-btn.active { background: var(--text-main); color: #FFFFFF; border-color: var(--text-main); }

  .chip {
    height: 24px; padding: 0 8px; border: 1px solid var(--border);
    background: var(--bg-panel); border-radius: 12px; cursor: pointer;
    font-size: 11.5px; color: var(--text-sub); display: inline-flex; align-items: center; gap: 5px;
    white-space: nowrap;
  }
  .chip:hover { border-color: var(--border-strong); color: var(--text-main); }
  .chip.active { background: var(--accent-soft); border-color: #9EB1C2; color: var(--accent); font-weight: 500; }
  .chip-dot { width: 7px; height: 7px; border-radius: 50%; display: inline-block; flex-shrink: 0; }

  /* Main Body */
  .main { flex: 1; display: flex; min-height: 0; position: relative; }

  /* Left Index Drawer */
  .left-drawer {
    width: 280px; min-width: 280px; background: var(--bg-panel);
    border-right: 1px solid var(--border); display: flex; flex-direction: column;
    overflow: hidden; transition: margin-left 0.16s ease;
  }
  .left-drawer.collapsed { margin-left: -280px; display: none; }
  .drawer-head {
    padding: 9px 12px; border-bottom: 1px solid var(--border);
    display: flex; align-items: center; justify-content: space-between;
    font-weight: 600; font-size: 12px; background: var(--bg-subtle);
  }
  .drawer-scroll { flex: 1; overflow-y: auto; padding: 6px 0; user-select: text; }
  .cat-block { border-bottom: 1px solid var(--border); }
  .cat-hd {
    padding: 7px 12px; cursor: pointer; display: flex; align-items: center;
    justify-content: space-between; font-size: 12px; font-weight: 600; color: var(--text-main);
  }
  .cat-hd:hover { background: var(--bg-subtle); }
  .cat-cnt { font-family: var(--font-mono); font-size: 11px; color: var(--text-muted); font-weight: 400; }
  .cat-list { display: none; padding: 2px 0 6px 0; }
  .cat-block.open .cat-list { display: block; }
  .cat-item {
    padding: 4px 12px 4px 20px; cursor: pointer; font-size: 12px; color: var(--text-sub);
    display: flex; align-items: center; justify-content: space-between; gap: 6px;
  }
  .cat-item:hover { background: var(--bg-subtle); color: var(--text-main); }
  .cat-item.selected { background: var(--accent-soft); color: var(--accent); font-weight: 600; }
  .cat-item-name { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .cat-item-meta { font-family: var(--font-mono); font-size: 10px; color: var(--text-muted); flex-shrink: 0; }

  /* Center Canvas Stage */
  .stage {
    flex: 1; display: flex; flex-direction: column; min-width: 0; min-height: 0;
    position: relative; background: var(--bg-canvas);
  }
  .canvas-wrap { flex: 1; position: relative; min-height: 0; overflow: hidden; }
  canvas#graphCanvas { display: block; width: 100%; height: 100%; cursor: grab; touch-action: none; }
  canvas#graphCanvas.grabbing { cursor: grabbing; }
  canvas#graphCanvas.pointer { cursor: pointer; }

  /* Overlays */
  .breadcrumb-bar {
    position: absolute; top: 10px; left: 12px;
    background: rgba(255, 255, 255, 0.94); border: 1px solid var(--border);
    border-radius: 4px; padding: 4px 10px; display: none; align-items: center;
    gap: 8px; font-size: 12px; color: var(--text-sub); z-index: 8;
  }
  .breadcrumb-bar.visible { display: flex; }
  .crumb-link { cursor: pointer; color: var(--accent); }
  .crumb-link:hover { text-decoration: underline; }
  .crumb-exit {
    border: 1px solid var(--border); background: var(--bg-subtle);
    border-radius: 3px; padding: 1px 6px; font-size: 11px; cursor: pointer;
  }
  .crumb-exit:hover { background: var(--bg-hover); color: var(--text-main); }

  .legend-box {
    position: absolute; bottom: 12px; left: 12px;
    background: rgba(255, 255, 255, 0.92); border: 1px solid var(--border);
    border-radius: 4px; padding: 6px 9px; font-size: 11px; color: var(--text-sub);
    display: flex; flex-wrap: wrap; gap: 6px 12px; max-width: 560px; z-index: 6;
    pointer-events: none;
  }
  .legend-item { display: inline-flex; align-items: center; gap: 5px; white-space: nowrap; }
  .legend-swatch { width: 9px; height: 9px; display: inline-block; border: 1.2px solid; }

  .zoom-controls {
    position: absolute; bottom: 12px; right: 12px; display: flex; flex-direction: column;
    gap: 3px; z-index: 6;
  }
  .zoom-btn {
    width: 28px; height: 28px; border: 1px solid var(--border);
    background: rgba(255, 255, 255, 0.95); border-radius: 4px; cursor: pointer;
    font-family: var(--font-mono); font-size: 13px; color: var(--text-sub);
    display: flex; align-items: center; justify-content: center;
  }
  .zoom-btn:hover { background: var(--bg-subtle); color: var(--text-main); }

  /* Hover Tooltip */
  .tooltip {
    position: absolute; pointer-events: none; z-index: 30; display: none;
    max-width: 310px; background: var(--bg-panel); border: 1px solid var(--border-strong);
    border-radius: 4px; padding: 8px 10px; box-shadow: 0 3px 12px rgba(31, 30, 28, 0.08);
    font-size: 12px; color: var(--text-main);
  }
  .tooltip-hd { display: flex; align-items: center; justify-content: space-between; gap: 8px; margin-bottom: 3px; }
  .tooltip-type { font-size: 10.5px; color: var(--text-muted); }
  .tooltip-title { font-family: var(--font-serif); font-weight: 700; font-size: 13px; margin-bottom: 2px; }
  .tooltip-sub { font-size: 11px; color: var(--text-muted); margin-bottom: 4px; }
  .tooltip-body { font-size: 11.5px; color: var(--text-sub); line-height: 1.45; }
  .tooltip-hint { font-size: 10.5px; color: var(--accent); margin-top: 5px; border-top: 1px solid var(--border); padding-top: 3px; }

  /* Bottom Era Filter Strip */
  .erabar {
    min-height: 36px; background: var(--bg-panel);
    border-top: 1px solid var(--border); display: flex; align-items: center;
    padding: 4px 10px; gap: 5px; overflow-x: auto; z-index: 10;
  }
  .era-pill {
    height: 24px; padding: 0 7px; border: 1px solid var(--border);
    background: var(--bg-canvas); border-radius: 3px; cursor: pointer;
    font-size: 11.5px; color: var(--text-sub); white-space: nowrap; flex-shrink: 0;
    display: inline-flex; align-items: center; gap: 4px;
  }
  .era-pill:hover { border-color: var(--border-strong); color: var(--text-main); }
  .era-pill.active { background: var(--accent); color: #FFFFFF; border-color: var(--accent); }
  .era-yr { font-family: var(--font-mono); font-size: 10.5px; opacity: 0.85; }
  .era-mode-group {
    display: inline-flex; border: 1px solid var(--border); border-radius: 3px;
    background: var(--bg-subtle); padding: 1px; gap: 1px; flex-shrink: 0; margin-right: 4px;
  }
  .era-mode-btn {
    border: none; background: transparent; padding: 2px 6px; font-size: 11px;
    color: var(--text-sub); border-radius: 2px; cursor: pointer; white-space: nowrap;
  }
  .era-mode-btn.active { background: var(--bg-panel); color: var(--accent); font-weight: 600; }
  .era-window-note {
    margin-left: auto; padding-left: 10px; font-size: 11px; color: var(--text-muted);
    white-space: nowrap; flex-shrink: 0;
  }

  /* Right Detail Drawer */
  .right-drawer {
    width: 400px; min-width: 400px; background: var(--bg-panel);
    border-left: 1px solid var(--border); display: flex; flex-direction: column;
    overflow: hidden; user-select: text;
  }
  .right-drawer.collapsed { display: none; }
  .detail-header {
    padding: 12px 14px 10px 14px; border-bottom: 1px solid var(--border);
    background: var(--bg-canvas);
  }
  .detail-meta-row {
    display: flex; align-items: center; justify-content: space-between; gap: 8px;
    margin-bottom: 5px;
  }
  .detail-badge {
    font-size: 11px; padding: 1px 7px; border-radius: 3px; border: 1px solid var(--border);
    background: var(--bg-panel); color: var(--text-sub); font-weight: 500;
  }
  .detail-close {
    border: none; background: transparent; cursor: pointer; color: var(--text-muted);
    font-size: 16px; line-height: 1; padding: 2px 5px; border-radius: 3px;
  }
  .detail-close:hover { background: var(--bg-hover); color: var(--text-main); }
  .detail-title {
    font-family: var(--font-serif); font-size: 17px; font-weight: 700;
    color: var(--text-main); line-height: 1.35; margin: 0 0 3px 0;
  }
  .detail-en { font-size: 12px; color: var(--text-sub); font-style: italic; margin-bottom: 4px; }
  .detail-aliases { font-size: 11px; color: var(--text-muted); line-height: 1.4; }
  .detail-actions { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 9px; }

  .detail-tabs {
    display: flex; border-bottom: 1px solid var(--border); background: var(--bg-panel);
    padding: 0 14px; gap: 14px;
  }
  .detail-tab {
    border: none; background: transparent; padding: 8px 2px; cursor: pointer;
    font-size: 12px; color: var(--text-muted); border-bottom: 2px solid transparent;
  }
  .detail-tab:hover { color: var(--text-main); }
  .detail-tab.active { color: var(--accent); font-weight: 600; border-bottom-color: var(--accent); }

  .detail-body { flex: 1; overflow-y: auto; padding: 12px 14px 20px 14px; }
  .sec-title {
    font-size: 11.5px; font-weight: 700; color: var(--text-sub);
    text-transform: uppercase; letter-spacing: 0.04em;
    margin: 14px 0 6px 0; padding-bottom: 4px; border-bottom: 1px solid var(--border);
  }
  .sec-title:first-child { margin-top: 0; }
  .prose { font-size: 14px; color: var(--text-main); line-height: 1.72; margin: 0 0 9px 0; }
  .bullet-list { margin: 0; padding-left: 18px; color: var(--text-main); font-size: 13.5px; line-height: 1.65; }
  .bullet-list li { margin-bottom: 6px; }
  .tag-row { display: flex; flex-wrap: wrap; gap: 5px; margin: 6px 0; }
  .tag {
    font-size: 11.5px; color: var(--text-sub); background: var(--bg-subtle);
    border: 1px solid var(--border); border-radius: 3px; padding: 2px 7px;
  }
  .tag.clickable { cursor: pointer; }
  .tag.clickable:hover { border-color: var(--accent); color: var(--accent); background: var(--accent-soft); }

  .rel-card {
    border-bottom: 1px solid var(--border); padding: 9px 4px;
    margin-bottom: 0; background: transparent; cursor: pointer;
    transition: background 0.1s;
  }
  .rel-card:hover { background: var(--bg-subtle); }
  .rel-card:last-child { border-bottom: none; }
  .rel-card-hd { display: flex; align-items: center; justify-content: space-between; gap: 6px; margin-bottom: 3px; }
  .rel-type { font-size: 12px; font-weight: 600; color: var(--accent); }
  .rel-period { font-family: var(--font-mono); font-size: 11px; color: var(--text-muted); }
  .rel-target { font-size: 13.5px; font-weight: 600; color: var(--text-main); margin-bottom: 3px; }
  .rel-digest { font-size: 12.5px; color: var(--text-sub); line-height: 1.55; }

  .quote-box {
    border-left: 3px solid var(--accent); background: var(--bg-subtle);
    padding: 9px 11px; font-size: 13px; color: var(--text-main);
    line-height: 1.65; margin: 6px 0 10px 0; border-radius: 0 3px 3px 0;
  }
  .warn-box {
    border-left: 3px solid var(--warn); background: var(--warn-soft);
    padding: 9px 11px; font-size: 13px; color: var(--text-main);
    line-height: 1.6; margin: 6px 0 10px 0; border-radius: 0 3px 3px 0;
  }
  .source-loc {
    display: flex; align-items: center; justify-content: space-between; gap: 8px;
    background: var(--bg-subtle); border: 1px solid var(--border); border-radius: 3px;
    padding: 5px 8px; margin: 5px 0; font-family: var(--font-mono); font-size: 11px;
    color: var(--text-sub); word-break: break-all;
  }
  .copy-btn {
    flex-shrink: 0; border: 1px solid var(--border); background: var(--bg-panel);
    color: var(--accent); border-radius: 3px; padding: 2px 7px; font-size: 11px;
    font-family: var(--font-sans); cursor: pointer;
  }
  .copy-btn:hover { background: var(--accent-soft); border-color: var(--accent); }
  .list-more-btn {
    width: 100%; margin: 8px 0 4px 0; padding: 6px 10px;
    border: 1px solid var(--border); background: var(--bg-subtle);
    color: var(--accent); border-radius: 3px; cursor: pointer; font-size: 12px;
  }
  .list-more-btn:hover { background: var(--bg-hover); border-color: var(--accent); }
  .mini-table-wrap { overflow-x: auto; border: 1px solid var(--border); border-radius: 4px; margin: 6px 0 10px 0; }
  table.mini-table { width: 100%; border-collapse: collapse; font-size: 12.5px; }
  table.mini-table th, table.mini-table td {
    padding: 6px 8px; border-bottom: 1px solid var(--border); text-align: left; vertical-align: top;
  }
  table.mini-table th { background: var(--bg-subtle); font-weight: 600; color: var(--text-sub); }
  table.mini-table tr:last-child td { border-bottom: none; }
  .tier-pill {
    font-family: var(--font-mono); font-size: 10px; padding: 0 4px; border-radius: 2px;
    border: 1px solid var(--border); background: var(--bg-panel);
  }
  .tier-S { border-color: #8C3B2B; color: #8C3B2B; background: #F8EDE9; }
  .tier-A { border-color: #2E4A62; color: #2E4A62; background: #EDF2F6; }
  .tier-B { border-color: #5C665E; color: #5C665E; background: #EFF2EF; }

  /* Standalone Readability: Prerequisites, Term Glossary & Multi-Paragraph Blocks */
  .prereq-box {
    background: var(--bg-subtle); border: 1px solid var(--border);
    border-left: 3px solid var(--accent); border-radius: 3px;
    padding: 9px 11px; margin-bottom: 12px;
  }
  .prereq-title {
    font-size: 11.5px; font-weight: 700; color: var(--accent);
    margin: 0 0 6px 0; letter-spacing: 0.02em;
  }
  .prereq-list { display: flex; flex-direction: column; gap: 6px; }
  .prereq-item {
    display: block; width: 100%; text-align: left; cursor: pointer;
    background: var(--bg-panel); border: 1px solid var(--border); border-radius: 3px;
    padding: 6px 8px; transition: border-color 0.12s, background 0.12s;
  }
  .prereq-item:hover { border-color: var(--accent); background: var(--accent-soft); }
  .prereq-hd { display: flex; align-items: baseline; justify-content: space-between; gap: 6px; margin-bottom: 2px; }
  .prereq-name { font-size: 12.5px; font-weight: 600; color: var(--accent); }
  .prereq-type { font-size: 10.5px; color: var(--text-muted); flex-shrink: 0; }
  .prereq-desc { font-size: 12px; color: var(--text-sub); line-height: 1.45; }

  .term-box {
    background: #FAF9F6; border: 1px solid var(--border); border-radius: 3px;
    margin: 10px 0 12px 0; overflow: hidden;
  }
  .term-box > summary {
    padding: 7px 10px; font-size: 12px; font-weight: 600; color: var(--text-main);
    background: var(--bg-subtle); cursor: pointer; list-style: none;
    display: flex; align-items: center; justify-content: space-between;
  }
  .term-box > summary::after { content: "▾"; font-size: 11px; color: var(--text-muted); }
  .term-box:not([open]) > summary::after { content: "▸"; }
  .term-list { padding: 7px 10px; display: flex; flex-direction: column; gap: 6px; }
  .term-item {
    font-size: 12.5px; line-height: 1.55; color: var(--text-sub);
    padding-bottom: 5px; border-bottom: 1px dashed var(--border);
  }
  .term-item:last-child { border-bottom: none; padding-bottom: 0; }
  .term-k { font-weight: 600; color: var(--text-main); margin-right: 4px; }

  .block-list { display: flex; flex-direction: column; gap: 10px; margin-bottom: 6px; }
  .block-item {
    background: var(--bg-panel); border: 1px solid var(--border); border-radius: 3px;
    padding: 9px 11px;
  }
  .block-hd {
    font-size: 13.5px; font-weight: 700; color: var(--text-main);
    line-height: 1.45; margin-bottom: 5px;
  }
  .block-p {
    margin: 0 0 6px 0; font-size: 13.5px; line-height: 1.72; color: var(--text-main);
  }
  .block-p:last-child { margin-bottom: 0; }
  .block-sublist {
    margin: 4px 0 0 0; padding-left: 16px; display: flex; flex-direction: column; gap: 7px;
  }
  .block-subitem { font-size: 13px; line-height: 1.65; color: var(--text-main); }
  .block-subhd { font-weight: 600; color: var(--text-main); }

  @media (max-width: 960px) {
    .topbar { flex-wrap: wrap; height: auto; min-height: 44px; padding: 6px 10px; gap: 6px; }
    .brand-span, .brand-stats, .search-kbd { display: none; }
    .level-tabs { order: 3; width: 100%; overflow-x: auto; }
    .top-actions { flex: 1; justify-content: flex-end; min-width: 0; }
    .search-wrap { flex: 1; min-width: 110px; max-width: 240px; }
    .search-dropdown { width: min(360px, calc(100vw - 20px)); }
    .left-drawer, .right-drawer {
      position: absolute; top: 0; bottom: 0; z-index: 35;
      width: min(390px, 92vw); min-width: 0; max-width: 92vw;
      box-shadow: 0 4px 20px rgba(31, 30, 28, 0.14);
    }
    .left-drawer { left: 0; margin-left: 0; }
    .right-drawer { right: 0; }
    .legend-box { max-width: calc(100vw - 64px); font-size: 10.5px; padding: 5px 7px; gap: 5px 8px; }
  }
  @media (max-width: 640px) {
    .brand { width: 100%; }
    .brand-title { font-size: 14.5px; overflow: hidden; text-overflow: ellipsis; }
    .top-actions { width: 100%; justify-content: space-between; }
    .search-wrap { flex: 1; max-width: none; }
    .breadcrumb-bar { left: 8px; right: 8px; flex-wrap: wrap; gap: 4px 6px; font-size: 11px; padding: 4px 8px; }
  }
</style>
</head>
<body>
<div class="app">
  <header class="topbar">
    <div class="brand">
      <span class="brand-title">卢德运动与卢德主义 · 知识图谱</span>
      <span class="brand-span">1750–2030</span>
      <span class="brand-stats" id="topStats">加载中…</span>
    </div>
    <nav class="level-tabs" id="levelTabs" aria-label="图谱层级">
      <button class="level-tab active" data-level="1"><span class="level-num">1</span>宏观总览</button>
      <button class="level-tab" data-level="2"><span class="level-num">2</span>核心网络</button>
      <button class="level-tab" data-level="3"><span class="level-num">3</span>细部展开</button>
      <button class="level-tab" data-level="4"><span class="level-num">4</span>观点交锋</button>
    </nav>
    <div class="top-actions">
      <div class="search-wrap">
        <input class="search-input" id="searchInput" type="text" placeholder="搜索事件、概念、学者、论断、札记…" autocomplete="off">
        <span class="search-kbd">/</span>
        <div class="search-dropdown" id="searchDropdown"></div>
      </div>
      <button class="btn" id="btnIndex" title="展开或收起目录">目录</button>
      <button class="btn" id="btnExport" title="导出当前视图为 PNG">导出 PNG</button>
      <button class="btn" id="btnReset" title="重置视图与缩放 (快捷键 0)">重置</button>
    </div>
  </header>

  <div class="subbar" id="subbar"></div>

  <div class="main">
    <aside class="left-drawer collapsed" id="leftDrawer">
      <div class="drawer-head">
        <span>全库目录</span>
        <button class="detail-close" id="btnCloseIndex" title="收起目录">×</button>
      </div>
      <div class="drawer-scroll" id="indexBody"></div>
    </aside>

    <section class="stage">
      <div class="canvas-wrap" id="canvasWrap">
        <canvas id="graphCanvas"></canvas>
        <div class="breadcrumb-bar" id="breadcrumbBar"></div>
        <div class="legend-box" id="legendBox"></div>
        <div class="zoom-controls">
          <button class="zoom-btn" id="btnZoomIn" title="放大">+</button>
          <button class="zoom-btn" id="btnZoomOut" title="缩小">−</button>
          <button class="zoom-btn" id="btnFit" title="适配画布 (0)">⊡</button>
        </div>
        <div class="tooltip" id="tooltip"></div>
      </div>
      <div class="erabar" id="eraBar"></div>
    </section>

    <aside class="right-drawer collapsed" id="rightDrawer">
      <div class="detail-header" id="detailHeader"></div>
      <div class="detail-tabs" id="detailTabs">
        <button class="detail-tab active" data-tab="overview">概览</button>
        <button class="detail-tab" data-tab="relations">关联关系</button>
        <button class="detail-tab" data-tab="details">详细资料</button>
      </div>
      <div class="detail-body" id="detailBody"></div>
    </aside>
  </div>
</div>

<script>
window.KB_GRAPH_DATA = __KB_GRAPH_DATA__;
</script>
<script>
(function () {
  "use strict";
  const DATA = window.KB_GRAPH_DATA;

  // -------------------------------------------------------------------------
  // Muted Scholarly Print Palette (Plain Bright Light Theme)
  // -------------------------------------------------------------------------
  const PALETTE = {
    era:         { fill: "#F5F1E6", stroke: "#6E5D38", text: "#1F1E1C", shape: "roundrect", label: "历史分期" },
    debate:      { fill: "#F8EAEA", stroke: "#7D2E2E", text: "#5C1E1E", shape: "doublecircle", label: "学术争鸣" },
    domain:      { fill: "#F1EFEA", stroke: "#4A463F", text: "#1F1E1C", shape: "roundrect", label: "知识板块" },
    concept:     { fill: "#EDF2F6", stroke: "#2E4A62", text: "#1F1E1C", shape: "circle", label: "概念" },
    theory:      { fill: "#EAF3F1", stroke: "#2F615A", text: "#1F1E1C", shape: "hex", label: "理论模型" },
    event:       { fill: "#F8EDE9", stroke: "#8C3B2B", text: "#1F1E1C", shape: "diamond", label: "历史事件" },
    case:        { fill: "#F9EFE5", stroke: "#9A5B25", text: "#1F1E1C", shape: "diamond", label: "比较案例" },
    person:      { fill: "#F2EDF5", stroke: "#5E4668", text: "#1F1E1C", shape: "circle", label: "历史人物" },
    policy:      { fill: "#F7F1E3", stroke: "#7C5C24", text: "#1F1E1C", shape: "square", label: "法律政策" },
    location:    { fill: "#ECF3EE", stroke: "#3D6346", text: "#1F1E1C", shape: "square", label: "地区" },
    institution: { fill: "#EEF1F3", stroke: "#4A555C", text: "#1F1E1C", shape: "hex", label: "国家机构" },
    organization:{ fill: "#EEF1F3", stroke: "#4A555C", text: "#1F1E1C", shape: "hex", label: "劳工组织" },
    timeline:    { fill: "#FAF1ED", stroke: "#8C3B2B", text: "#2B2623", shape: "dot", label: "编年事件" },
    scholar:     { fill: "#EEF2F6", stroke: "#4E5E73", text: "#232A33", shape: "dot", label: "学者 / 档案源" },
    genealogy:   { fill: "#EEF1F5", stroke: "#536B82", text: "#252B33", shape: "dot", label: "概念谱系" },
    dataset:     { fill: "#F4EFE6", stroke: "#6E5835", text: "#2B2418", shape: "square", label: "定量数据" },
    claimS:      { fill: "#F8EAEA", stroke: "#7D2E2E", text: "#1F1E1C", shape: "dot", label: "一手史料论断 (S)" },
    claimA:      { fill: "#EDF2F6", stroke: "#2E4A62", text: "#1F1E1C", shape: "dot", label: "同行评议论断 (A)" },
    claimB:      { fill: "#EFF2EF", stroke: "#5C665E", text: "#1F1E1C", shape: "dot", label: "综述与二手论断 (B)" }
  };

  const REL_COLORS = {
    lineage:     "#9C968B",
    contrast:    "#A65544",
    repression:  "#8C4A3E",
    theory:      "#3F6E67",
    institution: "#7A6238",
    space:       "#4D7356",
    supports:    "#4A7856",
    rebuts:      "#A63F33",
    qualifies:   "#9E7530",
    macro:       "#B5AFA3"
  };

  // -------------------------------------------------------------------------
  // Indexes & Lookups
  // -------------------------------------------------------------------------
  const BY_ID = new Map();
  DATA.eras.forEach(x => BY_ID.set(x.id, { kind: "era", data: x }));
  DATA.debates.forEach(x => BY_ID.set(x.id, { kind: "debate", data: x }));
  DATA.domains.forEach(x => BY_ID.set(x.id, { kind: "domain", data: x }));
  DATA.cards.forEach(x => BY_ID.set(x.id, { kind: "card", data: x }));
  DATA.timeline.forEach(x => BY_ID.set(x.id, { kind: "timeline", data: x }));
  DATA.scholars.forEach(x => BY_ID.set(x.id, { kind: "scholar", data: x }));
  DATA.claims.forEach(x => BY_ID.set(x.id, { kind: "claim", data: x }));
  DATA.genealogy.forEach(x => BY_ID.set(x.id, { kind: "genealogy", data: x }));
  DATA.datasets.forEach(x => BY_ID.set(x.id, { kind: "dataset", data: x }));
  DATA.reading_notes.forEach(x => BY_ID.set(x.id, { kind: "reading_note", data: x }));
  const RN_BY_ID = new Map(DATA.reading_notes.map(r => [r.id, r]));

  // Precompute reverse indexes for fast lookup & details
  const CARD_TIMELINE = new Map();
  const CARD_CLAIMS = new Map();
  const CARD_GENEALOGY = new Map();
  const CARD_DATASETS = new Map();
  const CARD_EDGES = new Map();
  const DEBATE_CLAIMS = new Map();
  const DEBATE_TIMELINE = new Map();
  const CLAIM_IN_ATTACKS = new Map(); // claimId -> {supports:[], rebuts:[], qualifies:[]}

  DATA.cards.forEach(c => {
    CARD_TIMELINE.set(c.id, []);
    CARD_CLAIMS.set(c.id, []);
    CARD_GENEALOGY.set(c.id, []);
    CARD_DATASETS.set(c.id, []);
    CARD_EDGES.set(c.id, []);
  });
  DATA.debates.forEach(d => {
    DEBATE_CLAIMS.set(d.id, []);
    DEBATE_TIMELINE.set(d.id, []);
  });
  DATA.claims.forEach(cl => {
    CLAIM_IN_ATTACKS.set(cl.id, { supports: [], rebuts: [], qualifies: [] });
  });

  DATA.timeline.forEach(tl => {
    tl.cards.forEach(cid => { if (CARD_TIMELINE.has(cid)) CARD_TIMELINE.get(cid).push(tl); });
    tl.debates.forEach(did => { if (DEBATE_TIMELINE.has(did)) DEBATE_TIMELINE.get(did).push(tl); });
  });
  DATA.claims.forEach(cl => {
    cl.targets.forEach(cid => { if (CARD_CLAIMS.has(cid)) CARD_CLAIMS.get(cid).push(cl); });
    if (DEBATE_CLAIMS.has(cl.debate)) DEBATE_CLAIMS.get(cl.debate).push(cl);
    cl.supports.forEach(t => { if (CLAIM_IN_ATTACKS.has(t)) CLAIM_IN_ATTACKS.get(t).supports.push(cl.id); });
    cl.rebuts.forEach(t => { if (CLAIM_IN_ATTACKS.has(t)) CLAIM_IN_ATTACKS.get(t).rebuts.push(cl.id); });
    cl.qualifies.forEach(t => { if (CLAIM_IN_ATTACKS.has(t)) CLAIM_IN_ATTACKS.get(t).qualifies.push(cl.id); });
  });
  DATA.genealogy.forEach(g => {
    g.cards.forEach(cid => { if (CARD_GENEALOGY.has(cid)) CARD_GENEALOGY.get(cid).push(g); });
  });
  DATA.datasets.forEach(ds => {
    ds.cards.forEach(cid => { if (CARD_DATASETS.has(cid)) CARD_DATASETS.get(cid).push(ds); });
  });
  DATA.edges.forEach(e => {
    if (CARD_EDGES.has(e.source)) CARD_EDGES.get(e.source).push({ dir: "out", edge: e, peer: e.target });
    if (CARD_EDGES.has(e.target)) CARD_EDGES.get(e.target).push({ dir: "in", edge: e, peer: e.source });
  });

  // -------------------------------------------------------------------------
  // State
  // -------------------------------------------------------------------------
  const state = {
    level: 1, // 1, 2, 3, 4
    layouts: { 1: "tripart", 2: "domain", 3: "domain", 4: "debate" },
    eraFilter: null, // "E00", "E01" .. "E06" or null
    eraMode: "object", // "object" | "pub"
    focusNodeId: null, // isolated focus mode
    navHistory: [], // parent view history for back navigation
    selectedId: null,
    hoveredId: null,
    detailTab: "overview",
    l2Groups: { eventcase: true, actor: true, policy: true, concept: true, debate: true },
    l2ShowExtended: false,
    l3Layers: { tlMode: "l1", schMode: "core", genealogy: false, datasets: false },
    l4Debate: "ALL",
    l4Tiers: { S: true, A: true, B: true },
    l4Attacks: { supports: true, rebuts: true, qualifies: true },
    expandedLists: new Set(),
    // Graph render buffer
    nodes: [],
    nodeMap: new Map(),
    edges: [],
    zones: [],
    axisTicks: [],
    // Camera
    cam: { x: 0, y: 0, scale: 1 },
    // Force simulation & dirty render state
    simActive: false,
    simTick: 0,
    renderQueued: false,
    dragNode: null,
    isPanning: false,
    panStart: null,
    dragMoved: false
  };

  // -------------------------------------------------------------------------
  // DOM Refs
  // -------------------------------------------------------------------------
  const canvas = document.getElementById("graphCanvas");
  const ctx = canvas.getContext("2d");
  const canvasWrap = document.getElementById("canvasWrap");
  const topStats = document.getElementById("topStats");
  const subbar = document.getElementById("subbar");
  const eraBar = document.getElementById("eraBar");
  const legendBox = document.getElementById("legendBox");
  const breadcrumbBar = document.getElementById("breadcrumbBar");
  const tooltip = document.getElementById("tooltip");
  const leftDrawer = document.getElementById("leftDrawer");
  const indexBody = document.getElementById("indexBody");
  const rightDrawer = document.getElementById("rightDrawer");
  const detailHeader = document.getElementById("detailHeader");
  const detailTabs = document.getElementById("detailTabs");
  const detailBody = document.getElementById("detailBody");
  const searchInput = document.getElementById("searchInput");
  const searchDropdown = document.getElementById("searchDropdown");

  // -------------------------------------------------------------------------
  // Utility Functions
  // -------------------------------------------------------------------------
  function esc(s) {
    return String(s || "").replace(/[&<>"']/g, ch => ({
      "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;", "'": "&#39;"
    }[ch]));
  }

  function splitParagraphs(text, maxLen = 210) {
    const clean = String(text || "").trim();
    if (!clean) return [];
    if (clean.length <= maxLen) return [clean];
    const parts = [];
    let cur = "";
    const pieces = clean.split(/(?<=[。；;])/);
    for (const seg of pieces) {
      if (!seg) continue;
      if (cur && (cur.length + seg.length > maxLen) && cur.length >= 70) {
        parts.push(cur.trim());
        cur = seg;
      } else {
        cur += seg;
      }
    }
    if (cur.trim()) parts.push(cur.trim());
    return parts.length ? parts : [clean];
  }

  function renderSubPoint(line) {
    const m = String(line || "").match(/^([^：:]{2,80})[：:]\s*(.+)$/);
    if (m) {
      const paras = splitParagraphs(m[2], 220);
      return `<li class="block-subitem"><span class="block-subhd">${esc(m[1])}：</span>${esc(paras[0])}` +
        (paras.slice(1).map(p => `<p class="block-p" style="margin-top:4px;">${esc(p)}</p>`).join("")) +
        `</li>`;
    }
    return `<li class="block-subitem">${esc(line)}</li>`;
  }

  function renderReadableBlocks(items) {
    if (!items || !items.length) return "";
    return `<div class="block-list">` + items.map(raw => {
      const lines = String(raw || "").split("\n").map(x => x.trim()).filter(Boolean);
      if (!lines.length) return "";
      const headLine = lines[0];
      const children = lines.slice(1);
      if (children.length) {
        const m = headLine.match(/^([^：:]{2,72})[：:]\s*(.*)$/);
        let inner = "";
        if (m) {
          inner += `<div class="block-hd">${esc(m[1])}</div>`;
          if (m[2].trim()) {
            inner += splitParagraphs(m[2], 210).map(p => `<p class="block-p">${esc(p)}</p>`).join("");
          }
        } else {
          inner += `<div class="block-hd">${esc(headLine.replace(/[：:]$/, ""))}</div>`;
        }
        inner += `<ul class="block-sublist">` + children.map(renderSubPoint).join("") + `</ul>`;
        return `<div class="block-item">${inner}</div>`;
      }
      const m = headLine.match(/^([^：:]{2,64})[：:]\s*(.+)$/);
      if (m) {
        const paras = splitParagraphs(m[2], 210);
        return `<div class="block-item"><div class="block-hd">${esc(m[1])}</div>` +
          paras.map(p => `<p class="block-p">${esc(p)}</p>`).join("") + `</div>`;
      }
      const paras = splitParagraphs(headLine, 210);
      return `<div class="block-item">` + paras.map(p => `<p class="block-p">${esc(p)}</p>`).join("") + `</div>`;
    }).join("") + `</div>`;
  }



  function cardGroup(type) {
    if (type === "event" || type === "case") return "eventcase";
    if (type === "person" || type === "organization" || type === "institution" || type === "location") return "actor";
    if (type === "policy") return "policy";
    return "concept";
  }

  // Piecewise nonlinear year -> [0, 1] scale giving 1811-1817 generous room
  function yearToRatio(yr) {
    const y = Math.max(1663, Math.min(2030, yr || 1812));
    const knots = [
      [1663, 0.00],
      [1750, 0.06],
      [1810, 0.22],
      [1817, 0.48],
      [1848, 0.64],
      [1960, 0.77],
      [2005, 0.89],
      [2030, 1.00]
    ];
    for (let i = 0; i < knots.length - 1; i++) {
      const [y0, r0] = knots[i];
      const [y1, r1] = knots[i + 1];
      if (y <= y1) {
        return r0 + ((y - y0) / (y1 - y0)) * (r1 - r0);
      }
    }
    return 1;
  }

  function pubYearToRatio(yr) {
    const y = Math.max(1770, Math.min(2028, yr || 1960));
    const knots = [
      [1770, 0.00],
      [1850, 0.16],
      [1920, 0.28],
      [1960, 0.42],
      [2000, 0.65],
      [2018, 0.80],
      [2026, 0.98],
      [2028, 1.00]
    ];
    for (let i = 0; i < knots.length - 1; i++) {
      const [y0, r0] = knots[i];
      const [y1, r1] = knots[i + 1];
      if (y <= y1) {
        return r0 + ((y - y0) / (y1 - y0)) * (r1 - r0);
      }
    }
    return 1;
  }

  function getPaletteForNode(n) {
    if (n.kind === "claim") return PALETTE["claim" + (n.tier || "A")] || PALETTE.claimA;
    if (n.kind === "card") return PALETTE[n.subType] || PALETTE.concept;
    return PALETTE[n.kind] || PALETTE.concept;
  }

  function getTitle(id) {
    const entry = BY_ID.get(id);
    if (!entry) return id;
    if (entry.kind === "claim") {
      const sch = BY_ID.get(entry.data.scholar);
      const sName = sch ? sch.data.title : "";
      return `${sName} (${entry.data.year}) · ${entry.data.short_title}`;
    }
    return entry.data.title || entry.data.zh || id;
  }

  function nodeMatchesEra(n, eraId) {
    if (!eraId) return true;
    const entry = BY_ID.get(n.id);
    if (!entry) return true;
    const k = entry.kind, d = entry.data;
    if (k === "era") return d.id === eraId;
    if (k === "domain") return true;

    if (state.eraMode === "pub") {
      if (k === "claim" || k === "scholar" || k === "dataset") {
        return (d.pub_eras || []).includes(eraId);
      }
      if (k === "debate") {
        return (DEBATE_CLAIMS.get(d.id) || []).some(cl => (cl.pub_eras || []).includes(eraId));
      }
      if (k === "card") {
        return (CARD_CLAIMS.get(d.id) || []).some(cl => (cl.pub_eras || []).includes(eraId));
      }
      if (k === "genealogy") {
        return (d.cards || []).some(cid => (CARD_CLAIMS.get(cid) || []).some(cl => (cl.pub_eras || []).includes(eraId)));
      }
      if (k === "timeline") return false;
      return true;
    }

    if (k === "timeline") return d.era === eraId;
    if (k === "card" || k === "debate" || k === "dataset" || k === "scholar") return (d.eras || []).includes(eraId);
    if (k === "genealogy") {
      return d.cards.some(cid => {
        const c = BY_ID.get(cid);
        return c && (c.data.eras || []).includes(eraId);
      });
    }
    if (k === "claim") {
      if ((d.targets || []).some(cid => {
        const c = BY_ID.get(cid);
        return c && (c.data.eras || []).includes(eraId);
      })) return true;
      const deb = BY_ID.get(d.debate);
      return deb ? (deb.data.eras || []).includes(eraId) : false;
    }
    return true;
  }

  // Compute direct neighbors across entire KB for Focus mode
  function getUniversalNeighbors(id) {
    const entry = BY_ID.get(id);
    if (!entry) return new Set();
    const res = new Set([id]);
    const k = entry.kind, d = entry.data;
    if (k === "era") {
      DATA.timeline.forEach(tl => { if (tl.era === d.id) res.add(tl.id); });
      DATA.cards.forEach(c => { if ((c.eras || []).includes(d.id)) res.add(c.id); });
      DATA.debates.forEach(db => { if ((db.eras || []).includes(d.id)) res.add(db.id); });
    } else if (k === "debate") {
      (d.core_cards || []).forEach(x => res.add(x));
      (DEBATE_TIMELINE.get(d.id) || []).forEach(t => res.add(t.id));
      (DEBATE_CLAIMS.get(d.id) || []).forEach(c => {
        res.add(c.id);
        if (c.scholar) res.add(c.scholar);
      });
      DATA.genealogy.forEach(g => { if (g.debates.includes(d.id)) res.add(g.id); });
      DATA.datasets.forEach(ds => { if (ds.debates.includes(d.id)) res.add(ds.id); });
    } else if (k === "card") {
      (CARD_EDGES.get(d.id) || []).forEach(it => res.add(it.peer));
      (d.debates_ref || []).forEach(x => res.add(x));
      (CARD_TIMELINE.get(d.id) || []).forEach(t => res.add(t.id));
      (CARD_GENEALOGY.get(d.id) || []).forEach(g => res.add(g.id));
      (CARD_DATASETS.get(d.id) || []).forEach(ds => res.add(ds.id));
      (CARD_CLAIMS.get(d.id) || []).forEach(cl => {
        res.add(cl.id);
        if (cl.scholar) res.add(cl.scholar);
      });
    } else if (k === "timeline") {
      (d.cards || []).forEach(x => res.add(x));
      (d.debates || []).forEach(x => res.add(x));
      (d.actors || []).forEach(x => res.add(x));
    } else if (k === "scholar") {
      (d.top_cards || []).forEach(x => res.add(x));
      (d.debates || []).forEach(x => res.add(x));
      (d.claims || []).forEach(x => res.add(x));
      (d.related_claims || []).forEach(x => res.add(x));
    } else if (k === "genealogy" || k === "dataset") {
      (d.cards || []).forEach(x => res.add(x));
      (d.debates || []).forEach(x => res.add(x));
    } else if (k === "claim") {
      (d.targets || []).forEach(x => res.add(x));
      if (d.debate) res.add(d.debate);
      if (d.scholar) res.add(d.scholar);
      (d.supports || []).forEach(x => res.add(x));
      (d.rebuts || []).forEach(x => res.add(x));
      (d.qualifies || []).forEach(x => res.add(x));
      const inc = CLAIM_IN_ATTACKS.get(d.id);
      if (inc) {
        inc.supports.forEach(x => res.add(x));
        inc.rebuts.forEach(x => res.add(x));
        inc.qualifies.forEach(x => res.add(x));
      }
    }
    return res;
  }

  // -------------------------------------------------------------------------
  // Build Active Graph Nodes & Edges for Each Level (1..4)
  // -------------------------------------------------------------------------
  function buildGraph(opts = {}) {
    const fit = opts.fit !== false;
    state.simActive = false;
    state.zones = [];
    state.axisTicks = [];
    const nodes = [];
    const edges = [];
    const layout = state.layouts[state.level];

    if (state.level === 1) {
      buildLevel1(nodes, edges, layout);
    } else if (state.level === 2) {
      buildLevel2(nodes, edges, layout);
    } else if (state.level === 3) {
      buildLevel3(nodes, edges, layout);
    } else if (state.level === 4) {
      buildLevel4(nodes, edges, layout);
    }

    // Apply focus isolation if active and relevant
    if (state.focusNodeId) {
      const allowed = getUniversalNeighbors(state.focusNodeId);
      const keepNodes = nodes.filter(n => allowed.has(n.id));
      if (keepNodes.length > 0) {
        const keepIds = new Set(keepNodes.map(n => n.id));
        state.nodes = keepNodes;
        state.edges = edges.filter(e => keepIds.has(e.source) && keepIds.has(e.target));
      } else {
        state.nodes = nodes;
        state.edges = edges;
      }
    } else {
      state.nodes = nodes;
      state.edges = edges;
    }

    state.nodeMap = new Map(state.nodes.map(n => [n.id, n]));
    topStats.textContent = `${state.nodes.length} 节点 · ${state.edges.length} 关系`;
    renderSubbar();
    renderEraBar();
    renderLegend();
    renderBreadcrumb();
    if (fit) fitView();
    else requestRender();
  }

  function buildLevel1(nodes, edges, layout) {
    const mainEras = DATA.eras.filter(e => !e.is_prehistory);
    if (layout === "tripart") {
      const W = 1360, H = 760;
      state.zones = [
        { x: 30, y: 26, w: W - 60, h: 175, title: "一 · 历史分期（1750–2030）" },
        { x: 30, y: 245, w: W - 60, h: 205, title: "二 · 学术争鸣（5 主干 + 1 延伸专题）" },
        { x: 30, y: 494, w: W - 60, h: 215, title: "三 · 六个主题板块（双击展开）" }
      ];
      mainEras.forEach((e, i) => {
        const x = 140 + i * ((W - 280) / (mainEras.length - 1));
        nodes.push({
          id: e.id, kind: "era", label: `${e.id} · ${e.title}`, subLabel: e.span,
          x, y: 122, w: 184, h: 58, r: 28, priority: 10, fixed: true
        });
      });
      DATA.debates.forEach((d, i) => {
        const x = 140 + i * ((W - 280) / Math.max(1, DATA.debates.length - 1));
        const short = d.title.split("：")[0];
        const isSub = !!d.is_subdebate;
        nodes.push({
          id: d.id, kind: "debate", label: short,
          subLabel: isSub ? `专题 · ${d.era}` : d.era,
          x, y: 355, r: isSub ? 22 : 30, priority: isSub ? 8 : 10, isSub, fixed: true
        });
      });
      DATA.domains.forEach((dom, i) => {
        const x = 140 + i * ((W - 280) / (DATA.domains.length - 1));
        nodes.push({
          id: dom.id, kind: "domain", label: dom.title, subLabel: dom.count_label,
          x, y: 615, w: 186, h: 60, r: 28, priority: 10, fixed: true
        });
      });
    } else {
      // radial layout
      const cx = 680, cy = 420;
      DATA.debates.forEach((d, i) => {
        const ang = -Math.PI / 2 + (i * 2 * Math.PI) / DATA.debates.length;
        const isSub = !!d.is_subdebate;
        nodes.push({
          id: d.id, kind: "debate", label: d.title.split("：")[0],
          subLabel: isSub ? `专题 · ${d.era}` : d.era,
          x: cx + Math.cos(ang) * 175, y: cy + Math.sin(ang) * 155,
          r: isSub ? 21 : 28, priority: isSub ? 8 : 10, isSub, fixed: true
        });
      });
      mainEras.forEach((e, i) => {
        const ang = Math.PI * 1.12 + (i / (mainEras.length - 1)) * Math.PI * 0.76;
        nodes.push({
          id: e.id, kind: "era", label: `${e.id} · ${e.title}`, subLabel: e.span,
          x: cx + Math.cos(ang) * 440, y: cy + Math.sin(ang) * 330, w: 182, h: 54, r: 26, priority: 10, fixed: true
        });
      });
      DATA.domains.forEach((dom, i) => {
        const ang = Math.PI * 0.12 + (i / (DATA.domains.length - 1)) * Math.PI * 0.76;
        nodes.push({
          id: dom.id, kind: "domain", label: dom.title, subLabel: dom.count_label,
          x: cx + Math.cos(ang) * 440, y: cy + Math.sin(ang) * 330, w: 182, h: 54, r: 26, priority: 10, fixed: true
        });
      });
    }

    DATA.macro_links.forEach(ml => {
      edges.push({
        source: ml.source, target: ml.target, kind: "macro",
        weight: ml.visual_weight || 1.2,
        count: ml.count || 0,
        isThematic: !!ml.is_thematic,
        dashed: !!ml.is_thematic,
        label: ml.label,
        bidirectional: false,
        directed: false
      });
    });
    // Sequential arrows between eras
    for (let i = 0; i < mainEras.length - 1; i++) {
      edges.push({
        source: mainEras[i].id, target: mainEras[i + 1].id, kind: "lineage",
        weight: 1.8, label: "分期先后", bidirectional: false, directed: true, seq: true
      });
    }
  }

  function buildLevel2(nodes, edges, layout) {
    if (!CARD_SHORT_TITLES["POL-1815-1846-corn-laws"]) {
      Object.assign(CARD_SHORT_TITLES, {
        "CON-industrial-revolution-machinery-genealogy": "工业革命机器时序",
        "INS-local-magistracy": "地方治安官",
        "POL-1815-1846-corn-laws": "英国《谷物法》"
      });
    }
    const activeCards = DATA.cards.filter(c =>
      state.l2Groups[cardGroup(c.type)] && (state.l2ShowExtended || c.display_tier !== "extended")
    );
    const activeDebates = state.l2Groups.debate ? DATA.debates : [];

    if (layout === "domain") {
      const gEv = activeCards.filter(c => cardGroup(c.type) === "eventcase")
        .sort((a, b) => (a.start_year || 1800) - (b.start_year || 1800));
      const gAc = activeCards.filter(c => cardGroup(c.type) === "actor")
        .sort((a, b) => a.type.localeCompare(b.type) || a.title.localeCompare(b.title));
      const gPo = activeCards.filter(c => cardGroup(c.type) === "policy")
        .sort((a, b) => (a.start_year || 1800) - (b.start_year || 1800));
      const gCo = activeCards.filter(c => cardGroup(c.type) === "concept")
        .sort((a, b) => (a.type === "theory" ? 1 : 0) - (b.type === "theory" ? 1 : 0));

      const colsEv = 4;
      const colsAc = gAc.length > 16 ? 5 : 4;
      const colsPo = 2;
      const colsCo = gCo.length > 16 ? 5 : 4;
      const rowsTop = Math.max(1, Math.ceil(gEv.length / colsEv), Math.ceil(gAc.length / colsAc));
      const rowsMid = Math.max(1, Math.ceil(gPo.length / colsPo), Math.ceil(gCo.length / colsCo));
      const hTop = Math.max(340, 140 + (rowsTop - 1) * 90);
      const hMid = Math.max(360, 140 + (rowsMid - 1) * 90);
      const yMid = 40 + hTop + 36;
      const yDeb = yMid + hMid + 36;

      const zEvent = { x: 40, y: 40, w: 960, h: hTop, title: `一 · 历史事件与比较案例（${gEv.length}）` };
      const zActor = { x: 1040, y: 40, w: 1120, h: hTop, title: `二 · 人物、组织、机构与地区（${gAc.length}）` };
      const zPolicy = { x: 40, y: yMid, w: 660, h: hMid, title: `三 · 法律与政策（${gPo.length}）` };
      const zConcept = { x: 740, y: yMid, w: 1420, h: hMid, title: `四 · 概念与理论模型（${gCo.length}）` };
      const zDebate = { x: 40, y: yDeb, w: 2120, h: 220, title: `五 · 学术争鸣（${activeDebates.length}）` };

      if (state.l2Groups.eventcase) state.zones.push(zEvent);
      if (state.l2Groups.actor) state.zones.push(zActor);
      if (state.l2Groups.policy) state.zones.push(zPolicy);
      if (state.l2Groups.concept) state.zones.push(zConcept);
      if (state.l2Groups.debate) state.zones.push(zDebate);

      const placeGrid = (items, zone, cols, maker) => {
        if (!items.length) return;
        const rows = Math.ceil(items.length / cols);
        const padX = 122, padTop = 78, padBot = 54;
        const stepX = cols > 1 ? (zone.w - padX * 2) / (cols - 1) : 0;
        const stepY = rows > 1 ? (zone.h - padTop - padBot) / (rows - 1) : 0;
        items.forEach((item, idx) => {
          const r = Math.floor(idx / cols);
          const c = idx % cols;
          const x = cols > 1 ? zone.x + padX + c * stepX : zone.x + zone.w / 2;
          const y = rows > 1 ? zone.y + padTop + r * stepY : zone.y + zone.h / 2 + 10;
          nodes.push(maker(item, x, y));
        });
      };

      placeGrid(gEv, zEvent, colsEv, (c, x, y) => makeCardNode(c, x, y));
      placeGrid(gAc, zActor, colsAc, (c, x, y) => makeCardNode(c, x, y));
      placeGrid(gPo, zPolicy, colsPo, (c, x, y) => makeCardNode(c, x, y));
      placeGrid(gCo, zConcept, colsCo, (c, x, y) => makeCardNode(c, x, y));
      placeGrid(activeDebates, zDebate, Math.max(5, activeDebates.length), (d, x, y) => ({
        id: d.id, kind: "debate", label: d.title.split("：")[0],
        subLabel: d.is_subdebate ? `专题 · ${d.era}` : d.era,
        x, y, r: d.is_subdebate ? 18 : 22, priority: d.is_subdebate ? 7 : 9, isSub: !!d.is_subdebate, fixed: true
      }));
    } else if (layout === "timeline") {
      const X0 = 120, W = 2000;
      const ticks = [1663, 1750, 1780, 1811, 1817, 1830, 1848, 1900, 1960, 1995, 2006, 2024, 2030];
      state.axisTicks = ticks.map(yr => ({ x: X0 + yearToRatio(yr) * W, label: String(yr) }));
      const lanes = [
        { key: "eventcase", y: 170, h: 210, title: "历史事件与比较案例" },
        { key: "actor",     y: 410, h: 210, title: "人物·组织·机构·地区" },
        { key: "policy",    y: 650, h: 190, title: "法律与政策" },
        { key: "concept",   y: 870, h: 220, title: "概念与理论模型" },
        { key: "debate",    y: 1120, h: 170, title: "学术争鸣" }
      ];
      lanes.forEach(ln => {
        if (state.l2Groups[ln.key]) {
          state.zones.push({ x: 40, y: ln.y - ln.h / 2, w: W + 160, h: ln.h, title: ln.title });
        }
      });
      const placeLane = (items, laneY, laneH, maker) => {
        const sorted = [...items].sort((a, b) => (a.start_year || 1812) - (b.start_year || 1812));
        const slots = [-0.36, 0.28, -0.06, 0.42, -0.44, 0.12];
        let prevX = -999, slotIdx = 0;
        sorted.forEach(it => {
          let x = X0 + yearToRatio(it.start_year || 1812) * W;
          if (Math.abs(x - prevX) < 195) {
            slotIdx = (slotIdx + 1) % slots.length;
            if (slotIdx === 0) x = prevX + 185;
          } else {
            slotIdx = 0;
          }
          prevX = x;
          const y = laneY + slots[slotIdx] * laneH;
          nodes.push(maker(it, x, y));
        });
      };
      placeLane(activeCards.filter(c => cardGroup(c.type) === "eventcase"), 170, 210, makeCardNode);
      placeLane(activeCards.filter(c => cardGroup(c.type) === "actor"), 410, 210, makeCardNode);
      placeLane(activeCards.filter(c => cardGroup(c.type) === "policy"), 650, 190, makeCardNode);
      placeLane(activeCards.filter(c => cardGroup(c.type) === "concept"), 870, 220, makeCardNode);
      placeLane(activeDebates, 1120, 170, (d, x, y) => ({
        id: d.id, kind: "debate", label: d.title.split("：")[0],
        subLabel: d.is_subdebate ? `专题 · ${d.era}` : d.era,
        x, y, r: d.is_subdebate ? 17 : 20, priority: d.is_subdebate ? 7 : 9, isSub: !!d.is_subdebate
      }));
    } else {
      // force layout seeded cleanly by domain centers
      const centers = {
        eventcase: [520, 290], actor: [1480, 290],
        policy: [450, 820], concept: [1450, 820], debate: [980, 560]
      };
      activeCards.forEach((c, i) => {
        const [cx, cy] = centers[cardGroup(c.type)];
        const ang = (i * 2.39996);
        const rad = 80 + (i % 6) * 48;
        nodes.push(makeCardNode(c, cx + Math.cos(ang) * rad, cy + Math.sin(ang) * rad, false));
      });
      activeDebates.forEach((d, i) => {
        const ang = (i * 2 * Math.PI) / Math.max(1, activeDebates.length);
        nodes.push({
          id: d.id, kind: "debate", label: d.title.split("：")[0], subLabel: d.era,
          x: 980 + Math.cos(ang) * 210, y: 560 + Math.sin(ang) * 160,
          r: d.is_subdebate ? 18 : 22, priority: 9, isSub: !!d.is_subdebate, vx: 0, vy: 0
        });
      });
      state.simActive = true;
      state.simTick = 0;
    }

    const activeIds = new Set(nodes.map(n => n.id));
    // Entity-entity edges
    DATA.edge_pairs.forEach(ep => {
      if (activeIds.has(ep.u) && activeIds.has(ep.v)) {
        edges.push({
          source: ep.u, target: ep.v, kind: ep.rel_group,
          label: ep.label, bidirectional: ep.bidirectional, directed: true,
          multi: !!ep.multi, items: ep.items, weight: ep.items.length
        });
      }
    });
    // Debate-core card links (lighter dashed)
    activeDebates.forEach(d => {
      (d.core_cards || []).forEach(cid => {
        if (activeIds.has(cid)) {
          edges.push({
            source: d.id, target: cid, kind: "debate-link",
            label: "核心议题", bidirectional: false, directed: true, weight: 1, dashed: true
          });
        }
      });
    });
  }

  const CARD_SHORT_TITLES = {
    "CAS-1844-silesian-weavers-uprising": "1844 西里西亚织工起义",
    "CAS-1970s-sedaka-combine-harvester-sabotage": "1970s 塞达卡收割机破坏",
    "CAS-2022-2024-nairobi-ai-data-labor-and-moderation": "2022–24 内罗毕 AI 标注",
    "CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue": "2025–26 Southaven 与图森案",
    "EVT-1802-wiltshire-shearmen-outrages": "1802 威尔特郡剪绒工风潮",
    "EVT-1813-york-trials": "1813 约克特别审判",
    "EVT-1830-1832-captain-swing-riots": "1830–32 斯温船长抗议",
    "EVT-2023-hollywood-wga-sag-aftra-strikes": "2023 好莱坞双罢工",
    "EVT-2024-2025-sag-aftra-video-game-strike": "2024–25 游戏语音罢工",
    "EVT-2024-2026-us-data-center-backlash-and-moratoriums": "2024–26 美国反数据中心抗争",
    "CON-ai-infrastructure-and-resource-extraction": "AI 算力与资源外部性",
    "CON-chartist-radicalism": "宪章激进主义与劳动产权",
    "CON-mass-petitioning-and-subscriptional-culture": "大众联署与请愿政治",
    "CON-task-scape": "半乡村劳作景观与权宜生计",
    "THE-automate-vs-informate": "自动化与信息化二重性",
    "THE-contentious-repertoire-and-wunc": "抗争剧目与 WUNC 理论",
    "THE-social-shaping-of-technology": "技术的社会形成 (SST)",
    "THE-task-displacement-and-reinstatement": "任务置换与复归模型",
    "POL-1814-statute-of-artificers-repeal": "1813–14 废除《工匠法》条款",
    "POL-2025-2026-us-ai-moratorium-and-ratepayer-acts": "2025–26 美国 AI 暂停与电价法",
    "LOC-west-riding": "约克郡西区与斯彭谷地",
    "LOC-nottinghamshire": "诺丁汉郡与东米德兰兹",
    "INS-home-office": "英国内政部与密探网",
    "ORG-croppers-institution": "约克郡剪绒工秘密行会",
    "ORG-london-corresponding-society-and-hampden-clubs": "伦敦通讯会与汉普登俱乐部",
    "ORG-mechanics-institutes": "英国技工讲习所运动",
    "ORG-amptp": "美国片商联盟 (AMPTP)",
    "ORG-sag-aftra": "演员工会 (SAG-AFTRA)",
    "ORG-wga": "美国编剧工会 (WGA)",
    "PER-ludd-ned": "内德·卢德 (卢德将军)",
    "PER-mellor-george": "乔治·梅勒",
    "PER-oliver-the-spy": "密探奥利弗",
    "PER-wiener-norbert": "诺伯特·维纳"
  };

  function makeCardNode(c, x, y, fixed = true) {
    const isExt = c.display_tier === "extended";
    const baseR = isExt ? 13 : (c.type === "concept" || c.type === "event" ? 18 : 15);
    return {
      id: c.id, kind: "card", subType: c.type, label: CARD_SHORT_TITLES[c.id] || c.title,
      subLabel: c.start_year ? (c.end_year && c.end_year !== c.start_year ? `${c.start_year}–${c.end_year}` : `${c.start_year}`) : "",
      x, y, r: baseR,
      priority: isExt ? 6 : 8, isSub: isExt, fixed, vx: 0, vy: 0
    };
  }

  function buildLevel3(nodes, edges, layout) {
    if (!CARD_SHORT_TITLES["POL-1815-1846-corn-laws"]) {
      Object.assign(CARD_SHORT_TITLES, {
        "CON-industrial-revolution-machinery-genealogy": "工业革命机器时序",
        "INS-local-magistracy": "地方治安官",
        "POL-1815-1846-corn-laws": "英国《谷物法》"
      });
    }
    const tlMode = state.l3Layers.tlMode; // "none" | "l1" | "all"
    const schMode = state.l3Layers.schMode; // "none" | "core" | "all"
    const showGen = state.l3Layers.genealogy;
    const showData = state.l3Layers.datasets;

    const tlItems = tlMode === "none" ? [] : (tlMode === "l1" ? DATA.timeline.filter(t => (t.display_level || t.level) === 1) : DATA.timeline);
    const schItems = schMode === "none" ? [] : (schMode === "core" ? DATA.scholars.filter(s => s.claim_count >= 3) : DATA.scholars);
    const genItems = showGen ? DATA.genealogy : [];
    const dsItems = showData ? DATA.datasets : [];

    if (layout === "timeline") {
      // Chronological view: Top band L1/L2/L3 timeline events along 1663-2030, bottom band core cards & datasets
      const X0 = 120, W = 2500;
      const ticks = [1663, 1750, 1780, 1799, 1811, 1813, 1817, 1830, 1842, 1848, 1880, 1914, 1963, 1985, 2005, 2019, 2024, 2030];
      state.axisTicks = ticks.map(yr => ({ x: X0 + yearToRatio(yr) * W, label: String(yr) }));
      state.zones = [
        { x: 40, y: 50, w: W + 160, h: 640, title: "一 · 编年事件（1663–2026 · 上行主干 / 中行区域 / 下行细目）" },
        { x: 40, y: 730, w: W + 160, h: 420, title: "二 · 相关概念、政策、地区与数据表" }
      ];
      // Place timeline items by year + level row + anti-collision stagger
      const levelY = { 1: 210, 2: 430, 3: 600 };
      const sortedTl = [...tlItems].sort((a, b) => (a.date_ns || "").localeCompare(b.date_ns || ""));
      const stagger = [0, -58, 58, -116, 116, -29, 29];
      const lastX = { 1: -999, 2: -999, 3: -999 };
      const idxMap = { 1: 0, 2: 0, 3: 0 };
      sortedTl.forEach(tl => {
        const lv = (tlMode === "l1" ? (tl.display_level || tl.level) : tl.level) || 1;
        let x = X0 + yearToRatio(tl.year || 1812) * W;
        if (Math.abs(x - lastX[lv]) < 70) {
          idxMap[lv] = (idxMap[lv] + 1) % stagger.length;
        } else {
          idxMap[lv] = 0;
        }
        lastX[lv] = x;
        const y = levelY[lv] + stagger[idxMap[lv]] * (lv === 3 ? 0.5 : 1);
        nodes.push({
          id: tl.id, kind: "timeline", tlLevel: lv, label: tl.title, subLabel: tl.display_date || tl.date_ns,
          x, y, r: lv === 1 ? 8 : (lv === 2 ? 6.5 : 5), priority: lv === 1 ? 6 : 4, fixed: true
        });
      });

      // Place cards along bottom band by start_year
      const sortedCards = [...DATA.cards].sort((a, b) => (a.start_year || 1812) - (b.start_year || 1812));
      const cSlots = [-140, 130, -50, 45, -185, 180];
      let prevCX = -999, cIdx = 0;
      sortedCards.forEach(c => {
        let x = X0 + yearToRatio(c.start_year || 1812) * W;
        if (Math.abs(x - prevCX) < 120) cIdx = (cIdx + 1) % cSlots.length;
        else cIdx = 0;
        prevCX = x;
        nodes.push(makeCardNode(c, x, 935 + cSlots[cIdx]));
      });

      if (showData) {
        dsItems.forEach((ds, i) => {
          nodes.push({
            id: ds.id, kind: "dataset", label: ds.short_title, subLabel: `${ds.row_count} 指标行`,
            x: 160 + i * ((W - 80) / Math.max(1, dsItems.length - 1)), y: 1210, r: 9, priority: 6, fixed: true
          });
        });
      }
    } else if (layout === "ego") {
      // Radial ego network around selectedId (or CON-luddism)
      const centerId = state.selectedId && BY_ID.has(state.selectedId) ? state.selectedId : "CON-luddism";
      const allowed = getUniversalNeighbors(centerId);
      const cx = 900, cy = 580;
      const centerEntry = BY_ID.get(centerId);
      nodes.push(makeGenericNode(centerId, centerEntry, cx, cy, 10));

      const ring1 = [], ring2 = [];
      allowed.forEach(id => {
        if (id === centerId) return;
        const e = BY_ID.get(id);
        if (!e) return;
        if (e.kind === "card" || e.kind === "debate") ring1.push([id, e]);
        else ring2.push([id, e]);
      });
      ring1.forEach(([id, e], i) => {
        const ang = (i * 2 * Math.PI) / Math.max(1, ring1.length);
        const rad = 250 + (i % 2) * 55;
        nodes.push(makeGenericNode(id, e, cx + Math.cos(ang) * rad, cy + Math.sin(ang) * rad, 8));
      });
      ring2.forEach(([id, e], i) => {
        const ang = (i * 2 * Math.PI) / Math.max(1, ring2.length);
        const rad = 460 + (i % 3) * 75;
        nodes.push(makeGenericNode(id, e, cx + Math.cos(ang) * rad, cy + Math.sin(ang) * rad, 5));
      });
    } else {
      // Domain-clustered fine-grained map (adaptive sizing for zero overflow)
      const allCore = [
        ...DATA.debates.map(d => ({ k: "debate", obj: d })),
        ...DATA.cards.map(c => ({ k: "card", obj: c }))
      ];
      const coreCols = 9;
      const coreRows = Math.max(1, Math.ceil(allCore.length / coreCols));
      const zCoreH = Math.max(660, 155 + (coreRows - 1) * 92);
      const zCore = { x: 40, y: 40, w: 1520, h: zCoreH, title: `一 · 核心条目与学术争鸣（${allCore.length}）` };
      state.zones.push(zCore);
      allCore.forEach((it, idx) => {
        const r = Math.floor(idx / coreCols);
        const c = idx % coreCols;
        const x = zCore.x + 105 + c * ((zCore.w - 210) / Math.max(1, coreCols - 1));
        const y = zCore.y + 88 + r * 92;
        if (it.k === "debate") {
          nodes.push({
            id: it.obj.id, kind: "debate", label: it.obj.title.split("：")[0], subLabel: it.obj.era,
            x, y, r: it.obj.is_subdebate ? 16 : 19, priority: 9, isSub: !!it.obj.is_subdebate, fixed: true
          });
        } else {
          nodes.push(makeCardNode(it.obj, x, y));
        }
      });

      if (schItems.length) {
        const cols = schItems.length > 50 ? 9 : 5;
        const rows = Math.max(1, Math.ceil(schItems.length / cols));
        const zSchH = Math.max(zCoreH, 130 + (rows - 1) * 54);
        const zSch = { x: 1600, y: 40, w: 920, h: zSchH, title: `三 · 学者与档案源（${schItems.length} 位）` };
        state.zones.push(zSch);
        const stepX = (zSch.w - 120) / Math.max(1, cols - 1);
        const stepY = Math.min(82, (zSch.h - 115) / Math.max(1, rows - 1));
        schItems.forEach((s, idx) => {
          const r = Math.floor(idx / cols), c = idx % cols;
          nodes.push({
            id: s.id, kind: "scholar", label: s.title, subLabel: `${s.claim_count} 论断`,
            x: zSch.x + 60 + c * stepX, y: zSch.y + 72 + r * stepY,
            r: Math.min(12, 5.5 + Math.sqrt(s.claim_count)),
            priority: s.claim_count >= 5 ? 7 : 4, fixed: true
          });
        });
      }

      const yBot = 40 + zCoreH + 40;
      const tlCols = tlItems.length > 130 ? 15 : 12;
      const tlRows = tlItems.length ? Math.max(1, Math.ceil(tlItems.length / tlCols)) : 0;
      const tlRowStep = tlItems.length > 130 ? 46 : 58;
      const zTlH = tlItems.length ? Math.max(520, 128 + (tlRows - 1) * tlRowStep) : 0;

      if (tlItems.length) {
        const zTl = { x: 40, y: yBot, w: 1520, h: zTlH, title: `二 · 历史事件编年（${tlItems.length} 条）` };
        state.zones.push(zTl);
        const stepX = (zTl.w - 130) / Math.max(1, tlCols - 1);
        const stepY = Math.min(72, (zTl.h - 115) / Math.max(1, tlRows - 1));
        tlItems.forEach((tl, idx) => {
          const r = Math.floor(idx / tlCols), c = idx % tlCols;
          const lv = (tlMode === "l1" ? (tl.display_level || tl.level) : tl.level) || 1;
          nodes.push({
            id: tl.id, kind: "timeline", tlLevel: tl.level, label: tl.title, subLabel: tl.display_date || tl.date_ns,
            x: zTl.x + 65 + c * stepX, y: zTl.y + 72 + r * stepY,
            r: lv === 1 ? 7 : 5, priority: lv === 1 ? 5 : 3, fixed: true
          });
        });
      }

      if (genItems.length || dsItems.length) {
        const dsCols = 9;
        const dsRows = dsItems.length ? Math.ceil(dsItems.length / dsCols) : 0;
        const genRows = genItems.length ? Math.ceil(genItems.length / 9) : 0;
        const minGDH = (genItems.length ? 80 + genRows * 42 : 70) + (dsItems.length ? dsRows * 54 + 45 : 20);
        const zGDH = Math.max(zTlH, minGDH, 520);
        const zGD = {
          x: 1600, y: yBot, w: 920, h: zGDH,
          title: `四 · 概念谱系（${genItems.length}）与定量数据表（${dsItems.length}）`
        };
        state.zones.push(zGD);
        if (genItems.length) {
          const cols = 9;
          const rows = Math.ceil(genItems.length / cols);
          const stepX = (zGD.w - 120) / (cols - 1);
          const genSpan = zGDH - (dsItems.length ? dsRows * 54 + 125 : 105);
          const stepY = Math.min(44, genSpan / Math.max(1, rows - 1));
          genItems.forEach((g, idx) => {
            const r = Math.floor(idx / cols), c = idx % cols;
            nodes.push({
              id: g.id, kind: "genealogy", label: g.zh.split("/")[0].trim(), subLabel: g.en,
              x: zGD.x + 60 + c * stepX, y: zGD.y + 68 + r * stepY,
              r: g.pitfall ? 5.5 : 4.5, priority: 3, fixed: true
            });
          });
        }
        if (dsItems.length) {
          const baseY = genItems.length ? zGD.y + zGDH - (dsRows * 50 + 18) : zGD.y + 150;
          const stepX = (zGD.w - 130) / (dsCols - 1);
          dsItems.forEach((ds, idx) => {
            const r = Math.floor(idx / dsCols), c = idx % dsCols;
            nodes.push({
              id: ds.id, kind: "dataset", label: `表${ds.num}: ${ds.short_title.slice(0, 10)}`,
              subLabel: `${ds.row_count} 行`,
              x: zGD.x + 65 + c * stepX, y: baseY + r * 50,
              r: 7, priority: 5, fixed: true
            });
          });
        }
      }
    }

    // Connect edges among active nodes in Level 3
    const activeIds = new Set(nodes.map(n => n.id));
    const isFocal = !!state.focusNodeId || layout === "ego";
    const focalSrcs = isFocal ? [state.focusNodeId || (state.selectedId && BY_ID.has(state.selectedId) ? state.selectedId : "CON-luddism")] : [];

    DATA.edge_pairs.forEach(ep => {
      if (activeIds.has(ep.u) && activeIds.has(ep.v)) {
        edges.push({
          source: ep.u, target: ep.v, kind: ep.rel_group,
          label: ep.label, bidirectional: ep.bidirectional, directed: true,
          multi: !!ep.multi, items: ep.items, weight: ep.items.length
        });
      }
    });
    tlItems.forEach(tl => {
      if (!activeIds.has(tl.id) || !(tl.cards || []).length) return;
      const targets = isFocal ? tl.cards : [tl.cards[0]];
      targets.forEach(target => {
        if (activeIds.has(target)) {
          edges.push({ source: tl.id, target, kind: "lineage", label: "相关条目", directed: true, weight: 1, subtle: true });
        }
      });
    });
    schItems.forEach(s => {
      if (!activeIds.has(s.id)) return;
      const targets = isFocal ? (s.top_cards || []) : (s.primary_card ? [s.primary_card] : []);
      targets.forEach(cid => {
        if (activeIds.has(cid)) {
          edges.push({ source: s.id, target: cid, kind: "theory", label: "研究主题", directed: true, weight: 1, subtle: true });
        }
      });
    });
    genItems.forEach(g => {
      if (!activeIds.has(g.id) || !(g.cards || []).length) return;
      const targets = isFocal ? g.cards : [g.cards[0]];
      targets.forEach(cid => {
        if (activeIds.has(cid)) {
          edges.push({ source: g.id, target: cid, kind: "theory", label: "对应条目", directed: true, weight: 1, subtle: true });
        }
      });
    });
    dsItems.forEach(ds => {
      if (!activeIds.has(ds.id) || !(ds.cards || []).length) return;
      const targets = isFocal ? ds.cards : [ds.cards[0]];
      targets.forEach(cid => {
        if (activeIds.has(cid)) {
          edges.push({ source: ds.id, target: cid, kind: "theory", label: "定量对照", directed: true, weight: 1, subtle: true });
        }
      });
    });
    if (isFocal) {
      DATA.claims.forEach(cl => {
        if (!activeIds.has(cl.id)) return;
        if (cl.scholar && activeIds.has(cl.scholar)) {
          edges.push({ source: cl.scholar, target: cl.id, kind: "supports", label: "提出", directed: true, weight: 1, subtle: true });
        }
        (cl.targets || []).forEach(cid => {
          if (activeIds.has(cid)) {
            edges.push({ source: cl.id, target: cid, kind: "debate-link", label: "涉及条目", directed: true, weight: 1, dashed: true });
          }
        });
      });
    }
    if (focalSrcs.length && layout === "ego") {
      // Ensure ego center debate/timeline/claim cross-links also surface if both endpoints exist
      DATA.debates.forEach(db => {
        if (!activeIds.has(db.id)) return;
        (db.core_cards || []).forEach(cid => {
          if (activeIds.has(cid)) {
            edges.push({ source: db.id, target: cid, kind: "debate-link", label: "核心议题", directed: true, weight: 1, dashed: true });
          }
        });
      });
    }
  }

  function makeGenericNode(id, entry, x, y, prio) {
    const k = entry.kind, d = entry.data;
    if (k === "card") return makeCardNode(d, x, y);
    if (k === "debate") return { id, kind: "debate", label: d.title.split("：")[0], subLabel: d.era, x, y, r: 20, priority: prio, fixed: true };
    if (k === "timeline") return { id, kind: "timeline", tlLevel: d.level, label: d.title, subLabel: d.display_date || d.date_ns, x, y, r: 7, priority: prio, fixed: true };
    if (k === "scholar") return { id, kind: "scholar", label: d.title, subLabel: `${d.claim_count} 论断`, x, y, r: 9, priority: prio, fixed: true };
    if (k === "genealogy") return { id, kind: "genealogy", label: d.zh.split("/")[0].trim(), subLabel: d.en, x, y, r: 6, priority: prio, fixed: true };
    if (k === "dataset") return { id, kind: "dataset", label: d.short_title, subLabel: `${d.row_count} 行`, x, y, r: 8, priority: prio, fixed: true };
    if (k === "claim") return { id, kind: "claim", tier: d.tier, label: d.short_title, subLabel: `${d.year}`, x, y, r: 6, priority: prio, fixed: true };
    return { id, kind: k, label: d.title || id, x, y, r: 12, priority: prio, fixed: true };
  }

  function shortScholarName(s) {
    if (!s) return "";
    const parts = s.title.split("·");
    return parts.length > 1 ? parts[parts.length - 1] : s.title;
  }

  function buildLevel4(nodes, edges, layout) {
    const filtered = DATA.claims.filter(cl => {
      if (state.l4Debate !== "ALL" && cl.debate !== state.l4Debate) return false;
      if (!state.l4Tiers[cl.tier]) return false;
      return true;
    });
    const scholarMap = new Map(DATA.scholars.map(s => [s.id, s]));

    if (layout === "debate") {
      // Arrange debate arenas dynamically by volume (2 large flagship rows top, remaining 4 below)
      const countByDeb = new Map(DATA.debates.map(d => [d.id, filtered.filter(c => c.debate === d.id).length]));
      const debList = state.l4Debate === "ALL"
        ? [...DATA.debates].sort((a, b) => (countByDeb.get(b.id) - countByDeb.get(a.id)))
        : DATA.debates.filter(d => d.id === state.l4Debate);

      const boxSpecs6 = [
        { x: 40,   y: 40,  w: 1220, h: 520 },
        { x: 1300, y: 40,  w: 960,  h: 520 },
        { x: 40,   y: 600, w: 640,  h: 460 },
        { x: 720,  y: 600, w: 580,  h: 460 },
        { x: 1340, y: 600, w: 560,  h: 460 },
        { x: 1940, y: 600, w: 320,  h: 460 }
      ];
      const arenas = debList.length === 1
        ? [{ deb: debList[0], x: 60, y: 50, w: 1700, h: 980 }]
        : debList.map((d, i) => {
            const spec = boxSpecs6[i] || { x: 40 + (i - 2) * 560, y: 1100, w: 520, h: 400 };
            return { deb: d, ...spec };
          });

      arenas.forEach(ar => {
        const list = filtered.filter(c => c.debate === ar.deb.id)
          .sort((a, b) => (a.year - b.year) || a.tier.localeCompare(b.tier));
        state.zones.push({
          x: ar.x, y: ar.y, w: ar.w, h: ar.h,
          title: `${ar.deb.title.split("：")[0]}（${list.length} 条论断）`
        });
        if (!list.length) return;
        const cols = list.length <= 4
          ? Math.max(2, list.length)
          : Math.max(4, Math.ceil(Math.sqrt(list.length * (ar.w / ar.h))));
        const rows = Math.ceil(list.length / cols);
        const padX = ar.w < 420 ? 78 : 100;
        const stepX = cols > 1 ? (ar.w - padX * 2) / (cols - 1) : 0;
        const stepY = rows > 1 ? Math.min(72, (ar.h - 116) / (rows - 1)) : 0;
        list.forEach((cl, idx) => {
          const r = Math.floor(idx / cols), c = idx % cols;
          const sch = scholarMap.get(cl.scholar);
          const sName = shortScholarName(sch) || cl.scholar;
          nodes.push({
            id: cl.id, kind: "claim", tier: cl.tier,
            label: `${sName}(${cl.year}): ${cl.short_title}`,
            compactLabel: `${sName}(${cl.year})`,
            subLabel: `${cl.tier}级 · ${cl.year}`,
            x: cols > 1 ? ar.x + padX + c * stepX : ar.x + ar.w / 2,
            y: rows > 1 ? ar.y + 74 + r * stepY : ar.y + 135,
            r: cl.tier === "S" ? 7.5 : (cl.tier === "A" ? 6 : 5.5),
            priority: debList.length === 1 || list.length <= 6 ? 6 : (cl.supports.length + cl.rebuts.length > 3 ? 6 : 3),
            fixed: true, vx: 0, vy: 0
          });
        });
      });
    } else if (layout === "chrono") {
      // X = piecewise publication year (1770..2028), Y = 6 debate lanes
      const X0 = 120, W = 2180;
      const ticks = [1776, 1812, 1848, 1885, 1920, 1960, 1980, 1995, 2006, 2018, 2023, 2026];
      state.axisTicks = ticks.map(yr => ({ x: X0 + pubYearToRatio(yr) * W, label: String(yr) }));
      let curY = 48;
      DATA.debates.forEach(deb => {
        const laneH = deb.is_subdebate ? 130 : 196;
        const ly = curY + laneH / 2;
        const list = filtered.filter(c => c.debate === deb.id)
          .sort((a, b) => a.year - b.year);
        state.zones.push({
          x: 40, y: curY, w: W + 160, h: laneH - 16,
          title: `${deb.title.split("：")[0]}（${list.length}）`
        });
        const stagger = deb.is_subdebate ? [-12, 18, -24, 24] : [-52, 52, -22, 22, -72, 72, 0];
        let prevX = -999, stIdx = 0;
        list.forEach(cl => {
          let x = X0 + pubYearToRatio(cl.year) * W;
          if (Math.abs(x - prevX) < 30) stIdx = (stIdx + 1) % stagger.length;
          else stIdx = 0;
          prevX = x;
          const sch = scholarMap.get(cl.scholar);
          const sName = shortScholarName(sch) || cl.scholar;
          nodes.push({
            id: cl.id, kind: "claim", tier: cl.tier,
            label: `${sName}(${cl.year}): ${cl.short_title}`,
            compactLabel: `${sName}(${cl.year})`,
            subLabel: `${cl.tier}级`,
            x, y: ly + 8 + stagger[stIdx],
            r: cl.tier === "S" ? 7 : 5.5,
            priority: deb.is_subdebate ? 6 : 4, fixed: true
          });
        });
        curY += laneH;
      });
    } else {
      // Force layout seeded by debate clusters
      const dCenter = {};
      DATA.debates.forEach((d, i) => {
        const ang = (i * 2 * Math.PI) / DATA.debates.length;
        dCenter[d.id] = [950 + Math.cos(ang) * 420, 560 + Math.sin(ang) * 320];
      });
      filtered.forEach((cl, i) => {
        const [cx, cy] = dCenter[cl.debate] || [950, 560];
        const ang = i * 2.39996;
        const rad = 35 + (i % 9) * 26;
        const sch = scholarMap.get(cl.scholar);
        const sName = shortScholarName(sch) || cl.scholar;
        nodes.push({
          id: cl.id, kind: "claim", tier: cl.tier,
          label: `${sName}(${cl.year}): ${cl.short_title}`,
          compactLabel: `${sName}(${cl.year})`,
          subLabel: `${cl.tier}级`,
          x: cx + Math.cos(ang) * rad, y: cy + Math.sin(ang) * rad,
          r: cl.tier === "S" ? 7 : 5.5, priority: 4, fixed: false, vx: 0, vy: 0
        });
      });
      state.simActive = true;
      state.simTick = 0;
    }

    const activeIds = new Set(nodes.map(n => n.id));
    filtered.forEach(cl => {
      if (state.l4Attacks.supports) {
        cl.supports.forEach(t => {
          if (activeIds.has(t)) edges.push({ source: cl.id, target: t, kind: "supports", label: "支持", directed: true, weight: 1 });
        });
      }
      if (state.l4Attacks.rebuts) {
        cl.rebuts.forEach(t => {
          if (activeIds.has(t)) edges.push({ source: cl.id, target: t, kind: "rebuts", label: "反驳", directed: true, weight: 1, dashed: true });
        });
      }
      if (state.l4Attacks.qualifies) {
        cl.qualifies.forEach(t => {
          if (activeIds.has(t)) edges.push({ source: cl.id, target: t, kind: "qualifies", label: "限定", directed: true, weight: 1, dotted: true });
        });
      }
    });
  }

  // -------------------------------------------------------------------------
  // Damped Force Simulation (auto-terminates cleanly)
  // -------------------------------------------------------------------------
  function stepSimulation() {
    if (!state.simActive) return;
    const nodes = state.nodes;
    const n = nodes.length;
    if (n === 0 || state.simTick > 210) {
      state.simActive = false;
      return;
    }
    state.simTick++;
    const repulse = state.level === 4 ? 2600 : 12000;
    const springLen = state.level === 4 ? 110 : 185;
    const springK = 0.015;
    const damping = 0.80;

    // Repulsion
    for (let i = 0; i < n; i++) {
      const a = nodes[i];
      if (a.fixed || a === state.dragNode) continue;
      let fx = 0, fy = 0;
      for (let j = 0; j < n; j++) {
        if (i === j) continue;
        const b = nodes[j];
        const dx = a.x - b.x;
        const dy = a.y - b.y;
        const d2 = dx * dx + dy * dy + 16;
        if (d2 > 420000) continue;
        const f = repulse / d2;
        fx += dx * f;
        fy += dy * f;
      }
      // gentle gravity toward canvas center
      fx += (950 - a.x) * 0.004;
      fy += (560 - a.y) * 0.004;
      a.vx = (a.vx + fx) * damping;
      a.vy = (a.vy + fy) * damping;
    }

    // Spring attraction
    state.edges.forEach(e => {
      const a = state.nodeMap.get(e.source);
      const b = state.nodeMap.get(e.target);
      if (!a || !b) return;
      const dx = b.x - a.x;
      const dy = b.y - a.y;
      const d = Math.sqrt(dx * dx + dy * dy) || 1;
      const f = (d - springLen) * springK;
      const fx = (dx / d) * f;
      const fy = (dy / d) * f;
      if (!a.fixed && a !== state.dragNode) { a.vx += fx; a.vy += fy; }
      if (!b.fixed && b !== state.dragNode) { b.vx -= fx; b.vy -= fy; }
    });

    let energy = 0;
    for (let i = 0; i < n; i++) {
      const a = nodes[i];
      if (a.fixed || a === state.dragNode) continue;
      a.vx = Math.max(-22, Math.min(22, a.vx));
      a.vy = Math.max(-22, Math.min(22, a.vy));
      a.x += a.vx;
      a.y += a.vy;
      energy += Math.abs(a.vx) + Math.abs(a.vy);
    }
    if (energy / Math.max(1, n) < 0.08 && state.simTick > 30) {
      state.simActive = false;
    }
  }

  // -------------------------------------------------------------------------
  // Canvas Rendering (Crisp DPR, Label Collision Avoidance, Plain Bright Style)
  // -------------------------------------------------------------------------
  function resizeCanvas() {
    const rect = canvasWrap.getBoundingClientRect();
    const dpr = window.devicePixelRatio || 1;
    canvas.width = Math.max(1, Math.floor(rect.width * dpr));
    canvas.height = Math.max(1, Math.floor(rect.height * dpr));
    canvas.style.width = rect.width + "px";
    canvas.style.height = rect.height + "px";
    requestRender();
  }

  function fitView() {
    if (!state.nodes.length) return;
    const rect = canvasWrap.getBoundingClientRect();
    let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
    state.nodes.forEach(n => {
      const padX = n.w ? n.w / 2 : 95;
      const padY = n.h ? n.h / 2 : 46;
      minX = Math.min(minX, n.x - padX);
      maxX = Math.max(maxX, n.x + padX);
      minY = Math.min(minY, n.y - padY);
      maxY = Math.max(maxY, n.y + padY);
    });
    state.zones.forEach(z => {
      minX = Math.min(minX, z.x);
      maxX = Math.max(maxX, z.x + z.w);
      minY = Math.min(minY, z.y);
      maxY = Math.max(maxY, z.y + z.h);
    });
    const bw = Math.max(100, maxX - minX);
    const bh = Math.max(100, maxY - minY);
    const padX = 44, padTop = 36, padBottom = 86;
    const sx = (rect.width - padX * 2) / bw;
    const sy = (rect.height - padTop - padBottom) / bh;
    state.cam.scale = Math.max(0.18, Math.min(1.35, Math.min(sx, sy)));
    state.cam.x = rect.width / 2 - ((minX + maxX) / 2) * state.cam.scale;
    state.cam.y = (rect.height - padBottom + padTop) / 2 - ((minY + maxY) / 2) * state.cam.scale;
    requestRender();
  }

  function nodeScreenRadius(n, sc) {
    return Math.max(3.5, n.r * Math.min(1.18, Math.max(0.58, sc)));
  }

  function edgePullback(node, ang, sc) {
    if (node.w && node.h) {
      const hw = (node.w * sc) / 2, hh = (node.h * sc) / 2;
      const ca = Math.abs(Math.cos(ang)), sa = Math.abs(Math.sin(ang));
      return Math.min(ca > 1e-4 ? hw / ca : 9999, sa > 1e-4 ? hh / sa : 9999) + 2;
    }
    return nodeScreenRadius(node, sc) + 2.5;
  }

  function drawArrowhead(tx, ty, ang, size, col) {
    ctx.save();
    ctx.fillStyle = col;
    ctx.beginPath();
    ctx.moveTo(tx, ty);
    ctx.lineTo(tx - Math.cos(ang - 0.36) * size, ty - Math.sin(ang - 0.36) * size);
    ctx.lineTo(tx - Math.cos(ang + 0.36) * size, ty - Math.sin(ang + 0.36) * size);
    ctx.closePath();
    ctx.fill();
    ctx.restore();
  }

  function worldToScreen(wx, wy) {
    return [wx * state.cam.scale + state.cam.x, wy * state.cam.scale + state.cam.y];
  }

  function screenToWorld(sx, sy) {
    return [(sx - state.cam.x) / state.cam.scale, (sy - state.cam.y) / state.cam.scale];
  }

  function drawShape(x, y, shape, r, w, h) {
    ctx.beginPath();
    if (shape === "roundrect") {
      const rw = w || r * 2.4, rh = h || r * 1.4;
      const rad = 6;
      const x0 = x - rw / 2, y0 = y - rh / 2;
      ctx.moveTo(x0 + rad, y0);
      ctx.lineTo(x0 + rw - rad, y0);
      ctx.quadraticCurveTo(x0 + rw, y0, x0 + rw, y0 + rad);
      ctx.lineTo(x0 + rw, y0 + rh - rad);
      ctx.quadraticCurveTo(x0 + rw, y0 + rh, x0 + rw - rad, y0 + rh);
      ctx.lineTo(x0 + rad, y0 + rh);
      ctx.quadraticCurveTo(x0, y0 + rh, x0, y0 + rh - rad);
      ctx.lineTo(x0, y0 + rad);
      ctx.quadraticCurveTo(x0, y0, x0 + rad, y0);
      ctx.closePath();
    } else if (shape === "diamond") {
      const d = r * 1.15;
      ctx.moveTo(x, y - d);
      ctx.lineTo(x + d, y);
      ctx.lineTo(x, y + d);
      ctx.lineTo(x - d, y);
      ctx.closePath();
    } else if (shape === "square") {
      const s = r * 1.75;
      ctx.rect(x - s / 2, y - s / 2, s, s);
    } else if (shape === "hex") {
      for (let i = 0; i < 6; i++) {
        const a = (Math.PI / 3) * i - Math.PI / 6;
        const px = x + Math.cos(a) * r * 1.08;
        const py = y + Math.sin(a) * r * 1.08;
        if (i === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }
      ctx.closePath();
    } else {
      ctx.arc(x, y, r, 0, Math.PI * 2);
    }
  }

  function render() {
    const dpr = window.devicePixelRatio || 1;
    const W = canvas.width / dpr;
    const H = canvas.height / dpr;

    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.fillStyle = "#FAF9F6";
    ctx.fillRect(0, 0, W, H);

    const activeFocus = state.hoveredId || state.selectedId;
    const neighbors = new Set();
    if (activeFocus) {
      neighbors.add(activeFocus);
      state.edges.forEach(e => {
        if (e.source === activeFocus) neighbors.add(e.target);
        if (e.target === activeFocus) neighbors.add(e.source);
      });
    }

    const sc = state.cam.scale;

    // 1. Zones (world space transformed cleanly)
    state.zones.forEach(z => {
      const [sx, sy] = worldToScreen(z.x, z.y);
      const sw = z.w * sc, sh = z.h * sc;
      ctx.save();
      ctx.fillStyle = "rgba(255, 255, 255, 0.55)";
      ctx.strokeStyle = "#E2DFD7";
      ctx.lineWidth = 1;
      ctx.fillRect(sx, sy, sw, sh);
      ctx.strokeRect(sx, sy, sw, sh);
      ctx.fillStyle = "#7D786F";
      ctx.font = `600 ${Math.max(10, Math.min(13, 12 * Math.sqrt(sc)))}px "PingFang SC", "Microsoft YaHei UI", sans-serif`;
      ctx.textAlign = "left";
      ctx.textBaseline = "top";
      ctx.fillText(z.title, sx + 10, sy + 8);
      ctx.restore();
    });

    // 2. Time Axis Ticks (when in timeline layout)
    if (state.axisTicks.length) {
      ctx.save();
      const topY = 32;
      ctx.strokeStyle = "#DCD8CE";
      ctx.lineWidth = 1;
      state.axisTicks.forEach(tk => {
        const [tx] = worldToScreen(tk.x, 0);
        if (tx < -40 || tx > W + 40) return;
        ctx.beginPath();
        ctx.setLineDash([3, 4]);
        ctx.moveTo(tx, topY);
        ctx.lineTo(tx, H - 14);
        ctx.stroke();
        ctx.setLineDash([]);
        ctx.fillStyle = "#6B675E";
        ctx.font = `600 11px ui-monospace, Consolas, monospace`;
        ctx.textAlign = "center";
        ctx.textBaseline = "top";
        ctx.fillText(tk.label, tx, 10);
      });
      ctx.restore();
    }

    // 3. Edges
    const isDenseL4 = state.level === 4 && !activeFocus && state.l4Debate === "ALL";
    const isDenseL3 = state.level === 3 && !activeFocus && state.nodes.length > 90;
    const pendingEdgeLabels = [];

    state.edges.forEach(e => {
      const a = state.nodeMap.get(e.source);
      const b = state.nodeMap.get(e.target);
      if (!a || !b) return;
      const [ax, ay] = worldToScreen(a.x, a.y);
      const [bx, by] = worldToScreen(b.x, b.y);
      if ((ax < -80 && bx < -80) || (ax > W + 80 && bx > W + 80)) return;
      if ((ay < -80 && by < -80) || (ay > H + 80 && by > H + 80)) return;

      const eraOk = !state.eraFilter || (nodeMatchesEra(a, state.eraFilter) && nodeMatchesEra(b, state.eraFilter));
      const isActiveEdge = activeFocus && (e.source === activeFocus || e.target === activeFocus);

      let alpha = 0.45;
      let lw = 1.05;
      if (activeFocus) {
        alpha = isActiveEdge ? 0.92 : 0.06;
        lw = isActiveEdge ? 1.8 : 0.8;
      } else if (!eraOk) {
        alpha = 0.07;
      } else if (isDenseL4) {
        alpha = 0.10;
        lw = 0.75;
      } else if (isDenseL3 && e.subtle) {
        alpha = 0.14;
        lw = 0.75;
      } else if (e.kind === "debate-link") {
        alpha = 0.24;
      } else if (state.level === 1) {
        alpha = e.isThematic ? 0.30 : 0.48;
        lw = e.isThematic ? 1.1 : Math.min(3.5, Number(e.weight) || 1.4);
      }

      const col = REL_COLORS[e.kind] || "#B5AFA3";
      ctx.save();
      ctx.globalAlpha = alpha;
      const strokeCol = isActiveEdge ? col : (e.kind === "supports" || e.kind === "rebuts" || e.kind === "qualifies" ? col : "#BFB9AE");
      ctx.strokeStyle = strokeCol;
      if (isActiveEdge && (e.kind === "lineage" || e.kind === "macro" || e.kind === "debate-link")) {
        ctx.strokeStyle = "#4A5A6A";
      }
      ctx.lineWidth = lw;
      if (e.dashed) ctx.setLineDash([4, 3]);
      else if (e.dotted) ctx.setLineDash([2, 3]);

      // Gentle quadratic curve
      const mx = (ax + bx) / 2;
      const my = (ay + by) / 2;
      const dx = bx - ax, dy = by - ay;
      const dist = Math.sqrt(dx * dx + dy * dy) || 1;
      const curve = e.seq ? 0 : Math.min(24, dist * 0.07);
      const cx = mx - (dy / dist) * curve;
      const cy = my + (dx / dist) * curve;

      ctx.beginPath();
      ctx.moveTo(ax, ay);
      ctx.quadraticCurveTo(cx, cy, bx, by);
      ctx.stroke();

      const showArrow = e.directed && dist > 24 && (e.seq || isActiveEdge || !!state.focusNodeId || (state.level === 4 && state.l4Debate !== "ALL"));
      if (showArrow) {
        ctx.setLineDash([]);
        const arrSize = isActiveEdge ? 8 : 6.5;
        const angEnd = Math.atan2(by - cy, bx - cx);
        const pullB = edgePullback(b, angEnd, sc);
        drawArrowhead(bx - Math.cos(angEnd) * pullB, by - Math.sin(angEnd) * pullB, angEnd, arrSize, ctx.strokeStyle);
        if (e.bidirectional) {
          const angStart = Math.atan2(ay - cy, ax - cx);
          const pullA = edgePullback(a, angStart, sc);
          drawArrowhead(ax - Math.cos(angStart) * pullA, ay - Math.sin(angStart) * pullA, angStart, arrSize, ctx.strokeStyle);
        }
      }

      // Queue edge labels only when hovered/selected to avoid clutter & overlap
      if (isActiveEdge && e.label && state.edges.length < 1500) {
        const lx = 0.25 * ax + 0.5 * cx + 0.25 * bx;
        const ly = 0.25 * ay + 0.5 * cy + 0.25 * by;
        pendingEdgeLabels.push({ lx, ly, lbl: e.label });
      }
      ctx.restore();
    });

    // 4. Nodes
    const sortedForLabels = [];
    state.nodes.forEach(n => {
      const [sx, sy] = worldToScreen(n.x, n.y);
      if (sx < -160 || sx > W + 160 || sy < -80 || sy > H + 80) return;
      const pal = getPaletteForNode(n);
      const eraOk = nodeMatchesEra(n, state.eraFilter);
      const isSelected = n.id === state.selectedId;
      const isHovered = n.id === state.hoveredId;
      const isNeighbor = activeFocus ? neighbors.has(n.id) : true;

      let alpha = 1;
      if (activeFocus && !isNeighbor) alpha = 0.16;
      else if (!eraOk) alpha = 0.18;

      const rr = nodeScreenRadius(n, sc);
      const rw = n.w ? n.w * sc : undefined;
      const rh = n.h ? n.h * sc : undefined;

      ctx.save();
      ctx.globalAlpha = alpha;
      ctx.fillStyle = isSelected ? "#FFFFFF" : pal.fill;
      ctx.strokeStyle = (isSelected || isHovered) ? "#1F1E1C" : pal.stroke;
      ctx.lineWidth = isSelected ? 2.4 : (isHovered ? 2.0 : (n.isSub ? 1.05 : 1.35));
      if (n.isSub && !isSelected && !isHovered) ctx.setLineDash([3, 2]);

      drawShape(sx, sy, pal.shape, rr, rw, rh);
      ctx.fill();
      ctx.stroke();

      if (pal.shape === "doublecircle") {
        ctx.setLineDash([]);
        ctx.beginPath();
        ctx.arc(sx, sy, Math.max(2, rr - 4), 0, Math.PI * 2);
        ctx.strokeStyle = pal.stroke;
        ctx.lineWidth = n.isSub ? 0.7 : 0.9;
        ctx.stroke();
      }
      ctx.restore();

      // Priority for label collision avoidance
      let lp = n.priority || 3;
      if (isSelected) lp = 100;
      else if (isHovered) lp = 99;
      else if (activeFocus && isNeighbor) lp = 80 + lp;
      else if (!eraOk) lp = -1;

      sortedForLabels.push({ n, sx, sy, rr, rw, rh, pal, alpha, lp });
    });

    // 5. Labels with Screen-Space Collision Avoidance
    sortedForLabels.sort((a, b) => b.lp - a.lp);
    const placedBoxes = [];
    const overlaps = (b) => {
      for (let i = 0; i < placedBoxes.length; i++) {
        const o = placedBoxes[i];
        if (!(b.x2 < o.x1 || b.x1 > o.x2 || b.y2 < o.y1 || b.y1 > o.y2)) return true;
      }
      return false;
    };

    sortedForLabels.forEach(item => {
      if (item.lp < 0) return;
      const { n, sx, sy, rr, rw, rh, pal, alpha, lp } = item;
      const isBoxed = pal.shape === "roundrect";
      const text = n.label;
      ctx.save();
      ctx.globalAlpha = alpha;

      if (isBoxed && rw && rw > 90) {
        // Draw centered inside wide Era / Domain card
        ctx.fillStyle = pal.text;
        ctx.font = `600 ${Math.max(10, Math.min(13, 12.5 * sc))}px "PingFang SC", "Microsoft YaHei UI", sans-serif`;
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        ctx.fillText(text, sx, sy - (n.subLabel ? 7 * sc : 0), rw - 14);
        if (n.subLabel && rh > 38) {
          ctx.fillStyle = "#6B675E";
          ctx.font = `${Math.max(9, Math.min(11, 10.5 * sc))}px ui-monospace, Consolas, monospace`;
          ctx.fillText(n.subLabel, sx, sy + 10 * sc, rw - 14);
        }
        placedBoxes.push({ x1: sx - rw / 2, y1: sy - rh / 2, x2: sx + rw / 2, y2: sy + rh / 2 });
        ctx.restore();
        return;
      }

      // Label below or beside small node
      const fontSize = n.kind === "debate" || n.kind === "card"
        ? Math.max(10, Math.min(12.5, 11.5 * Math.max(0.85, Math.sqrt(sc))))
        : Math.max(9.5, Math.min(11.5, 10.5 * Math.max(0.85, Math.sqrt(sc))));
      const weight = (n.kind === "debate" || n.kind === "card") ? "600 " : "";
      ctx.font = `${weight}${fontSize}px "PingFang SC", "Microsoft YaHei UI", sans-serif`;
      const useCompact = state.level === 4 && lp < 80 && state.l4Debate === "ALL" && n.compactLabel;
      const rawText = useCompact ? n.compactLabel : text;
      const maxLen = lp >= 99 ? 26 : (lp >= 80 ? (state.level === 4 ? 15 : 22) : (state.level >= 3 && state.nodes.length > 60 ? 12 : 18));
      const disp = rawText.length > maxLen ? rawText.slice(0, maxLen - 1) + "…" : rawText;
      const tw = ctx.measureText(disp).width;
      const th = fontSize + 4;
      const ly = sy + rr + 4 + th / 2;
      const padH = state.level >= 3 ? 9 : 5;
      const box = { x1: sx - tw / 2 - padH, y1: ly - th / 2 - 2, x2: sx + tw / 2 + padH, y2: ly + th / 2 + 2 };

      const forceDraw = lp >= 99;
      if (!forceDraw && overlaps(box)) {
        ctx.restore();
        return;
      }
      placedBoxes.push(box);

      // Subtle paper halo behind text for legibility over edges
      ctx.fillStyle = "rgba(250, 249, 246, 0.88)";
      ctx.fillRect(box.x1 + 2, box.y1 + 1, box.x2 - box.x1 - 4, box.y2 - box.y1 - 2);
      ctx.fillStyle = lp >= 80 ? "#1F1E1C" : pal.text;
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText(disp, sx, ly);
      ctx.restore();
    });

    // 6. Active edge labels (placed cleanly avoiding node labels & other edge labels)
    pendingEdgeLabels.slice(0, 24).forEach(({ lx, ly, lbl }) => {
      ctx.save();
      ctx.font = `10px "PingFang SC", "Microsoft YaHei UI", sans-serif`;
      const tw = ctx.measureText(lbl).width + 8;
      const box = { x1: lx - tw / 2, y1: ly - 8, x2: lx + tw / 2, y2: ly + 8 };
      if (!overlaps(box)) {
        placedBoxes.push(box);
        ctx.fillStyle = "rgba(250, 249, 246, 0.94)";
        ctx.fillRect(box.x1, box.y1 + 1, tw, 14);
        ctx.fillStyle = "#2E4A62";
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        ctx.fillText(lbl, lx, ly);
      }
      ctx.restore();
    });
  }

  function requestRender() {
    if (state.renderQueued) return;
    state.renderQueued = true;
    requestAnimationFrame(renderFrame);
  }

  function renderFrame() {
    state.renderQueued = false;
    if (state.simActive) stepSimulation();
    render();
    if (state.simActive) requestRender();
  }

  // -------------------------------------------------------------------------
  // Hit Testing & Pointer / Keyboard Interactions
  // -------------------------------------------------------------------------
  function hitTest(sx, sy) {
    const sc = state.cam.scale;
    for (let i = state.nodes.length - 1; i >= 0; i--) {
      const n = state.nodes[i];
      const [nsx, nsy] = worldToScreen(n.x, n.y);
      if (n.w && n.h) {
        if (Math.abs(sx - nsx) <= (n.w * sc) / 2 && Math.abs(sy - nsy) <= (n.h * sc) / 2) return n;
      } else {
        const hitR = Math.max(11, nodeScreenRadius(n, sc) + 5);
        const dx = sx - nsx, dy = sy - nsy;
        if (dx * dx + dy * dy <= hitR * hitR) return n;
      }
    }
    return null;
  }

  canvas.addEventListener("pointerdown", (ev) => {
    if (ev.button && ev.button !== 0) return;
    const rect = canvas.getBoundingClientRect();
    const sx = ev.clientX - rect.left, sy = ev.clientY - rect.top;
    const hit = hitTest(sx, sy);
    state.dragMoved = false;
    if (hit) {
      state.dragNode = hit;
      state.panStart = { sx, sy, nx: hit.x, ny: hit.y, pointerId: ev.pointerId };
      canvas.classList.add("grabbing");
    } else {
      state.isPanning = true;
      state.panStart = { sx, sy, cx: state.cam.x, cy: state.cam.y, pointerId: ev.pointerId };
      canvas.classList.add("grabbing");
    }
    if (canvas.setPointerCapture) {
      try { canvas.setPointerCapture(ev.pointerId); } catch (_) {}
    }
    requestRender();
  });

  window.addEventListener("pointermove", (ev) => {
    const rect = canvas.getBoundingClientRect();
    const sx = ev.clientX - rect.left, sy = ev.clientY - rect.top;
    if (state.dragNode) {
      const dx = sx - state.panStart.sx, dy = sy - state.panStart.sy;
      if (Math.abs(dx) > 3 || Math.abs(dy) > 3) state.dragMoved = true;
      state.dragNode.x = state.panStart.nx + dx / state.cam.scale;
      state.dragNode.y = state.panStart.ny + dy / state.cam.scale;
      requestRender();
      return;
    }
    if (state.isPanning) {
      const dx = sx - state.panStart.sx, dy = sy - state.panStart.sy;
      if (Math.abs(dx) > 3 || Math.abs(dy) > 3) state.dragMoved = true;
      state.cam.x = state.panStart.cx + dx;
      state.cam.y = state.panStart.cy + dy;
      requestRender();
      return;
    }
    if (sx >= 0 && sy >= 0 && sx <= rect.width && sy <= rect.height) {
      const hit = hitTest(sx, sy);
      const nextId = hit ? hit.id : null;
      if (state.hoveredId !== nextId) {
        state.hoveredId = nextId;
        requestRender();
      }
      canvas.classList.toggle("pointer", !!hit);
      updateTooltip(hit, sx, sy);
    } else {
      if (state.hoveredId !== null) {
        state.hoveredId = null;
        requestRender();
      }
      tooltip.style.display = "none";
    }
  });

  function endPointerDrag(ev) {
    if (state.dragNode && !state.dragMoved) {
      selectNode(state.dragNode.id);
    }
    if (canvas.releasePointerCapture && ev && ev.pointerId != null) {
      try { canvas.releasePointerCapture(ev.pointerId); } catch (_) {}
    }
    state.dragNode = null;
    state.isPanning = false;
    canvas.classList.remove("grabbing");
    requestRender();
  }
  window.addEventListener("pointerup", endPointerDrag);
  window.addEventListener("pointercancel", endPointerDrag);

  canvas.addEventListener("dblclick", (ev) => {
    const rect = canvas.getBoundingClientRect();
    const hit = hitTest(ev.clientX - rect.left, ev.clientY - rect.top);
    if (hit) drillDown(hit.id);
    else fitView();
  });

  canvas.addEventListener("wheel", (ev) => {
    ev.preventDefault();
    const rect = canvas.getBoundingClientRect();
    const sx = ev.clientX - rect.left, sy = ev.clientY - rect.top;
    const factor = ev.deltaY < 0 ? 1.12 : 0.89;
    const nextScale = Math.max(0.15, Math.min(3.5, state.cam.scale * factor));
    const wx = (sx - state.cam.x) / state.cam.scale;
    const wy = (sy - state.cam.y) / state.cam.scale;
    state.cam.scale = nextScale;
    state.cam.x = sx - wx * nextScale;
    state.cam.y = sy - wy * nextScale;
    requestRender();
  }, { passive: false });

  function updateTooltip(hit, sx, sy) {
    if (!hit) { tooltip.style.display = "none"; return; }
    const entry = BY_ID.get(hit.id);
    if (!entry) { tooltip.style.display = "none"; return; }
    const k = entry.kind, d = entry.data;
    let badge = DATA.meta.type_zh[k] || k;
    let title = d.title || d.zh || hit.label;
    let sub = d.en || hit.subLabel || "";
    let body = "";
    if (k === "era") { badge = `历史分期 · ${d.span}`; body = d.anchors; }
    else if (k === "debate") { badge = `学术争鸣 · ${d.era}`; body = d.t1; }
    else if (k === "domain") { badge = d.count_label; body = d.summary; }
    else if (k === "card") { badge = d.type_zh; body = d.t1; }
    else if (k === "timeline") { badge = `编年事件 · ${d.display_date || d.date_ns}`; body = d.summary; }
    else if (k === "scholar") { badge = `学者/档案 · ${d.claim_count} 论断`; body = d.t1; }
    else if (k === "genealogy") { badge = `概念词条 #${d.num}`; title = d.zh; body = d.pitfall || `关联条目：${d.cards.map(getTitle).join("、")}`; }
    else if (k === "dataset") { badge = `定量数据 · 观测 ${d.obs_period || ""} · ${d.row_count} 行`; body = d.note; }
    else if (k === "claim") {
      const sch = BY_ID.get(d.scholar);
      badge = `${d.tier}级论断 · ${d.year}`;
      title = `${sch ? sch.data.title : ""}：${d.short_title}`;
      sub = d.work;
      body = d.thesis;
    }
    if (body.length > 130) body = body.slice(0, 128) + "…";
    const hint = (k === "era" || k === "debate" || k === "domain" || k === "card")
      ? "单击看详情 · 双击展开" : "单击看详情";
    tooltip.innerHTML = `
      <div class="tooltip-hd"><span class="tooltip-type">${esc(badge)}</span></div>
      <div class="tooltip-title">${esc(title)}</div>
      ${sub ? `<div class="tooltip-sub">${esc(sub)}</div>` : ""}
      <div class="tooltip-body">${esc(body)}</div>
      <div class="tooltip-hint">${esc(hint)}</div>`;
    tooltip.style.display = "block";
    const wrapW = canvasWrap.clientWidth, wrapH = canvasWrap.clientHeight;
    const left = Math.min(wrapW - 320, sx + 14);
    const top = Math.min(wrapH - 170, sy + 14);
    tooltip.style.left = Math.max(8, left) + "px";
    tooltip.style.top = Math.max(8, top) + "px";
  }

  // -------------------------------------------------------------------------
  // Navigation, Drilling Down & Cross-Level Jumping
  // -------------------------------------------------------------------------
  function setLevel(lv) {
    state.level = lv;
    document.querySelectorAll(".level-tab").forEach(btn => {
      btn.classList.toggle("active", Number(btn.dataset.level) === lv);
    });
    buildGraph();
  }

  function pushNavState() {
    state.navHistory.push({
      level: state.level,
      layout: state.layouts[state.level],
      eraFilter: state.eraFilter,
      eraMode: state.eraMode,
      focusNodeId: state.focusNodeId,
      selectedId: state.selectedId,
      l4Debate: state.l4Debate,
    });
    if (state.navHistory.length > 16) state.navHistory.shift();
  }

  function popNavState() {
    const snap = state.navHistory.pop();
    if (!snap) return;
    state.level = snap.level;
    state.layouts[snap.level] = snap.layout;
    state.eraFilter = snap.eraFilter;
    state.eraMode = snap.eraMode || "object";
    state.focusNodeId = snap.focusNodeId;
    state.l4Debate = snap.l4Debate || "ALL";
    document.querySelectorAll(".level-tab").forEach(btn => {
      btn.classList.toggle("active", Number(btn.dataset.level) === state.level);
    });
    buildGraph();
    if (snap.selectedId && BY_ID.has(snap.selectedId)) {
      selectNode(snap.selectedId);
    }
  }

  function jumpToNode(id, preferredLevel = null) {
    const entry = BY_ID.get(id);
    if (!entry) return;
    const k = entry.kind;
    pushNavState();
    let targetLv = preferredLevel;
    if (!targetLv) {
      if (k === "era" || k === "domain") targetLv = 1;
      else if (k === "card" || k === "debate") targetLv = state.level === 3 ? 3 : 2;
      else if (k === "claim") targetLv = 4;
      else targetLv = 3;
    }

    if (k === "timeline") {
      if (entry.data.level > 1) state.l3Layers.tlMode = "all";
      else if (state.l3Layers.tlMode === "none") state.l3Layers.tlMode = "l1";
    } else if (k === "scholar") {
      if (entry.data.claim_count < 3) state.l3Layers.schMode = "all";
      else if (state.l3Layers.schMode === "none") state.l3Layers.schMode = "core";
    } else if (k === "reading_note") {
      state.l3Layers.schMode = "all";
    } else if (k === "genealogy") {
      state.l3Layers.genealogy = true;
    } else if (k === "dataset") {
      state.l3Layers.datasets = true;
    } else if (k === "claim") {
      state.l4Tiers[entry.data.tier] = true;
      if (state.l4Debate !== "ALL" && state.l4Debate !== entry.data.debate) state.l4Debate = "ALL";
    } else if (k === "card") {
      state.l2Groups[cardGroup(entry.data.type)] = true;
      if (entry.data.display_tier === "extended") state.l2ShowExtended = true;
    } else if (k === "debate") {
      state.l2Groups.debate = true;
    }

    if (state.focusNodeId && !getUniversalNeighbors(state.focusNodeId).has(id)) {
      state.focusNodeId = null;
    }
    state.level = targetLv;
    document.querySelectorAll(".level-tab").forEach(btn => {
      btn.classList.toggle("active", Number(btn.dataset.level) === targetLv);
    });
    buildGraph();
    selectNode(id);
    if (k === "reading_note" && entry.data.scholar && state.nodeMap.has(entry.data.scholar)) {
      centerOnNode(entry.data.scholar);
    } else {
      centerOnNode(id);
    }
  }

  function centerOnNode(id) {
    const n = state.nodeMap.get(id);
    if (!n) return;
    const rect = canvasWrap.getBoundingClientRect();
    state.cam.scale = Math.max(state.cam.scale, state.level >= 3 ? 0.95 : 0.85);
    state.cam.x = rect.width / 2 - n.x * state.cam.scale;
    state.cam.y = rect.height / 2 - n.y * state.cam.scale;
    requestRender();
  }

  function drillDown(id) {
    const entry = BY_ID.get(id);
    if (!entry) return;
    const k = entry.kind;
    pushNavState();
    if (k === "era") {
      state.eraFilter = entry.data.id;
      state.eraMode = "object";
      state.focusNodeId = null;
      if (state.level === 1) {
        setLevel(2);
      } else {
        state.l3Layers.tlMode = "all";
        state.layouts[3] = "timeline";
        setLevel(3);
      }
      selectNode(id);
    } else if (k === "domain") {
      state.focusNodeId = null;
      if (id === "DOM-scholars-notes") {
        state.l3Layers.schMode = "all";
        setLevel(3);
      } else if (id === "DOM-genealogy-data") {
        state.l3Layers.genealogy = true;
        state.l3Layers.datasets = true;
        setLevel(3);
      } else {
        Object.keys(state.l2Groups).forEach(gk => state.l2Groups[gk] = false);
        if (id === "DOM-concepts-theories") state.l2Groups.concept = true;
        else if (id === "DOM-events-cases") state.l2Groups.eventcase = true;
        else if (id === "DOM-actors-orgs") state.l2Groups.actor = true;
        else if (id === "DOM-policies-locations") { state.l2Groups.policy = true; state.l2Groups.actor = true; }
        state.l2Groups.debate = true;
        setLevel(2);
      }
      selectNode(id);
    } else if (k === "debate") {
      if (state.level === 1) {
        state.focusNodeId = id;
        setLevel(2);
        selectNode(id);
      } else if (state.level === 2) {
        state.focusNodeId = id;
        state.l3Layers.tlMode = "all";
        state.l3Layers.schMode = "all";
        state.layouts[3] = "domain";
        setLevel(3);
        selectNode(id);
      } else {
        state.focusNodeId = null;
        state.l4Debate = id;
        setLevel(4);
        selectNode(id);
      }
    } else if (k === "card") {
      if (state.level === 3 && state.layouts[3] === "ego" && (entry.data.debates_ref || []).length) {
        state.focusNodeId = null;
        state.l4Debate = entry.data.debates_ref[0];
        setLevel(4);
        selectNode(id);
      } else {
        state.focusNodeId = id;
        state.l3Layers.tlMode = "all";
        state.l3Layers.schMode = "all";
        state.l3Layers.genealogy = true;
        state.l3Layers.datasets = true;
        state.layouts[3] = "ego";
        setLevel(3);
        selectNode(id);
      }
    } else {
      state.focusNodeId = id;
      buildGraph();
      selectNode(id);
    }
  }

  // -------------------------------------------------------------------------
  // Subbar, Era Bar, Breadcrumb & Legend
  // -------------------------------------------------------------------------
  function renderSubbar() {
    const lv = state.level;
    const ly = state.layouts[lv];
    let leftHtml = `<div class="subbar-group"><span class="subbar-label">布局</span>`;
    const layoutOpts = {
      1: [["tripart", "三层结构"], ["radial", "环形布局"]],
      2: [["domain", "分区排列"], ["timeline", "时间轴"], ["force", "力导向"]],
      3: [["domain", "分区展开"], ["timeline", "编年时间轴"], ["ego", "单点关系网"]],
      4: [["debate", "按争鸣分区"], ["chrono", "按发表年代"], ["force", "力导向"]]
    }[lv];
    layoutOpts.forEach(([k, lbl]) => {
      leftHtml += `<button class="seg-btn ${ly === k ? "active" : ""}" data-layout="${k}">${lbl}</button>`;
    });
    leftHtml += `</div>`;

    let rightHtml = `<div class="subbar-group">`;
    if (lv === 1) {
      rightHtml += `<span class="subbar-label">双击分期、争鸣或板块可逐层展开</span>`;
    } else if (lv === 2) {
      const grpMeta = [
        ["eventcase", "事件与案例", "#8C3B2B"],
        ["actor", "人物·组织·地区", "#5E4668"],
        ["policy", "法律与政策", "#7C5C24"],
        ["concept", "概念与理论", "#2E4A62"],
        ["debate", "学术争鸣", "#7D2E2E"]
      ];
      grpMeta.forEach(([k, lbl, col]) => {
        rightHtml += `<button class="chip ${state.l2Groups[k] ? "active" : ""}" data-l2grp="${k}"><span class="chip-dot" style="background:${col}"></span>${lbl}</button>`;
      });
      const extCnt = DATA.cards.filter(c => c.display_tier === "extended").length;
      if (extCnt > 0) {
        rightHtml += `<button class="chip ${state.l2ShowExtended ? "active" : ""}" id="btnL2Ext" title="展开或收起细分行业组织与延伸个案条目"><span class="chip-dot" style="background:#8A867E"></span>延伸细目 (${state.l2ShowExtended ? "全 " + DATA.cards.length : "+" + extCnt})</button>`;
      }
    } else if (lv === 3) {
      const coreSchCnt = DATA.scholars.filter(s => s.claim_count >= 3).length;
      const mainTlCnt = DATA.timeline.filter(t => (t.display_level || t.level) === 1).length;
      const tlLbl = state.l3Layers.tlMode === "all" ? `全部事件 (${DATA.timeline.length})` : (state.l3Layers.tlMode === "l1" ? `主干事件 (${mainTlCnt})` : "事件 (关)");
      const schLbl = state.l3Layers.schMode === "all" ? `全部学者 (${DATA.scholars.length})` : (state.l3Layers.schMode === "core" ? `主要学者 (${coreSchCnt})` : "学者 (关)");
      rightHtml += `
        <button class="chip ${state.l3Layers.tlMode !== "none" ? "active" : ""}" data-l3="tl"><span class="chip-dot" style="background:#8C3B2B"></span>${tlLbl}</button>
        <button class="chip ${state.l3Layers.schMode !== "none" ? "active" : ""}" data-l3="sch"><span class="chip-dot" style="background:#4E5E73"></span>${schLbl}</button>
        <button class="chip ${state.l3Layers.genealogy ? "active" : ""}" data-l3="gen"><span class="chip-dot" style="background:#536B82"></span>概念谱系 (${DATA.genealogy.length})</button>
        <button class="chip ${state.l3Layers.datasets ? "active" : ""}" data-l3="ds"><span class="chip-dot" style="background:#6E5835"></span>定量数据 (${DATA.datasets.length})</button>
      `;
    } else if (lv === 4) {
      const DEB_SHORT = {
        "DEB-automation-productivity-bandwagon": "自动化与生产力",
        "DEB-luddism-economic-vs-political": "经济vs政治",
        "DEB-luddism-to-neo-luddism-continuity": "新卢德连续性",
        "DEB-luddite-ideology-and-rhetoric": "话语与法权",
        "DEB-rural-vs-industrial-luddism": "城乡与劳作空间",
        "DEB-chartism-property-socialism-and-suffrage": "宪章运动专题"
      };
      rightHtml += `<button class="seg-btn ${state.l4Debate === "ALL" ? "active" : ""}" data-l4deb="ALL">全部 (${DATA.claims.length})</button>`;
      DATA.debates.forEach(d => {
        const short = DEB_SHORT[d.id] || d.title.slice(0, 6);
        rightHtml += `<button class="seg-btn ${state.l4Debate === d.id ? "active" : ""}" data-l4deb="${d.id}">${short}</button>`;
      });
      rightHtml += `<span class="subbar-label" style="margin-left:6px;">信源</span>`;
      [["S", "#7D2E2E"], ["A", "#2E4A62"], ["B", "#5C665E"]].forEach(([t, col]) => {
        rightHtml += `<button class="chip ${state.l4Tiers[t] ? "active" : ""}" data-l4tier="${t}"><span class="chip-dot" style="background:${col}"></span>${t}级</button>`;
      });
      rightHtml += `<span class="subbar-label" style="margin-left:4px;">关系</span>`;
      [["supports", "支持", "#4A7856"], ["rebuts", "反驳", "#A63F33"], ["qualifies", "限定", "#9E7530"]].forEach(([k, lbl, col]) => {
        rightHtml += `<button class="chip ${state.l4Attacks[k] ? "active" : ""}" data-l4att="${k}"><span class="chip-dot" style="background:${col}"></span>${lbl}</button>`;
      });
    }
    rightHtml += `</div>`;
    subbar.innerHTML = leftHtml + rightHtml;

    subbar.querySelectorAll("[data-layout]").forEach(btn => {
      btn.onclick = () => { state.layouts[state.level] = btn.dataset.layout; buildGraph(); };
    });
    subbar.querySelectorAll("[data-l2grp]").forEach(btn => {
      btn.onclick = () => { state.l2Groups[btn.dataset.l2grp] = !state.l2Groups[btn.dataset.l2grp]; buildGraph({ fit: false }); };
    });
    const bExt = document.getElementById("btnL2Ext");
    if (bExt) bExt.onclick = () => { state.l2ShowExtended = !state.l2ShowExtended; buildGraph(); };
    subbar.querySelectorAll("[data-l3]").forEach(btn => {
      btn.onclick = () => {
        const k = btn.dataset.l3;
        if (k === "tl") state.l3Layers.tlMode = state.l3Layers.tlMode === "l1" ? "all" : (state.l3Layers.tlMode === "all" ? "none" : "l1");
        else if (k === "sch") state.l3Layers.schMode = state.l3Layers.schMode === "core" ? "all" : (state.l3Layers.schMode === "all" ? "none" : "core");
        else if (k === "gen") state.l3Layers.genealogy = !state.l3Layers.genealogy;
        else if (k === "ds") state.l3Layers.datasets = !state.l3Layers.datasets;
        buildGraph();
      };
    });
    subbar.querySelectorAll("[data-l4deb]").forEach(btn => {
      btn.onclick = () => { state.l4Debate = btn.dataset.l4deb; buildGraph(); };
    });
    subbar.querySelectorAll("[data-l4tier]").forEach(btn => {
      btn.onclick = () => { state.l4Tiers[btn.dataset.l4tier] = !state.l4Tiers[btn.dataset.l4tier]; buildGraph({ fit: false }); };
    });
    subbar.querySelectorAll("[data-l4att]").forEach(btn => {
      btn.onclick = () => { state.l4Attacks[btn.dataset.l4att] = !state.l4Attacks[btn.dataset.l4att]; buildGraph({ fit: false }); };
    });
  }

  function renderEraBar() {
    eraBar.style.display = "flex";
    const ERA_SHORT = { E00: "前史", E01: "制度断裂", E02: "经典卢德", E03: "后卢德", E04: "去技能化", E05: "新卢德", E06: "AI与平台" };
    let html = `<span class="subbar-label">时段高亮</span>
      <div class="era-mode-group" title="区分研究对象的历史时期与学界论断的发表年代">
        <button class="era-mode-btn ${state.eraMode === "object" ? "active" : ""}" data-eramode="object">对象时期</button>
        <button class="era-mode-btn ${state.eraMode === "pub" ? "active" : ""}" data-eramode="pub">发表时期</button>
      </div>
      <button class="era-pill ${!state.eraFilter ? "active" : ""}" data-era="">全部</button>`;
    DATA.eras.forEach(e => {
      const fullLbl = `${e.id} · ${e.title} (${e.span})`;
      const shortLbl = ERA_SHORT[e.id] || e.title;
      html += `<button class="era-pill ${state.eraFilter === e.id ? "active" : ""}" data-era="${e.id}" title="${esc(fullLbl)}">
        <span class="era-yr">${e.id}</span>${esc(shortLbl)}<span class="era-yr">${esc(e.span)}</span>
      </button>`;
    });
    html += `<span class="era-window-note">经验记录截至 2026-11 · 2027–2030 为研究窗口</span>`;
    eraBar.innerHTML = html;
    eraBar.querySelectorAll("[data-era]").forEach(btn => {
      btn.onclick = () => {
        const val = btn.dataset.era || null;
        state.eraFilter = state.eraFilter === val ? null : val;
        renderEraBar();
        renderBreadcrumb();
        requestRender();
      };
    });
    eraBar.querySelectorAll("[data-eramode]").forEach(btn => {
      btn.onclick = () => {
        state.eraMode = btn.dataset.eramode;
        renderEraBar();
        renderBreadcrumb();
        requestRender();
      };
    });
  }

  function renderLegend() {
    const seen = new Set();
    state.nodes.forEach(n => {
      const key = n.kind === "claim" ? ("claim" + (n.tier || "A")) : (n.kind === "card" ? n.subType : n.kind);
      seen.add(key);
    });
    let html = "";
    seen.forEach(k => {
      const p = PALETTE[k];
      if (!p) return;
      const rad = p.shape === "circle" || p.shape === "doublecircle" || p.shape === "dot" ? "50%" : "2px";
      html += `<span class="legend-item"><span class="legend-swatch" style="background:${p.fill};border-color:${p.stroke};border-radius:${rad}"></span>${esc(p.label)}</span>`;
    });
    legendBox.innerHTML = html;
  }

  function renderBreadcrumb() {
    const parts = [];
    const lvNames = { 1: "1 宏观总览", 2: "2 核心网络", 3: "3 细部展开", 4: "4 观点交锋" };
    parts.push(`<span class="crumb-link" id="crumbHome">全库总览</span> › <span>${lvNames[state.level]}</span>`);
    if (state.eraFilter) {
      const er = BY_ID.get(state.eraFilter);
      const modeLbl = state.eraMode === "pub" ? "发表时期" : "对象时期";
      parts.push(` › <span>高亮(${modeLbl})：${esc(er ? er.data.title : state.eraFilter)}</span>`);
    }
    if (state.focusNodeId) {
      parts.push(` › <strong>聚焦：${esc(getTitle(state.focusNodeId))}</strong>`);
    }
    if (state.navHistory.length || state.focusNodeId || state.eraFilter) {
      breadcrumbBar.classList.add("visible");
      const backBtn = state.navHistory.length ? `<button class="crumb-exit" id="crumbBack">← 返回</button>` : "";
      const exitBtn = (state.focusNodeId || state.eraFilter) ? `<button class="crumb-exit" id="crumbExit">清除聚焦/高亮</button>` : "";
      breadcrumbBar.innerHTML = backBtn + parts.join("") + exitBtn;
      const bBack = document.getElementById("crumbBack");
      if (bBack) bBack.onclick = popNavState;
      document.getElementById("crumbHome").onclick = () => {
        state.focusNodeId = null; state.eraFilter = null; state.navHistory = []; setLevel(1);
      };
      const bExit = document.getElementById("crumbExit");
      if (bExit) bExit.onclick = () => {
        state.focusNodeId = null; state.eraFilter = null;
        if (state.level === 3 && state.layouts[3] === "ego") state.layouts[3] = "domain";
        buildGraph();
      };
    } else {
      breadcrumbBar.classList.remove("visible");
    }
  }

  function copyText(txt, btn) {
    const done = () => {
      if (!btn) return;
      const prev = btn.textContent;
      btn.textContent = "已复制";
      setTimeout(() => { btn.textContent = prev; }, 1200);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(txt).then(done).catch(() => fallbackCopy(txt, done));
    } else {
      fallbackCopy(txt, done);
    }
  }

  function fallbackCopy(txt, cb) {
    const ta = document.createElement("textarea");
    ta.value = txt;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand("copy"); } catch (_) {}
    document.body.removeChild(ta);
    if (cb) cb();
  }

  function renderSourceBox(label, pathStr) {
    if (!pathStr) return "";
    return `<div class="source-loc">
      <span><strong>${esc(label)}：</strong>${esc(pathStr)}</span>
      <button class="copy-btn" data-copy="${esc(pathStr)}">复制路径</button>
    </div>`;
  }

  // -------------------------------------------------------------------------
  // Right Detail Drawer (Coarse-to-Fine 3 Tabs)
  // -------------------------------------------------------------------------
  function selectNode(id) {
    state.selectedId = id;
    const entry = BY_ID.get(id);
    if (!entry) return;
    if (window.innerWidth <= 960 && !leftDrawer.classList.contains("collapsed")) {
      leftDrawer.classList.add("collapsed");
      document.getElementById("btnIndex").classList.remove("active");
    }
    rightDrawer.classList.remove("collapsed");
    renderDetailHeader(entry);
    renderDetailBody(entry);
    indexBody.querySelectorAll(".cat-item").forEach(el => {
      el.classList.toggle("selected", el.dataset.id === id);
    });
    requestRender();
  }

  function renderDetailHeader(entry) {
    const k = entry.kind, d = entry.data;
    let badge = DATA.meta.type_zh[k] || k;
    let title = d.title || d.zh || d.id;
    let en = d.en || "";
    let aliases = "";

    if (k === "card") {
      badge = `${d.type_zh}${d.start_year ? " · " + d.start_year + (d.end_year && d.end_year !== d.start_year ? "–" + d.end_year : "") : ""}`;
      aliases = (d.aliases || []).join(" / ");
    } else if (k === "debate") {
      badge = `${d.is_subdebate ? "学术争鸣（延伸专题）" : "学术争鸣"} · ${d.era}`;
    } else if (k === "era") {
      badge = `历史分期 · ${d.span}`;
    } else if (k === "domain") {
      badge = d.count_label;
    } else if (k === "timeline") {
      badge = `编年事件 L${d.level} · ${d.display_date || d.date_ns} (${d.era})`;
    } else if (k === "scholar") {
      const relCnt = (d.related_claims || []).length;
      const noteCnt = d.reading_notes.length + (d.related_notes || []).length;
      badge = `学者 / 档案 · ${d.claim_count} 论断${relCnt ? " (含关联 " + relCnt + ")" : ""} · ${noteCnt} 札记`;
      aliases = (d.aliases || []).join(" / ");
    } else if (k === "claim") {
      const sch = BY_ID.get(d.scholar);
      badge = `${d.tier}级论断 · ${d.year}`;
      title = `${sch ? sch.data.title : d.scholar}（${d.year}）：${d.short_title}`;
      en = d.work;
    } else if (k === "genealogy") {
      badge = `概念谱系 #${d.num}`;
      title = d.zh;
    } else if (k === "dataset") {
      badge = `定量数据 · 观测 ${d.obs_period || ""} · ${d.row_count} 行`;
    } else if (k === "reading_note") {
      badge = `${d.kind === "web-brief" ? "外网简报" : "精读札记"} · ${d.tier}级${d.year ? " · " + d.year : ""}`;
    }

    const canFocus = k !== "domain" && k !== "reading_note";
    const canDrill = ["era", "debate", "domain", "card"].includes(k);

    detailHeader.innerHTML = `
      <div class="detail-meta-row">
        <span class="detail-badge">${esc(badge)}</span>
        <button class="detail-close" id="btnCloseDetail" title="关闭详情 (Esc)">×</button>
      </div>
      <h2 class="detail-title">${esc(title)}</h2>
      ${en ? `<div class="detail-en">${esc(en)}</div>` : ""}
      ${aliases ? `<div class="detail-aliases">别名：${esc(aliases)}</div>` : ""}
      <div class="detail-actions">
        ${canFocus ? `<button class="btn ${state.focusNodeId === d.id ? "active" : ""}" id="btnActFocus">${state.focusNodeId === d.id ? "退出聚焦" : "只看关联节点"}</button>` : ""}
        ${canDrill ? `<button class="btn" id="btnActDrill">展开下层</button>` : ""}
        <button class="btn" id="btnActCenter">居中定位</button>
      </div>
    `;
    document.getElementById("btnCloseDetail").onclick = () => {
      rightDrawer.classList.add("collapsed");
      state.selectedId = null;
      requestRender();
    };
    const bf = document.getElementById("btnActFocus");
    if (bf) bf.onclick = () => {
      state.focusNodeId = state.focusNodeId === d.id ? null : d.id;
      buildGraph();
      renderDetailHeader(entry);
    };
    const bd = document.getElementById("btnActDrill");
    if (bd) bd.onclick = () => drillDown(d.id);
    document.getElementById("btnActCenter").onclick = () => {
      if (!state.nodeMap.has(d.id)) jumpToNode(d.id);
      else centerOnNode(d.id);
    };
  }

  function renderDetailBody(entry) {
    const k = entry.kind, d = entry.data, tab = state.detailTab;
    let html = "";

    if (tab === "overview") {
      html += renderOverviewTab(k, d);
    } else if (tab === "relations") {
      html += renderRelationsTab(k, d);
    } else {
      html += renderDetailsTab(k, d);
    }

    detailBody.innerHTML = html;
    detailBody.querySelectorAll("[data-jump]").forEach(el => {
      el.onclick = () => jumpToNode(el.dataset.jump);
    });
    detailBody.querySelectorAll("[data-evjump]").forEach(el => {
      el.onclick = (ev) => { ev.stopPropagation(); jumpToNode(el.dataset.evjump); };
    });
    detailBody.querySelectorAll("[data-copy]").forEach(el => {
      el.onclick = (ev) => { ev.stopPropagation(); copyText(el.dataset.copy, el); };
    });
    detailBody.querySelectorAll("[data-expand-key]").forEach(el => {
      el.onclick = () => {
        const key = el.dataset.expandKey;
        if (state.expandedLists.has(key)) state.expandedLists.delete(key);
        else state.expandedLists.add(key);
        renderDetailBody(entry);
      };
    });
    detailBody.querySelectorAll("[data-drill-l4]").forEach(el => {
      el.onclick = () => {
        pushNavState();
        state.focusNodeId = null;
        state.l4Debate = el.dataset.drillL4;
        setLevel(4);
      };
    });
  }

  function renderJumpTags(ids, emptyText = "无") {
    if (!ids || !ids.length) return `<p class="prose" style="color:var(--text-muted)">${emptyText}</p>`;
    return `<div class="tag-row">` + ids.map(id =>
      `<span class="tag clickable" data-jump="${esc(id)}">${esc(getTitle(id))}</span>`
    ).join("") + `</div>`;
  }

  function renderOverviewTab(k, d) {
    let html = "";
    if (k === "card") {
      if ((d.prereqs || []).length) {
        html += `<div class="prereq-box"><div class="prereq-title">阅读提示 · 建议先了解</div><div class="prereq-list">` +
          d.prereqs.map(p => `<button type="button" class="prereq-item" data-jump="${esc(p.id)}">` +
            `<div class="prereq-hd"><span class="prereq-name">${esc(p.title)}</span>` +
            `<span class="prereq-type">${esc(p.type_zh)}</span></div>` +
            `<div class="prereq-desc">${esc(p.brief_intro)}</div></button>`).join("") +
          `</div></div>`;
      }
      html += `<div class="sec-title">摘要</div><p class="prose" style="font-size:13.8px;line-height:1.72;">${esc(d.t1)}</p>`;
      if ((d.term_hints || []).length) {
        const isOpen = d.term_hints.length <= 5 ? " open" : "";
        html += `<details class="term-box"${isOpen}><summary>本卡专名与缩写速释（${d.term_hints.length} 项）</summary><div class="term-list">` +
          d.term_hints.map(t => `<div class="term-item"><span class="term-k">${esc(t.term)}：</span>${esc(t.desc)}</div>`).join("") +
          `</div></details>`;
      }
      if (d.t21.length) {
        html += `<div class="sec-title">演变过程与结构特征</div>` + renderReadableBlocks(d.t21);
      }
      if (d.t23.length) {
        html += `<div class="sec-title">学界观点与分歧</div>` + renderReadableBlocks(d.t23);
      }
      if (d.perspectives.length) {
        html += `<div class="sec-title">相关理论视角</div><div class="tag-row">` +
          d.perspectives.map(p => `<span class="tag">${esc(DATA.meta.perspective_zh[p] || p)}</span>`).join("") + `</div>`;
      }
      html += `<div class="sec-title">相关学术争鸣</div>` + renderJumpTags(d.debates_ref);
      html += `<div class="sec-title">本地文件与说明</div>` + renderSourceBox("实体档案", d.path) +
        `<p class="prose" style="color:var(--text-sub);font-size:12.5px;">此处仅显示摘要与索引；完整考证请查本地文件，也可切换上方“关联关系”或“详细资料”查看事件和论断。</p>`;
    } else if (k === "debate") {
      html += `<div class="sec-title">核心分歧</div><p class="prose">${esc(d.t1)}</p>`;
      html += `<div class="sec-title">相关概念与事件（${d.core_cards.length}）</div>` + renderJumpTags(d.core_cards);
      const clms = DEBATE_CLAIMS.get(d.id) || [];
      html += `<div class="sec-title">相关论断</div>
        <p class="prose">这一争鸣下收录 <strong>${clms.length}</strong> 条带原文出处的论断。</p>
        <button class="btn" data-drill-l4="${esc(d.id)}">在“4 观点交锋”中查看全部论断 →</button>`;
    } else if (k === "era") {
      html += `<div class="sec-title">主要史实与变化</div><p class="prose">${esc(d.anchors)}</p>`;
      html += `<div class="sec-title">争议焦点与证据边界</div><p class="prose">${esc(d.boundary)}</p>`;
      const tls = DATA.timeline.filter(t => t.era === d.id);
      const activeCards = DATA.cards.filter(c => (c.eras || []).includes(d.id)).map(c => c.id);
      html += `<div class="sec-title">本时期包含 ${tls.length} 条事件与 ${activeCards.length} 个主要条目</div>` + renderJumpTags(activeCards);
    } else if (k === "domain") {
      html += `<div class="sec-title">板块说明</div><p class="prose">${esc(d.summary)}</p>`;
      const memberIds = [];
      if (d.types.includes("scholar")) [...DATA.scholars].sort((a, b) => b.claim_count - a.claim_count).slice(0, 20).forEach(s => memberIds.push(s.id));
      else if (d.types.includes("genealogy")) DATA.datasets.forEach(ds => memberIds.push(ds.id));
      else DATA.cards.filter(c => d.types.includes(c.type)).forEach(c => memberIds.push(c.id));
      html += `<div class="sec-title">代表条目（点击跳转）</div>` + renderJumpTags(memberIds);
    } else if (k === "timeline") {
      const PREC_ZH = { year: "按年", month: "按月", day: "按日" };
      html += `<div class="sec-title">时间与摘要</div>`;
      html += `<p class="prose" style="color:var(--text-sub);font-size:12.5px;">时间：<strong>${esc(d.display_date || d.date_ns)}</strong>（记录精度：${esc(PREC_ZH[d.precision] || d.precision)}；排序基准：<code>${esc(d.date_ns)}</code>）</p>`;
      html += `<p class="prose">${esc(d.summary)}</p>`;
      html += `<div class="sec-title">相关人物与条目</div>` + renderJumpTags([...d.actors, ...d.cards]);
      html += `<div class="sec-title">相关争鸣</div>` + renderJumpTags(d.debates);
      html += `<div class="sec-title">出处与档案路径（${d.sources.length}）</div>`;
      if (d.sources.length) {
        d.sources.forEach(s => {
          const jumpId = s.ref_id || (s.rn_id && BY_ID.has(s.rn_id) ? s.rn_id : "");
          const jumpLbl = s.ref_id ? "查看论断" : (s.rn_id ? "查看札记" : "");
          html += `<div class="source-loc">
            <span>${esc(s.raw)}</span>
            <span style="display:inline-flex;gap:4px;flex-shrink:0;">
              ${jumpId ? `<button class="copy-btn" data-jump="${esc(jumpId)}">${esc(jumpLbl)}</button>` : ""}
              <button class="copy-btn" data-copy="${esc(s.raw)}">复制出处</button>
            </span>
          </div>`;
        });
      } else {
        html += `<p class="prose" style="color:var(--text-muted)">该事件暂未附外部出处。</p>`;
      }
    } else if (k === "scholar") {
      html += `<div class="sec-title">简介</div><p class="prose">${esc(d.t1)}</p>`;
      if (d.traditions_zh.length) {
        html += `<div class="sec-title">研究取向</div><div class="tag-row">` +
          d.traditions_zh.map(t => `<span class="tag">${esc(t)}</span>`).join("") + `</div>`;
      }
      html += `<div class="sec-title">主要研究主题</div>` + renderJumpTags(d.top_cards);
      html += `<div class="sec-title">参与争鸣</div>` + renderJumpTags(d.debates);
    } else if (k === "claim") {
      html += `<div class="sec-title">主要观点</div><p class="prose">${esc(d.thesis)}</p>`;
      if (d.quote) {
        const qTitle = d.quote_kind === "evidence" ? "经验依据摘录" : "原文摘引";
        html += `<div class="sec-title">${qTitle}</div><div class="quote-box">${esc(d.quote)}</div>`;
      }
      html += `<div class="sec-title">原典页码与文件路径</div>`;
      if (d.pages) html += `<p class="prose" style="color:var(--text-sub);font-size:13px;">页码：<code>${esc(d.pages)}</code></p>`;
      if (d.local_source_path) html += renderSourceBox(d.local_source_path.startsWith("reading-notes/") ? "精读札记" : "原典章节", d.local_source_path);
      html += renderSourceBox("论断文件", d.path);
      html += `<div class="sec-title">所属学者与争鸣</div>` + renderJumpTags([d.scholar, d.debate].filter(Boolean));
      html += `<div class="sec-title">涉及条目</div>` + renderJumpTags(d.targets);
    } else if (k === "genealogy") {
      html += `<div class="sec-title">术语对照</div><p class="prose"><strong>${esc(d.zh)}</strong><br><span style="color:var(--text-sub)">${esc(d.en)}</span></p>`;
      if (d.pitfall) html += `<div class="sec-title">常见误读与辨析</div><div class="warn-box">${esc(d.pitfall)}</div>`;
      html += `<div class="sec-title">对应条目</div>` + renderJumpTags(d.cards);
      html += `<div class="sec-title">相关争鸣</div>` + renderJumpTags(d.debates);
    } else if (k === "dataset") {
      html += `<div class="sec-title">观测范围与统计口径</div>
        <p class="prose"><strong>观测时期：</strong>${esc(d.obs_period || "见表")}<br><strong>文献出版年：</strong>${esc(d.pub_years || "见表")}</p>
        <p class="prose">${esc(d.note)}</p>`;
      html += `<div class="sec-title">相关条目与争鸣</div>` + renderJumpTags([...d.cards, ...d.debates]);
    } else if (k === "reading_note") {
      html += `<div class="sec-title">文献信息</div>
        <p class="prose"><strong>标题：</strong>${esc(d.title)}<br><strong>信源等级：</strong>${esc(d.tier)}级${d.year ? `<br><strong>出版年代：</strong>${esc(d.year)}` : ""}</p>`;
      if (d.scholar) html += `<div class="sec-title">对应学者 / 档案源</div>` + renderJumpTags([d.scholar]);
      html += `<div class="sec-title">本地路径</div>` + renderSourceBox("札记文件", d.path) +
        `<p class="prose" style="color:var(--text-sub);font-size:12.5px;">此处仅显示目录信息；复制路径后可在本地打开完整札记。</p>`;
    }
    return html;
  }

  function shortEvidenceLabel(evId) {
    const e = BY_ID.get(evId);
    if (!e) return evId;
    if (e.kind === "debate") {
      return `争鸣：${e.data.title.split("：")[0]}`;
    }
    if (e.kind === "claim") {
      const sch = BY_ID.get(e.data.scholar);
      const sName = shortScholarName(sch ? sch.data : null) || e.data.scholar;
      const st = e.data.short_title || "";
      const trunc = st.length > 16 ? st.slice(0, 15) + "…" : st;
      return `论断：${sName}(${e.data.year}) ${trunc}`;
    }
    return getTitle(evId);
  }

  function renderRelationsTab(k, d) {
    let html = "";
    if (k === "card") {
      const edges = CARD_EDGES.get(d.id) || [];
      html += `<div class="sec-title">关联关系（${edges.length} 条）</div>`;
      if (!edges.length) return html + `<p class="prose" style="color:var(--text-muted)">暂无直接关联关系。</p>`;
      edges.forEach(({ dir, edge, peer }) => {
        const arrow = dir === "out" ? "→ 指向" : "← 来自";
        const evList = edge.evidence || [];
        const evHtml = evList.length ? `<div class="tag-row" style="margin-top:4px;">` + evList.map(evId =>
          BY_ID.has(evId)
            ? `<span class="tag clickable" data-evjump="${esc(evId)}" title="${esc(evId)}">${esc(shortEvidenceLabel(evId))}</span>`
            : `<span class="tag" data-copy="${esc(evId)}">${esc(evId)}</span>`
        ).join("") + `</div>` : "";
        html += `<div class="rel-card" data-jump="${esc(peer)}">
          <div class="rel-card-hd">
            <span class="rel-type">${arrow} · ${esc(edge.relation_zh)}</span>
            <span class="rel-period">${esc(edge.period)}</span>
          </div>
          <div class="rel-target">${esc(getTitle(peer))}</div>
          <div class="rel-digest">${esc(edge.digest)}</div>
          ${evHtml}
        </div>`;
      });
    } else if (k === "claim") {
      const inc = CLAIM_IN_ATTACKS.get(d.id) || { supports: [], rebuts: [], qualifies: [] };
      const groups = [
        ["本论断支持", d.supports, "#4A7856"],
        ["本论断反驳", d.rebuts, "#A63F33"],
        ["本论断限定", d.qualifies, "#9E7530"],
        ["被以下论断支持", inc.supports, "#4A7856"],
        ["被以下论断反驳", inc.rebuts, "#A63F33"],
        ["被以下论断限定", inc.qualifies, "#9E7530"]
      ];
      let any = false;
      groups.forEach(([title, ids, col]) => {
        if (!ids.length) return;
        any = true;
        html += `<div class="sec-title" style="color:${col}">${title}（${ids.length}）</div>`;
        ids.forEach(tid => {
          const tc = BY_ID.get(tid);
          if (!tc) return;
          if (tc.kind === "scholar") {
            html += `<div class="rel-card" data-jump="${esc(tid)}">
              <div class="rel-card-hd">
                <span class="rel-target" style="margin:0">${esc(tc.data.title)}</span>
                <span class="detail-badge">讨论对象</span>
              </div>
              <div class="rel-digest">${esc(tc.data.t1)}</div>
            </div>`;
            return;
          }
          const sch = BY_ID.get(tc.data.scholar);
          html += `<div class="rel-card" data-jump="${esc(tid)}">
            <div class="rel-card-hd">
              <span class="rel-target" style="margin:0">${esc(sch ? sch.data.title : "")}（${tc.data.year}）</span>
              <span class="tier-pill tier-${tc.data.tier}">${tc.data.tier}级</span>
            </div>
            <div class="rel-digest">${esc(tc.data.short_title)}</div>
          </div>`;
        });
      });
      if (!any) html += `<p class="prose" style="color:var(--text-muted)">该论断暂无关联的支持、反驳或限定记录。</p>`;
    } else {
      const nbs = [...getUniversalNeighbors(d.id)].filter(x => x !== d.id);
      html += `<div class="sec-title">直接关联条目（${nbs.length}）</div>` + renderJumpTags(nbs);
    }
    return html;
  }

  function renderDetailsTab(k, d) {
    let html = "";
    if (k === "card") {
      const tls = [...(CARD_TIMELINE.get(d.id) || [])].sort((a, b) => (a.date_ns || "").localeCompare(b.date_ns || ""));
      const gens = CARD_GENEALOGY.get(d.id) || [];
      const dss = CARD_DATASETS.get(d.id) || [];
      const clms = [...(CARD_CLAIMS.get(d.id) || [])].sort((a, b) => (a.year - b.year) || a.tier.localeCompare(b.tier));

      if (tls.length) {
        const tlKey = `tl:${d.id}`;
        const showAllTl = state.expandedLists.has(tlKey);
        const tlVis = showAllTl ? tls : tls.slice(0, 25);
        html += `<div class="sec-title">相关历史事件（${tls.length}，按时间升序）</div>`;
        tlVis.forEach(t => {
          html += `<div class="rel-card" data-jump="${esc(t.id)}">
            <div class="rel-card-hd"><span class="rel-type">${esc(t.display_date || t.date_ns)}</span><span class="rel-period">L${t.level} · ${t.era}</span></div>
            <div class="rel-target">${esc(t.title)}</div>
            <div class="rel-digest">${esc(t.summary)}</div>
          </div>`;
        });
        if (tls.length > 25) {
          html += `<button class="list-more-btn" data-expand-key="${esc(tlKey)}">${showAllTl ? "收起事件列表" : `展开全部事件（共 ${tls.length} 条）`}</button>`;
        }
      }
      if (gens.length) {
        html += `<div class="sec-title">相关概念谱系（${gens.length}）</div>`;
        gens.forEach(g => {
          html += `<div class="rel-card" data-jump="${esc(g.id)}">
            <div class="rel-target">${esc(g.zh)}</div>
            <div class="rel-digest">${esc(g.pitfall || g.en)}</div>
          </div>`;
        });
      }
      if (dss.length) {
        html += `<div class="sec-title">相关定量数据表（${dss.length}）</div>` + renderJumpTags(dss.map(x => x.id));
      }
      if (clms.length) {
        const clKey = `clm:${d.id}`;
        const showAllClm = state.expandedLists.has(clKey);
        const clmVis = showAllClm ? clms : clms.slice(0, 25);
        html += `<div class="sec-title">相关学者论断（${clms.length}，按年代升序）</div>`;
        clmVis.forEach(cl => {
          const sch = BY_ID.get(cl.scholar);
          html += `<div class="rel-card" data-jump="${esc(cl.id)}">
            <div class="rel-card-hd"><span class="rel-type">${esc(sch ? sch.data.title : "")} (${cl.year})</span><span class="tier-pill tier-${cl.tier}">${cl.tier}级</span></div>
            <div class="rel-digest">${esc(cl.short_title)}</div>
          </div>`;
        });
        if (clms.length > 25) {
          html += `<button class="list-more-btn" data-expand-key="${esc(clKey)}">${showAllClm ? "收起论断列表" : `展开全部论断（共 ${clms.length} 条）`}</button>`;
        }
      }
    } else if (k === "debate") {
      html += `<div class="sec-title">各学派立场对照（${d.positions.length}）</div>`;
      d.positions.forEach(p => {
        html += `<div class="rel-card" style="cursor:default">
          <div class="rel-target">${esc(p.school)}</div>
          <div class="rel-period" style="margin-bottom:4px;">代表：${esc(p.representative)}</div>
          <div class="rel-digest" style="color:var(--text-main);margin-bottom:4px;">${esc(p.summary)}</div>
          <div class="rel-digest">盲区：${esc(p.blindspots)}</div>
          ${p.claims.length ? `<div class="tag-row" style="margin-top:5px;">${p.claims.map(cid => `<span class="tag clickable" data-jump="${esc(cid)}">${esc(getTitle(cid))}</span>`).join("")}</div>` : ""}
        </div>`;
      });
    } else if (k === "era") {
      const tls = [...DATA.timeline.filter(t => t.era === d.id)].sort((a, b) => (a.date_ns || "").localeCompare(b.date_ns || ""));
      html += `<div class="sec-title">本时期事件编年（${tls.length} 条）</div>`;
      tls.forEach(t => {
        html += `<div class="rel-card" data-jump="${esc(t.id)}">
          <div class="rel-card-hd"><span class="rel-type">${esc(t.display_date || t.date_ns)}</span><span class="rel-period">L${t.level}</span></div>
          <div class="rel-target">${esc(t.title)}</div>
          <div class="rel-digest">${esc(t.summary)}</div>
        </div>`;
      });
    } else if (k === "scholar") {
      const allNotes = [...d.reading_notes, ...(d.related_notes || [])];
      if (allNotes.length) {
        html += `<div class="sec-title">精读札记与简报（${allNotes.length} 篇）</div>`;
        allNotes.forEach(rid => {
          const rn = RN_BY_ID.get(rid);
          if (!rn) return;
          html += `<div class="rel-card" data-jump="${esc(rn.id)}">
            <div class="rel-card-hd"><span class="rel-type">${esc(rn.year || "综合")}</span><span class="tier-pill tier-${rn.tier}">${esc(rn.tier)}级</span></div>
            <div class="rel-target">${esc(rn.title)}</div>
            <div class="source-loc" style="margin:4px 0 0 0;">
              <span>${esc(rn.path)}</span>
              <button class="copy-btn" data-copy="${esc(rn.path)}">复制路径</button>
            </div>
          </div>`;
        });
      }
      if (d.claims.length || !(d.related_claims && d.related_claims.length)) {
        html += `<div class="sec-title">名下论断（${d.claims.length} 条）</div>`;
        d.claims.forEach(cid => {
          const cl = BY_ID.get(cid);
          if (!cl) return;
          html += `<div class="rel-card" data-jump="${esc(cid)}">
            <div class="rel-card-hd"><span class="rel-type">${cl.data.year} · ${esc(cl.data.work)}</span><span class="tier-pill tier-${cl.data.tier}">${cl.data.tier}级</span></div>
            <div class="rel-target">${esc(cl.data.short_title)}</div>
            <div class="rel-digest">${esc(cl.data.thesis.slice(0, 140))}…</div>
          </div>`;
        });
      }
      if (d.related_claims && d.related_claims.length) {
        html += `<div class="sec-title">合著与关联论断（${d.related_claims.length} 条）</div>`;
        d.related_claims.forEach(cid => {
          const cl = BY_ID.get(cid);
          if (!cl) return;
          html += `<div class="rel-card" data-jump="${esc(cid)}">
            <div class="rel-card-hd"><span class="rel-type">${cl.data.year} · ${esc(cl.data.work)}</span><span class="tier-pill tier-${cl.data.tier}">${cl.data.tier}级</span></div>
            <div class="rel-target">${esc(cl.data.short_title)}</div>
            <div class="rel-digest">${esc(cl.data.thesis.slice(0, 140))}…</div>
          </div>`;
        });
      }
    } else if (k === "genealogy") {
      if (d.drift_items && d.drift_items.length) {
        html += `<div class="sec-title">不同时期 / 立场下的语义演变</div>
          <div class="mini-table-wrap"><table class="mini-table">
            <thead><tr><th>语境 / 立场</th><th>语义界定</th></tr></thead>
            <tbody>` +
              d.drift_items.map(it => `<tr><td><strong>${esc(it.label)}</strong></td><td>${esc(it.body)}</td></tr>`).join("") +
            `</tbody>
          </table></div>`;
      } else {
        html += `<p class="prose" style="color:var(--text-muted)">概览中已列出本词条的基本释义与关联条目。</p>`;
      }
    } else if (k === "dataset") {
      d.subtables.forEach(st => {
        if (st.subtitle) html += `<div class="sec-title">${esc(st.subtitle)}</div>`;
        html += `<div class="mini-table-wrap"><table class="mini-table"><thead><tr>` +
          st.headers.map(h => `<th>${esc(h)}</th>`).join("") + `</tr></thead><tbody>` +
          st.rows.map(r => `<tr>` + r.map(cell => `<td>${esc(cell)}</td>`).join("") + `</tr>`).join("") +
          `</tbody></table></div>`;
      });
    } else {
      html += renderOverviewTab(k, d);
    }
    return html;
  }

  // -------------------------------------------------------------------------
  // Left Directory Drawer
  // -------------------------------------------------------------------------
  function buildIndexDrawer() {
    const groups = [
      { title: "历史分期（含 1663–1750 前史）", items: DATA.eras.map(e => ({ id: e.id, name: `${e.id} · ${e.title}`, meta: e.span })), open: true },
      { title: "学术争鸣（5 主干 + 1 专题）", items: DATA.debates.map(d => ({ id: d.id, name: d.title.split("：")[0], meta: d.era })), open: true },
      { title: "概念与理论模型", items: DATA.cards.filter(c => cardGroup(c.type) === "concept").map(c => ({ id: c.id, name: c.title, meta: c.type_zh })) },
      { title: "历史事件与比较案例", items: DATA.cards.filter(c => cardGroup(c.type) === "eventcase").map(c => ({ id: c.id, name: c.title, meta: String(c.start_year || "") })) },
      { title: "人物·组织·机构·地区", items: DATA.cards.filter(c => cardGroup(c.type) === "actor").map(c => ({ id: c.id, name: c.title, meta: c.type_zh })) },
      { title: "法律与政策", items: DATA.cards.filter(c => cardGroup(c.type) === "policy").map(c => ({ id: c.id, name: c.title, meta: String(c.start_year || "") })) },
      { title: "编年事件索引", items: DATA.timeline.map(t => ({ id: t.id, name: t.title, meta: t.display_date || t.date_ns })) },
      { title: "学者与档案源", items: [...DATA.scholars].sort((a, b) => b.claim_count - a.claim_count).map(s => ({ id: s.id, name: s.title, meta: `${s.claim_count} 论断` })) },
      { title: "精读札记与外网简报", items: DATA.reading_notes.map(r => ({ id: r.id, name: r.title, meta: `${r.tier}·${r.year || ""}` })) },
      { title: "概念谱系词条", items: DATA.genealogy.map(g => ({ id: g.id, name: g.zh, meta: `#${g.num}` })) },
      { title: "定量数据表", items: DATA.datasets.map(ds => ({ id: ds.id, name: ds.title, meta: `${ds.row_count} 行` })) },
      { title: "学者论断索引", items: DATA.claims.map(cl => {
        const sch = BY_ID.get(cl.scholar);
        return { id: cl.id, name: `${sch ? sch.data.title : ""}: ${cl.short_title}`, meta: `${cl.tier}·${cl.year}` };
      }) }
    ];

    indexBody.innerHTML = groups.map(g => `
      <div class="cat-block ${g.open ? "open" : ""}">
        <div class="cat-hd" tabindex="0" role="button" aria-expanded="${g.open ? "true" : "false"}"><span>${esc(g.title)}</span><span class="cat-cnt">${g.items.length}</span></div>
        <div class="cat-list">
          ${g.items.map(it => `<div class="cat-item" tabindex="0" role="button" data-id="${esc(it.id)}">
            <span class="cat-item-name">${esc(it.name)}</span>
            <span class="cat-item-meta">${esc(it.meta)}</span>
          </div>`).join("")}
        </div>
      </div>`).join("");

    indexBody.querySelectorAll(".cat-hd").forEach(hd => {
      const toggle = () => {
        const open = hd.parentElement.classList.toggle("open");
        hd.setAttribute("aria-expanded", open ? "true" : "false");
      };
      hd.onclick = toggle;
      hd.onkeydown = (ev) => { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); toggle(); } };
    });
    indexBody.querySelectorAll(".cat-item").forEach(it => {
      it.onclick = () => jumpToNode(it.dataset.id);
      it.onkeydown = (ev) => { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); jumpToNode(it.dataset.id); } };
    });
  }

  // -------------------------------------------------------------------------
  // Ranked Global Search (incl. Reading Notes)
  // -------------------------------------------------------------------------
  const SEARCH_CORPUS = [];
  DATA.eras.forEach(e => SEARCH_CORPUS.push({
    id: e.id, group: "分期", rankBias: 30, title: `${e.id} · ${e.title}`,
    aliases: e.id, sub: e.span, hay: `${e.id} ${e.title} ${e.span} ${e.anchors}`.toLowerCase()
  }));
  DATA.debates.forEach(d => SEARCH_CORPUS.push({
    id: d.id, group: "争鸣", rankBias: 30, title: d.title,
    aliases: d.id, sub: d.era, hay: `${d.id} ${d.title} ${d.t1}`.toLowerCase()
  }));
  DATA.cards.forEach(c => SEARCH_CORPUS.push({
    id: c.id, group: c.type_zh, rankBias: 25, title: c.title,
    aliases: `${c.en || ""} ${(c.aliases || []).join(" ")}`.toLowerCase(),
    sub: c.en || c.t1, hay: `${c.id} ${c.title} ${c.en} ${(c.aliases || []).join(" ")} ${c.t1}`.toLowerCase()
  }));
  DATA.scholars.forEach(s => SEARCH_CORPUS.push({
    id: s.id, group: "学者", rankBias: 22, title: s.title,
    aliases: `${s.en || ""} ${(s.aliases || []).join(" ")}`.toLowerCase(),
    sub: s.en || s.t1, hay: `${s.id} ${s.title} ${s.en} ${(s.aliases || []).join(" ")} ${s.t1}`.toLowerCase()
  }));
  DATA.timeline.forEach(t => SEARCH_CORPUS.push({
    id: t.id, group: `事件 L${t.level}`, rankBias: 16, title: t.title,
    aliases: t.display_date || t.date_ns, sub: `${t.display_date || t.date_ns} · ${t.summary}`,
    hay: `${t.display_date || ""} ${t.date_ns} ${t.title} ${t.summary}`.toLowerCase()
  }));
  DATA.reading_notes.forEach(rn => {
    const sName = rn.scholar && BY_ID.has(rn.scholar) ? BY_ID.get(rn.scholar).data.title : "";
    SEARCH_CORPUS.push({
      id: rn.id, group: rn.kind === "web-brief" ? "简报" : "札记", rankBias: 18, title: rn.title,
      aliases: `${rn.id} ${sName}`.toLowerCase(),
      sub: `${sName ? sName + " · " : ""}${rn.year || ""} · ${rn.path}`,
      hay: `${rn.id} ${rn.title} ${sName} ${rn.year || ""} ${rn.path}`.toLowerCase()
    });
  });
  DATA.genealogy.forEach(g => SEARCH_CORPUS.push({
    id: g.id, group: "概念谱系", rankBias: 20, title: g.zh,
    aliases: (g.en || "").toLowerCase(), sub: g.en, hay: `${g.id} ${g.zh} ${g.en} ${g.pitfall}`.toLowerCase()
  }));
  DATA.datasets.forEach(ds => SEARCH_CORPUS.push({
    id: ds.id, group: "定量数据", rankBias: 18, title: ds.title,
    aliases: (ds.obs_period || "").toLowerCase(), sub: `观测 ${ds.obs_period || ""} · ${ds.note}`,
    hay: `${ds.title} ${ds.obs_period || ""} ${ds.pub_years || ""} ${ds.note}`.toLowerCase()
  }));
  DATA.claims.forEach(cl => {
    const sch = BY_ID.get(cl.scholar);
    const sName = sch ? sch.data.title : "";
    SEARCH_CORPUS.push({
      id: cl.id, group: `${cl.tier}级论断`, rankBias: 10,
      title: `${sName}(${cl.year})：${cl.short_title}`,
      aliases: `${cl.short_title} ${sName}`.toLowerCase(),
      sub: cl.work, hay: `${cl.id} ${sName} ${cl.short_title} ${cl.work} ${cl.thesis}`.toLowerCase()
    });
  });

  function scoreSearchItem(item, q) {
    const tokens = q.split(/\s+/).filter(Boolean);
    if (!tokens.length || !tokens.every(t => item.hay.includes(t))) return 0;
    const tLow = item.title.toLowerCase();
    const idLow = item.id.toLowerCase();
    const aLow = item.aliases || "";
    let sc = item.rankBias || 0;
    if (tLow === q || idLow === q) sc += 220;
    else if (tLow.startsWith(q)) sc += 140;
    else if (tLow.includes(q)) sc += 80;
    else if (tokens.every(t => tLow.includes(t))) sc += 45;
    if (aLow.includes(q)) sc += 65;
    else if (tokens.every(t => aLow.includes(t))) sc += 20;
    if ((item.sub || "").toLowerCase().includes(q)) sc += 25;
    return sc + 5;
  }

  function updateSearch() {
    const q = searchInput.value.trim().toLowerCase();
    if (!q) { searchDropdown.classList.remove("open"); return; }
    const scored = [];
    for (let i = 0; i < SEARCH_CORPUS.length; i++) {
      const s = scoreSearchItem(SEARCH_CORPUS[i], q);
      if (s > 0) scored.push({ item: SEARCH_CORPUS[i], score: s });
    }
    scored.sort((a, b) => b.score - a.score);
    const hits = scored.slice(0, 40).map(x => x.item);
    if (!hits.length) {
      searchDropdown.innerHTML = `<div class="search-item"><div class="search-item-sub">没有找到匹配条目</div></div>`;
      searchDropdown.classList.add("open");
      return;
    }
    searchDropdown.innerHTML = hits.map(h => `
      <div class="search-item" data-id="${esc(h.id)}">
        <div class="search-item-top">
          <span class="search-item-title">${esc(h.title)}</span>
          <span class="search-item-tag">${esc(h.group)}</span>
        </div>
        <div class="search-item-sub">${esc(h.sub)}</div>
      </div>`).join("");
    searchDropdown.classList.add("open");
    searchDropdown.querySelectorAll(".search-item[data-id]").forEach(el => {
      el.onclick = () => {
        searchDropdown.classList.remove("open");
        jumpToNode(el.dataset.id);
      };
    });
  }

  searchInput.addEventListener("input", updateSearch);
  searchInput.addEventListener("focus", () => { if (searchInput.value.trim()) updateSearch(); });
  document.addEventListener("click", (ev) => {
    if (!ev.target.closest(".search-wrap")) searchDropdown.classList.remove("open");
  });

  // -------------------------------------------------------------------------
  // Top Buttons, Detail Tabs & Keyboard Shortcuts
  // -------------------------------------------------------------------------
  document.querySelectorAll(".level-tab").forEach(btn => {
    btn.onclick = () => {
      state.focusNodeId = null;
      setLevel(Number(btn.dataset.level));
    };
  });

  detailTabs.querySelectorAll(".detail-tab").forEach(btn => {
    btn.onclick = () => {
      state.detailTab = btn.dataset.tab;
      detailTabs.querySelectorAll(".detail-tab").forEach(t => t.classList.toggle("active", t === btn));
      if (state.selectedId && BY_ID.has(state.selectedId)) renderDetailBody(BY_ID.get(state.selectedId));
    };
  });

  document.getElementById("btnIndex").onclick = () => {
    const willOpen = leftDrawer.classList.contains("collapsed");
    if (willOpen && window.innerWidth <= 960) {
      rightDrawer.classList.add("collapsed");
      state.selectedId = null;
    }
    leftDrawer.classList.toggle("collapsed");
    document.getElementById("btnIndex").classList.toggle("active", !leftDrawer.classList.contains("collapsed"));
    setTimeout(() => { resizeCanvas(); }, 20);
  };
  document.getElementById("btnCloseIndex").onclick = () => {
    leftDrawer.classList.add("collapsed");
    document.getElementById("btnIndex").classList.remove("active");
    setTimeout(() => { resizeCanvas(); }, 20);
  };
  document.getElementById("btnReset").onclick = () => {
    state.focusNodeId = null;
    state.eraFilter = null;
    state.navHistory = [];
    buildGraph();
  };
  document.getElementById("btnFit").onclick = fitView;
  document.getElementById("btnZoomIn").onclick = () => {
    const rect = canvasWrap.getBoundingClientRect();
    const cx = rect.width / 2, cy = rect.height / 2;
    const wx = (cx - state.cam.x) / state.cam.scale, wy = (cy - state.cam.y) / state.cam.scale;
    state.cam.scale = Math.min(3.5, state.cam.scale * 1.25);
    state.cam.x = cx - wx * state.cam.scale;
    state.cam.y = cy - wy * state.cam.scale;
    requestRender();
  };
  document.getElementById("btnZoomOut").onclick = () => {
    const rect = canvasWrap.getBoundingClientRect();
    const cx = rect.width / 2, cy = rect.height / 2;
    const wx = (cx - state.cam.x) / state.cam.scale, wy = (cy - state.cam.y) / state.cam.scale;
    state.cam.scale = Math.max(0.15, state.cam.scale * 0.8);
    state.cam.x = cx - wx * state.cam.scale;
    state.cam.y = cy - wy * state.cam.scale;
    requestRender();
  };
  document.getElementById("btnExport").onclick = () => {
    const a = document.createElement("a");
    a.download = `luddite-knowledge-graph-L${state.level}.png`;
    a.href = canvas.toDataURL("image/png");
    a.click();
  };

  window.addEventListener("keydown", (ev) => {
    if (document.activeElement === searchInput) {
      if (ev.key === "Escape") { searchInput.blur(); searchDropdown.classList.remove("open"); }
      return;
    }
    if (ev.key === "/") { ev.preventDefault(); searchInput.focus(); }
    else if (["1", "2", "3", "4"].includes(ev.key)) { state.focusNodeId = null; setLevel(Number(ev.key)); }
    else if (ev.key === "0") fitView();
    else if (ev.key === "Escape") {
      if (state.focusNodeId) { state.focusNodeId = null; buildGraph(); }
      else { rightDrawer.classList.add("collapsed"); state.selectedId = null; requestRender(); }
    }
  });

  window.addEventListener("resize", () => { resizeCanvas(); });

  // -------------------------------------------------------------------------
  // Init
  // -------------------------------------------------------------------------
  resizeCanvas();
  buildIndexDrawer();
  setLevel(1);
  requestRender();
})();
</script>
</body>
</html>
"""


def main() -> int:
    payload, stats = build_payload()
    json_str = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html_out = HTML_TEMPLATE.replace("__KB_GRAPH_DATA__", json_str)
    OUT_HTML.write_text(html_out, encoding="utf-8")

    print("=== Knowledge Graph Built ===")
    for k, v in stats.items():
        print(f"  {k:24s}: {v}")
    size_kb = OUT_HTML.stat().st_size / 1024
    print(f"  output_file             : {OUT_HTML} ({size_kb:.1f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
