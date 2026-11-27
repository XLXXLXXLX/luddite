# AUD-007 · Wave 16 反数据中心扩张、公用事业费率与 AI 遏制议程异源审计

审计方为 OpenAI 模型家族，被审产出由 Gemini 与 Grok 撰写。审计覆盖四张实体卡、专题编年和对应 E06 条目、表 16、概念系谱、两张争鸣卡、13 张论断卡、五份卷宗及简报和档案索引的相关条目。

| 严重级别 | 缺陷数 | 涉及文件数 | 替换片段数 |
| :--- | ---: | ---: | ---: |
| P0 | 8 | 18 | 68 |
| P1 | 4 | 6 | 9 |
| P2 | 2 | 2 | 2 |
| 合计（文件去重） | 14 | 20 | 79 |

79 条 Target 均以 UTF-8 读取并统一换行后核对，每条在目标文件精确出现一次。按报告顺序在内存模拟替换并复核四张实体卡摘要长度及 JSONL 格式。

## P0

### P0-01 Cerrillos 的居民用水分母与精确倍数无原文依据

Hao 正文 ch17 第 170–173 行给出拟用饮用水 169 升/秒，并写 “more than one thousand times”，比较对象为约 8.8 万居民一年消费。ch38 第 394–398 行只交代访谈和 CIPER 来源，两处均未给居民总量、年份或单位。169×31,536,000＝5,329,584,000 升（约 53.30 亿升），仅是持续按该流量运行的年化情景。509.8 万升相当于约 0.159 升/人/日。用它可机械算得约 1,045 倍，但本地文本无法证实该分母，也不能自行改成十亿升或立方米。

[historiography/claims/CLM-hao-2025-hyperscale-compute-water-and-energy-extraction.md:41](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-hao-2025-hyperscale-compute-water-and-energy-extraction.md:41>)

**Target**

```text
拟从全国唯一公有供水系统每秒抽取 169 升饮用水（年计 53.30 亿升，为 Cerrillos 约 8.8 万居民 2019 年全年总用水量 509.8 万升的 1,045 倍）
```

**Replacement**

```text
拟按每秒 169 升饮用水为服务器冷却（若全年持续按该流量运行，约 53.30 亿升）；Hao 称其超过当地约 8.8 万居民全年用水量的千倍，未列出该分母
```

[historiography/claims/CLM-hao-2025-hyperscale-compute-water-and-energy-extraction.md:52](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-hao-2025-hyperscale-compute-water-and-energy-extraction.md:52>)

**Target**

```text
智利 Cerrillos “1,045 倍”系以 Google 环评最大峰值（169 升/秒全年满载）除以该市 2019 年公有水务总供给量得出，代表环评允许上限而非实测均值
```

**Replacement**

```text
Hao 写 Cerrillos 拟用水量超过当地居民年用水量的千倍，但未列出居民年用水量或计算依据；169 升/秒是申报方案的拟用流量，年化数值仅为持续运行情景
```

[cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:27](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:27>)

**Target**

```text
揭露每秒 **169 升**饮用水上限——为当地 8.8 万居民 2019 年公有供水总量的 1,045 倍
```

**Replacement**

```text
发现申报方案估计每秒用 **169 升**饮用水；Hao 称超过当地约 8.8 万居民年用水量的千倍，未列分母
```

[cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:54](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:54>)

**Target**

```text
智利环评上限 **169 升/秒**（年 53.30 亿升 = 当地 8.8 万居民 2019 年公有水务供给 509.8 万升的 **1,045 倍**）
```

**Replacement**

```text
智利环评申报拟用 **169 升/秒**（持续一年约 53.30 亿升；Hao 的逾千倍比较缺居民用水分母）
```

[cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:54](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:54>)

**Target**

```text
智利 1,045 倍系环评最大峰值满载上限而非实测均值
```

**Replacement**

```text
智利 53.30 亿升为按申报流量推算的满年情景
```

[cards/concepts/CON-ai-infrastructure-and-resource-extraction.md:58](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-ai-infrastructure-and-resource-extraction.md:58>)

**Target**

```text
智利 Cerrillos 环评上限 **169 升/秒（1,045 倍）**
```

**Replacement**

```text
智利 Cerrillos 环评申报拟用 **169 升/秒**
```

[cards/concepts/CON-ai-infrastructure-and-resource-extraction.md:58](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-ai-infrastructure-and-resource-extraction.md:58>)

**Target**

```text
Cerrillos 1,045 倍系环评最大峰值满载上限
```

**Replacement**

```text
Hao 的 Cerrillos 逾千倍比较缺居民年用水分母
```

[cards/concepts/CON-ai-infrastructure-and-resource-extraction.md:26](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-ai-infrastructure-and-resource-extraction.md:26>)

**Target**

```text
智利 Cerrillos（环评上限 169 升/秒）
```

**Replacement**

```text
智利 Cerrillos（申报方案估计 169 升/秒）
```

[glossary/CONCEPT_GENEALOGY_INDEX.md:181](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:181>)

**Target**

```text
智利 Cerrillos“1,045 倍”系环评许可峰值对公有水务供给比而非实测均值
```

**Replacement**

```text
Hao 对智利 Cerrillos 的逾千倍比较未列居民年用水分母
```

[historiography/debates/DEB-luddism-to-neo-luddism-continuity.md:70](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-luddism-to-neo-luddism-continuity.md:70>)

**Target**

```text
Cerrillos“1,045 倍”系环评许可上限比
```

**Replacement**

```text
Hao 对 Cerrillos 的逾千倍比较未列居民年用水分母
```

[data/DATA-01-luddism-wages-and-automation-series.md:316](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:316>)

**Target**

```text
Google 环评峰值 `169` 升/秒（年满载 `53.30` 亿升）
```

**Replacement**

```text
Google 环评申报估计 `169` 升/秒（按该流量持续一年约 `53.30` 亿升）
```

### P0-02 Cerrillos 判决的救济、当事人及作用范围被写宽

智利第二环境法院 2024-02-27 官方摘要记载部分撤销该项目原环境批准，并命环境评估退回补评含水层及气候影响。法院仅部分支持居民 Claudia Fuentes 的申诉，市政府撤回其申诉。Hao ch17 第 233 行的概括压缩了判决范围。 [智利第二环境法院裁判摘要](https://tribunalambiental.cl/sentencia-r27-270-2020-cerrillos-data-center/)

[historiography/claims/CLM-hao-2025-hyperscale-compute-water-and-energy-extraction.md:41](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-hao-2025-hyperscale-compute-water-and-energy-extraction.md:41>)

**Target**

```text
圣地亚哥 Cerrillos 胜利（MOSACAT 诉 Google）
```

**Replacement**

```text
圣地亚哥 Cerrillos 水权动员与环评诉讼
```

[historiography/claims/CLM-hao-2025-hyperscale-compute-water-and-energy-extraction.md:41](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-hao-2025-hyperscale-compute-water-and-energy-extraction.md:41>)

**Target**

```text
，并经 2020 年起诉于 2024 年赢得智利环境法院禁止耗水数据中心的判决
```

**Replacement**

```text
。居民 Claudia Fuentes 于 2020 年提出申诉，智利第二环境法院于 2024 年部分撤销该项目的环境批准并责令补评
```

[cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:27](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:27>)

**Target**

```text
并于 **2024 年**获智利环境法院禁令
```

**Replacement**

```text
；**2024 年**智利第二环境法院部分撤销该项目的环境批准并责令补评
```

[cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:54](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:54>)

**Target**

```text
MOSACAT 诉 Google（智利）
```

**Replacement**

```text
MOSACAT 社区动员与居民 Claudia Fuentes 环评申诉（智利）
```

[cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:54](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:54>)

**Target**

```text
`2024` 环境法院判禁
```

**Replacement**

```text
`2024` 环境法院部分撤销该项目环境批准并责令补评
```

### P0-03 PJM 把反事实容量收入写成跨年价格涨幅份额

22→147 亿美元与 28.92→269.92 美元/MW-日的约 +568% 与 +833% 计算正确。Monitoring Analytics 情景 88 的 93.32 亿美元为实际收入 146.87 亿与反事实 53.55 亿之差，占实际拍卖收入 63.5%，相对反事实增加 174.3%。IEEFA 把约 63% 表述成价格涨幅份额，93.32 亿除以跨年增加的约 125 亿实际约为 74.7%。2026/27 的 72.71 亿美元相对反事实 88.53 亿增加 82.1%，占实际收入约 45.1%。三场 231 亿是各场反事实差额之和。 [2025/26 情景 88](https://www.monitoringanalytics.com/reports/Reports/2025/IMM_Analysis_of_the_20252026_RPM_Base_Residual_Auction_Part_G_20250603_Revised.pdf) · [2026/27 情景 4](https://www.monitoringanalytics.com/reports/Reports/2025/IMM_Analysis_of_the_20262027_RPM_Base_Residual_Auction_Part_A_20251001.pdf) · [跨场汇总表](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)

[timeline/L2_chronicles/L2_2024_2026_us_data_center_and_ai_restraint.md:11](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_2024_2026_us_data_center_and_ai_restraint.md:11>)

**Target**

```text
数据中心占2025/26价格涨幅的63%（93亿美元），占2026/27容量市场收入增幅的82.1%（72.71亿美元），2025/26–2027/28三场合计增231亿美元
```

**Replacement**

```text
对 2025/26 拍卖，计入既有及预测数据中心负荷使容量市场收入较无该负荷的反事实情景增加约 93.32 亿美元（相当于实际收入的 63.5%）；2026/27 同类反事实差额为 72.71 亿美元（较反事实收入增加 82.1%）；2025/26–2027/28 三场情景差额约 231 亿美元
```

[timeline/events_ledger.jsonl:133](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:133>)

**Target**

```text
数据中心占2025/26价格涨幅的63%（93亿美元），占2026/27容量市场收入增幅的82.1%（72.71亿美元），2025/26–2027/28三场合计增231亿美元
```

**Replacement**

```text
对 2025/26 拍卖，计入既有及预测数据中心负荷使容量市场收入较无该负荷的反事实情景增加约 93.32 亿美元（相当于实际收入的 63.5%）；2026/27 同类反事实差额为 72.71 亿美元（较反事实收入增加 82.1%）；2025/26–2027/28 三场情景差额约 231 亿美元
```

[cards/events/EVT-2024-2026-us-data-center-backlash-and-moratoriums.md:62](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-2024-2026-us-data-center-backlash-and-moratoriums.md:62>)

**Target**

```text
| Monitoring Analytics 归因双分母 | IEEFA（2025-07-30）转述其归因：数据中心占2025/26拍卖**价格涨幅的63%**（合**93亿美元**）；2026年州市场报告第一卷称，数据中心负荷占2026/27基线拍卖**容量市场收入增幅的82.1%**（约**72.71亿美元**），2025/26–2027/28三场合计增**231亿美元**。 | 63%与82.1%分母不同，不可互换，亦无监测机构官方公布的“60%–80%”区间；居民账单增量（如DC Pepco总增21美元/月、其中容量约10美元/月；西马里兰18美元/月；俄亥俄16美元/月）分母各异。 |
```

**Replacement**

```text
| Monitoring Analytics 归因双分母 | 对 2025/26 拍卖，计入既有及预测数据中心负荷使容量市场收入较无该负荷的反事实情景增加约 93.32 亿美元（相当于实际收入的 63.5%）；2026/27 同类反事实差额为 72.71 亿美元（较反事实收入增加 82.1%）；2025/26–2027/28 三场情景差额约 231 亿美元。 | 两个百分数的分母分别为实际拍卖收入和反事实拍卖收入。居民账单增量（如DC Pepco总增21美元/月、其中容量约10美元/月；西马里兰18美元/月；俄亥俄16美元/月）分母各异。 |
```

[cards/concepts/CON-ai-infrastructure-and-resource-extraction.md:25](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-ai-infrastructure-and-resource-extraction.md:25>)

**Target**

```text
测算数据中心负荷预期占 `2025/26` 拍卖**价格涨幅的 `63%`（93 亿美元）**，另按容量收入口径占 `2026/27` 拍卖**容量市场收入增幅的 `82.1%`（72.71 亿美元）**，2025/26–2027/28 三场合计增加 231 亿美元
```

**Replacement**

```text
的情景分析显示，对 2025/26 拍卖，计入既有及预测数据中心负荷使容量市场收入较无该负荷的反事实情景增加约 93.32 亿美元（相当于实际收入的 63.5%）；2026/27 同类反事实差额为 72.71 亿美元（较反事实收入增加 82.1%）；2025/26–2027/28 三场情景差额约 231 亿美元
```

[cards/concepts/CON-ai-infrastructure-and-resource-extraction.md:55](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-ai-infrastructure-and-resource-extraction.md:55>)

**Target**

```text
   | **Monitoring Analytics 归因占比** | 2025/26 价格涨幅 **`63%`**（$9.3B）；2026/27 容量收入增幅 **`82.1%`**（$7.271B）；三场合计 **`$23.1B`** | IEEFA 转述（2025-07-30）与 2026 州市场报告卷一（`S级`） | `63%` 与 `82.1%` 属不同交付年与会计分母，严禁捏造“官方 60%–80% 区间” |
```

**Replacement**

```text
   | **Monitoring Analytics 反事实估算** | 对 2025/26 拍卖，计入既有及预测数据中心负荷使容量市场收入较无该负荷的反事实情景增加约 93.32 亿美元（相当于实际收入的 63.5%）；2026/27 同类反事实差额为 72.71 亿美元（较反事实收入增加 82.1%）；2025/26–2027/28 三场情景差额约 231 亿美元 | 监测机构容量拍卖情景 88 与情景 4 | 两个百分数的分母分别为实际拍卖收入和反事实拍卖收入 |
```

[data/DATA-01-luddism-wages-and-automation-series.md:313](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:313>)

**Target**

```text
| PJM 区域电网容量拍卖总负荷费用 vs 单位容量出清价及数据中心归因（`2024/25–2026/27`） | **对负荷总费用**：`2023/24` 与 `2024/25` 各 **`$22` 亿** → `2025/26` **`$147` 亿**（**`6.68` 倍 / 约 `+568%`**，出清非能效容量 `135,684 MW`、备用裕度 `18.6%`）；**RTO 出清单价**：`2024/25` **`$28.92/MW-日`** → `2025/26` **`$269.92/MW-日`**（**`9.33` 倍 / 约 `+833%`**；BGE 区 `$466.35`、Dominion 区 `$444.26`）→ `2026/27` **`$329.17/MW-日`**。**Monitoring Analytics 归因**：数据中心占 `2025/26` **价格涨幅的 `63%`（`$93` 亿）**；另在 `2026` 报告卷一占 `2026/27` **容量市场收入增幅的 `82.1%`（`$72.71` 亿）**，`2025/26–2027/28` 三场合计增 **`$231` 亿**。居民月账单估计（`2025` 年中）：特区 Pepco 总账单 `+$21/月`（其中容量费约 **`+$10/月`**）、西马里兰容量约 `+$18/月`、俄亥俄约 `+$16/月` | PJM *2025/2026 Base Residual Auction Report*（2024-07 开标）执行摘要；IEEFA（Cathy Kunkel, 2025-07-30）转述 Monitoring Analytics；档案 `2024-2026-pjm-capacity-spike-and-data-center-watch.md`；札记 `RN-us-2024-2026-data-center-moratorium-and-ai-restraint.md`。分母覆盖 PJM 13 州及华盛顿特区容量市场 | `S级`（拍卖报告与监管监测数据）。**严禁将总费用涨幅（`+568%`）误写为 `+800%`**；**严禁将 `63%`（2025/26 价格增量份额）与 `82.1%`（2026/27 收入增量份额）捏造为官方公布“60%–80% 区间”**；居民月度美元数为各州消费者顾问分区估算，不可合并为全区统一常数 |
```

**Replacement**

```text
| PJM 区域电网容量拍卖总负荷费用 vs 单位容量出清价及数据中心归因（`2024/25–2026/27`） | **对负荷总费用**：`2023/24` 与 `2024/25` 各 **`$22` 亿** → `2025/26` **`$147` 亿**（**`6.68` 倍 / 约 `+568%`**，出清非能效容量 `135,684 MW`、备用裕度 `18.6%`）；**RTO 出清单价**：`2024/25` **`$28.92/MW-日`** → `2025/26` **`$269.92/MW-日`**（**`9.33` 倍 / 约 `+833%`**；BGE 区 `$466.35`、Dominion 区 `$444.26`）→ `2026/27` **`$329.17/MW-日`**。对 2025/26 拍卖，计入既有及预测数据中心负荷使容量市场收入较无该负荷的反事实情景增加约 93.32 亿美元（相当于实际收入的 63.5%）；2026/27 同类反事实差额为 72.71 亿美元（较反事实收入增加 82.1%）；2025/26–2027/28 三场情景差额约 231 亿美元。居民月账单估计（`2025` 年中）：特区 Pepco 总账单 `+$21/月`（其中容量费约 **`+$10/月`**）、西马里兰容量约 `+$18/月`、俄亥俄约 `+$16/月` | PJM *2025/2026 Base Residual Auction Report*（2024-07 开标）执行摘要；IEEFA（Cathy Kunkel, 2025-07-30）转述 Monitoring Analytics；档案 `2024-2026-pjm-capacity-spike-and-data-center-watch.md`；札记 `RN-us-2024-2026-data-center-moratorium-and-ai-restraint.md`。分母覆盖 PJM 13 州及华盛顿特区容量市场 | `S级`（拍卖报告与监管监测数据）。**严禁将总费用涨幅（`+568%`）误写为 `+800%`**；居民月度美元数为各州消费者顾问分区估算，不可合并为全区统一常数 |
```

[historiography/claims/CLM-pjm-dcw-2024-2026-capacity-cost-shift-and-project-blockages.md:27](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-pjm-dcw-2024-2026-capacity-cost-shift-and-project-blockages.md:27>)

**Target**

```text
2024–2026 年美国反数据中心浪潮得以跨越党派边界（从蓝州公用事业选举扩展至 49 州 833 个地方抗议团体），其直接物质触发器是**区域电网容量市场规则将超算负荷预期前置社会化为普通居民电费涨幅**：在覆盖大西洋中部与中西部 13 州及华盛顿特区的 PJM 电网 2025/2026 交付年容量拍卖中，全系统对负荷总费用从 **22 亿美元跃升至 147 亿美元（`+568%`）**，RTO 出清单价从 **28.92 升至 269.92 美元/MW-日（`+833%`）**，独立市场监测机构测算数据中心负荷预期占该场价格涨幅的 **63%（93 亿美元）**，直接催化了 2025 年至 2026 年初地方层面对数百亿美元数据中心项目的密集阻击与延期。
```

**Replacement**

```text
PJM 2025/26 交付年的容量拍卖中，全系统对负荷总费用从 **22 亿美元跃升至 147 亿美元（`+568%`）**，RTO 出清单价从 **28.92 升至 269.92 美元/MW-日（`+833%`）**。Monitoring Analytics 的反事实测算显示，计入既有及预测数据中心负荷对应约 93.32 亿美元的容量市场收入差额。容量成本、水资源与污染等争议同时出现在多地反数据中心动员中。
```

[historiography/claims/CLM-pjm-dcw-2024-2026-capacity-cost-shift-and-project-blockages.md:33](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-pjm-dcw-2024-2026-capacity-cost-shift-and-project-blockages.md:33>)

**Target**

```text
   - 能源经济与金融分析研究所（IEEFA, 2025-07-30）转述独立市场监测机构 Monitoring Analytics 分析指出，数据中心电力需求预测对 2025/26 拍卖**价格涨幅**承担 **63%** 责任（折合由全体用户电价回收的 **93 亿美元**）；在 2026 年州市场报告第一卷中，监测机构另算得数据中心负荷使 2026/27 拍卖**容量市场总收入**增加 **82.1%（72.71 亿美元）**，2025/26 至 2027/28 三场拍卖累计推高容量成本 **231 亿美元**。反映到居民终端，2025 年中起西马里兰与俄亥俄居民月均容量账单分别增加约 **18 美元**与 **16 美元**，华盛顿特区 Pepco 居民月均总账单上涨 **21 美元**（其中约 **10 美元**来自容量费跳升）。
```

**Replacement**

```text
   - Monitoring Analytics 的情景分析显示，对 2025/26 拍卖，计入既有及预测数据中心负荷使容量市场收入较无该负荷的反事实情景增加约 93.32 亿美元（相当于实际收入的 63.5%）；2026/27 同类反事实差额为 72.71 亿美元（较反事实收入增加 82.1%）；2025/26–2027/28 三场情景差额约 231 亿美元。反映到居民终端，2025 年中起西马里兰与俄亥俄居民月均容量账单分别增加约 **18 美元**与 **16 美元**，华盛顿特区 Pepco 居民月均总账单上涨 **21 美元**（其中约 **10 美元**来自容量费跳升）。
```

[historiography/claims/CLM-pjm-dcw-2024-2026-capacity-cost-shift-and-project-blockages.md:41](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-pjm-dcw-2024-2026-capacity-cost-shift-and-project-blockages.md:41>)

**Target**

```text
1. **严禁跨分母混拼**：`+833%` 仅适用于 RTO 单位容量出清价（$/MW-day），全系统总费用涨幅为 `+568%`；`63%`（2025/26 价格增量份额）与 `82.1%`（2026/27 容量收入增量份额）分属不同交付年与会计分母，不可捏造为“官方公布 60%–80% 区间”。
```

**Replacement**

```text
1. **统计分母**：RTO 单位容量出清价同比约增 833%，全系统对负荷总费用同比约增 568%。2025/26 的 63.5% 以实际容量拍卖收入为分母，2026/27 的 82.1% 以无既有及预测数据中心负荷的反事实容量拍卖收入为分母。
```

[historiography/debates/DEB-automation-productivity-bandwagon.md:112](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-automation-productivity-bandwagon.md:112>)

**Target**

```text
| 区域电网容量成本社会化与基层阻击实证档案群（`S级`/`B级`） | PJM 2025/26 BRA Report, IEEFA / Monitoring Analytics & Data Center Watch (2024–2026) | 实证算力资本开支如何前置转嫁为民生账单：PJM 2025/26 全系统容量总费用由 $22 亿跃至 $147 亿（+568%）、RTO 单价由 $28.92 跃至 $269.92/MW-日（+833%），监测机构归因数据中心占该场价格涨幅 63%（$93 亿），直接催化 2025 全年约 $1,560 亿与 2026 Q1 75 个项目/$1,300 亿受阻或延期及 49 州 833 个地方反对组织 | `CLM-pjm-dcw-2024-2026-capacity-cost-shift-and-project-blockages` | 严守双分母隔离（总费用 +568% ≠ 单价 +833%；2025/26 价格涨幅 63% ≠ 2026/27 收入增幅 82.1%）；Data Center Watch 含延期项目，跨季美元严禁相加 |
```

**Replacement**

```text
| 区域电网容量成本社会化与基层阻击实证档案群（`S级`/`B级`） | PJM 2025/26 BRA Report, IEEFA / Monitoring Analytics & Data Center Watch (2024–2026) | 实证算力资本开支如何前置转嫁为民生账单：PJM 2025/26 全系统容量总费用由 $22 亿跃至 $147 亿（+568%）、RTO 单价由 $28.92 跃至 $269.92/MW-日（+833%），监测机构估算，计入既有及预测的数据中心负荷使该场容量市场收入增加约 93.32 亿美元。Data Center Watch 同期另记录 2025 全年约 1,560 亿美元及 2026 Q1 约 1,300 亿美元宣布投资额受阻或延期，涉及不同市场与地方争议。 | `CLM-pjm-dcw-2024-2026-capacity-cost-shift-and-project-blockages` | 容量拍卖收入来自区域反事实估算；全国项目追踪包含延期，跨期金额可能重叠 |
```

[historiography/debates/DEB-automation-productivity-bandwagon.md:159](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-automation-productivity-bandwagon.md:159>)

**Target**

```text
数据中心负荷预测已将 PJM 全系统容量总账单从 22 亿美元推高至 147 亿美元（`+568%`，单价 `+833%`），其中 63% 价格涨幅（93 亿美元）由普通公用事业用户先行买单，成为触发 49 州 833 个地方团体阻击项目的核心经济机制
```

**Replacement**

```text
PJM 全系统对负荷的容量费用从 22 亿美元增至 147 亿美元（约 +568%，单位出清价约 +833%）。监测机构估算，计入数据中心负荷对应约 93.32 亿美元的反事实收入差额。Data Center Watch 的 49 州 833 个地方反对组织是全国追踪数，无法用该区域容量拍卖估计其成因
```

[sources/web-archive/anti-data-center-and-ai-restraint/2024-2026-pjm-capacity-spike-and-data-center-watch.md:37](<C:/Users/lsaax/.t3/projects/luddite/sources/web-archive/anti-data-center-and-ai-restraint/2024-2026-pjm-capacity-spike-and-data-center-watch.md:37>)

**Target**

```text
IEEFA 2025-07-30 转述独立市场监测机构 Monitoring Analytics：数据中心对 **2025/2026 这场拍卖的价格涨幅负责 63%**，换算为将从 PJM 全体用户电价中回收的 **93 亿美元**。IEEFA 的句子是：若无数据中心电力需求，用户在这一年不会多付这 93 亿美元。这是一场拍卖、价格**增量**的份额，不是容量总费用的 63%，也不是负荷的 63%。
```

**Replacement**

```text
2025-07-30 IEEFA 将约 93 亿美元表述为该场价格涨幅的 63%。Monitoring Analytics 的原始情景 88 实际比较容量市场收入：移除既有及预测的数据中心负荷后，收入由 146.87 亿美元降至 53.55 亿美元，差额 93.32 亿美元，占实际收入 63.5%。
```

[sources/web-archive/anti-data-center-and-ai-restraint/2024-2026-pjm-capacity-spike-and-data-center-watch.md:45](<C:/Users/lsaax/.t3/projects/luddite/sources/web-archive/anti-data-center-and-ai-restraint/2024-2026-pjm-capacity-spike-and-data-center-watch.md:45>)

**Target**

```text
监测机构后来的州市场报告使用了另一套会计，不能与 63% / 93 亿美元互换。2026 年第一卷摘录：把既有与预测的数据中心负荷计入 2026 年峰值负荷预测，使 2026/2027 基线拍卖容量市场收入增加 **7,271,197,971 美元，即 82.1%**；2025/26、2026/27、2027/28 三场合计增加 **231 亿美元**。2026 年 11 月的季度报告（新闻转述，非本档已读 PDF）把 2025/26 至 2028/29 多场合计说成容量成本增加 **294 亿美元**，并警告 2026 年 12 月拍卖可能再增加 50 亿至 100 亿美元。82.1% 的分母是一场拍卖的容量市场收入；63% 的分母是前一场拍卖的价格涨幅。60%–80% 不是监测机构公布的区间。
```

**Replacement**

```text
Monitoring Analytics 2026/27 情景 4 显示，2026/27 同类反事实差额为 72.71 亿美元（较反事实收入增加 82.1%）；2025/26–2027/28 三场情景差额约 231 亿美元。2026 年 11 月的季度报告（新闻转述，非本档已读 PDF）把 2025/26 至 2028/29 多场合计说成容量成本增加 **294 亿美元**，并警告 2026 年 12 月拍卖可能再增加 50 亿至 100 亿美元。
```

[reading-notes/web-briefs/WB-anti-data-center-and-ai-restraint.md:15](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/web-briefs/WB-anti-data-center-and-ai-restraint.md:15>)

**Target**

```text
IEEFA 转述监测机构：数据中心占这场拍卖**价格涨幅**的 63%，合 93 亿美元
```

**Replacement**

```text
监测机构情景 88 的容量收入差额为 93.32 亿美元，占实际收入 63.5%
```

[reading-notes/web-briefs/WB-anti-data-center-and-ai-restraint.md:24](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/web-briefs/WB-anti-data-center-and-ai-restraint.md:24>)

**Target**

```text
| 数据中心占容量成本 60%–80% | 已核的是两个不同分数：2025/26 拍卖**价格涨幅**的 63%（93 亿美元）；2026/27 拍卖容量收入增幅的 82.1%（约 72.7 亿美元）。后来的 294 亿美元是多场合计 |
```

**Replacement**

```text
| 数据中心占容量成本 60%–80% | 对 2025/26 拍卖，计入既有及预测数据中心负荷使容量市场收入较无该负荷的反事实情景增加约 93.32 亿美元（相当于实际收入的 63.5%）；2026/27 同类反事实差额为 72.71 亿美元（较反事实收入增加 82.1%）；2025/26–2027/28 三场情景差额约 231 亿美元 |
```

[reading-notes/web-briefs/WB-anti-data-center-and-ai-restraint.md:53](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/web-briefs/WB-anti-data-center-and-ai-restraint.md:53>)

**Target**

```text
监测机构：数据中心占该场价格涨幅 63%、93 亿美元
```

**Replacement**

```text
监测机构情景 88：容量收入差额 93.32 亿美元，占实际收入 63.5%
```

[sources/WEB_REPOSITORIES.md:92](<C:/Users/lsaax/.t3/projects/luddite/sources/WEB_REPOSITORIES.md:92>)

**Target**

```text
Monitoring Analytics 估算数据中心占该场价格涨幅 63%（93 亿美元）
```

**Replacement**

```text
Monitoring Analytics 情景 88：容量收入差额 93.32 亿美元，占实际收入 63.5%
```

### P0-04 纽约法案门槛与官方点名记录未落实

纽约州参院官方 2026-06-04 点名册载 A.11560 替代 S.10642 后 43 赞成、17 反对。A.11560 第 31-0101(7) 条的 20 MW 门槛含等号。众院通过日期可核，众院票数本次仍只见二手转述。 [A.11560 官方法案文本及点名册](https://www.nysenate.gov/legislation/bills/2025/A11560)

[cards/events/EVT-2024-2026-us-data-center-backlash-and-moratoriums.md:66](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-2024-2026-us-data-center-backlash-and-moratoriums.md:66>)

**Target**

```text
| 纽约三份文本 | **S.9144**（≥3年暂停，未通过）≠ **S.10642/A.11560**（2026-06两院通过但未签署，**20 MW+**暂停DEC新许可1年）≠ **EO 62**（2026-07-14 Hochul签署，**50 MW+**搁置未完整DEC许可至完成SEQRA GEIS，豁免制造/科研/高校/Empire AI/医疗，不冻地方许可；引2026年5月NYISO队列近**12 GW**申请）。 | S.10642/A.11560参院票比二手报道存**44:16**（DLA Piper/Lexology，众院102:39）与**43:17**（TechInformed）冲突，未开官方点名册前保留冲突不取单数。 |
```

**Replacement**

```text
| 纽约三份文本 | **S.9144**（≥3年暂停，未通过）≠ **S.10642/A.11560**（2026-06两院通过但未签署，**20 MW+**暂停DEC新许可1年）≠ **EO 62**（2026-07-14 Hochul签署，**50 MW+**搁置未完整DEC许可至完成SEQRA GEIS，豁免制造/科研/高校/Empire AI/医疗，不冻地方许可；引2026年5月NYISO队列近**12 GW**申请）。 | 纽约州参院官方点名册记 A.11560 于 2026-06-04 以 43:17 通过。 |
```

[cards/policies/POL-2025-2026-us-ai-moratorium-and-ratepayer-acts.md:28](<C:/Users/lsaax/.t3/projects/luddite/cards/policies/POL-2025-2026-us-ai-moratorium-and-ratepayer-acts.md:28>)

**Target**

```text
- **类别④：纽约州三份不可混同的文本**：① 未通过的早期提案 **`S.9144`**（`≥3` 年暂停，NYC-DSA 2026-05 仍列优先）；② 两院通过但截至检索日未获签署的 **`S.10642 / A.11560`**（DSA 州参议员 Kristen Gonzalez 领衔，**峰值 `20 MW+`** 中心暂停 DEC 新许可 **1 年**，`5 MW+` 设能效与现行工资标准；参院票比在二手简报中存在 `44:16` 与 `43:17` 冲突）；③ 州长 Kathy Hochul 于 **`2026-07-14`** 签署的 **`Executive Order No. 62`**（针对 **`50 MW+`** 设施，在完成 SEQRA 通用环境影响报告 GEIS 前搁置未完整 DEC 自由裁量许可，**豁免制造、科研、高校/Empire AI 与医疗设施，不冻结市政许可**；序言披露截至 2026-05 NYISO 互联队列有近 **12 GW** 数据中心申请，逾 8 GW 于 2025 年入队，并要求 PSC 评估防范“搁浅资产”转嫁的保险池）。
```

**Replacement**

```text
- **类别④：纽约州三份不可混同的文本**：① 未通过的早期提案 **`S.9144`**（`≥3` 年暂停，NYC-DSA 2026-05 仍列优先）；② 两院通过但截至检索日未获签署的 **`S.10642 / A.11560`**（DSA 州参议员 Kristen Gonzalez 领衔，**峰值 `20 MW+`** 中心暂停 DEC 新许可 **1 年**，`5 MW+` 设能效与现行工资标准；纽约州参院官方点名册记 A.11560 于 2026-06-04 以 43:17 通过）；③ 州长 Kathy Hochul 于 **`2026-07-14`** 签署的 **`Executive Order No. 62`**（针对 **`50 MW+`** 设施，在完成 SEQRA 通用环境影响报告 GEIS 前搁置未完整 DEC 自由裁量许可，**豁免制造、科研、高校/Empire AI 与医疗设施，不冻结市政许可**；序言披露截至 2026-05 NYISO 互联队列有近 **12 GW** 数据中心申请，逾 8 GW 于 2025 年入队，并要求 PSC 评估防范“搁浅资产”转嫁的保险池）。
```

[cards/policies/POL-2025-2026-us-ai-moratorium-and-ratepayer-acts.md:56](<C:/Users/lsaax/.t3/projects/luddite/cards/policies/POL-2025-2026-us-ai-moratorium-and-ratepayer-acts.md:56>)

**Target**

```text
   | ④ 纽约 **`S.9144`** / **`S.10642 (A.11560)`** / **`EO 62`** | `S.9144` 未通过；`S.10642` 两院通过未签署；**`EO 62`** `2026-07-14` 签署生效 | `S.9144`（20 MW+，≥3 年）；`S.10642`（**20 MW+** 暂停 1 年，5 MW+ 劳工/能效）；`EO 62`（**50 MW+**，豁免制造/高校/Empire AI/医疗） | `EO 62` 搁置未完整 DEC 自由裁量许可直至完成 SEQRA GEIS，不冻结市政许可；要求评估“搁浅资产”开发商保险池 | 严禁三文混称；`S.10642` 参院票比二手有 `44:16` 与 `43:17` 冲突；序言 2026-05 NYISO 近 **12 GW** 系互联申请队列非已投运负荷 |
```

**Replacement**

```text
   | ④ 纽约 **`S.9144`** / **`S.10642 (A.11560)`** / **`EO 62`** | `S.9144` 未通过；`S.10642` 两院通过未签署；**`EO 62`** `2026-07-14` 签署生效 | `S.9144`（20 MW+，≥3 年）；`S.10642`（**20 MW+** 暂停 1 年，5 MW+ 劳工/能效）；`EO 62`（**50 MW+**，豁免制造/高校/Empire AI/医疗） | `EO 62` 搁置未完整 DEC 自由裁量许可直至完成 SEQRA GEIS，不冻结市政许可；要求评估“搁浅资产”开发商保险池 | 严禁三文混称；纽约州参院官方点名册记 A.11560 于 2026-06-04 以 43:17 通过；序言 2026-05 NYISO 近 **12 GW** 系互联申请队列非已投运负荷 |
```

[timeline/L2_chronicles/L2_2024_2026_us_data_center_and_ai_restraint.md:25](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_2024_2026_us_data_center_and_ai_restraint.md:25>)

**Target**

```text
| 2026-06-04 | 纽约州两院通过S.10642 / A.11560《Responsible Data Center Development Act》。 | 由DSA州参议员Kristen Gonzalez领衔，针对20 MW+暂停DEC新许可1年（替代未通过的≥3年提案S.9144），截至检索日未获州长签署。二手报道参院票比存44:16（众院102:39）与43:17分歧，待核官方点名册。[州级卷宗](../../sources/web-archive/anti-data-center-and-ai-restraint/2025-2026-state-moratoriums-ny-eo62-ca-sb53-elections.md)（S/B级）。 |
```

**Replacement**

```text
| 2026-06-04 | 纽约州两院通过S.10642 / A.11560《Responsible Data Center Development Act》。 | 由DSA州参议员Kristen Gonzalez领衔，针对20 MW+暂停DEC新许可1年（替代未通过的≥3年提案S.9144），截至检索日未获州长签署。纽约州参院官方点名册记 A.11560 于 2026-06-04 以 43:17 通过。[州级卷宗](../../sources/web-archive/anti-data-center-and-ai-restraint/2025-2026-state-moratoriums-ny-eo62-ca-sb53-elections.md)（S/B级）。 |
```

[timeline/events_ledger.jsonl:151](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:151>)

**Target**

```text
二手报道对参院票比存44:16（众院102:39）与43:17分歧，官方点名册未开前保留冲突。
```

**Replacement**

```text
纽约州参院官方点名册记 A.11560 于 2026-06-04 以 43:17 通过。
```

[reading-notes/web-briefs/WB-anti-data-center-and-ai-restraint.md:14](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/web-briefs/WB-anti-data-center-and-ai-restraint.md:14>)

**Target**

```text
| `2025-2026-state-moratoriums-ny-eo62-ca-sb53-elections.md` | 纽约 EO 62（2026-07-14）：50 MW 以上，DEC 搁置未完整申请，直至 SEQRA GEIS；2026 年 5 月 NYISO 队列近 12 GW，其中逾 8 GW 于 2025 年入队。S.10642/A.11560 为一年、20 MW。S.9144 为未通过的三年案。SB 1047 于 2024-09 否决。SB 53 于 2025-09-29 签署（10<sup>26</sup> FLOPs；大型开发者年收入逾 5 亿美元）。SB 57 于 2025-10-11 签署，只授权 CPUC 在 2027-01-01 前交研究。佐治亚 PSC 2025-11-04：Hubbard、Alicia Johnson 各近 63%。新泽西 EO 1 与 EO 2，2026-01-20 | 纽约两院计票 44:16 / 102:39 与另一报道的参议院 43:17 冲突，官方点名册未打开。SB 53 的罚款与报告时限未对照 chaptered 文本 |
```

**Replacement**

```text
| `2025-2026-state-moratoriums-ny-eo62-ca-sb53-elections.md` | 纽约 EO 62（2026-07-14）：50 MW 以上，DEC 搁置未完整申请，直至 SEQRA GEIS；2026 年 5 月 NYISO 队列近 12 GW，其中逾 8 GW 于 2025 年入队。S.10642/A.11560 为一年、20 MW。S.9144 为未通过的三年案。SB 1047 于 2024-09 否决。SB 53 于 2025-09-29 签署（10<sup>26</sup> FLOPs；大型开发者年收入逾 5 亿美元）。SB 57 于 2025-10-11 签署，只授权 CPUC 在 2027-01-01 前交研究。佐治亚 PSC 2025-11-04：Hubbard、Alicia Johnson 各近 63%。新泽西 EO 1 与 EO 2，2026-01-20 | 纽约州参院官方点名册记 A.11560 于 2026-06-04 以 43:17 通过。SB 53 的罚款与报告时限未对照 chaptered 文本 |
```

[sources/web-archive/anti-data-center-and-ai-restraint/2025-2026-state-moratoriums-ny-eo62-ca-sb53-elections.md:28](<C:/Users/lsaax/.t3/projects/luddite/sources/web-archive/anti-data-center-and-ai-restraint/2025-2026-state-moratoriums-ny-eo62-ca-sb53-elections.md:28>)

**Target**

```text
两院计票冲突，官方点名册本轮未打开：DLA Piper / Lexology（2026-07-01）写 2026-06-04 参议院 **44:16**、众议院 **102:39**。TechInformed（2026-06-09）写参议院同日 **43:17**、众议院同日较早通过。在 `nysenate.gov` 点名页被打开之前，本档只记录冲突，不取其中一个比例。NYLPI 图与纽约州城镇协会 2026-07-14 摘要都写：法案已通过、尚未签署；行政令是另一套 50 MW 工具。Gonzalez 2026-07-14 新闻稿把行政令说成其法案势头的延伸，同时其办公室文本中的法案号一度印成 S.10462，与 S.10642 不一致，以立法数据库的 S.10642 / A.11560 为准。
```

**Replacement**

```text
纽约州参院官方点名册记 A.11560 于 2026-06-04 以 43:17 通过；众院通过日期已核，众院 102:39 仍为 DLA Piper / Lexology 转述。NYLPI 图与纽约州城镇协会 2026-07-14 摘要都写：法案已通过、尚未签署；行政令是另一套 50 MW 工具。Gonzalez 2026-07-14 新闻稿把行政令说成其法案势头的延伸，同时其办公室文本中的法案号一度印成 S.10462，与 S.10642 不一致，以立法数据库的 S.10642 / A.11560 为准。
```

[data/DATA-01-luddism-wages-and-automation-series.md:314](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:314>)

**Target**

```text
**`>20 MW`** 暂停 `1` 年（`>5 MW` 现行工资）
```

**Replacement**

```text
**`≥20 MW`** 暂停 `1` 年（`≥5 MW` 现行工资）
```

[data/DATA-01-luddism-wages-and-automation-series.md:314](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:314>)

**Target**

```text
纽约 `S.10642` 参院票比二手有 `44:16` 与 `43:17` 冲突、联邦
```

**Replacement**

```text
纽约州参院官方点名册记 A.11560 于 2026-06-04 以 43:17 通过；联邦
```

[sources/web-archive/anti-data-center-and-ai-restraint/2025-2026-state-moratoriums-ny-eo62-ca-sb53-elections.md:21](<C:/Users/lsaax/.t3/projects/luddite/sources/web-archive/anti-data-center-and-ai-restraint/2025-2026-state-moratoriums-ny-eo62-ca-sb53-elections.md:21>)

**Target**

```text
**峰值 20 MW 以上**的大型数据中心才进入
```

**Replacement**

```text
**峰值至少 20 MW** 的大型数据中心才进入
```

### P0-05 加州卷宗标题把大型开发商营收门槛缩小一百倍

卷宗标题写 500 万美元，同卷正文、州级政策卡、简报与定量表写 5 亿美元。标题也应表明这是大型开发商门槛。

[sources/web-archive/anti-data-center-and-ai-restraint/2025-2026-state-moratoriums-ny-eo62-ca-sb53-elections.md:12](<C:/Users/lsaax/.t3/projects/luddite/sources/web-archive/anti-data-center-and-ai-restraint/2025-2026-state-moratoriums-ny-eo62-ca-sb53-elections.md:12>)

**Target**

```text
500 万美元营收的模型透明度
```

**Replacement**

```text
大型开发商年营收逾 5 亿美元的模型透明度
```

### P0-06 Southaven 把联邦政府介入与被告撤诉裁定并为一次

联邦政府获准介入但其撤诉动议于 10 月 14 日被驳回；10 月 30 日为被告自己的撤诉动议被驳回。27 台是起诉时指控所涉数量。将无证运行作为既定事实会掩盖程序阶段。 [10 月 14 日裁定摘要](https://earthjustice.org/bdeal?_bdeal_issue_publication_date=2026-10-21) · [10 月 30 日裁定书](https://earthjustice.org/wp-content/uploads/2026/11/naacp-v.-x.ai-corp.pdf)

[cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:24](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:24>)

**Target**

```text
（同期亦拒绝司法部以国家安全为由的驳回请求）
```

**Replacement**

```text
（法院于 10 月 14 日另行准许联邦政府介入，但驳回其撤诉动议）
```

[cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:19](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:19>)

**Target**

```text
2025–2026年美国三起地方反超算冲突：密西西比Southaven的xAI 27台无证甲烷轮机案获联邦法院驳回“移动源”撤诉动议；图森市议会7:0终止Project Blue供水并入；路易维尔24:1通过180日暂停令。三案地址、口径与程序阶段各自独立。
```

**Replacement**

```text
2025–2026年美国三起地方冲突：NAACP指控xAI在Southaven无证运行27台轮机，法院驳回被告撤诉动议；图森市议会7:0终止Project Blue市界并入谈判；路易维尔24:1通过180日暂停令。
```

[cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:51](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:51>)

**Target**

```text
诉 xAI 及 MZX Tech；**27 台**无证甲烷燃气轮机
```

**Replacement**

```text
诉 xAI 及 MZX Tech，指控无证运行 **27 台**甲烷燃气轮机
```

[cards/concepts/CON-ai-infrastructure-and-resource-extraction.md:25](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-ai-infrastructure-and-resource-extraction.md:25>)

**Target**

```text
供给吃紧同时迫使多地推迟煤电/气电退役、微软重启三里岛核电，并催生密西西比 Southaven xAI 无证甲烷燃气轮机等绕开电网的现场化石供电模式。
```

**Replacement**

```text
部分电力供应方推迟煤电或气电退役，也有企业签约支持重启核电。现场化石供电引起诉讼，例如 NAACP 指控 xAI 在密西西比 Southaven 无证运行燃气轮机。
```

### P0-07 《The AI Con》九处引文定位与本地行号脱节

八段论断卡引文和概念卡复用的一段英文在本地章节文字均可逐段命中，但所列行号落在别处。替换对应行锚，保留引文文本。

[historiography/claims/CLM-bender-hanna-2025-ai-hype-doomerism-and-resource-drain.md:44](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-bender-hanna-2025-ai-hype-doomerism-and-resource-drain.md:44>)

**Target**

```text
ch03_chapter_1_an_introduction_to_ai_hype.md#L99-L102
```

**Replacement**

```text
ch03_chapter_1_an_introduction_to_ai_hype.md#L136-L142
```

[historiography/claims/CLM-bender-hanna-2025-ai-hype-doomerism-and-resource-drain.md:46](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-bender-hanna-2025-ai-hype-doomerism-and-resource-drain.md:46>)

**Target**

```text
ch08_chapter_6_i_m_sorry_dave_i_m_afraid_i_ca.md#L29-L30
```

**Replacement**

```text
ch08_chapter_6_i_m_sorry_dave_i_m_afraid_i_ca.md#L40-L41
```

[historiography/claims/CLM-bender-hanna-2025-ai-hype-doomerism-and-resource-drain.md:48](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-bender-hanna-2025-ai-hype-doomerism-and-resource-drain.md:48>)

**Target**

```text
ch08_chapter_6_i_m_sorry_dave_i_m_afraid_i_ca.md#L319-L323
```

**Replacement**

```text
ch08_chapter_6_i_m_sorry_dave_i_m_afraid_i_ca.md#L451-L459
```

[historiography/claims/CLM-bender-hanna-2025-ai-hype-doomerism-and-resource-drain.md:50](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-bender-hanna-2025-ai-hype-doomerism-and-resource-drain.md:50>)

**Target**

```text
ch08_chapter_6_i_m_sorry_dave_i_m_afraid_i_ca.md#L488-L490
```

**Replacement**

```text
ch08_chapter_6_i_m_sorry_dave_i_m_afraid_i_ca.md#L687-L691
```

[historiography/claims/CLM-bender-hanna-2025-workplace-deskilling-and-refusal-playbook.md:46](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-bender-hanna-2025-workplace-deskilling-and-refusal-playbook.md:46>)

**Target**

```text
ch05_chapter_3_leisure_for_me_gig_work_for_th.md#L28-L34
```

**Replacement**

```text
ch05_chapter_3_leisure_for_me_gig_work_for_th.md#L40-L50
```

[historiography/claims/CLM-bender-hanna-2025-workplace-deskilling-and-refusal-playbook.md:48](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-bender-hanna-2025-workplace-deskilling-and-refusal-playbook.md:48>)

**Target**

```text
ch05_chapter_3_leisure_for_me_gig_work_for_th.md#L502-L507
```

**Replacement**

```text
ch05_chapter_3_leisure_for_me_gig_work_for_th.md#L737-L746
```

[historiography/claims/CLM-bender-hanna-2025-workplace-deskilling-and-refusal-playbook.md:50](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-bender-hanna-2025-workplace-deskilling-and-refusal-playbook.md:50>)

**Target**

```text
ch09_chapter_7_do_you_believe_in_hope_after_h.md#L18
```

**Replacement**

```text
ch09_chapter_7_do_you_believe_in_hope_after_h.md#L27
```

[historiography/claims/CLM-bender-hanna-2025-workplace-deskilling-and-refusal-playbook.md:52](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-bender-hanna-2025-workplace-deskilling-and-refusal-playbook.md:52>)

**Target**

```text
ch09_chapter_7_do_you_believe_in_hope_after_h.md#L534-L537
```

**Replacement**

```text
ch09_chapter_7_do_you_believe_in_hope_after_h.md#L781-L787
```

[cards/concepts/CON-ai-infrastructure-and-resource-extraction.md:63](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-ai-infrastructure-and-resource-extraction.md:63>)

**Target**

```text
ch08_chapter_6_i_m_sorry_dave_i_m_afraid_i_ca.md#L488-L490
```

**Replacement**

```text
ch08_chapter_6_i_m_sorry_dave_i_m_afraid_i_ca.md#L687-L691
```

### P0-08 加州把 SB 887 环境审查条款归入电费分摊法

Padilla 办公室区分 SB 886 与 AB 2383 的费率保护组合及 SB 887 的环境审查规定。州长公告同日另列 SB 1168 为费率结构法。 [Padilla 办公室签署公报](https://sd18.senate.ca.gov/news/nation-leading-data-center-regulations-signed-law) · [州长签署公告](https://www.gov.ca.gov/2026/09/21/governor-newsom-signs-most-comprehensive-data-center-laws-in-the-nation-providing-communities-more-control-on-water-electricity-and-land-use/)

[cards/policies/POL-2025-2026-us-ai-moratorium-and-ratepayer-acts.md:29](<C:/Users/lsaax/.t3/projects/luddite/cards/policies/POL-2025-2026-us-ai-moratorium-and-ratepayer-acts.md:29>)

**Target**

```text
方签署 **`SB 886 / SB 887`** 强制数据中心承担输电升级与发电成本
```

**Replacement**

```text
签署 **`SB 886`** 与 `AB 2383` 等费率保护法，要求数据中心承担输电升级与发电成本；同日签署的 **`SB 887`** 涉及环境审查
```

[cards/policies/POL-2025-2026-us-ai-moratorium-and-ratepayer-acts.md:57](<C:/Users/lsaax/.t3/projects/luddite/cards/policies/POL-2025-2026-us-ai-moratorium-and-ratepayer-acts.md:57>)

**Target**

```text
`SB 886/887` 输配发电成本
```

**Replacement**

```text
`SB 886` 与 `AB 2383` 输电升级及发电成本；`SB 887` 环境审查
```

[cards/policies/POL-2025-2026-us-ai-moratorium-and-ratepayer-acts.md:57](<C:/Users/lsaax/.t3/projects/luddite/cards/policies/POL-2025-2026-us-ai-moratorium-and-ratepayer-acts.md:57>)

**Target**

```text
`SB 886/887` 与 NJ `S.731` 落地费用分摊
```

**Replacement**

```text
`SB 886` 与 `AB 2383` 及 NJ `S.731` 各自落实费用分摊
```

[cards/events/EVT-2024-2026-us-data-center-backlash-and-moratoriums.md:30](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-2024-2026-us-data-center-backlash-and-moratoriums.md:30>)

**Target**

```text
签署SB 886/SB 887方要求数据中心承担输电与发电成本
```

**Replacement**

```text
签署SB 886与AB 2383等费率保护法，要求数据中心承担输电升级与发电成本；同日SB 887涉及环境审查
```

[cards/events/EVT-2024-2026-us-data-center-backlash-and-moratoriums.md:67](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-2024-2026-us-data-center-backlash-and-moratoriums.md:67>)

**Target**

```text
**SB 886/SB 887**（2026-09-21签署，数据中心承担输发电成本）
```

**Replacement**

```text
**SB 886与AB 2383**（2026-09-21签署，数据中心承担输发电成本）；同日**SB 887**涉及环境审查
```

[cards/events/EVT-2024-2026-us-data-center-backlash-and-moratoriums.md:67](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-2024-2026-us-data-center-backlash-and-moratoriums.md:67>)

**Target**

```text
绝不可将2026年SB 886/887的强制付费内容回写给2025年SB 57。
```

**Replacement**

```text
2025年SB 57规定成本转移评估，2026年SB 886等规定成本分摊。
```

[sources/WEB_REPOSITORIES.md:90](<C:/Users/lsaax/.t3/projects/luddite/sources/WEB_REPOSITORIES.md:90>)

**Target**

```text
强制自付系 2026-09-21 SB 886/887
```

**Replacement**

```text
强制自付见 2026-09-21 SB 886 与 AB 2383 等费率保护法
```

[timeline/events_ledger.jsonl:157](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:157>)

**Target**

```text
加州签署SB 886与SB 887要求数据中心承担输发电成本
```

**Replacement**

```text
加州签署数据中心费率保护和环境审查法案
```

[timeline/events_ledger.jsonl:157](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:157>)

**Target**

```text
签署SB 886/SB 887，正式要求数据中心承担输电升级与发电成本、分担更大野火减灾份额并接受环境审查
```

**Replacement**

```text
签署SB 886与AB 2383等费率保护法，要求数据中心承担输电升级与发电成本并分担更大野火减灾份额；同日SB 887涉及环境审查
```

[timeline/L2_chronicles/L2_2024_2026_us_data_center_and_ai_restraint.md:32](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_2024_2026_us_data_center_and_ai_restraint.md:32>)

**Target**

```text
距SB 57近一年后正式要求数据中心承担输电升级与发电成本、扩大野火减灾份额及环境审查
```

**Replacement**

```text
距SB 57近一年后，SB 886与AB 2383等费率保护法要求数据中心承担输电升级与发电成本、扩大野火减灾份额；SB 887涉及环境审查
```

[sources/web-archive/anti-data-center-and-ai-restraint/2025-2026-state-moratoriums-ny-eo62-ca-sb53-elections.md:44](<C:/Users/lsaax/.t3/projects/luddite/sources/web-archive/anti-data-center-and-ai-restraint/2025-2026-state-moratoriums-ny-eo62-ca-sb53-elections.md:44>)

**Target**

```text
另签 Padilla 的 **SB 886 / SB 887** 等一包法案，要求数据中心承担输电升级与发电成本、承担更大野火减灾份额，并做环境审查
```

**Replacement**

```text
另签 **SB 886** 与 **AB 2383** 等费率保护法，要求数据中心承担输电升级与发电成本及更大野火减灾份额；同日签署的 **SB 887** 涉及环境审查
```

## P1

### P1-01 三张卷宗论断卡与两张实体卡把中文卷宗摘录标作英文逐字引文

逐段检索四个不同英文片段在五份本地卷宗中均未命中，五张卡共出现七次。PJM 引句还把两类指标综合为一个英文句。此项只判断本地归档证据的可追溯性。

[historiography/claims/CLM-us-2025-2026-dual-ai-moratoriums-and-state-preemption.md:38](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-us-2025-2026-dual-ai-moratoriums-and-state-preemption.md:38>)

**Target**

```text
## 原文直引（Verbatim Quote）
> "Specifically, no AI data center may be constructed or upgraded until laws are enacted that (1) require pre-release federal review and approval of the safety and efficacy of AI products, and (2) ensure AI-related economic benefits accrue to workers and the American people, including by preventing AI-related job losses." `[Congress.gov Official Bill Summary for S.4214, 119th Cong., introduced 2026-03-25; cited in 2025-2026-sanders-aoc-ai-moratorium-and-help-report.md#L24-L28]`

> "Within 30 days of the date of this order, the Attorney General shall establish an AI Litigation Task Force whose sole responsibility shall be to challenge State AI laws inconsistent with the policy set forth in section 2 of this order..." `[Executive Order 14365, Sec. 3, 90 FR 58499, signed 2025-12-11 / published 2025-12-16; cited in 2025-2026-federal-preemption-99-1-and-ratepayer-bills.md#L40-L44]`
```

**Replacement**

```text
## 本地卷宗摘要

- 据本地卷宗中文摘要，S.4214 拟暂停新建或升级 AI 数据中心，直至联邦立法建立产品发布前安全与有效性审查，并保障工人和公众分享收益，包括防止相关岗位流失。见 `2025-2026-sanders-aoc-ai-moratorium-and-help-report.md#L22-L32`。
- 据本地卷宗中文摘要，EO 14365 第 3 条要求司法部长在 30 日内设立 AI 诉讼工作组，专责挑战与第 2 条政策不一致的州 AI 法。见 `2025-2026-federal-preemption-99-1-and-ratepayer-bills.md#L38-L47`。
```

[historiography/claims/CLM-pjm-dcw-2024-2026-capacity-cost-shift-and-project-blockages.md:37](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-pjm-dcw-2024-2026-capacity-cost-shift-and-project-blockages.md:37>)

**Target**

```text
## 原文直引（Verbatim Quote）
> "Total load charges in the 2025/2026 Base Residual Auction were $14.7 billion, compared to $2.2 billion in both the 2023/2024 and 2024/2025 auctions, while the RTO clearing price rose from $28.92/MW-day to $269.92/MW-day." `[PJM 2025/2026 Base Residual Auction Report Summary & IEEFA 2025-07-30; synthesized in 2024-2026-pjm-capacity-spike-and-data-center-watch.md#L19-L31]`
```

**Replacement**

```text
## 本地卷宗摘要
- 本地卷宗综合 PJM 拍卖报告的数据，2025/26 交付年对负荷总费用为 147 亿美元，前两个交付年均为 22 亿美元；RTO 单位出清价由前一交付年的 28.92 升至 269.92 美元/MW-日。见 `2024-2026-pjm-capacity-spike-and-data-center-watch.md#L14-L31`。
```

[historiography/claims/CLM-dsa-ej-2025-2026-public-power-xai-turbinelawsuit-and-labor-split.md:39](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-dsa-ej-2025-2026-public-power-xai-turbinelawsuit-and-labor-split.md:39>)

**Target**

```text
## 原文直引（Verbatim Quote）
> "Mayor and Council directed staff to end annexation discussions and negotiations related to Project Blue." `[City of Tucson Official Project Blue Information Page, updated 2025-08-06; cited in 2024-2026-dsa-campaigns-memphis-xai-and-civil-society.md#L16-L17]`
```

**Replacement**

```text
## 本地卷宗摘要
- 据本地卷宗中文摘录，2025-08-06 图森市长与市议会指示工作人员停止 Project Blue 市界并入磋商。见 `2024-2026-dsa-campaigns-memphis-xai-and-civil-society.md#L14-L18`。
```

[cards/policies/POL-2025-2026-us-ai-moratorium-and-ratepayer-acts.md:58](<C:/Users/lsaax/.t3/projects/luddite/cards/policies/POL-2025-2026-us-ai-moratorium-and-ratepayer-acts.md:58>)

**Target**

```text
2. **关键原典条文直引**：
   - Congress.gov Official Summary for `S.4214`（119th Cong., 2026-03-25，`S级`）：
     > "Specifically, no AI data center may be constructed or upgraded until laws are enacted that (1) require pre-release federal review and approval of the safety and efficacy of AI products, and (2) ensure AI-related economic benefits accrue to workers and the American people, including by preventing AI-related job losses."
   - `Executive Order 14365`, Sec. 3（`90 FR 58499`, signed 2025-12-11 / published 2025-12-16，`S级`）：
     > "Within 30 days of the date of this order, the Attorney General shall establish an AI Litigation Task Force whose sole responsibility shall be to challenge State AI laws inconsistent with the policy set forth in section 2 of this order..."
```

**Replacement**

```text
2. **本地卷宗中的法律文本摘要**
   - 据本地卷宗中文摘要，S.4214 拟暂停新建或升级 AI 数据中心，直至联邦立法建立产品发布前安全与有效性审查，并保障工人和公众分享收益，包括防止相关岗位流失。见 `2025-2026-sanders-aoc-ai-moratorium-and-help-report.md#L22-L32`。
   - 据本地卷宗中文摘要，EO 14365 第 3 条要求司法部长在 30 日内设立 AI 诉讼工作组，专责挑战与第 2 条政策不一致的州 AI 法。见 `2025-2026-federal-preemption-99-1-and-ratepayer-bills.md#L38-L47`。
```

[cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:55](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue.md:55>)

**Target**

```text
2. **关键原典与官方页面直引**：
   - City of Tucson Official Project Blue Page（2025-08-06 更新，`sources/web-archive/anti-data-center-and-ai-restraint/2024-2026-dsa-campaigns-memphis-xai-and-civil-society.md#L16-L17`）：
     > "Mayor and Council directed staff to end annexation discussions and negotiations related to Project Blue."
```

**Replacement**

```text
2. **图森官方资料摘要与 Hao 原文节录**
   - 据本地卷宗中文摘录，2025-08-06 图森市长与市议会指示工作人员停止 Project Blue 市界并入磋商。见 `2024-2026-dsa-campaigns-memphis-xai-and-civil-society.md#L14-L18`。
```

### P1-02 把区域电价机制外推为全国结成抗争团体的原因

PJM 拍卖和 Data Center Watch 分别识别市场情景和项目追踪。2025 年选举发生于 2026 年一季度追踪数之前，卷宗只能支持电费和能源议题在部分选举突出。涉及 PJM 的其他过强因果句也随 P0 分母修订校正。

[historiography/claims/CLM-pjm-dcw-2024-2026-capacity-cost-shift-and-project-blockages.md:35](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-pjm-dcw-2024-2026-capacity-cost-shift-and-project-blockages.md:35>)

**Target**

```text
，并推动 2025-11-04 弗吉尼亚、新泽西州长选举与佐治亚公共服务委员会特别选举（民主党候选人以近 **63%** 得票率翻转两席）围绕公用事业成本洗牌
```

**Replacement**

```text
。公用事业成本也是 2025-11-04 弗吉尼亚、新泽西州长选举与佐治亚公共服务委员会特别选举的议题之一
```

[cards/events/EVT-2024-2026-us-data-center-backlash-and-moratoriums.md:28](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-2024-2026-us-data-center-backlash-and-moratoriums.md:28>)

**Target**

```text
居民电费预期与水资源/燃气排放压力迅速激活跨党派地方抵制
```

**Replacement**

```text
居民电费预期、水资源与燃气排放均进入部分地方抵制的议程
```

### P1-03 创意工会的联合政策声明被上推为背书 S.4214

卷宗支持 NNU 和 AAUP 背书全国暂停案。WGA East 所列依据是 2025 年 7 月《人民的 AI 行动计划》，早于 S.4214 提出。

[historiography/claims/CLM-dsa-ej-2025-2026-public-power-xai-turbinelawsuit-and-labor-split.md:28](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-dsa-ej-2025-2026-public-power-xai-turbinelawsuit-and-labor-split.md:28>)

**Target**

```text
护理、高教与创意工会背书全国暂停令
```

**Replacement**

```text
护理和高教工会 NNU、AAUP 背书 S.4214，创意工会 WGA East 参与《人民的 AI 行动计划》
```

### P1-04 事件卡将两份 FWW 文本的水量并列成同一换算

1,850 万户冷却水当量来自联名信的扩张情景。7,200 亿加仑来自同日公报另引 2025 年 3 月报告。两份文本的用电当量也不同。

[cards/events/EVT-2024-2026-us-data-center-backlash-and-moratoriums.md:68](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-2024-2026-us-data-center-backlash-and-moratoriums.md:68>)

**Target**

```text
Food & Water Watch 2025-12-08信件3,000万户与新闻稿2,800万户/300 TWh、1,850万户/7,200亿加仑水为情景推算，不可混并
```

**Replacement**

```text
Food & Water Watch 2025-12-08信件的扩张情景为用电约当3,000万户、冷却水约当1,850万户；同日新闻稿另引2025年3月报告，用电300 TWh约当2,800万户以上，年用水7,200亿加仑
```

## P2

### P2-01 REPO-82 索引 URL 缺少官方路径词段

简报第 49 行与 Markey 办公室页面一致，索引第 88 行漏掉 of-legislation。 [Markey 办公室公告](https://www.markey.senate.gov/news/press-releases/senator-markey-releases-discussion-draft-of-legislation-to-create-a-national-framework-to-address-data-center-harm)

[sources/WEB_REPOSITORIES.md:88](<C:/Users/lsaax/.t3/projects/luddite/sources/WEB_REPOSITORIES.md:88>)

**Target**

```text
https://www.markey.senate.gov/news/press-releases/senator-markey-releases-discussion-draft-to-create-a-national-framework-to-address-data-center-harm
```

**Replacement**

```text
https://www.markey.senate.gov/news/press-releases/senator-markey-releases-discussion-draft-of-legislation-to-create-a-national-framework-to-address-data-center-harm
```

### P2-02 路易维尔表格漏字

表格行缺少“过”字。

[cards/events/EVT-2024-2026-us-data-center-backlash-and-moratoriums.md:68](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-2024-2026-us-data-center-backlash-and-moratoriums.md:68>)

**Target**

```text
以**24:1**通**180日**暂停
```

**Replacement**

```text
以**24:1**通过**180日**暂停
```

## 无 P0/P1 缺陷

CLM-hao 帝国规模与数据劳工卡、两张 Klein–Thompson 卡、两张 McQuillan 卡、两张 Narayanan–Kapoor 卡，无 P0/P1 缺陷。

## 核验边界

Congress.gov 两案页面本轮无法直接读取，提案日、转委与版本区分据本地卷宗；H.R.9340 全院票数尚未取得官方点名册，图森市府项目页返回 403，7:0 据本地卷宗收录的地方报道。书中印刷页码未作跨版本比对。
