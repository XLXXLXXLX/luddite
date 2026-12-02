---
id: CLM-dao-2026-33707-agent-prs-two-regime-ghosting-and-auc-096-circuit-breaker
title: Dao 等 (2026, MSR '26) 33,707 个智能体 PR 实证：28.3% 瞬时合并 vs 主观反馈下“幽灵弃单”（Codex 弃单率
  10.0%）及 AUC 0.96 创建时断路器
scholar: SCH-dao-rajpal-2026-ai-pr-review-effort-and-validation-deskilling
source_work: Dao Sy Duy Minh et al. (2026), 'Early-Stage Prediction of Review Effort
  in AI-Generated Pull Requests' (MSR '26), pp. 1–5
local_source_path: sources/articles/dao_2026_review_effort_ai_pull_requests/ch02_2_methodology.md
source_locator: ch00_abstract#L51-L68, ch02_2_methodology#L31-L137
source_tier: A
claim_type: empirical-quantitative
supports_debates:
- DEB-software-engineering-labor-process-and-ai-coding
- DEB-automation-productivity-bandwagon
related_cards:
- CON-vibe-coding-and-agentic-verification-tax
- EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
- CON-software-routinization-and-structured-programming
created_at: '2026-12-02'
---

## [T1] 原子论断一句话核心（≤150字）
Dao等(2026)分析33,707个智能体PR揭示28.3%瞬时合并与反馈后幽灵弃单(Codex达10.0%)的双峰分布，构建创建时断路器(AUC 0.96)以20%预算拦截69%高耗PR。

## [T2] 论证逻辑、量化支点与史学坐标
- **核心论断与数据矩阵**：
  1. **33,707 个智能体 PR 的双峰分布（Two-Regime Reality）与“幽灵弃单（True Ghosting）”**（`sources/articles/dao_2026_review_effort_ai_pull_requests/ch00_abstract.md#L51-L68`, `ch02_2_methodology.md#L33-L89`）：
     - 基于 AIDev v1.0 数据集 `2,807` 个高星仓库（`>100` stars）的 **`33,707` 个生成式智能体 PR**（人工抽检精度 `94%`），发现 **`28.3%` 的 PR 零评论瞬时合并**，但一旦遭遇人类主观审查反馈（`2,364` 个被拒且收到人类反馈的 PR），智能体频繁在反馈后逾 **14 天无任何后续提交**而弃单（全样本严格幽灵弃单率 `3.8%`），给开源维护者造成隐形“注意力税（attention tax）”。
     - **表 2 四大编码智能体规模、瞬时合并率与反馈后弃单率**（`ch02_2_methodology.md#L68-L89`）：
       - **OpenAI Codex**（`21,799` PRs）：瞬时合并 **`42.9%`**，反馈后幽灵弃单率 **`10.0%`**；
       - **Claude 3.5**（`523` PRs）：瞬时合并 **`2.9%`**，反馈后幽灵弃单率 **`3.1%`**；
       - **Devin**（`4,827` PRs）：瞬时合并 **`1.0%`**，反馈后幽灵弃单率 **`0.9%`**；
       - **GitHub Copilot**（`5,017` PRs）：瞬时合并 **`0.1%`**，反馈后幽灵弃单率 **`2.3%`**。
  2. **创建时刻（`T0`）断路器模型（Circuit Breaker）与结构足迹压倒语义文本**（`ch02_2_methodology.md#L37-L49, #L94-L137`）：
     - 利用 PR 创建时刻的 35 项静态复杂度、意图（含 `91%` 精度正则提取的 `has_plan` 标志）与上下文特征预测前 20% 高审查成本 PR（排除机器人评论后标签一致性达 **`99%`**）；
     - LightGBM 在时序划分上达到 **`AUC 0.9571`（摘要记 `0.96`，`PR-AUC 0.8812`）**，在跨仓库隔离划分（Repo-Disjoint）上达到 **`AUC 0.8345`**，大幅超越 `CodeBERT` 文本描述基线（**`AUC 0.52`**）与纯代码体积基线（跨仓 **`0.65`**），使维护者在仅投入 **`20%` 审查预算**时即可拦截 **`69%` 的高工作量智能体 PR**。

## [T3] 原始文献段落与行号引证
- **原文直引**：
  > "Analyzing 33,707 agent-authored PRs, we uncover a stark two-regime reality: agents excel at narrow automation (28.3% of PRs merge instantly), but frequently fail at iterative refinement, leading to 'ghosting' (abandonment) when faced with subjective feedback. This creates a hidden 'attention tax' on maintainers... At a 20% review budget, this approach captures 69% of the high-effort PRs." (`ch00_abstract.md#L55-L67`)
  > "Table 2: Per-Agent Statistics: Codex (21,799 PRs, Instant 42.9%, Ghosting 10.0%), Claude 3.5 (523 PRs, Instant 2.9%, Ghosting 3.1%), Devin (4,827 PRs, Instant 1.0%, Ghosting 0.9%), GitHub Copilot (5,017 PRs, Instant 0.1%, Ghosting 2.3%)." (`ch02_2_methodology.md#L68-L89`)
