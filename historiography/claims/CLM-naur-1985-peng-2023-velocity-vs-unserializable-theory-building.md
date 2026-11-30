---
id: CLM-naur-1985-peng-2023-velocity-vs-unserializable-theory-building
type: claim
title: "Naur (1985) 与 Peng 等 (2023) 的范式对撞：单任务 55.8% 编码提速假象 vs 不可序列化为文档的“活体理论建构”与程序死亡"
scholar: SCH-naur-peter
work: "Programming as Theory Building (1985) / The Impact of AI on Developer Productivity: Evidence from GitHub Copilot (2023)"
year: 1985
debate: DEB-software-engineering-labor-process-and-ai-coding
stance: Cognitive_Debt_And_Comprehension_Erosion
confidence: High
local_source_path: "sources/articles/naur_1985_programming_as_theory_building/ch00_pages_1-9.md#L1-L320"
targets_cards:
  - CON-vibe-coding-and-agentic-verification-tax
  - CON-software-routinization-and-structured-programming
  - EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
supports:
  - CLM-naur-1985-programming-as-theory-building-and-program-death
  - CLM-peng-2023-copilot-rct-sandbox-speedup-and-heterogeneity
updated_at: "2026-12-01"
---

> **[T1]** Peng 等 (2023) 以 95 名外包者单次编写 JS HTTP 服务器测得 Copilot 提速 55.8%；但 Naur (1985) 早已论证：编程本质是在人脑中建构不可序列化为源码或文档的“活体理论”，脱离理论持有团队的代码改动必致程序结构性死亡。

## 1. 核心论断与定量证据 (Core Claim & Quantitative Evidence)
- **Peng et al. (2023) 的外包单次绿地任务 `55.8%` 提速实验及其方法论局限**：Peng, Kalliamvakou, Cihon 与 Demirer (`sources/articles/peng_2023_impact_of_ai_developer_productivity_copilot/ch00_pages_1-19.md#L1-L180`) 于 2022 年 5–6 月招募 **`95` 名 Upwork 自由职业程序员**，随机分组在 GitHub Classroom 中用 JavaScript 编写一个标准的绿地 HTTP 服务器：实验组完成率 `78.3%`（对照组 `70.4%`，`p = 0.38`），**实验组平均耗时 `71.17` 分钟，比对照组的 `160.89` 分钟缩短 `55.8%`**（`95% CI [21%, 89%]`, `p = 0.0017`），且低经验、低时薪、每日长工时与年长受试者的短期提速幅度更大，受试者自报愿为 Copilot 支付每月 `$27.25`。然而该实验完全规避了既有系统的长期维护、理论传承与架构演进。
- **Naur (1985) 基于 Gilbert Ryle 的“编程即理论建构（Theory Building）”铁律**：图灵奖得主 Peter Naur 在 1984 年 8 月 28 日 Euromicro 主题演讲及 1985 年论文 (`sources/articles/naur_1985_programming_as_theory_building/ch00_pages_1-9.md#L1-L320`) 中援引哲学家 Gilbert Ryle *The Concept of Mind* (1949) 指出，软件开发的核心产物不是源代码文本或文档，而是程序员头脑中持有的**关于现实世界领域与程序内部机制如何映射的“活体理论（Theory）”**。
- **理论的不可序列化性与“程序死亡（Program Death）”**：Naur 证明，真正的程序理论包含回答“为何如此设计”与“新需求应如何无缝嵌入既有结构”的隐性洞察，**在认识论上无法被完整序列化为源码注释、规格说明或外部文档**；一旦掌握该理论的程序员团队解散，即便源码与文档 100% 完好，该程序在认知上也已经**“死亡（dead）”**——后续没有内化该理论的修改者（或今日脱离人类心智理论的 AI 智能体）只能像打补丁一样破坏系统架构一致性，加速软件腐化。

## 2. 文献溯源与知识图谱定位 (Provenance & Graph Positioning)
- **原典定位**：`sources/articles/naur_1985_programming_as_theory_building/ch00_pages_1-9.md#L1-L320` 与 `sources/articles/peng_2023_impact_of_ai_developer_productivity_copilot/ch00_pages_1-19.md#L1-L180`。
- **史学增量**：将 `DEB-generative-ai-coding-comprehension-vs-velocity` 正反双方奠基文献直接锚定对撞，揭示短期单任务吞吐量指标（`+55.8%`）与长期软件生命力（Theory Building）之间的认识论断裂。
