---
id: CLM-brooks-1995-forsgren-2018-accidental-under-half-90pct-threshold-and-queue-utilization-infinity
type: claim
title: "Brooks (1995) 与 Forsgren 等 (2018) 论软件次要表征工作 <=50% 封死 10 倍银弹上限及排队论 100% 利用率导致前置时间趋近无穷大"
scholar: SCH-greenbaum-brooks-forsgren
work: "The Mythical Man-Month 20th Anniversary Edition (1995) & Accelerate (2018)"
year: 1995
debate: DEB-software-engineering-labor-process-and-ai-coding
stance: Cognitive_Debt_And_Comprehension_Erosion
confidence: High
local_source_path: "sources/monographs/brooks_1995_mythical_man_month/ch04_pages_101_125.md#L26-L108"
targets_cards:
  - CON-software-routinization-and-structured-programming
  - CON-vibe-coding-and-agentic-verification-tax
  - EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
supports:
  - CLM-brooks-1995-brooks-law-conceptual-integrity-and-no-silver-bullet
  - CLM-forsgren-2018-dora-four-keys-batch-size-and-generative-culture
updated_at: "2026-12-01"
---

> **[T1]** Brooks (1995) 证明：现代软件中次要表征工作已降至总工作量 1/2 以下（远低于 9/10 阈值），故即便将编码实现耗时压至零也绝无可能带来 10 倍生产率跃升；Forsgren 等 (2018) 则依排队论证明人员利用率趋近 100% 时交付前置时间将趋于无穷大。

## 1. 核心论断与定量证据 (Core Claim & Quantitative Evidence)
- **Brooks (1995)“次要表征 `<=50%` vs `9/10` 数量级阈值”的算术反证法**：在《人月神话》20 周年纪念版第 17 章（`sources/monographs/brooks_1995_mythical_man_month/ch04_pages_101_125.md#L26-L108`）中，Brooks 严格区分了亚里士多德意义上的**“本质（essence）”**（在心智中建构概念结构，面临**复杂性、一致性、可变性、不可见性**四大固有困难）与**“次要/偶性（accident）”**（将其编码实现于具体媒介的表征过程，`#L47-L94`）。Brooks 指出：**在现代软件工程中，次要/表征性工作占比已降至总工作量的 `1/2（50%）` 或更低（没有任何公开或私下研究者敢断言其达到 `9/10`）；根据简单算术，若次要工作占比低于 `9/10（90%）`，即便靠魔法将其耗时压缩为零，也绝对不可能获得数量级（`10 倍`）的软件生产率提升**（`#L72-L80`）。他还引述管理顾问 Lars Sødahl 指出，系统开发中的大量复杂性实为组织机能失调的症状，“用同样复杂的程序去模拟这种现实，只是在保存混乱而非解决问题”（`#L95-L96`）。
- **Forsgren, Humble & Kim (2018) 对代码行数/敏捷速率/高利用率的批判与排队论死锁**：在《加速》第 2 章（`sources/monographs/forsgren_humble_kim_2018_accelerate/ch10_chapter_2.md#L12-L120`）中，作者指出：(1) 以**代码行数（LOC）**考核生产率会诱发本可用 `10` 行或删代码解决的问题被写成 `1,000` 行臃肿代码，推高后续维护成本（`#L18-L20`）；(2) 将**敏捷速率（Velocity）**用作跨团队比较会迫使开发者虚报故事点并拒绝跨组协作（`#L21-L24`）；(3) 将**高利用率（Utilization）**当作生产率代理指标违背了**数学排队论（Queue Theory）：当利用率趋近 `100%` 时，由于彻底丧失吸收计划外工作与变更的冗余容量（slack），交付前置时间（lead time）将呈指数级发散并趋近于无穷大（infinity）**（`#L25`）。这从理论上解释了为何 AI 编码生成局部大量代码（推高代码行数与审查队列利用率至接近 100%）反而会触发系统级交付与稳定性退化。

## 2. 文献溯源与知识图谱定位 (Provenance & Graph Positioning)
- **原典定位**：`sources/monographs/brooks_1995_mythical_man_month/ch04_pages_101_125.md#L26-L108` 与 `sources/monographs/forsgren_humble_kim_2018_accelerate/ch10_chapter_2.md#L12-L120`。
- **史学增量**：为批判“AI 生成代码行数激增 = 软件工程 10 倍提速”提供了 Brooks `9/10` 算术铁律与 DORA 排队论 `100%` 利用率死锁两大经典工程学定理支撑。
