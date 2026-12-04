---
id: CLM-rahman-shihab-2026-ch11-five-verdict-mechanisms-pdfme-1059-41-7pct-50x-narrow-ci-and-87-7pct-human-maintenance
scholar: SCH-rahman-begoug-shihab
local_source_path: "sources/articles/rahman_shihab_2026_survival_agent_attributed_code/ch11_11_discussion.md#L16-L138"
entities:
  - CON-vibe-coding-and-agentic-verification-tax
  - CON-software-routinization-and-structured-programming
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
debates:
  - DEB-software-engineering-labor-process-and-ai-coding
---

# CLM-rahman-shihab-2026-ch11-five-verdict-mechanisms-pdfme-1059-41-7pct-50x-narrow-ci-and-87-7pct-human-maintenance

## [T1] Rahman等(2026)第11节揭五大测量机制翻转结论：单PR pdfme#1059占Devin 41.7%行；不按仓库聚类令区间缩窄50倍(15/22降至3/22)；跨88规格最稳健结论是人类承担87.7%后续维护提交。
[T1] Rahman等(2026)第11节揭五大测量机制翻转结论：单PR pdfme#1059占Devin 41.7%行；不按仓库聚类令区间缩窄50倍(15/22降至3/22)；跨88规格最稳健结论是人类承担87.7%后续维护提交。

## [T2] 论断展开与一手引证

### 1. 五大测量选择如何剧烈翻转智能体代码生存结论（`ch11_11_discussion.md#L27-L75`）
- （1）修改判定：行号追踪在 `276,314` 单元上多记约一倍修改，第三方/生成文件将人类行修改率从 `25.0%` 拉高至 `46.5%`；（2）大 PR 集中度：**`pdfme/pdfme#1059` 一单即占全部 Devin 代码行的 `41.7%`**（仅 `4.8%` 被改），导致 Devin 风险比随权重在 `0.90`（按行）、`1.19`（按 PR）与 `1.56`（按 hunk）间巨震；（3）`8` 个月随访剔除 `61.7%` Devin 行并将跨库风险比从 `0.90` 推至 `1.70`；（4）**方差估计**：将 `644,177` 行视作独立样本会使置信区间**缩窄约 `50` 倍**，按仓库聚类后 Devin 跨库“更快被改”显著规格由 `15/22` 暴跌至 `3/22`；（5）关键词规则比三款 LLM 多贴 `584` 个纠错标签，令 Xia & Miller 风险比从 `0.68` 翻转为 `1.37`。

### 2. 跨全部 `88` 规格唯一站得住的稳健结论（`#L76-L112`）
- 人类监督代码（主要受 Copilot 驱动）留存显著更长（仓库内结构定义 `HR=0.717`）；Devin 在仓库内全部 `22` 规格均无显著差异；**人类开发者承担了 `87.7%` 的合并后修改提交**（人类监督类 `88.6%`、Devin `85.7%`），且三组纠错比例经混淆矩阵校正后高度重叠（`24.8%`、`26.1%`、`23.1%`）。
