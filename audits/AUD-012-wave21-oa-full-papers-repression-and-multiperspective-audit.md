# AUD-012 · Wave 21 开放获取全本论文精读、自动化与镇压模型及全库多视角升级对勘审计

> 审计说明：本报告对 Wave 21 新增的 5 篇 `reading-notes/RN-*.md`、13 张 `historiography/claims/CLM-*.md`、2 张 `historiography/scholars/SCH-*.md`、4 张由 `grounded` 升级为 `multi-perspective` 的卡片以及 4 本中文扫描版 PDF 的 OCR 成果执行结构化路径、行号越界、外键一致性与基准回归（`v2_wave20` → `v2_wave21`）对勘。严格遵循 Defect-Only 规范。

| 严重级别 | 缺陷数 | 涉及文件数 | 修复状态 |
| :--- | ---: | ---: | :--- |
| P0 | 0 | 0 | — |
| P1 | 1 | 1 | 已立即闭环修复 |

## P1

### 1. `CLM-xiao-2026-oss-code-churn-rdd-vs-gitclear.md` 本地行号尾端越界 1 行（`#L331-L350` vs 实有 349 行）

`sources/articles/xiao_2026_self_admitted_genai_usage_oss/ch04_impact_of_genai_usage_on_code_churn.md` 全文共 `349` 行，论断卡 YAML `local_source_path` 末尾标注为 `#L331-L350`，越界 1 行。

**historiography/claims/CLM-xiao-2026-oss-code-churn-rdd-vs-gitclear.md**

Target

~~~~text
local_source_path: "sources/articles/xiao_2026_self_admitted_genai_usage_oss/ch04_impact_of_genai_usage_on_code_churn.md#L331-L350"
~~~~

Replacement

~~~~text
local_source_path: "sources/articles/xiao_2026_self_admitted_genai_usage_oss/ch04_impact_of_genai_usage_on_code_churn.md#L331-L349"
~~~~

## 附：全库体检与 `v2_wave21` 基线对照记录

- **全库结构体检（`kb.py audit-graph`）**：647 个独立节点、516 条时效有向关系边、215 条事件台账、0 个 Stub 节点，YAML / `[T1]` 字数 / 外键 / 历法校验 100% 通过。
- **多视角覆盖度**：全库 78/78 实体卡与争鸣卡全部达到 `multi-perspective`（0 张 `stub` / `draft` / `grounded`）。
- **基准回归（`v2_wave20` → `v2_wave21`）**：B1（100%）、B3（书级与精确章 Hit@3 均为 100%，空扫隔离 100%）、B4（正向锚点 100%、陷阱清零 100%、目标卡多视角 100%）、B5（实测长文通过率 100%、超 80k 预算数 0）均保持高位通过；`mean_bundle_chars` 微增 `+196`（52,121 → 52,317），系 4 张实体卡与 `THE-task-displacement-and-reinstatement` 补齐缺失视角所致。
- **外部抓取受限项留档**：`W-110`（Dorschel 2025, *The Social Codes of Tech Workers*, MIT Press OA）因出版商 Cloudflare 403 拦截未能自动抓取，保留于愿望单待手工下载补入 `inbox/batch-k/`。
