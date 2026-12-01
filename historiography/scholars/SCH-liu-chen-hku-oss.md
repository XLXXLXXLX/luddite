---
id: SCH-liu-chen-hku-oss
type: scholar
title: 刘一诺、吕云龙与陈浩团队（香港大学/华中科大/西安交大开源 AI 缺陷报告演进与维护者验证负担研究团队）
names:
  en: Yinuo Liu, Yunlong Lyu & Hao Chen Team (HKU / HUST / XJTU Open-Source AI Bug Reporting & Maintenance Team)
  aliases: ["Yinuo Liu", "Yunlong Lyu", "Zichao Luo", "Tian Dong", "Hao Chen"]
tradition: ["quantitative-cliometric", "sts-technopolitics", "weberian-institutional"]
updated_at: "2026-12-01"
---

## [T1] 60秒定性微摘要
港大、华中科大与西安交大联合团队。2026年对101个开源项目120,918份缺陷报告开展全链路研究，记录了2026年1月curl因AI垃圾报告致确认漏洞率跌破5%而关停悬赏至4月回升至16%的演进，证明AI用于复现与诊断能提升有效性，而仅用于润色报告文本则无效。

## [T2] 核心方法论、代表作与学术坐标
- **代表著作**：
  - Yinuo Liu, Yunlong Lyu, Zichao Luo, Tian Dong, Zian Luo, Peng Chen & Hao Chen, *"Copilot or Culprit? How AI Is Changing Open-Source Bug Reporting and Maintenance"* (Nov 2026, `arXiv:2611.25605v1`；本地切片：`sources/articles/liu_2026_copilot_or_culprit_ai_oss_bug_reporting/ch00_introduction.md#L1-L111`, `ch04_how_reliable_are_ai-involved_reports.md#L1-L200`, `ch05_how_does_ai_influence_the_handling_of_bu.md#L1-L200`)。
- **核心贡献**：
  1. **`120,918` 份开源缺陷报告与从“低质 AI Slop 泛滥”到“高量高质审查重担”的两阶段演进**：追踪 2024 年 1 月至 2026 年 9 月 `101` 个开源项目，记录了 2026 年 1 月 `curl` 因 AI 虚假报告激增导致确认漏洞率跌破 **`5%`** 而被迫终结漏洞悬赏计划（HackerOne 与 Google 亦暂停部分提交通道），随后随模型能力提升，`curl` 确认漏洞率于 2026 年 4 月恢复至 **`~16%`**，并在 2026 年 10 月转向“高数量、高质量”下的维护者验证与修复承载力危机。
  2. **任务级效度分野（复现/诊断 vs 文本代写）与 `69.81%` 严苛验证接受率**：证明将 AI 用于**缺陷复现（reproduction）与根因诊断（diagnosis）**显著提升报告有效性，而仅用 AI **代写/润色报告（report writing）**则毫无帮助；维护者对“人类发现缺陷+AI 辅助报告”投入的交互审查精力远高于纯 AI 发现的报告；团队遵循“可复现性+人工核验+问责”准则提交的 `53` 份 AI 发现缺陷报告获得了 **`69.81%`** 的维护者采纳率。
- **关联论断卡**：
  - `CLM-liu-2026-120918-oss-bug-reports-curl-bounty-collapse-and-reproduction-validity-split`
