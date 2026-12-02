---
id: CLM-peng-2023-github-copilot-rct-95-upwork-developers-55-8pct-speedup-and-35pct-perceived-gain
title: Peng 等 (2023) GitHub Copilot 95 名 Upwork 程序员随机对照实验：JS HTTP 服务器耗时缩短 55.8%（160.89→71.17
  分钟）、新手获益更大与主观感知 35%
scholar: SCH-peng-sida
source_work: 'Sida Peng, Eirini Kalliamvakou, Peter Cihon & Mert Demirer (2023), ''The
  Impact of AI on Developer Productivity: Evidence from GitHub Copilot'' (arXiv:2302.06590),
  pp. 1–19'
local_source_path: sources/articles/peng_2023_github_copilot_developer_productivity/ch00_pages_1-19.md
source_locator: ch00_pages_1-19#L60-L220
source_tier: A
claim_type: experimental-rct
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
Peng等(2023)招募95名Upwork程序员进行Copilot随机实验，证实绿地JS服务器开发耗时缩短55.8%(160.89→71.17分钟，p=0.0017)，浅资历者获益最大且主观仅自估提速35%。

## [T2] 论证逻辑、量化支点与史学坐标
- **核心论断与实验数据**：
  1. **Upwork 招募 `95` 名职业程序员与 GitHub Classroom 12 项测试自动计时**（`sources/articles/peng_2023_github_copilot_developer_productivity/ch00_pages_1-19.md#L60-L132`）：2022 年 5 月 15 日至 6 月 20 日，从 Upwork 招募 **`95` 名程序员**随机分入实验组（`45` 人，使用 GitHub Copilot）与对照组（`50` 人，自由使用搜索引擎与 Stack Overflow），编写 JavaScript HTTP 服务器并通过 GitHub Classroom 的 **`12` 项预设测试套件**测定完成时间；两组各 **`35` 人**完成任务与问卷（主要为 `25–34` 岁印度/巴基斯坦开发者，年收入中位数 `$10,000–$19,000`，平均 `6` 年经验、日均编码 `9` 小时）。
  2. **完成时间缩短 `55.8%`（`160.89 -> 71.17` 分钟）与异质性回归（Table 1）**（`#L133-L220`）：
     - **主效应**：实验组平均完成时间为 **`71.17 分钟`**，对照组为 **`160.89 分钟`**，耗时缩短 **`55.8%`**（`p = 0.0017`，95% CI **`[21%, 89%]`**；实验组通过率高出 `7` 个百分点但 95% CI `[-0.11, 0.25]` 不显著）；
     - **异质性效应（Table 1）**：编程资历较浅者（每多 1 年经验少省 `8.23` 分钟，`p = 0.0629`）、日均编码时长更长者（每多 1 小时多省 `11.70` 分钟，`p = 0.0168`）及 `25–44` 岁开发者（多省 `74.55` 分钟，`p = 0.0303`）从 Copilot 获益最大；
     - **主观感知 vs. 实测（方法论坐标）**：两组在问卷中平均自估 Copilot 提速幅度均为 **`35%`**（低于绿地微任务实测的 `55.8%`），与 2025 年 METR Becker 等在成熟复杂开源仓库中测出“资深维护者自估快 20%、实测反慢 19%”共同标定了**标准化绿地微任务与高耦合遗留代码库**的生产力边界。

## [T3] 原始文献段落与行号引证
- **原文直引**：
  > "The 95 developers were randomly assigned into control and treated groups, with 45 in the treated group and 50 in control. Thirty-five developers from both the treated and control groups completed the task and survey... Conditioning on completing the task, the average completion time from the treated group is 71.17 minutes and 160.89 minutes for the control group. This represents a 55.8% reduction in completion time. The p-value for the t-test is 0.0017, and a 95% confidence interval for the improvement is between [21%, 89%]." (`ch00_pages_1-19.md#L124-L137`)
  > "On average, participants in both treated and control groups estimated a 35% increase in productivity, which is an underestimation compared with the 55.8% increase in their revealed productivity." (`ch00_pages_1-19.md#L218-L220`)
