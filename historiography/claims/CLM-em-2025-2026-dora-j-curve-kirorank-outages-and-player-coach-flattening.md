---
id: CLM-em-2025-2026-dora-j-curve-kirorank-outages-and-player-coach-flattening
type: claim
title: "2025–2026 AI工程管理实证：DORA J曲线与停办、Meta 60.2万亿Token/亚马逊KiroRank纠偏、LinearB 32.7%合入率与中层扁平化"
scholar: SCH-larson-boeckeler-terkowitz
debate: DEB-software-engineering-labor-process-and-ai-coding
perspective: weberian-institutional
epistemic_tier: "A级"
source_tier: "S级"
local_source_path: "sources/web-archive/engineering-management-ai-2026/2024-2026-dora-reports-j-curve-and-survey-halt.md#L1-L77; 2024-2026-gitclear-maintainability-gap-vs-oss-churn-debate.md#L1-L58; 2025-2026-ceo-ai-mandates-leaderboards-and-perf-surveillance.md#L1-L59; 2025-2026-linearb-and-faros-pr-review-queue-telemetry.md#L1-L57; 2025-2026-metr-developer-productivity-rct-and-uplift-series.md#L1-L65; 2025-2026-spec-driven-development-context-engineering-and-scrum.md#L1-L61; 2025-2026-stackoverflow-developer-surveys-almost-right-tax.md#L1-L76; 2026-03-10-amazon-ai-outages-kirorank-and-renaissance-developer-memo.md#L1-L52; 2026-06-11-leaddev-and-larson-em-flattening-player-coach.md#L1-L63; 2026-06-dora-conaway-tokenmaxxing-and-vanity-metrics.md#L1-L53"
targets_cards: ["CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing", "CON-vibe-coding-and-agentic-verification-tax", "CON-ai-sop-and-prompt-taylorism", "EVT-2025-2026-agentic-coding-transition-and-junior-squeeze"]
supports: ["CLM-chen-stratton-amazon-2026-pr-review-bottleneck-and-tokenmaxxing-reversal", "CLM-becker-metr-2025-experienced-oss-slowdown-and-perception-inversion"]
updated_at: "2026-11-30"
---

## [T1] 核心论断微摘要
2025–2026工程管理实证：大厂AI强制令与Token榜单（Meta单月烧60.2万亿Token、Uber Q1耗尽预算、亚马逊KiroRank与主站6小时宕机）诱发生产力剧场，迫使亚马逊发《文艺复兴开发者》备忘录纠偏；LinearB显示AI合入率32.7%，LeadDev显示65%中层缩编。

## [T2] 多源遥测、实验与企业制度证据链
1. **强制令、Tokenmaxxing 算力狂欢与亚马逊《文艺复兴开发者》S级备忘录纠偏（`2025-2026-ceo-ai-mandates`、`2026-06-dora-conaway`、`2026-03-10-amazon-ai-outages`）**：
   - **行政强制与算力排行榜**：Shopify（`2025-04-07`）与 Duolingo（`2025-04-28`）确立“申请 HC 先证 AI 不能干”；Coinbase CEO Brian Armstrong（`2025-08-22`）周六当场解雇未按期激活 Copilot/Cursor 的工程师；埃森哲（`2026-02-19`）后台抓取高管每周登录 `AI Refinery` 数据挂钩晋升；Meta 内网 `Claudeonomics` 榜单汇总 `85,000+` 员工，**30 天狂烧 `60.2 万亿` Tokens**（API 标价 `$9 亿/月`）并诱发多起草率 AI 代码线上故障（SEVs）；至 2026 年中 **Uber 在 Q1 即烧光全年 AI 预算**，Salesforce（改推“智能体工作单元 AWUs”）、DoorDash 与 Shopify（加装智能体费用熔断器）被迫踩刹车。
   - **亚马逊三幕剧**：`2026-03` 零售主站因工程师采信“AI 智能体从过时内部 Wiki 推断的错误建议”爆发 **6 小时结账/登录瘫痪**，被迫增设高级工程师强制审批锁；`2026-05` 关停 `KiroRank` 刷榜；**`2026-10-27` 全球商店 VP Terk Terkowitz 发布官方 SDE 角色指南备忘录**，提出“文艺复兴开发者”，点名批判 **`tokenmaxxing` 违背“节俭（Frugality）”、考核 LOC 违背“创新与简化”**，但同时保留对 AI 采用率 **P10（末位 10%）与 P90（前 10%）** 的两端监控。
2. **DORA J 曲线与停办、LinearB (811 万 PR) / Faros AI / GitClear vs IEEE TSE / METR / Stack Overflow 对勘**：
   - **DORA（`2024-2026-dora-reports`）**：2024 报告显示 AI 采用每增 25% 关联吞吐量 `-1.5%`、**交付稳定性 `-7.2%`**；2026-05 ROI 报告提出由**学习曲线、验证税与下游瓶颈**构成的**转型 J 曲线**及变更失败率上升带来的 `-$344,000` 不稳定性税；**2026-09 Google Cloud 宣布停办第 12 届 DORA 全球年度调查**。
   - **LinearB（`8,109,244` PRs）与 Faros AI（`1,255` 团队 `10,000+` 开发者）**：AI PR 的 30 天合入率仅 **`32.7%`（纯人工 `84.4%`）**；AI 辅助 PR 的 P75 体积达 **`408 行`（纯人工 `157 行` 的 2.6x）**，Agentic PR 等待接单 P75 达 **`17.6 小时`（纯人工 `3.4 小时` 的 5.18x）**，但活跃审查反而仅花 **`3.2 小时` 草草放行（短于纯人工 `4.2 小时`）**；Faros AI 证实高 AI 团队 PR 审查耗时 `+91%`、单 PR 体积 `+154%`、人均 Bug `+9%`，受**阿姆达尔定律**制约公司级净交付改善为零。
   - **GitClear（`6.23 亿`次变更）vs Xiao et al.（*IEEE TSE* 2026, `151` 开源仓）**：GitClear 检出重复块 **`+81%`**、静默吞异常（Error-masking）**`+47%`**、移动重构 **`-70%`**、遗留重构 **`-74%`**；但 Xiao et al. 在 151 个显式声明 GenAI 使用的开源仓库中**未发现代码流失率（churn）普遍上升**，凸显开源强维护门禁与商业车间刷量体制的分叉。
   - **METR（`2025-2026-metr`）与 Stack Overflow（`2025-2026-stackoverflow`）**：METR 2025-07 RCT（16 名资深维护者、246 任务）实测 AI 使耗时**增加 `+19%`**（事后主观仍信提速 `20%`），2026-02 因 **`30%–50%` 受试者拒在禁用 AI 对照组工作**致 RCT 失效，2026-05 确立任务替代不等式（自评速度 `3x` vs 价值 `1.4x–2x`），2026-11 证实无清晰反馈时 AI 判断力劣于人类且**模型裁判高估同级/更强模型产出**；Stack Overflow 2025 底层表（`n=31,476`，勘正官方博客倒写笔误）中 **`66.0%` 抱怨“几乎正确（Almost right, but not quite）”**、**`45.2%` 抱怨调试更费时**，2026 表中 **Claude Code 以 `65.5%` 超越 Copilot（`58.7%`）**，但仅 **`6.6%` 敢托付重要决策**、**`17.1%` 首惧去技能化与训练替代自己的机器**。
3. **中层管理扁平化、Player-Coach 转型与套件工程（`2026-06-11-leaddev-and-larson`、`2025-2026-spec-driven-development`）**：
   - LeadDev 2026（`n=600`）显示缩编企业中**中层管理受冲击达 `65%`**，`37%` 领导者动手技术活增加、`45%` 工时拉长、**`32%` 在任经理考虑退回 IC 岗**、`84%` 认定 AI 损害新人成长；Will Larson 指出“官僚中层原罪论”系后 ZIRP 紧缩借口，并实录 CTO 周合入 115–170 个 PR 时中位审查耗时仍从 **33 分钟升至 77 分钟（`+133%`）**。
   - Thoughtworks（Böckeler / Morris / Edwards-Alexander）拆解 SDD 三层级（*Spec-first / Spec-anchored / Spec-as-source*），以 15 万行纯智能体应用中 **`17,155 行`零去重单文件灾难**揭穿“上下文工程控制幻觉”，确立结合确定性架构测试、Linter 与清理智能体的**套件工程（Harness Engineering）**与**“人在回路之上（On the Loop）”**。
