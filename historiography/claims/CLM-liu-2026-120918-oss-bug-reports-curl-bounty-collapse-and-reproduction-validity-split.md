---
id: CLM-liu-2026-120918-oss-bug-reports-curl-bounty-collapse-and-reproduction-validity-split
type: claim
title: "Liu 等 (2026) 基于 101 个开源项目 120,918 份缺陷报告论 curl 悬赏崩盘（确认率 <5% 至 16% 复苏）、复现/诊断 vs 文本代写效度分野与 69.81% 验证采纳率"
scholar: SCH-liu-chen-hku-oss
work: "Copilot or Culprit? How AI Is Changing Open-Source Bug Reporting and Maintenance (2026)"
year: 2026
debate: DEB-software-engineering-labor-process-and-ai-coding
stance: Cognitive_Debt_And_Comprehension_Erosion
confidence: High
local_source_path: "sources/articles/liu_2026_copilot_or_culprit_ai_oss_bug_reporting/ch00_introduction.md#L14-L103"
targets_cards:
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
  - CON-vibe-coding-and-agentic-verification-tax
  - EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
supports:
  - CLM-shen-2026-claude55-reviewer-effort-false-success-and-fix-recall
updated_at: "2026-12-01"
---

> **[T1]** Liu 等 (2026) 追踪 101 个开源项目 120,918 份缺陷报告（2024.01–2026.09）揭示：2026 年 1 月 curl 因 AI 垃圾报告致确认漏洞率跌破 5% 而关停悬赏，4 月恢复至 16%；AI 用于复现与诊断能显著提升有效性而仅代写文本无效，遵循可复现验证规范提交的 53 份报告采纳率达 69.81%。

## 1. 核心论断与定量证据 (Core Claim & Quantitative Evidence)
- **`101` 个开源项目、`120,918` 份缺陷报告的全周期追踪与 `curl` 确认漏洞率从 `<5%` 到 `~16%` 的两阶段演进**：Liu、Lyu、Luo、Dong、Chen 与 Chen (`sources/articles/liu_2026_copilot_or_culprit_ai_oss_bug_reporting/ch00_introduction.md#L14-L103`) 对 2024 年 1 月至 2026 年 9 月间 **`101` 个开源项目的 `120,918` 份缺陷报告**进行了首项从发现、报告到验证、修复的全链路实证研究。作者记录了两个标志性阶段：(1) **2024–2026 年 1 月的“AI Slop 泛滥与通道熔断”**：大批看似可信但完全错误的 AI 漏洞报告耗尽了 Log4j 与 Python 等维护者精力，**2026 年 1 月 `curl` 因确认漏洞比例跌破 `5%` 被迫终结其漏洞悬赏计划**，HackerOne 与 Google 亦暂停部分漏洞提交渠道（`#L42-L86`）；(2) **2026 年 4 月–10 月的“高量高质验证挤压”**：随模型能力演进，Mozilla 与 Linux 内核（Greg Kroah-Hartman）开始确认带可复现测试的真实报告，**`curl` 确认漏洞比例于 2026 年 4 月恢复至约 `16%`**，10 月维护者 Daniel Stenberg 将新困境概括为“高数量、高质量（high volume, high quality）”下的验证与修复承载力瓶颈（`#L87-L103`）。
- **任务级效度分野（复现/诊断 vs 文本润色）与维护者注意力不对称**：研究证明，**在缺陷报告中将 AI 用于复现构造（reproduction）和根因诊断（diagnosis）与更高报告有效性显著正相关，而仅用 AI 代写或润色报告文本（report writing）则与有效性无关**；在维护端，维护者对**“人类发现的缺陷 + AI 辅助撰写的报告”**投入的审查精力反而显著高于纯 AI 发现的报告（`#L26-L35`）。
- **可复现性+人工验证+问责指南下的 `69.81%`（`53` 份报告）采纳率**：作者提出将 AI 发现转化为可验证报告的三原则（可复现性 reproducibility、验证 verification、问责 accountability），并据此向开源项目提交了 **`53` 份 AI 发现的缺陷报告，截至发稿已被维护者正式采纳 `69.81%`**（`#L35-L40`）。

## 2. 文献溯源与知识图谱定位 (Provenance & Graph Positioning)
- **原典定位**：`sources/articles/liu_2026_copilot_or_culprit_ai_oss_bug_reporting/ch00_introduction.md#L14-L103`。
- **史学增量**：为 `SCH-liu-chen-hku-oss` 与 `CAS-2024-2026-open-source-ai-slop-revolt-and-policies` 补齐了 `120,918` 份报告、`<5% -> 16%` `curl` 漏洞确认率曲线与 `53` 份实测报告 `69.81%` 采纳率的完整定量链条。
