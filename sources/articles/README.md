# 同行评议学术论文与专题研究库（`sources/articles/`）

本目录专门存放同行评议期刊论文、集刊论文与专题考证/实证文章（默认信源等级：`epistemic_tier: A`）。

## 一、核心采集方法论：以高质量专著为起点的引文顺藤摸瓜法（Monograph-Seeded Citation Chaining）

严禁在海量数据库中盲目随机搜词；采集核心论文应坚持四步法：
1. **挖掘旗舰专著书目与尾注**：扫描 `sources/monographs/` 中一流专著的 `Bibliography` 与 `Notes`，提取被反复征引或重点商榷的期刊论文；
2. **三类高杠杆优先队列**：
   - 多部权威专著共同征引（Co-cited）的奠基性论文；
   - 直接填补卡片 `perspectives_missing` 或计量模型/核心概念源头的原始论文；
   - 依托地方档案、微观田野或原始普查数据的实证论文；
3. **完整性门禁**：提取 PDF 后核查页数与 `empty_page_ratio`，剔除仅 1–3 页的出版商试读残件并隔离 `needs_ocr` 空扫；
4. **显式写回专著引文溯源（`cited_by_monographs`）**：
   ```bash
   python scripts/extract_book.py --input "inbox/articles/<slug>.pdf" --out-dir "sources/articles/<slug>" --cited-by <monograph_slug_1> <monograph_slug_2>
   ```
   自动生成 `manifest.yaml` 与 `toc.md`，并接入 `python scripts/kb.py locate-chapters` FTS5 章节定位雷达。
