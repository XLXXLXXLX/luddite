---
id: CLM-shen-zhang-wang-2026-claude55-90-django-patches-swe-abs-18-6pct-rejection-and-45pct-false-success-floor
title: Shen, Zhang & Wang (2026) Claude 5.5 代码审查努力度受控实验：SWE-ABS 揭露 18.6% 伪正确补丁、PR 审查耗时涨 91%，且高努力度仍漏放 ≥45% 错误补丁
scholar: SCH-beitler-zhang-wang-2026-ax-context-health-and-swe-abs-review-gates
source_work: 'Zax Shen, Hanling Zhang & Zixu Wang (2026), ''How Much Effort Does an AI Code Reviewer Need? A Controlled Study and Practical Challenges'', arXiv:2611.15831'
local_source_path: sources/articles/shen_2026_ai_code_reviewer_effort_plausible_wrong/ch00_abstract.md
source_locator: 'ch00_abstract#L21-L100'
source_tier: A
claim_type: empirical-software-engineering
supports_debates:
- DEB-software-engineering-labor-process-and-ai-coding
- DEB-automation-productivity-bandwagon
related_cards:
- CON-vibe-coding-and-agentic-verification-tax
- CON-accountability-sink-and-moral-crumple-zone
- CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing
- EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
created_at: '2026-12-02'
---

## [T1] 原子论断一句话核心（≤150字）
Shen等(2026)指出SWE-ABS重测剔除18.6%(2682/14446)伪正确补丁、工业界PR审查耗时涨91%；对90个Django补丁810次审查证实Claude5.5高努力度仍漏放≥45%错误补丁。

## [T2] 论证逻辑、量化支点与史学坐标
- **核心论断与预注册实验数据**：
  1. **工业界“生成快—审查慢”瓶颈（Cursor 首月代码行数 `+281%` vs. PR 审查耗时 `+91%`）与 SWE-ABS `18.6%` 伪正确补丁率**（`sources/articles/shen_2026_ai_code_reviewer_effort_plausible_wrong/ch00_abstract.md#L55-L88`）：
     - Across **`806` 个采纳 Cursor 的开源项目**，首月新增代码行数激增 **`281%`**（两月后消退）但静态分析告警与复杂度同步恶化；跨 **`>10,000` 名开发者**的遥测证实高 AI 采纳团队的**单次 PR 审查时间暴涨 `91%`**；
     - 强化测试套件 **SWE-ABS** 对 SWE-bench Verified 上 39 个智能体通过原测试的 **14,446 个补丁**重测发现，**`18.6%`（`2,682 / 14,446`）实为貌似合理实则错误的伪正确补丁**（前 30 名智能体平均伪正确率达 **`19.78%`**）。
  2. **`90` 个 Django 补丁（`55` 错 / `35` 对）× Claude 5.5 三模型 × 三档努力度 = `810` 次审查受控实验**（`#L21-L48`）：
     - 在 SWE-bench Verified 的 **`90` 个 Django 通过补丁**（含 **`55` 个 SWE-ABS 伪正确错误补丁**与 `35` 个真正确补丁）上测试 **Claude Opus 5.5（预注册）、Sonnet 5.5 与 Haiku 5.5** 的低、中、高努力度：
     - 将努力度从 low 升至 high 使放行错误补丁的**伪成功率（false-success rate）**下降：**Opus 5.5 从 `.67` 降至 `.45`**，**Sonnet 5.5 从 `.65` 降至 `.49`**，**Haiku 5.5 从 `.78` 降至 `.51`**；但**即便在最高努力度下，所有模型仍漏放了至少 `45%` 的伪正确错误补丁**；
     - Opus 5.5 的中努力度在 15pp 界值内非劣于高努力度（差值 `.018`，95% CI `[-.065, .108]`），仅省 `20%` 成本（未达预注册 `30%` 门槛）；且剔除 **`32/55` 个源于 Issue 描述欠规范（underspecified）的错误补丁**后，所有准确度提升假设均不再成立。

## [T3] 原始文献段落与行号引证
- **原文直引**：
  > "Across all 39 SWE-bench Verified agents, SWE-ABS rejects 18.6% (2,682/14,446) of patches that pass the original benchmark tests... Even at high effort, every model accepted at least 45% of wrong patches (false-success rates, high vs. low effort: Opus 5.5 .45 vs. .67; Sonnet 5.5 .49 vs. .65; Haiku 5.5 .51 vs. .78)." (`ch00_abstract.md#L31-L41, #L81-L86`)
  > "For Opus 5.5, medium effort was non-inferior to high within a 15 percentage-point margin (difference .018, 95% CI [-.065, .108]) while costing 20% less, short of our preregistered 30% threshold. Removing 32 of 55 wrong patches with underspecified issue descriptions causes both accuracy hypotheses to fail across all models." (`#L36-L46`)
