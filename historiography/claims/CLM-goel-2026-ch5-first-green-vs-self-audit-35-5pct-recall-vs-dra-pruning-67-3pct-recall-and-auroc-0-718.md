---
id: CLM-goel-2026-ch5-first-green-vs-self-audit-35-5pct-recall-vs-dra-pruning-67-3pct-recall-and-auroc-0-718
scholar: SCH-goel-steenhoek-hu-microsoft
local_source_path: "sources/articles/goel_2026_coding_agents_over_edit/ch05_discussion_and_limitations.md#L9-L86"
entities:
  - CON-vibe-coding-and-agentic-verification-tax
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
  - CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing
debates:
  - DEB-software-engineering-labor-process-and-ai-coding
---

# CLM-goel-2026-ch5-first-green-vs-self-audit-35-5pct-recall-vs-dra-pruning-67-3pct-recall-and-auroc-0-718

## [T1] Goel等(2026)第5节对比三类冗余清理：首次全绿仅降2.0%单元；自审召回仅35.5%(κ=0.39)且破1.8%补丁；DRA+Oagent+P2P剪枝召回67.3%、NPcode升至0.975，AUROC达0.718。
[T1] Goel等(2026)第5节对比三类冗余清理：首次全绿仅降2.0%单元；自审召回仅35.5%(κ=0.39)且破1.8%补丁；DRA+Oagent+P2P剪枝召回67.3%、NPcode升至0.975，AUROC达0.718。

## [T2] 论断展开与一手引证

### 1. SWE-bench Verified 三种补丁瘦身机制横向对比（`ch05_discussion_and_limitations.md#L9-L58`）
- **First green 提前截断**（`3,031` 份补丁）：`97.3%` 仍可通过测试，但仅净删 `2.0%` 代码单元（`NPcode` 仅从 `0.700` 微升至 `0.710`）。
- **模型自审（Self-audit）**（`17` 模型、`6,345` 份补丁）：精确率 `65.7%`，但**召回率仅 `35.5%`**（一致性 `κ=0.39`），还会破坏 `1.8%` 已通过补丁（`NPcode` `0.924 -> 0.944`）。
- **DRA + `Oagent+P2P` 剪枝**（`2,495` 份补丁）：**召回率飙升至 `67.3%`**（精确率 `46.3%`），将 `NPcode` 由 `0.936` 推高至 **`0.975`**，且 `89.1%` 补丁仍维持通过。

### 2. 外部效度检验：AUROC `0.718` vs 单元尺寸 `0.478`（`#L59-L86`）
- 在 `6,596` 个实例、`14,591` 个代码单元上对照真实开发者补丁，DRA 冗余标记预测“补丁外无关修改”的 **AUROC 达 `0.718`**，显著优于单纯按代码单元体积筛查的 `0.478`。
