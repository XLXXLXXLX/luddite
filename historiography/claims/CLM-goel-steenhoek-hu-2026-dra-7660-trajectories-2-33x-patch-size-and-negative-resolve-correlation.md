---
id: CLM-goel-steenhoek-hu-2026-dra-7660-trajectories-2-33x-patch-size-and-negative-resolve-correlation
type: claim
title: "微软 Goel 等 (2026) 基于 7,660 条轨迹 DRA 归因论智能体补丁行数膨胀 2.33 倍、11% 冗余单元中 89% 篡改行为及解决率与代码必要性负相关（ρ=-0.59）"
scholar: SCH-goel-steenhoek-hu-microsoft
work: "How Much Do Coding Agents Over-Edit, and Why? An Empirical Study of Unneeded Edits in Repository-Level Agent Patches (2026)"
year: 2026
debate: DEB-software-engineering-labor-process-and-ai-coding
stance: Cognitive_Debt_And_Comprehension_Erosion
confidence: High
local_source_path: "sources/articles/goel_2026_coding_agents_over_edit/ch00_introduction.md#L15-L35"
targets_cards:
  - EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
  - CON-vibe-coding-and-agentic-verification-tax
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
supports:
  - CLM-goel-shen-2026-agent-over-editing-and-plausible-wrong-review-effort
  - CLM-rahman-shihab-2026-88-spec-curve-devin-cluster-null-and-87-7pct-human-maintenance
updated_at: "2026-12-01"
---

> **[T1]** 微软 Goel 等 (2026) 用 DRA 回放 18 个模型的 7,660 条 Copilot CLI 轨迹发现：智能体补丁行数是人类的 2.33 倍，平均 11% 代码单元冗余且其中 89% 改变运行行为；在增强神谕 O+ 下智能体代码必要性低于人类 4.5 个百分点，且 DeepSWE 上解决率与代码必要性显著负相关（ρ=-0.59）。

## 1. 核心论断与定量证据 (Core Claim & Quantitative Evidence)
- **增量残余归因法（DRA）与 `7,660` 条跨基准轨迹（`56,474` 个编辑单元）**：Goel、Steenhoek 与 Hu (`sources/articles/goel_2026_coding_agents_over_edit/ch00_introduction.md#L15-L35`, `ch04_results.md#L15-L120`) 提出 **Delta Residue Attribution (DRA)**，对 `18` 个前沿模型在 GitHub Copilot CLI 上解决的 **`6,728` 条 SWE-bench Verified 轨迹（`30,265` 个单元，对照 `470` 个人类补丁）** 与 **`932` 条 DeepSWE 轨迹（`26,209` 个单元，对照 `103` 个人类补丁）** 逐块回滚并重跑测试。
- **补丁膨胀 `2.33 倍`、冗余成分翻转与 `89%` 行为篡改型冗余**：
  1. **体积膨胀与成分翻转**：中位模型修改行数为人类补丁的 **`2.33 倍`**（非测试文件为 `1.09 倍`）；在修 Bug 为主的 SWE-bench Verified 上，额外编辑的 **`61%` 为测试文件（`81.5%` 的补丁改了测试）、`21%` 为业务代码、`13%` 为文档、`5%` 为注释/格式**；而在长周期功能开发基准 DeepSWE 上，**额外编辑的 `58%` 直接是业务代码**（`ch04#L41-L45, #L115-L120`）。
  2. **增强神谕 `O+` 下的劣势翻转（`+2.3pp -> -4.5pp`）与 `89%` 行为篡改**：虽然在薄弱的原始测试 `Otest` 下智能体平均代码必要率 `NPcode` 为 `0.887`（人类 `0.864`，Gemini 3.6/3.7/3.8 Flash 显著劣于人类），但**在增强测试神谕 `O+` 下，智能体相对人类开发者的代码必要性直接从 `+2.3` 个百分点翻转为 `-4.5` 个百分点**（`ch04#L45-L55`）。平均而言，**智能体补丁中 `11%` 的代码单元是不必要的，且其中高达 `89%` 会静默改变程序运行行为**（`ch00#L25-L26`）。
- **排行榜解决率与代码必要性的显著负相关（Spearman $ho = -0.59, p = 0.01$）及事后剪枝局限**：在 DeepSWE 上，**模型解决率（resolve rate）与代码必要性呈显著负相关（$ho = -0.59, p = 0.01$）**，揭示高分模型靠“散弹枪式过度改代码”撞过测试；用可见测试做 DRA 剪枝（召回率 `67%`、准确率 `46%`）会导致 `11%` 已解决补丁崩坏，而让智能体自审 diff 的召回率仅 `36%`（准确率 `66%`）（`ch00#L28-L35`）。

## 2. 文献溯源与知识图谱定位 (Provenance & Graph Positioning)
- **原典定位**：`sources/articles/goel_2026_coding_agents_over_edit/ch00_introduction.md#L15-L35` 与 `ch04_results.md#L15-L120`。
- **史学增量**：为 `SCH-goel-steenhoek-hu-microsoft` 提供了 `7,660` 条轨迹的独立原子论断卡，从机制上解释了为何“能通过 SWE-bench 的智能体补丁有一半会被开源维护者拒合”。
