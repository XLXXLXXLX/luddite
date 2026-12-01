---
id: SCH-goel-steenhoek-hu-microsoft
type: scholar
title: 阿卡什·戈埃尔、本杰明·斯廷胡克与胡宇（微软 Delta Residue Attribution 与编码智能体过度编辑研究团队）
names:
  en: Aakash Goel, Benjamin Steenhoek & Yu Hu (Microsoft Delta Residue Attribution & Agent Over-Editing Team)
  aliases: ["Aakash Goel", "Benjamin Steenhoek", "Yu Hu", "Microsoft DRA Over-Editing Team"]
tradition: ["quantitative-cliometric", "sts-technopolitics", "marxist-labor-process"]
updated_at: "2026-12-01"
---

## [T1] 60秒定性微摘要
微软软件工程实证团队。2026年提出增量残余归因法（DRA），回放18个模型在SWE-bench与DeepSWE上的7,660条Copilot CLI轨迹，证实智能体补丁行数达人类2.33倍，平均11%代码单元纯属冗余且其中89%暗中改变行为，且长任务上代码必要性与解决率显著负相关（ρ=-0.59）。

## [T2] 核心方法论、代表作与学术坐标
- **代表著作**：
  - Aakash Goel, Benjamin Steenhoek & Yu Hu, *"How Much Do Coding Agents Over-Edit, and Why? An Empirical Study of Unneeded Edits in Repository-Level Agent Patches"* (Microsoft Research, Nov 2026, `arXiv:2611.34875v1`；本地切片：`sources/articles/goel_2026_coding_agents_over_edit/ch00_introduction.md#L1-L51`, `ch04_results.md#L1-L120`)。
- **核心贡献**：
  1. **增量残余归因法（Delta Residue Attribution, DRA）与 `7,660` 条轨迹实证**：将最终补丁的每个代码块（unit）溯源至写入它的轨迹步骤，逐一回滚并重跑测试集以判定代码必要性（涵盖 `6,728` 个 SWE-bench Verified 补丁的 `30,265` 个单元与 `932` 个 DeepSWE 补丁的 `26,209` 个单元，对照 `470` 与 `103` 个人类开发者补丁）。
  2. **补丁膨胀解剖（`2.33x`）、`89%` 行为篡改型冗余与“刷榜解决率 vs 代码必要性”负相关悖论**：中位模型改动行数为人类补丁的 **`2.33 倍`**（SWE-bench 额外编辑中 `61%` 为测试、`21%` 代码、`13%` 文档；而在功能开发型 DeepSWE 中 **`58%` 额外编辑为代码**）；智能体补丁中平均 **`11%` 的代码单元是不必要的，且其中 `89%` 会改变程序行为**；在增强测试神谕 `O+` 下智能体代码必要性较人类低 `-4.5` 个百分点，且在 DeepSWE 上**模型解决率（resolve rate）与代码必要性呈显著负相关（Spearman $ho = -0.59, p = 0.01$）**。
- **关联论断卡**：
  - `CLM-goel-steenhoek-hu-2026-dra-7660-trajectories-2-33x-patch-size-and-negative-resolve-correlation`
