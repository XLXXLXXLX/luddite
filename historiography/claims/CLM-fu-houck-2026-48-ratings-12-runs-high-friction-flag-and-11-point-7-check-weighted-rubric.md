---
id: CLM-fu-houck-2026-48-ratings-12-runs-high-friction-flag-and-11-point-7-check-weighted-rubric
title: "傅与霍克2026年基于三大评审模型48次评分构建高摩擦诊断标志与7项11分制加权检查量表"
scholar: SCH-fu-houck-dx
source_work: "Michael Fu, Eitan Beitler & Brian Houck (2026), 'From DevEx for Humans to Agent Experience (AX)'"
local_source_path: sources/articles/fu_houck_2026_devex_humans_ax_agents/ch04_4_results.md
source_locator: 'ch04_4_results#L7-L93'
source_tier: A
claim_type: empirical-software-engineering
supports_debates:
- DEB-software-engineering-labor-process-and-ai-coding
related_cards:
- CON-software-routinization-and-structured-programming
- CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing
- CON-vibe-coding-and-agentic-verification-tax
created_at: '2026-12-03'
---

## [T1] 原子论断一句话核心（≤150字）
Fu等（2026）用GPT-6 Luna、GPT-6.1 Terra与Claude Opus 5.5对12次运行（每序列48个评分）定义高摩擦标志F_jcd，并设计由7项二元检查（权重2,2,3,1,1,1,1）组成的11分制加权量表校验智能体产出保真度。

## [T2] 论证逻辑、量化支点与史学坐标
1. **三大前沿评审模型、每序列 48 个评分与高摩擦诊断触发标志 $F_{jcd}$（`#L7-L62`）**：
   - 采用 **GPT-6 Luna、GPT-6.1 Terra 与 Claude Opus 5.5** 对固定 Rovo 智能体会话做交叉评审，每条评分序列包含 **`48` 个评分（`12` 次运行：含 `20` 项靶向摩擦评估与 `28` 项非靶向评估）**；
   - 定义高摩擦诊断标志 $F_{jcd} = \mathbb{1}[s_{jcd} < 3 \lor b_{jd} - s_{jcd} \ge 2]$，精准捕捉绝对低分（$<3$）或较基线跌幅 $\ge 2$ 分的工具与上下文摩擦维。
2. **7 项二元检查构成的 11 分制加权自动检查点量表（归一化为 100 分，`#L83-L93`）**：
   - 构建由 **`7` 项二元检查组成的 `11` 分制加权量表（权重依次为 `2, 2, 3, 1, 1, 1, 1`）**：考核两个目标群组样本量（各 `2` 分）、数值活动估计值容差（`3` 分）、全组对比方向（`1` 分）、最小差距指标识别（`1` 分）、显著对比项数量（`1` 分）与零捏造伪影（`1` 分），证实高工具摩擦即使不彻底阻断任务完成也会侵蚀产出准确度。
