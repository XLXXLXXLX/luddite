---
id: CLM-rahman-shihab-2026-88-spec-curve-devin-cluster-null-and-87-7pct-human-maintenance
type: claim
title: "Rahman & Shihab 等 (2026) 88 规格生存曲线论 Devin 自主代码按仓库聚类后零显著差异及人类承担 87.7% 合并后修改提交"
scholar: SCH-rahman-begoug-shihab
work: "Revisiting the Survival of Agent-Attributed Code: How Measurement Choices Decide the Verdict (2026)"
year: 2026
debate: DEB-software-engineering-labor-process-and-ai-coding
stance: Cognitive_Debt_And_Comprehension_Erosion
confidence: High
local_source_path: "sources/articles/rahman_shihab_2026_survival_agent_attributed_code/ch00_abstract.md#L12-L28"
targets_cards:
  - EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
  - CON-vibe-coding-and-agentic-verification-tax
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
supports:
  - CLM-shen-2026-claude55-reviewer-effort-false-success-and-fix-recall
updated_at: "2026-12-01"
---

> **[T1]** Rahman 与 Shihab 等 (2026) 对 215 个仓库 2,802 个 PR 的 854,139 行代码构建 88 规格生存曲线：按仓库聚类标准误后 Devin 代码“更快被改”从 15/22 骤降至 3/22（仓库内 0/22 显著），且人类开发者承担了智能体代码合并后 87.7% 的修改提交。

## 1. 核心论断与定量证据 (Core Claim & Quantitative Evidence)
- **`854,139` 行智能体代码与 `88` 规格生存曲线（Specification Curve）**：Rahman, Begoug 与 Shihab (`sources/articles/rahman_shihab_2026_survival_agent_attributed_code/ch00_abstract.md#L12-L28`, `ch10_10_synthesis_the_specification_curve_and.md#L43-L120`) 在 AIDev 数据集 **`215` 个开源仓库、`2,802` 个已合并 PR 新增的 `854,139` 行代码**上变换 9 项度量选择，构建了 **`88` 个生存分析规格**。
- **Devin 全自主代码“更快被修改”的伪相关性与仓库内零差异（`0/22`）**：跨仓库比较时，若将每行代码视为独立观测（model-based），`22` 个规格中有 **`15` 个**报告全自主智能体 **Devin** 代码比人类代码更快被修改；但一旦采用**按仓库聚类标准误（clustered by repository）**，仅 **`3/22`**（全 44 个跨仓库/仓库内规格中 `1` 个留存更长、`40` 个无差异、`3` 个更快修改）达到统计显著，不高于随机置换标签（permuted labels）的噪声水平；**在同一仓库内部对比（within-repository）中，`22/22` 个规格均未检测到任何生存期差异（中位 `HR = 0.91`）**（`ch00#L19-L23`, `ch10#L51-L119`）。
- **关键词规则失灵（$\kappa = 0.38$ vs LLM $\kappa = 0.69–0.72$）与人类开发者承担 `87.7%` 合并后维护重担**：传统关键词分类器与人类标注的一致性仅 **$\kappa = 0.38$**（错误夸大智能体纠错修改占比 `46.9% vs 33.4%`），而 LLM 分类器达 **$\kappa = 0.69–0.72$**；在 `618` 个标注提交中，智能体修改更多为预防性（`16.7% vs 8.2%`）而非完善性（`13.3% vs 26.7%`, $p = 0.040$）（`ch10#L9-L23`）。最关键的劳动分工事实是：**在所有统计单位、时间窗口与识别规则下，人类开发者承担了智能体归属代码合并后 `87.7%` 的修改提交**（复现 Sawada 等的设计为 `88.2%`；合并后 30 天内全部跟进 PR 中智能体仅占 Devin 的 `25.5%`、人类监督智能体的 `13.3%`，`ch10#L25-L41`）。重跑 5 项已发表研究证实每一项仅改变单一路径选择即可翻转其核心结论。

## 2. 文献溯源与知识图谱定位 (Provenance & Graph Positioning)
- **原典定位**：`sources/articles/rahman_shihab_2026_survival_agent_attributed_code/ch00_abstract.md#L12-L28` 与 `ch10_10_synthesis_the_specification_curve_and.md#L9-L119`。
- **史学增量**：以 `854,139` 行代码的规格曲线与 `87.7%` 人类后续维护占比，证明“自主智能体包办代码全生命周期”是统计未聚类伪影，实质维护重担仍高度转嫁给人类开发者。
