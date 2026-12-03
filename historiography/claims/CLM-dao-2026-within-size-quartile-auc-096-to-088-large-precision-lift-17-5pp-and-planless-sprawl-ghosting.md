---
id: CLM-dao-2026-within-size-quartile-auc-096-to-088-large-precision-lift-17-5pp-and-planless-sprawl-ghosting
title: "陶等2026年证AI拉取请求在四个规模四分位内AUC达0.82–0.96且无计划蔓延频发幽灵弃单"
scholar: SCH-dao-rajpal-2026-ai-pr-review-effort-and-validation-deskilling
source_work: "Minh Dao et al. (2026), 'Early-Stage Prediction of Review Effort in AI-Generated Pull Requests', MSR '26"
local_source_path: sources/articles/dao_2026_review_effort_ai_pull_requests/ch04_4_robustness_evaluation.md
source_locator: 'ch04_4_robustness_evaluation#L19-L100'
source_tier: A
claim_type: empirical-software-engineering
supports_debates:
- DEB-software-engineering-labor-process-and-ai-coding
related_cards:
- CON-software-routinization-and-structured-programming
- CAS-2024-2026-open-source-ai-slop-revolt-and-policies
- EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
- CON-technological-determinism
created_at: '2026-12-03'
---

## [T1] 原子论断一句话核心（≤150字）
Dao等（2026）证AI拉取请求在四个规模四分位内AUC达0.82–0.96，大型PR的Precision@20%较纯规模基线跃升17.5个百分点，按文件足迹可瞬时拦截69%高负担PR，而无计划蔓延易引发幽灵弃单。

## [T2] 论证逻辑、量化支点与史学坐标
1. **四个代码规模四分位内的 AUC 稳健性与大型 PR `+17.5pp` 精度跃升（Table 4 & Table 5, `#L19-L53`）**：
   - 在全部测试集按变更行数（LOC）切分的四个四分位内，审查负担预测模型均保持强区分度：小型 PR（`Q1: <51 LOC`, $N=1,699$）**AUC `0.96`**、中型 PR（`Q2: 51–124 LOC`, $N=1,666$）**AUC `0.88`**、大型 PR（`Q3: 124–324 LOC`, $N=1,682$）**AUC `0.82`**、超大型 PR（`Q4: >324 LOC`, $N=1,680$）**AUC `0.88`**；
   - 在 `Precision@20%` 指标上（Table 5），引入语义与结构特征的完整模型较纯规模基线（Size-Only）在**大型 PR 四分位（Large Q3）跃升 `+17.5` 个百分点（`0.329 -> 0.504`）**，在中型与小型四分位亦分别提升 `+7.5pp`（`0.495 -> 0.570`）与 `+2.7pp`（`0.824 -> 0.851`）。
2. **忽略文本描述拦截 69% 高负担 PR 的断路器与双态幽灵弃单（`#L54-L100`）**：
   - 由于智能体“言少而触多（'tell' less than they 'touch'）”，维护者忽略 PR 描述文本、直接按文件触碰足迹设卡即可**在提交瞬间拦截 `69%` 的高审查负担 PR**；
   - **`28.3%`** 的简单智能体 PR 被瞬时合并，但进入多轮审查的非瞬时 PR 接受率跌至 **`68.7%`** 并频发静默幽灵弃单（silent abandonment），缺乏显式计划的跨文件蔓延（`"plan-less sprawls"`）是高违约风险的交互债务。
