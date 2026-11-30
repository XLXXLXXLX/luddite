---
id: CLM-schutz-sarma-2026-eeg-vibe-paradox-interest-atrophy-and-cognitive-load
type: claim
title: "Schutz & Sarma 等 (2026) 脑电实验论 Vibe Coding 悖论：兴趣脑电波坍缩（AW -0.04）、认知负荷飙升（0.94 vs 0.67）与代码审查减半"
scholar: SCH-schutz-sarma-eeg
work: "The Vibe Paradox: What EEG Reveals About Your Brain When Vibe Coding (2026)"
year: 2026
debate: DEB-software-engineering-labor-process-and-ai-coding
stance: Cognitive_Debt_And_Comprehension_Erosion
confidence: High
local_source_path: "sources/articles/schutz_2026_vibe_paradox_eeg_vibe_coding/ch00_pages_1-12.md#L658-L1045"
targets_cards:
  - EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
  - CON-vibe-coding-and-agentic-verification-tax
  - CON-accountability-sink-and-moral-crumple-zone
supports:
  - CLM-shen-2026-claude55-reviewer-effort-false-success-and-fix-recall
  - CLM-forsgren-2018-dora-four-keys-batch-size-and-generative-culture
updated_at: "2026-12-01"
---

> **[T1]** Schutz 与 Sarma 等 (2026) 基于 22 场脑电实验发现“Vibe 悖论”：使用编码智能体使自有项目趋近动机崩溃至冷漠（AW=-0.04 vs 非智能体 0.38），认知负荷反升至 0.94（vs 0.67），代码审查周期从 62%/73% 暴跌至 34%/29%。

## 1. 核心论断与定量证据 (Core Claim & Quantitative Evidence)
- **被试内交叉 EEG 实验设计**：Schutz, Choudhuri, Sarma 等 (`sources/articles/schutz_2026_vibe_paradox_eeg_vibe_coding/ch00_pages_1-12.md#L1-L390`) 对 **`11` 名开发者、`22` 场实验会话**（共采集 **`7,924` 个 2 秒 EEG 脑电窗口**、`984` 项编程活动、`141` 条提示词）进行被试内交叉对照，比较非智能体 AI（**GitHub Copilot Chat**）与自主编码智能体（**Cursor Agents**）在开发者自有项目（Own Project）与陌生遗留代码库（Legacy Project）上的神经认知差异。
- **兴趣萎缩（Interest Atrophy / 趋近动机坍缩）**：前额叶 Alpha 波趋近-回避不对称指数（`AW`）显示，开发者在自有项目中使用非智能体 AI 时呈显著趋近投入（总体 **`M = 0.38, SD = 0.25`**，阅读 AI 输出时达 `M = 0.67`），但切换为自主编码智能体后**趋近动机直接坍缩至中性冷漠（自有项目 `M = -0.04, SD = 0.23`；遗留项目 `M = 0.17`）**；整个智能体会话中强趋近/回避脑电窗口占比仅 **`5%`**（非智能体自有项目为 **`21%`**，非智能体遗留项目为 **`35%`**，`#L658-L694`）。
- **认知负荷不降反升（Higher Cognitive Load）**：EEG 认知负荷指标在两类项目上**使用编码智能体时均显著高于非智能体 AI**——**自有项目 `M = 0.94 (SD = 0.18)` vs `M = 0.67 (SD = 0.35)`**；**遗留项目 `M = 0.49 (SD = 0.38)` vs `M = 0.25 (SD = 0.29)`**（`#L695-L716`）。负荷飙升主要源于撰写冗长规格说明提示词（智能体提示词负荷 **`M = 0.81 vs 0.39`**，规格型提示占比从 `39%` 跃升至 **`79%`**）以及被迫通过运行态黑盒排错（查看运行应用时负荷 **`M = 0.74 vs 0.45`**，`#L717-L742`）。
- **心智模型退化与自动化自满（Automation Complacency）**：使用智能体时，针对应用表象而非代码的提示词占比从 `28%/33%` 跃升至 **`72%/90%`**（`p = 0.010, r = 0.89`），**包含代码阅读的验证周期从 `62%/73%` 暴跌至 `34%/29%`**（`p = 0.006, r = 0.93`），从 AI 输出转向阅读代码的转移概率从 **`76%` 暴跌至 `32%`**（`p = 0.001, r = 0.99`），且 **`28%` 的智能体交互直接从提示词跳到运行应用、完全跳过代码与输出检查**（`#L760-L920`）。在陌生遗留代码上直接使用智能体的 Group B 情境态势感知（Situation Awareness）最低，却对 AI 表现出更高的盲目信任（`#L990-L1045`）。

## 2. 文献溯源与知识图谱定位 (Provenance & Graph Positioning)
- **原典定位**：`sources/articles/schutz_2026_vibe_paradox_eeg_vibe_coding/ch00_pages_1-12.md#L658-L1045`。
- **史学增量**：首次以神经科学 EEG 定量证据证明自主编码智能体同时造成**内在动机剥夺（`AW = -0.04`）**、**更高脑电认知负荷（`0.94 vs 0.67`）** 与**程序心智模型向表象域模型退化（代码审查从 `76%` 跌至 `32%`）**。
