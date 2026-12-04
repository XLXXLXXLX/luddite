---
id: CLM-chowdhury-2026-ch7-8-92-31pct-cras-below-60pct-signal-67-99pct-human-dominated-merge-and-semgrep-narrow-check-prescription
scholar: SCH-monperrus-gui-chowdhury-agentic-code-review
local_source_path: "sources/articles/cra_2026_code_review_agents_empirical_reality/ch07_7_discussion.md#L7-L120"
entities:
  - CON-vibe-coding-and-agentic-verification-tax
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
  - CON-accountability-sink-and-moral-crumple-zone
debates:
  - DEB-software-engineering-labor-process-and-ai-coding
---

# CLM-chowdhury-2026-ch7-8-92-31pct-cras-below-60pct-signal-67-99pct-human-dominated-merge-and-semgrep-narrow-check-prescription

## [T1] Chowdhury等 (2026) 第7—8节驳“80% PR无需人类评论”宣传：13个CRA中12个（92.31%）信噪比低于60%，纯CRA废弃率34.88%（人类21.60%）；倡停用通用AI审查，改用Semgrep窄域检查并强制人类审批（合并率67.99%）。
[T1] Chowdhury等 (2026) 第7—8节驳“80% PR无需人类评论”宣传：13个CRA中12个（92.31%）信噪比低于60%，纯CRA废弃率34.88%（人类21.60%）；倡停用通用AI审查，改用Semgrep窄域检查并强制人类审批（合并率67.99%）。

## [T2] 论断展开与一手引证

### 1. 反驳“80% PR 无需人类评论”神话：`92.31%` CRA 信噪比低于 `60%` 与 `34.88%` 废弃率（`ch07_7_discussion.md#L7-L80`）
- 在 `3,109` 个 AIDev PR 实证中，纯 CRA 审查合并率仅 **`45.20%`**（纯人类 **`68.37%`**），废弃率高达 **`34.88%`**（人类仅 **`21.60%`**）；`98` 个被关闭纯 CRA PR 中 **`60.2%`** 落入 `0–30%` 极低信噪比区间，**`13` 个独立 CRA 中有 `12` 个（`92.31%`）平均信噪比低于 `60%`**，低质噪声评论大幅加重开发者认知负荷。

### 2. 工程处方：窄域确定性检查（`semgrep-code-getsentry[bot]`）+ 强制人类架构审批（`67.99%` 合并率）（`#L81-L120`）
- 作者提出三项实操规范：将 CRA 配置为安全漏洞与风格违规等**窄域专查**（如高精度表现的 **`semgrep-code-getsentry[bot]`**）而非通用审查；强制合入前**人类批准**（人类主导审查合并率达 **`67.99%`**）；建立由 CRA 评论触发人类评审而非让开发者盲目响应 AI 的工作流。
