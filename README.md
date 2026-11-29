<img src="assets/icon.svg" width="64" height="64" alt="">

# 卢德运动与卢德主义（1750–2030）研究知识库

本仓库是基于 [`framework/`](./framework/README.md)（Scholar KB Framework）构建的**社会学 / 历史社会学多层级研究知识库**，研究范围覆盖 **1750–2030 年**间从英国前工业手工行会与经典卢德运动（1811–1817），经工业资本主义与劳动过程变迁，直至当代新卢德主义、平台算法管理与人工智能时代技术政治的长时段演变。

## 核心配置与文档

- **学科定位**：社会学研究（`sociology`，兼顾历史社会学、劳工史、技术政治与社会运动视角）
- **覆盖时段**：`1750–2030`（标准公历 `gregorian`）
- **项目配置**：[`kb_config.yaml`](./kb_config.yaml)
- **双模态与多 Agent 编排总纲**：[`AGENTS.md`](./AGENTS.md)
- **模型路由配置**：[`config/agent_models.json`](./config/agent_models.json)
- **框架引擎子模块**：[`framework/`](./framework/README.md)
- **L0 宏观分期草案**：[`timeline/L0_macro_epochs.md`](./timeline/L0_macro_epochs.md)
- **概念系谱排雷总表**：[`glossary/CONCEPT_GENEALOGY_INDEX.md`](./glossary/CONCEPT_GENEALOGY_INDEX.md)
- **待寻文献与档案愿望单**：[`BIBLIOGRAPHY_WISHLIST.md`](./BIBLIOGRAPHY_WISHLIST.md)

## 目录结构

```text
.
├── inbox/                # 待拆解的原始 PDF/EPUB/DOCX/DjVu（Git 忽略二进制文件）
├── sources/              # 拆解后的分章文本、toc.md、manifest.yaml（monographs/primary/fieldwork/articles/web-archive）
├── reading-notes/        # 整章顺读精读札记与外网调研简报
├── historiography/       # 学者档案（SCH-*）、学术争鸣（DEB-*）、带页码原文直引的原子论断（CLM-*）
├── cards/                # 三层定长实体/概念/案例/理论卡（[T1]/[T2]/[T3] + 2.2 时效边表）
├── graph/                # 多语种译名表（aliases.yaml）与单一真源边表（edges.jsonl）
├── timeline/             # 底层台账（events_ledger.jsonl）与 L0–L3 多尺度时间线
├── data/                 # 定量微序列与统计口径防线（DATA-*）
├── glossary/             # 概念系谱与语义漂移排雷总表
├── audits/               # 异源模型 Defect-Only 交叉审计报告
├── benchmarks/           # B1–B5 基准套件、基线与回归门禁
├── config/               # 多 Agent 三层算力路由配置
├── scripts/              # 指向 framework/engine 的薄包装入口
└── framework/            # Scholar KB Framework Git Submodule
```

## 原始文献下载（Google Drive 镜像）

出于版权与仓库体积考虑，`inbox/` 下的原始 PDF / EPUB 二进制文献以及 `sources/` 下拆解出的分章正文均被 `.gitignore` 屏蔽，未推送至 Git 远端。Clone 本仓库后，如需本地查阅原书或重新拆解，可前往以下 Google Drive 目录下载全部原始文件并放入 `inbox/`：

- **原始二进制文献归档**：<https://drive.google.com/drive/folders/1LKRAun4Lteza-7pyK4aaa2IDAWniWbFN?usp=sharing>

## 常用命令

推荐使用项目虚拟环境 `.venv\Scripts\python` 执行全部工具命令：

```powershell
# 1. 扫描投递箱并记录 Git 清单
.venv\Scripts\python scripts/kb.py scan-inbox --write

# 2. 拆解文献（自动注入页码锚点并隔离纯扫描空书）
.venv\Scripts\python scripts/extract_book.py --input inbox/<file> --out-dir sources/<category>/<slug>

# 3. FTS5 全语料章节定位雷达
.venv\Scripts\python scripts/kb.py locate-chapters "关键词" --top 8

# 4. 动态编译防偏斜 1-Hop 上下文包
.venv\Scripts\python scripts/kb.py pack <CARD_ID>

# 5. 全量同步译名表、2.2 时效边表、时间线并执行图谱体检
.venv\Scripts\python scripts/sync_graph_and_packs.py

# 6. 运行 B1–B5 基准健康度与回归门禁
.venv\Scripts\python benchmarks/run_benchmarks.py check-health
.venv\Scripts\python benchmarks/run_benchmarks.py run --save-baseline init_v1
```
