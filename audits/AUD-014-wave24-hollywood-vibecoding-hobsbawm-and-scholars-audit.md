# AUD-014 · Wave 24 好莱坞劳工史、Vibe Coding、霍布斯鲍姆原典对勘与学者/时间线扩充审计

> 审计说明：本报告对 Wave 24 五路并发产出的 3 篇深度精读札记、7 张原子论断卡、5 张低边缘度扩充实体卡、3 张新建学者卡（`SCH-evans-richard`、`SCH-chabal-emile`、`SCH-raymond-dillon`）及 3 条新增时间线里程碑执行逐行路径核验、中英原典定量对勘、全库图谱体检与 `v2_wave24` 基准回归。严格遵循 Defect-Only 规范。

| 严重级别 | 缺陷数 | 涉及文件数 | 修复状态 |
| :--- | ---: | ---: | :--- |
| P0 | 1 | 2 | 已修复 |
| P1 | 1 | 1 | 已修复 |

## 缺陷清单与修复记录

### P0 · 中英原典定量误译（1 项，已修复）

- **问题**：`reading-notes/RN-hobsbawm-1959-primitive-rebels-labour-sects.md#L76` 与 `historiography/claims/CLM-hobsbawm-1959-labour-sects-and-primitive-methodism.md#L38` 在转述霍布斯鲍姆《原始的叛乱》第 8 章关于 1850 年原始卫理公会礼拜堂数（1,555 间）与卫斯理派牧师数（1,034 人）的比例时，将英文习惯用法 `"half as many chapels again"` 误译为“几近……的一半 / 近 1/2”。
- **核证**：对照英文原版 `sources/monographs/hobsbawm_1959_primitive_rebels_en/ch00_pages_1_25.md#L1999` 原文 `"This may explain why in 1850 the Primitives had half as many chapels again as the Wesleyans had ministers – 1555 and 1034 respectively"`，实为**“多出一半 / 达 1.5 倍”**（1,555 / 1,034 ≈ 1.504）。
- **修复**：已同步修正上述 2 处既有笔记与论断卡表述，并在 `benchmarks/suites/b4_domain_canaries.jsonl` 新增回归金丝雀 `B4-49` 防止回退。

### P1 · 本地源码行号边界越界（1 项，已修复）

- **问题**：`historiography/claims/CLM-prindle-1988-sag-internal-stratification-and-ideological-factions.md#L8` 的 `local_source_path` 出现 2 处 `+1` 行号越界：`ch00_pages_1-25.md#L363-L563`（实际总行 `562`）与 `ch08_pages_201-225.md#L9-L1272`（实际总行 `1271`）。
- **修复**：已修正为 `#L363-L562` 与 `#L9-L1271`，全部 7 张 Wave 24 新论断卡的本地路径与行号边界经脚本复核 100% 通过。

## 校验与回归记录

- **全库图谱体检（`kb.py audit-graph`）**：全库升至 **672 个独立节点**、**575 条时效有向活边**（0 僵尸边、0 Stub 节点）、**218 条事件台账**；全部 **81/81 实体与争鸣卡**维持 100% `multi-perspective`。
- **基准健康与回归（`v2_wave24`）**：`B4` 增至 **50 题**（新增 `B4-49` dev / `B4-50` holdout，dev 25 / holdout 25 = 50%），`check-health` 0 断锚、0 警告。
