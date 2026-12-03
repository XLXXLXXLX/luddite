---
id: CLM-shen-2026-810-reviews-geometric-mean-api-cost-0798-opus-ratio-and-18-of-27-shared-django-defects
title: "沈等2026年量化810次AI代码审查几何平均API成本（Opus中/高比0.798）并证实27次误报中18次检出Django官方补丁共有缺陷"
scholar: SCH-shen-zax
source_work: "Shen, Zhang & Wang (2026), 'How Much Effort Does an AI Code Reviewer Need?'"
local_source_path: sources/articles/shen_2026_ai_code_reviewer_effort_plausible_wrong/ch05_5_discussion.md
source_locator: 'ch05_5_discussion#L8-L89'
source_tier: A
claim_type: empirical-software-engineering
supports_debates:
- DEB-software-engineering-labor-process-and-ai-coding
related_cards:
- CON-software-routinization-and-structured-programming
- CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing
- EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
- CON-technological-determinism
created_at: '2026-12-03'
---

## [T1] 原子论断一句话核心（≤150字）
Shen等（2026）统计810次AI代码审查几何平均API成本：仅Opus 5.5中/高档成本比达0.798（$0.0805/$0.1009，超.70门槛），232次拒绝中216次含具体复现，27次误报中有18次检出Django官方修复共有真实缺陷。

## [T2] 论证逻辑、量化支点与史学坐标
1. **810 次审查的几何平均 API 标价成本与 Opus 5.5 的 `0.798` 中/高档成本比（Figure 4, `#L8-L50`）**：
   - 横跨 **`810` 次审查（每模型每档位 `90` 次）**的每次审查几何平均 API 成本为：**Claude Opus 5.5** 低档 `$0.0397`、中档 `$0.0805`、高档 `$0.1009`（中/高成本比 **`0.798`**，95% BCa `[0.750, 0.849]`，唯一保持在预注册 `.70` H3 门槛之上的模型）；**Sonnet 5.5** 低档 `$0.0210`、中档 `$0.0241`、高档 `$0.0392`（比率 **`0.614`** `[0.573, 0.656]`）；**Haiku 5.5** 低档 `$0.0021`、中档 `$0.0031`、高档 `$0.0063`（比率 **`0.487`** `[0.447, 0.531]`）。
2. **232 次拒绝中的 216 次具体复现与 27 次误报中 18 次检出 Django 官方补丁伴生缺陷（`#L51-L89`）**：
   - **`232` 次拒绝审查中有 `216` 次给出了具体复现步骤**；若剔除 `5` 个仅靠阅读代码即可识破错误的补丁，Opus 从中档升至高档便无额外收益（`50` 题中 `20` vs `19`）；
   - 在对正确补丁的 **`27` 次误报拒绝**中，有 **`18` 次实际抓出了连 Django 官方修复补丁本身也同样存在的真实缺陷**，另有 `5` 次指出了超出当前 Issue 范围的真实缺陷（人工编码将 `17` 项归为超出目标，$\kappa = .20$）。
