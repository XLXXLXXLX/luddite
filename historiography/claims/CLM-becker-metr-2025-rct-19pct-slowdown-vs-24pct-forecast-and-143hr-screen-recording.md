---
id: CLM-becker-metr-2025-rct-19pct-slowdown-vs-24pct-forecast-and-143hr-screen-recording
type: claim
title: "Becker 等 (METR 2025) 246 项开源任务 RCT 论资深开发者使用前沿 AI 反而变慢 19%、事前/事后 24%/20% 提速错觉与 143 小时录屏活动分解"
scholar: SCH-becker-joel
work: "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity (METR 2025)"
year: 2025
debate: DEB-software-engineering-labor-process-and-ai-coding
stance: Cognitive_Debt_And_Comprehension_Erosion
confidence: High
local_source_path: "sources/articles/becker_metr_2025_early_2025_ai_oss_productivity/ch00_introduction.md#L11-L90"
targets_cards:
  - EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
  - CON-vibe-coding-and-agentic-verification-tax
  - CON-software-routinization-and-structured-programming
supports:
  - CLM-becker-metr-2025-experienced-oss-slowdown-and-perception-inversion
  - CLM-schutz-sarma-2026-eeg-vibe-paradox-interest-atrophy-and-cognitive-load
updated_at: "2026-12-01"
---

> **[T1]** Becker 等 (METR 2025) 对 16 名资深开源维护者（项目均 2.3 万星、5 年经验）完成 246 项真实任务的 RCT 发现：使用 Cursor Pro+Claude 3.5/3.7 Sonnet 使耗时反增 19%（原始比值慢 34%），与事前预测提速 24%、事后错觉提速 20% 及专家预测提速 38–39% 彻底倒置。

## 1. 核心论断与定量证据 (Core Claim & Quantitative Evidence)
- **成熟开源代码库（平均 `23,000` Stars、`5` 年维护经验）上的 `246` 项真实任务 RCT**：METR 团队 (`sources/articles/becker_metr_2025_early_2025_ai_oss_productivity/ch00_introduction.md#L11-L90`, `ch02_results.md#L12-L76`) 招募 **`16` 名资深开源开发者**，在其熟悉的大型开源仓库上完成事前界定范围并随机分配的 **`246` 项真实开发任务**（平均每项 `2.0` 小时；**`136` 项允许使用 AI**［主要为 **Cursor Pro + Claude 3.5/3.7 Sonnet**］，**`110` 项禁止使用 AI**），彻底规避了合成玩具任务与代码行数注水指标的干扰。
- **四重主观提速预期（`-24%` / `-20%` / `-39%` / `-38%`）vs 客观减速 `+19%`（原始比值 `+34%`）**：
  1. 任务开始前，开发者预测允许使用 AI 将使完成时间缩短 **`24%`**；
  2. `34` 名经济学专家预测缩短 **`39%`**，`54` 名机器学习专家预测缩短 **`38%`**；
  3. 甚至在完成实验后，开发者事后自评（post-hoc estimate）仍认为 AI 帮自己缩短了 **`20%`** 的耗时；
  4. **客观计时却显示：允许使用 AI 反而使任务完成时间平均增加了 `19%`（未作事前难度微调的原始均值比甚至慢了 `34%`），且在几乎所有耗时分位数上 AI 组均慢于非 AI 组**（`ch02#L27-L58, #L70-L75`）。与此同时，开发者对任务本身耗时的预测与实际耗时高度相关（AI 组 `r = 0.64`，非 AI 组 `r = 0.59`），证明资深开发者对任务难度本身判断极准，唯独对 AI 辅助效果存在系统性认知倒置（`ch02#L48-L53`）。
- **`143` 小时（精滤 `74` 段、`84` 小时）屏幕录像的 `10 秒` 粒度时间去向分解**：通过对屏幕录像按 `~10 秒` 分辨率进行 `8` 大类、`27` 细类标注（`ch02#L12-L24, #L60-L69`），作者发现使用 AI 时开发者主动编码和阅读检索文档的时间占比显著萎缩，大量时间被转移至**撰写提示词、等待 AI 生成、审查与返工似是而非的 AI 代码输出，以及更高的屏幕闲置（idle）占比**。

## 2. 文献溯源与知识图谱定位 (Provenance & Graph Positioning)
- **原典定位**：`sources/articles/becker_metr_2025_early_2025_ai_oss_productivity/ch00_introduction.md#L11-L90` 与 `ch02_results.md#L12-L76`。
- **史学增量**：补齐了 `becker_metr_2025` 中 `136 vs 110` 任务划分、`34` 名经济学与 `54` 名 ML 专家预测偏差、`r = 0.64/0.59` 难度校准系数及 `143/84` 小时 `10 秒` 级录屏分解的完整实验参数。
