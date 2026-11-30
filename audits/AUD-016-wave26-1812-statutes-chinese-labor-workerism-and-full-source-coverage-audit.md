# AUD-016 · Wave 26 1812 英国治安三法、中文马列卢/中国算法与机器霸权、批判期刊/工人主义、新卢德/STS 经典及全库 475 张论断卡路径边界零盲区审计

> 审计说明：本报告对 Wave 26 新增的 3 篇深度精读札记、8 张原子论断卡、5 张新建学者卡（`SCH-lenin-lukacs-taylorism`、`SCH-chen-sun-xu-chinese-labor`、`SCH-panzieri-bologna-workerism`、`SCH-mumford-illich-berry-convivial`、`SCH-tan-nedzhvetskaya-cait`）、5 张低出度扩充实体卡、4 条新增时间线事件及全库 475 张 `CLM-*` 卡的 `local_source_path` 文件存在性与行号边界执行逐行校验。严格遵循 Defect-Only 规范。

| 严重级别 | 缺陷数 | 涉及文件数 | 修复状态 |
| :--- | ---: | ---: | :--- |
| P0 | 0 | 0 | — |
| P1 | 2 | 29 | 已修复 |

## 缺陷清单与修复记录

### P1-1 · 8 张早期好莱坞专题论断卡缺失 `local_source_path` 字段（已修复）

- **问题**：Wave 17 阶段生成的 8 张好莱坞专题论断卡（`CLM-banks-fisk-wga-foundations-credits-and-separated-rights.md`、`CLM-fisk-wga-work-for-hire-governance-and-working-rules.md`、`CLM-fortmueller-working-actors-precarity-and-2012-sag-aftra-merger.md`、`CLM-prindle-segrave-horne-sag-origins-democracy-and-cold-war.md`、`CLM-sagaftra-2023-2026-primary-moa-replicas-synthetics-and-pensions.md`、`CLM-svelch-sagaftra-2016-2025-video-game-strikes-and-voice-ai.md`、`CLM-wga-2007-2008-new-media-strike-and-solidarity-networks.md`、`CLM-wga-2023-2026-primary-moa-ai-guardrails-and-licensing.md`）仅声明了 `source_work` 与 `reading_note`，缺失 `local_source_path` 字段，导致 `wga_2023_mba_moa`、`wga_2026_mba_moa`、`wga_2023_usco_ai_comment`、`wga_sagaftra_2026_nyt_openai_amicus`、`wga_screen_credits_manual_2021`、`wgaw_constitution_2016`、`sagaftra_2026_summary` 等已精读目录在 `CLM` 层面的路径覆盖统计为 0。
- **修复**：已依据各卡正文行号引用补齐精确到文件与行号区间的 `local_source_path`。

### P1-2 · 21 张早期历史论断卡引用旧版分章文件名或行号上限超出重提取后的实际文件行数（已修复）

- **问题**：全库 475 张 `CLM` 扫描发现，14 张早期论断卡（含 Hammond 1919 4 张、Mill 1848 3 张、Thompson 1963 中译本 7 张）仍引用旧版分章文件名（如 `ch20_01_第十四章_替天行道_1_黑灯照.md`，后已归并为 `ch20_第十四章_替天行道.md`），另有 7 张论断卡（`CLM-brynjolfsson-raymond-2026`、`CLM-cwa-challenger-wilmers-2026`、`CLM-oss-policies-2024-2026`、`CLM-qian-1988`、`CLM-willison-ronacher-karpathy-2025-2026`、`CLM-hobsbawm-rude-1969-appendix-i-ii-county-matrix`、`CLM-tilly-1995-repertoire-transformation-parochial-to-modular`）的行号终点超出了当前文件实际总行数。
- **修复**：已将上述 21 张论断卡的 `local_source_path` 全部对齐至当前 `sources/` 下的真实章节文件名与精确行号上限。经脚本复核，**全库 475/475 张 `CLM` 卡 100% 携带合法 `local_source_path` 且 0 缺失文件、0 行号越界**。

## 校验与回归记录

- **全库图谱体检（`kb.py audit-graph`）**：全库升至 **698 个独立节点**（+13）、**607 条时效有向活边**（+15，0 僵尸边、0 Stub 节点）、**226 条事件台账**（+4）；全部 **81/81 实体与争鸣卡**维持 100% `multi-perspective`。
- **基准健康与回归（`v2_wave26`）**：`B4` 增至 **54 题**（新增 `B4-53` dev / `B4-54` holdout，dev 27 / holdout 27 = 50%），`check-health` 0 断锚、0 警告；**B1、B2、B3、B4、B5 五大基准套件全部 100% PASS**。
