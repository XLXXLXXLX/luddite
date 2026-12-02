---
id: CLM-monperrus-2026-swe-bench-1-7-to-70pct-rubber-stamp-human-review-bottleneck-and-legal-accountability-gate
title: Monperrus (2026)《代码审查的终结》：SWE-bench 两年从 1.7% 跃升至 >70%、“AI 写码+人类审查”橡皮图章与 10–15% 工时瓶颈，及法定问责人类门禁
scholar: SCH-elish-monperrus-chowdhury-moral-crumple-zones-and-agent-code-review
source_work: 'Martin Monperrus (2026), ''The End of Code Review: An Argument for Agent-Based Verification'', Sections III–V'
local_source_path: sources/articles/monperrus_2026_end_of_code_review_coding_agents/ch03_the_end_of_code_review_the_argument.md
source_locator: 'ch03_the_end_of_code_review_the_argument#L7-L114, ch04_implications#L7-L89'
source_tier: A
claim_type: software-engineering-theory
supports_debates:
- DEB-software-engineering-labor-process-and-ai-coding
- DEB-automation-productivity-bandwagon
related_cards:
- CON-vibe-coding-and-agentic-verification-tax
- CON-accountability-sink-and-moral-crumple-zone
- CON-ai-sop-and-prompt-taylorism
- EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
created_at: '2026-12-02'
---

## [T1] 原子论断一句话核心（≤150字）
Monperrus(2026)指SWE-bench两年内从1.7%升至>70%，“AI写码+人类审查”既退化为橡皮图章又制造10–15%工时队列瓶颈，主张用智能体验证流水线取代常规审查，仅在法定问责路径留人类签名。

## [T2] 论证逻辑、量化支点与史学坐标
- **核心论断与工程劳动重构**：
  1. **SWE-bench 两年跃迁（`1.7% → 12.5% → >50% → >70%`）与“AI 写码 + 人类审查”橡皮图章幻觉**（`sources/articles/monperrus_2026_end_of_code_review_coding_agents/ch03_the_end_of_code_review_the_argument.md#L7-L114`）：
     - 编码智能体在 SWE-bench 上的解决率从早期 GPT-4 检索的 **`1.7%`** 升至 SWE-agent 的 **`12.5%`**、2024 年底 SWE-bench Verified 的 **`>50%`** 与 2025 年底的 **`>70%`**；
     - 在此背景下，企业普遍采用的“智能体写码、人类审查”折衷模式彻底失效：LLM 生成的数百行貌似合理且测试通过的代码隐藏着深层语义缺陷，仅在屏幕上读 diff 的人类因认知成本过高而沦为**“橡皮图章（rubber-stamps）”**（`#L93-L114`）。
  2. **`10%–15%` 审查工时瓶颈与“智能体验证流水线 + 法定问责人类把关”新分工**（`ch04_implications.md#L7-L89`）：
     - 大型组织开发者原本就耗费 **`10%–15%` 的工作时间**审查代码（`#L26-L28`）；当 AI 编码使提交与 PR 数量激增时，固定容量的人类审查队列成为拖累交付流水线的**绑定约束（binding constraint）**（`#L7-L20`）；
     - Monperrus 主张以**独立智能体闭环合并验证流水线（agent-in-the-loop verification pipeline）**取代常规人工审查，仅在**高风险变更、新架构选择以及必须由具名自然人承担法律问责（legal accountability）的受监管代码路径**保留人类审批，使工程师从逐行检查转向**规范制定者与编排者（specifiers and orchestrators）**（`#L48-L79`）。

## [T3] 原始文献段落与行号引证
- **原文直引**：
  > "Early results were sobering: GPT-4 with retrieval-based context selection resolved approximately 1.7 % of tasks. SWE-agent... raised this figure to approximately 12.5 % [6]. By late 2024, the best-performing systems on SWE-bench Verified... exceeded 50 %. By late 2025, top agents on the public leaderboard resolved more than 70 % of tasks [20]... In practice, reviews of agent-generated code become rubber-stamps." (`ch03_the_end_of_code_review_the_argument.md#L7-L16, #L110-L114`)
  > "Developers at large organisations spend 10–15 % of their working hours reviewing code [2]... Human approval is not eliminated; it is reserved for the decisions that genuinely require it: high-risk changes, novel architecture choices, and regulated code paths where a named human must bear legal accountability." (`ch04_implications.md#L26-L28, #L58-L61`)
