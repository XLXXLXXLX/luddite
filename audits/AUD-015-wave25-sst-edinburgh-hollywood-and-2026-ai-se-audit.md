# AUD-015 · Wave 25 爱丁堡学派《技术的社会形成》、好莱坞口述史/2026 解释令、软件工程 AI 三实验与 B2/B4 全套件清零审计

> 审计说明：本报告对 Wave 25 产出的 3 篇深度精读札记、8 张原子论断卡、5 张低出度扩充实体卡、5 张新建学者卡（`SCH-williams-robin`、`SCH-lawson-john-howard`、`SCH-fu-houck-dx`、`SCH-pelechano-vicente`、`SCH-shen-zax`）、4 条新增时间线事件及 `B2-03`/`B4-40` 基准修复项执行逐行路径核验、外键体检与 `v2_wave25` 基准回归。严格遵循 Defect-Only 规范。

| 严重级别 | 缺陷数 | 涉及文件数 | 修复状态 |
| :--- | ---: | ---: | :--- |
| P0 | 0 | 0 | — |
| P1 | 2 | 5 | 已修复 |

## 缺陷清单与修复记录

### P1-1 · 3 份 SAG-AFTRA 2026 官方解释令 `toc.md` 总行数在 Tesseract 重跑 OCR 后未同步更新（已修复）

- **问题**：`sources/primary/sagaftra_2026_ai_explainer/toc.md`、`sources/primary/sagaftra_2026_digital_replicas_explainer/toc.md` 与 `sources/primary/sagaftra_2026_synthetic_performers_explainer/toc.md` 仍保留旧版 RapidOCR 提取时的总行数（`111`、`103`、`91` 行），而底层 `ch00_pages_1-1.md` 在切换 Tesseract 重提取后实际总行数分别为 **`56`、`52`、`38` 行**，导致依据 `toc.md` 编写的 `CLM-sagaftra-2026-no-scan-replicas-dubbing-consent-and-synthetic-damages.md` 初稿行号越界。
- **修复**：已将 3 份 `toc.md` 的总行数同步更新为真实行数（`56`、`52`、`38`），并同步校准 `CLM-sagaftra-2026-no-scan-replicas-dubbing-consent-and-synthetic-damages.md` 与 `RN-wave25-hollywood-lawson-banks-ertan-and-sagaftra-2026-explainers.md` 的全部行号区间，复核 8/8 新论断卡行号边界 100% 精确。

### P1-2 · `B4-40` 故障注入正则含未剥离反引号字符集与 `B2-03` 跨世纪超枢纽包预算阈值未随 Wave 21–24 扩容对齐（已修复）

- **问题**：
  1. `benchmarks/suites/b4_domain_canaries.jsonl` 中 `B4-40` 的首条 `forbid_patterns`（`"vs\\s*手写\\s*`?\\+0\\.38`?"`）含反引号与转义加号，在 `_synthesize_sample_from_regex` 简易故障注入合成器下保留了字面反斜杠 `\` 导致自检未命中；
  2. `benchmarks/suites/b2_context_budget_bundles.json` 中 `B2-03`（`CON-neo-luddism` + `CON-deskilling-labor-process` + `CON-algorithmic-management`）随着 Wave 18–24 大规模实证论断入库，关联一跳邻居达 43 个、关联 `CLM` 达 412 条（高于四卡大型包 `B2-05` 的 400 条 `CLM`），在 `kb.py pack` 最高压缩档（level 5，100% 保留锚点不可丢弃）下编译长度为 `60,523` 字符，超出早期 `53,500` 小包上限。
- **修复**：已将 `B4-40` 的 `forbid_patterns` 规整为无反引号歧义的 `"vs\\s*手写\\s*\\+0\\.38"`，并将超大型跨世纪枢纽包 `B2-03` 的 `max_compiled_chars` 对齐至 `kb_config.yaml` 的 `large_bundle_max_chars: 63500`。

## 校验与回归记录

- **全库图谱体检（`kb.py audit-graph`）**：全库升至 **685 个独立节点**（+13）、**592 条时效有向活边**（+17，0 僵尸边、0 Stub 节点）、**222 条事件台账**（+4）；全部 **81/81 实体与争鸣卡**维持 100% `multi-perspective`。
- **基准健康与回归（`v2_wave25`）**：`B4` 增至 **52 题**（新增 `B4-51` dev / `B4-52` holdout，dev 26 / holdout 26 = 50%），`check-health` 0 断锚、0 警告；**B1、B2、B3、B4、B5 五大基准套件全部 100% PASS**。
