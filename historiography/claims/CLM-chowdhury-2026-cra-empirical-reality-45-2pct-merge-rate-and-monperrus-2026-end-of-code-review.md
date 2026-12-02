---
id: CLM-chowdhury-2026-cra-empirical-reality-45-2pct-merge-rate-and-monperrus-2026-end-of-code-review
title: Chowdhury 等 (2026, MSR '26) 3,109 个 PR 代码审查智能体实证：纯 CRA 审查合并率仅 45.20%（比纯人类低
  23.17pp）且 12/13 款 CRA 信噪比低于 60%
scholar: SCH-monperrus-gui-chowdhury-agentic-code-review
source_work: 'Kowshik Chowdhury, Dipayan Banik, K M Ferdous & Shazibul Islam Shamim
  (2026), ''From Industry Claims to Empirical Reality: An Empirical Study of Code
  Review Agents in Pull Requests'' (MSR ''26), pp. 1–5'
local_source_path: sources/articles/cra_2026_code_review_agents_empirical_reality/ch04_4_analysis_and_findings.md
source_locator: ch00_abstract#L26-L53, ch04_4_analysis_and_findings#L17-L60, ch05_5_threats_to_validity#L9-L15
source_tier: A
claim_type: empirical-quantitative
supports_debates:
- DEB-software-engineering-labor-process-and-ai-coding
- DEB-automation-productivity-bandwagon
related_cards:
- CON-vibe-coding-and-agentic-verification-tax
- EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
- POL-2024-eu-platform-work-directive
created_at: '2026-12-02'
---

## [T1] 原子论断一句话核心（≤150字）
Chowdhury等(2026)分析3,109个PR证实纯审查智能体(CRA)合并率仅45.20%(比纯人类68.37%低23.17pp)，60.2%废弃PR信号率≤30%且12/13款CRA低于60%。

## [T2] 论证逻辑、量化支点与史学坐标
- **核心论断与数据矩阵**：
  1. **五类审查者构成的 PR 合并率与废弃率实证（Table 1，`2,456` 个 Commented 状态 PR，源自 AIDev `19,450` 个 PR 提炼的 `3,109` 个唯一 PR）**（`sources/articles/cra_2026_code_review_agents_empirical_reality/ch04_4_analysis_and_findings.md#L17-L60`）：
     - **纯代码审查智能体（`CRA-only`，`n=281`）**：合并 `127` 个（**`45.20%`**），关闭废弃 `98` 个（**`34.88%`**），停滞 `56` 个（`19.93%`）；
     - **纯人类审查（`User / Human-only`，`n=1,176`）**：合并 `804` 个（**`68.37%`**），纯 CRA 审查合并率比纯人类审查暴跌 **`23.17 个百分点`**；
     - **人机混合审查**：`Mixed(Human)`（`n=278`）合并 `189` 个（**`67.99%`**，关闭仅 `14.75%`），`Mixed(CRA)`（`n=117`）合并 `74` 个（`63.25%`），`Mixed`（`n=604`）合并 `369` 个（`61.09%`）。
  2. **低信噪比（Signal-to-Noise Ratio）与 PR 废弃直接关联**（`ch00_abstract.md#L41-L53`, `ch05_5_threats_to_validity.md#L9-L15`）：对 `98` 个被关闭废弃的纯 CRA 审查 PR 的双层关键词与人工核验表明，**`60.2%` 落在 `0–30%` 的极低有效信号区间**；在全部 **13 款代码审查智能体中，多达 12 款（`92.31%`）的平均信号率低于 `60%`**，直接驳斥了业界所谓“CRA 无需人工介入即可接管 80% 开源 PR”的宣称，证实缺乏人类监督的纯自动审查会制造高昂噪声负担并引发 PR 废弃。

## [T3] 原始文献段落与行号引证
- **原文直引**：
  > "CRA-only PRs achieve a 45.20% merge rate, 23.17 percentage points lower than human-only PRs (68.37%), with significantly higher abandonment. Our signal-to-noise analysis reveals that 60.2% of closed CRA-only PRs fall into the 0–30% signal range, and 12 of 13 CRAs exhibit average signal ratios below 60%, indicating substantial noise in automated review feedback." (`ch00_abstract.md#L43-L48`)
