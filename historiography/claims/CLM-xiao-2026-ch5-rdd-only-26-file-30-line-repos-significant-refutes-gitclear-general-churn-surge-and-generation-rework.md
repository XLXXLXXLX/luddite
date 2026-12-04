---
id: CLM-xiao-2026-ch5-rdd-only-26-file-30-line-repos-significant-refutes-gitclear-general-churn-surge-and-generation-rework
scholar: SCH-xiao-tao
local_source_path: "sources/articles/xiao_2026_self_admitted_genai_usage_oss/ch05_discussion.md#L68-L140"
entities:
  - CON-vibe-coding-and-agentic-verification-tax
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
  - CON-software-routinization-and-structured-programming
debates:
  - DEB-software-engineering-labor-process-and-ai-coding
---

# CLM-xiao-2026-ch5-rdd-only-26-file-30-line-repos-significant-refutes-gitclear-general-churn-surge-and-generation-rework

## [T1] Xiao等(2026)第5节断点回归(RDD)反驳GitClear“代码翻修普遍暴涨”说：仅26个文件级与30个行级仓库显著(行级升15对降15打平)，但显著断点高度集中于代码/测试/正则等生成类任务。
[T1] Xiao等(2026)第5节断点回归(RDD)反驳GitClear“代码翻修普遍暴涨”说：仅26个文件级与30个行级仓库显著(行级升15对降15打平)，但显著断点高度集中于代码/测试/正则等生成类任务。

## [T2] 论断展开与一手引证

### 1. RDD 断点回归证伪“普遍代码翻修暴涨”（`ch05_discussion.md#L68-L91`）
- 针对 GitClear 报告断言 GenAI 引发代码翻修（code churn）飙升并施压代码质量，作者在开源仓库首次自认使用 GenAI 前后实施断点回归（RDD），发现仅有 **`26` 个（文件级）**与 **`30` 个（行级）**仓库呈现显著趋势（`p < 0.05`）。行级显著上升（`15` 个，且多数截断后斜率为负）与显著下降（`15` 个）完全持平；文件级最常见模式亦是截断后呈负斜率（`12` 个），故无法支持“代码翻修普遍上升”的宏观断言。

### 2. 任务分化：生成类辅助最易引发返工（`#L92-L140`）
- 按任务拆解（Table 10）显示，跨所有模型的显著断点均高度集中于**生成类任务**（代码、测试数据、测试方法、正则表达式与注释生成），而优化与维护类任务无一致趋势，说明“从零生成”比“存量优化”更易触发后续返工。
