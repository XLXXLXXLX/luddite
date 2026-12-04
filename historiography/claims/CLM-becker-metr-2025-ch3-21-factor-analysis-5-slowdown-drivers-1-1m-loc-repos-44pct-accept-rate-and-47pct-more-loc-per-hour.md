---
id: CLM-becker-metr-2025-ch3-21-factor-analysis-5-slowdown-drivers-1-1m-loc-repos-44pct-accept-rate-and-47pct-more-loc-per-hour
scholar: SCH-becker-joel
local_source_path: "sources/articles/becker_metr_2025_early_2025_ai_oss_productivity/ch03_discussion.md#L7-L158"
entities:
  - CON-vibe-coding-and-agentic-verification-tax
  - EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
debates:
  - DEB-software-engineering-labor-process-and-ai-coding
  - DEB-automation-productivity-bandwagon
---

# CLM-becker-metr-2025-ch3-21-factor-analysis-5-slowdown-drivers-1-1m-loc-repos-44pct-accept-rate-and-47pct-more-loc-per-hour

## [T1] Becker/METR (2025) 第3.3节排查21项因子锁定5大减速驱动：过度乐观（估快24%、事后误判20%）、高熟悉度（5年/1,500次提交）、超110万行大型仓库、低可靠性（接受率<44%、9%时间清代码）及隐性上下文；AI组每小时多产47%代码，同IDE组仍慢24%。
[T1] Becker/METR (2025) 第3.3节排查21项因子锁定5大减速驱动：过度乐观（估快24%、事后误判20%）、高熟悉度（5年/1,500次提交）、超110万行大型仓库、低可靠性（接受率<44%、9%时间清代码）及隐性上下文；AI组每小时多产47%代码，同IDE组仍慢24%。

## [T2] 论断展开与一手引证

### 1. `21` 项因子排查中的 `5` 大实证减速驱动（`ch03_discussion.md#L11-L74`）
- METR 团队系统排查了 `21` 项潜在因子（`5` 项有证据支持、`10` 项混合/不明、`6` 项反证），锁定 `5` 大核心减速机制：（1）对 AI 过度乐观（事前预测提速 **`24%`**，事后仍误判提速 **`20%`**）；（2）高仓库熟悉度（开发者平均 **`5` 年经验、`1,500` 次提交**）；（3）大型复杂仓库（平均 **`10` 年历史、逾 `1,100,000` 行代码**）；（4）低 AI 可靠性（开发者接受率 **`<44%`**、**`9%`** 工作时间耗费在审查与清理 AI 代码）；（5）隐性仓库上下文（AI 无法利用默会架构知识）。

### 2. 排除 `6` 项实验伪影：`+47%` 单位小时代码膨胀、`24%` 同 IDE 减速与前 `30–50` 小时零学习曲线（`#L75-L158`）
- 在 AI 允许组中，开发者每预测小时多写出 **`47%` 代码行**、**`4%`** 时间等待生成；使用同等 IDE 的开发者依然减速 **`24%`**，在 Cursor 前 **`30–50` 小时**使用期内无明显学习提速效应，54 段标注录屏中仅 `3` 起违规作弊。
