# AUD-013 · Wave 23 S 级法政原件、好莱坞/科技民族志/霍布斯鲍姆传记深读与新建枢纽卡对勘审计

> 审计说明：本报告对 Wave 23 新增的 2 份 S 级官方一手法政 PDF（EU `Regulation (EU) 2026/1744`、*Mobley v. Workday* `Doc. 128`）、4 篇深度精读札记、12 张原子论断卡、1 张新建争鸣卡（`DEB-creative-labor-ai-and-collective-bargaining`）、2 张新建概念卡（`CON-automation-repression-and-state-coercion`、`CON-creative-labor-residuals-and-digital-replicas`）及 5 张扩充低边缘度实体卡执行逐行路径校验、外键体检与 `v2_wave23` 基准回归。严格遵循 Defect-Only 规范。

| 严重级别 | 缺陷数 | 涉及文件数 | 修复状态 |
| :--- | ---: | ---: | :--- |
| P0 | 0 | 0 | — |
| P1 | 0 | 0 | — |

## 校验与回归记录

- **新论断卡逐项验尸（12/12 通过）**：全部 12 张新 `CLM-*` 卡的 `local_source_path` 本地文件存在性、行号起止边界、英文原文直引块与 YAML 外键均 100% 通过校验，未检出越界或空锚点。
- **全库图谱体检（`kb.py audit-graph`）**：全库升至 **662 个独立节点**、**555 条时效有向活边**（0 僵尸边、0 Stub 节点）、**215 条事件台账**；全部 **81/81 实体与争鸣卡**均达 `multi-perspective`（0 张 `stub`/`draft`/`grounded`）。
- **基准健康与回归（`v2_wave23`）**：`B4` 增至 **48 题**（新增 `B4-47` dev / `B4-48` holdout，holdout 保持 50%），`check-health` 0 断锚、0 警告。
- **外部受限项留档**：`W-117b`（纽约州审计长 `2024-N-6` 官方 PDF `sga-2026-24n6.pdf`）与 `W-090`（Huzzey & Miller 2020 *Past & Present* `gtz061.pdf`）在全部公开 PDF 端点均遭 Cloudflare `HTTP 403` 挑战，保留原 `web-archive` 卷宗并留待本地浏览器下载补入 `inbox/batch-l/`。
