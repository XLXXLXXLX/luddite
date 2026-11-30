---
id: CLM-chen-stratton-2026-code-surge-vs-output-employment-null
type: claim
scholar: SCH-chen-stratton
work_title: "Artificial Intelligence in the Firm: Bottlenecks in Software Production"
publication_year: 2026
source_tier: A
perspectives: ["quantitative-cliometric", "weberian-institutional"]
local_source_path: "sources/articles/chen_stratton_2026_ai_in_the_firm_bottlenecks/ch04_effects_on_code_output_software_output_a.md#L145-L369"
original_pages: "pp. 30-35"
targets_cards: ["CON-vibe-coding-and-agentic-verification-tax", "CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing", "EVT-2025-2026-agentic-coding-transition-and-junior-squeeze"]
debate: DEB-software-engineering-labor-process-and-ai-coding
supports: ["CLM-becker-metr-2025-experienced-oss-slowdown-and-perception-inversion", "CLM-forsgren-2018-dora-four-keys-batch-size-and-generative-culture"]
rebuts: []
qualifies: ["CLM-peng-2023-copilot-rct-sandbox-speedup-and-heterogeneity", "CLM-brynjolfsson-raymond-2026-canaries-and-copilot-iv-junior-hiring-drop"]
---

## 核心论断命题（Thesis）
企业级采纳两代 AI 编码工具（助手与智能体）均显著推高了中间代码产出，但这一增量在 12–16 个月内并未按比例传导至最终软件交付（Jira 工单与 Epic 解决量）或工程就业缩减，且在 LinkedIn 雇员面板中未观察到针对初级工程师的招聘下滑。

## 论证链条与经验依据（Reasoning & Evidence）
1. **交错双重差分识别（655 家企业、720,542 名员工、2021-01 至 2026-08）**：依托企业内部商务、法务、安全评估与小规模试点所导致的采购周期差异，控制企业固定效应、月份固定效应、基线企业规模随时间变化项及 Jellyfish 接入时长，并在 Callaway–Sant'Anna、Sun–Abraham、Borusyak 等异质性稳健估计量及平衡面板中保持一致（`ch04` pp. 28–32）。
2. **中间代码产出显著跃升，但智能体 PR 合并率断崖衰减**：采纳第 12 个月，AI 编码助手使人均月增代码行（LOC）`+30.4%`（`+1,045.9` 行，边缘不显著）、提交 `+16.8%`（`+3.11`）、发起 PR `+20.9%`（`+0.734`），合并 PR `+19.4%`（新增 PR 合并率 `79.2%`，接近基线 `85.4%`）；AI 编码智能体在此基础上额外推高 LOC `+44.0%`（`+2,113.6` 行，边缘不显著）、提交 `+36.0%`（`+9.51`）、发起 PR `+35.7%`（`+1.73`），但合并 PR 仅增 `+26.0%`（`+1.08`），新增 PR 的边际合并率跌至 **`62.7%`**（远低于基线 `86.1%`）。2SLS-IV 估算（第一阶段 `F = 46.91 / 49.46`）显示单个采用者月均 LOC 增幅上限达 `+139.7%`（助手）与 `+172.1%`（智能体）（pp. 30–33）。
3. **最终软件产出增幅微弱且并非任务规模膨胀假象**：AI 助手对已部署至生产环境的 Jira 工单（`-1.5%`）与 Epic（`+3.4%`）无显著影响；AI 智能体仅带来 `+13.7%`（工单，边缘不显著，可排除 `>30.7%`）与 `+18.0%`（Epic，边缘不显著，可排除 `>41.5%`）。以 GPT-4o 标注 0.5% 分层样本再经 SBERT + 神经网络外推预测任务工时（`MSE = 0.4105`），及以 2022 年约 200 万工单训练周期时间预测模型，均未发现工单平均复杂度上升；Jira 缺陷报告亦无显著恶化（pp. 13, 33–34）。
4. **短期就业与初级招聘未现显著缩减**：Jellyfish 活跃工程师人数点估计为助手 `+3.0%`（排除 `<-4.7%`）与智能体 `-2.6%`（排除 `<-15.6%`）；合并 Revelio/LinkedIn 全员面板后精度更高（助手排除 `<-4.5%` 至 `+5.1%`，智能体排除 `<-2.5%` 至 `+10.3%`）。按资历与入离职拆解，两代工具均未造成初级工程师存量或招聘下降（助手反而伴随高级工程师招聘温和上升，智能体仅在高级工程师离职率上出现边缘显著上升）（pp. 34–35）。

## 原文直引（Verbatim Quote）
> "For AI agents, by contrast, we observe a significant increase, though not as large as on pull requests opened: 1.08 additional pull requests merged per worker-month, or 26.0% of the baseline mean of 4.16, compared to 35.7% for pull requests opened. Put differently, only about 62.7% of the additional pull requests opened following agent adoption are merged, well below the 86.1% of pull requests merged at baseline." `[p. 31]`

> "We find no evidence of a decline in hiring after either tool’s adoption. AI assistants show a modest increase in hiring, driven by senior workers, and an insignificant change in separations. AI agents show null effects on both hires and separations. In particular, we do not find the decline in junior hiring documented in prior work." `[p. 35]`

## 语境说明与局限提示
作者明确提醒三项边界条件：（1）事件研究窗口限于采纳后 12–16 个月，无法排除更长周期的缓慢用工调整；（2）交错 DiD 识别的是企业层面的局部均衡效应，若采纳企业的产出扩张部分来自抢占未采纳对手的市场份额（business-stealing），行业一般均衡就业仍可能承压；（3）样本为平均雇员 1,677 人、成立 19.4 年的中大型成熟企业（虽覆盖美国软件业 88% 就业与 92% 营收），未必直接适用于初创公司。
