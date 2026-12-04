---
id: CLM-liu-2026-ch6-82pct-multi-action-maintainer-replies-and-ai-assisted-reports-beget-human-ai-validation-plus-1-64pp
scholar: SCH-liu-chen-hku-oss
local_source_path: "sources/articles/liu_2026_copilot_or_culprit_ai_oss_bug_reporting/ch06_implications_and_recommendations.md#L50-L150"
entities:
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
  - CON-vibe-coding-and-agentic-verification-tax
  - CON-accountability-sink-and-moral-crumple-zone
debates:
  - DEB-software-engineering-labor-process-and-ai-coding
---

# CLM-liu-2026-ch6-82pct-multi-action-maintainer-replies-and-ai-assisted-reports-beget-human-ai-validation-plus-1-64pp

## [T1] Liu等(2026)第6节发现82.0%的AI介入维护者回复混合≥2类动作；AI涉入缺陷报告触发AI回复比例达4.48%（其余1.26%），且AI辅助报告显著拉升人类维护者用AI核验(+1.64pp, q=0.009)。
[T1] Liu等(2026)第6节发现82.0%的AI介入维护者回复混合≥2类动作；AI涉入缺陷报告触发AI回复比例达4.48%（其余1.26%），且AI辅助报告显著拉升人类维护者用AI核验(+1.64pp, q=0.009)。

## [T2] 论断展开与一手引证

### 1. 维护者复合响应结构与 `4.48%` vs `1.26%` 不对称触发（`ch06_implications_and_recommendations.md#L50-L105`）
- 在涉及 AI 的开源维护者回复中，**`82.0%`** 同时组合了 `≥2` 类行动（其中 Code/API + Fix 达 `908` 例、Code/API + Reproduction 达 `600` 例、Reproduction + Fix 达 `411` 例）。
- AI 介入的缺陷报告收到 AI 介入维护者回复的比例达 **`4.48%`**，而普通报告仅为 **`1.26%`**。

### 2. “AI 报告催生 AI 核验”循环（`#L106-L150`）
- 进一步拆解显示，自动化机器人（bot）回复率并无显著差异，真正显著跃升的是**人类维护者主动借助 AI 处理回复（`+1.33` pp，`q=0.003`）**；该效应主要由**AI 辅助报告驱动（`+1.58` pp，`q=0.005`）**，且集中爆发在**缺陷验证（Validation）环节（`+1.64` pp，`q=0.009`）**，印证开源维护正陷入“以 AI 核验 AI 产出”的军备升级循环。
