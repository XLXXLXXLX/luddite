---
id: CLM-cra-2026-3109-prs-45-20-vs-68-37pct-merge-gap-60-2pct-low-snr-and-copilot-19-79pct-signal
title: MSR '26 代码审查智能体（CRA）3,109 个 PR 实证研究：纯 CRA 合并率仅 45.20%（比人类低 23.17 个百分点）、弃单 PR 中 60.2% 信噪比 <30% 且 Copilot 平均信噪比仅 19.79%
scholar: SCH-elish-monperrus-chowdhury-moral-crumple-zones-and-agent-code-review
source_work: 'From Industry Claims to Empirical Reality: An Empirical Study of Code Review Agents in Pull Requests (MSR ''26, April 2026), Section 4'
local_source_path: sources/articles/cra_2026_code_review_agents_empirical_reality/ch04_4_analysis_and_findings.md
source_locator: 'ch04_4_analysis_and_findings#L14-L162'
source_tier: A
claim_type: empirical-software-engineering
supports_debates:
- DEB-software-engineering-labor-process-and-ai-coding
- DEB-automation-productivity-bandwagon
related_cards:
- CON-vibe-coding-and-agentic-verification-tax
- CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing
- EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
created_at: '2026-12-02'
---

## [T1] 原子论断一句话核心（≤150字）
MSR'26对3109个PR实测显示纯CRA审查合并率仅45.20%(比纯人类68.37%低23.17个百分点)，98个弃单CRA-PR中60.2%落入0–30%低信噪比区，Copilot信噪比仅19.79%。

## [T2] 论证逻辑、量化支点与史学坐标
- **核心论断与统计支点**：
  1. **`3,109` 个 PR 中五类审查主体的合并率与弃单率落差（$\chi^2 = 83.0319, df = 8, p < 0.001$）**（`sources/articles/cra_2026_code_review_agents_empirical_reality/ch04_4_analysis_and_findings.md#L14-L81`）：
     - 在 `2,456` 个 Commented PR（占总样本 `3,109` 的 `79.0%`）中，**纯 CRA 审查（`281` 个 PR）合并率仅为 `45.20%`（`127` 个）**，而**纯人类审查（`1,176` 个 PR）合并率达 `68.37%`（`804` 个）**，差距高达 **`23.17` 个百分点**；
     - 纯 CRA 审查的**未合并关闭（弃单）率达 `34.88%`（`98/281`）**，显著高于纯人类审查的 **`21.60%`（`254/1,176`）**；而人类主导混合审查 `Mixed(Human)` 合并率回升至 `67.99%`（`189/278`）。
  2. **`98` 个弃单纯 CRA PR 的信噪比（SNR）分布：`60.2%` 沦为 `<30%` 噪音区，Copilot 信噪比仅 `19.79%`**（`#L82-L162`）：
     - 在 `98` 个被关闭的纯 CRA PR（涉及 `13` 款审查机器人）中，**`59` 个 PR（`60.2%`）落入最低的 `0–30%` 信噪比区间**（`31–59%` 占 `14.3%`，`60–79%` 占 `7.1%`，`80–100%` 占 `18.4%`）；
     - 分工具看：**GitHub Copilot（`24` 个 PR）平均信噪比仅 `19.79%`**，**`github-advanced-security[bot]`（`36` 个 PR）为 `27.62%`**，`codefactor-io[bot]` 为 `0.00%`，`aikido-pr-checks[bot]` 为 `20.00%`，`semgrep-code-assistant-ws[bot]` 为 `25.00%`，有实质样本工具中最高为 `entelligence-ai-pr-reviews[bot]`（`52.29%`，`7` 个 PR）与 `cursor[bot]`（`43.40%`，`5` 个 PR）。

## [T3] 原始文献段落与行号引证
- **原文直引**：
  > "PRs reviewed solely by CRAs achieve 127 merged outcomes from 281 total PRs, yielding a 45.20% merge rate. In contrast, human-only reviewed PRs merge 804 out of 1,176 PRs, achieving 68.37%. This represents a 23.17 percentage point difference in merge success... The test yields chi^2 = 83.0319 with 8 degrees of freedom and p < 0.001." (`ch04_4_analysis_and_findings.md#L27-L31, #L74-L77`)
  > "59 PRs (60.2%) fall into the 0-30% signal range... Copilot achieves only a 19.79% average signal ratio, while github-advanced-security[bot] achieves 27.62%." (`#L90-L91, #L155-L157`)
