---
id: RN-klein-thompson-2025-abundance
type: reading_note
title: "精读札记：Ezra Klein & Derek Thompson, *Abundance* (2025)"
updated_at: "2026-12-01"
---

# 精读札记：Ezra Klein & Derek Thompson, *Abundance* (2025)

- **文献编号 / 书目信息**：Ezra Klein & Derek Thompson, *Abundance* (New York: Avid Reader Press / Simon & Schuster, 2025)
- **信源等级**：`B级`（公共政策与政治纲领专著；代表 2025–2026 年美国民主党内“丰裕议程 / 供给侧自由主义”流派的核心文本，非同行评议原始计量研究，书中大量转引学术论文与政府审计）
- **本地来源目录**：`sources/monographs/klein_thompson_2025_abundance/`（`needs_ocr: false`，原生英文 EPUB，共 16 个分章文件）
- **连续顺读范围**（未使用 grep 跳读）：
  - Introduction: *Beyond Scarcity*（`ch02_introduction_beyond_scarcity.md#L1-L159`）
  - Chapter 2: *Build*（`ch04_2_build.md#L1-L372`，完整顺读两段字节窗口）
  - Chapter 3: *Govern*（`ch05_3_govern.md#L1-L200`）
  - Chapter 5: *Deploy*（`ch07_5_deploy.md#L1-L330`，完整顺读两段字节窗口，含第 293–309 行 AI 数据中心与能源丰裕专节）
  - Conclusion: *Toward Abundance*（`ch08_conclusion_toward_abundance.md#L1-L157`）
  - **未顺读范围声明**：`ch03_1_grow.md`（Chapter 1: Grow）与 `ch06_4_invent.md`（Chapter 4: Invent）及尾注文件 `ch13_notes.md` 未逐行顺读，本札记引述的所有统计数据均标明系原书正文转引口径。

---

## 一、论证结构图与理论坐标

```mermaid
flowchart TD
    A["诊断：被选择的稀缺（Chosen Scarcities, Intro）<br/>民主党长期退守需求侧补贴，忽视住房、清洁能源与基础设施供给瓶颈<br/>蓝州生活成本危机与人口净流出反哺右翼民粹主义"]
    B["制度病灶：对抗式法制主义与“什锦百吉饼自由主义”（Ch.2–Ch.3）<br/>1970s 纳德式“诉讼民主”与 60+ 项联邦审批程序形成百万否决点（veto points）<br/>公共项目叠加过多附带目标（如 CHIPS 法案 NOFO 与加州高铁），导致审批瘫痪"]
    C["反去增长（Anti-Degrowth）与清洁电网扩张（Ch.2）<br/>批驳 Jason Hickel 去增长路线在政治上不可行且将选民推向极右翼<br/>并网队列中 95% 容量为风光储，旧环保程序反而阻滞脱碳基建"]
    D["AI 数据中心与“能源丰裕”战略要务（Ch.5 & Conclusion）<br/>承认数据中心十年内美用电占比拟翻三倍、无供给增长将推高居民电价<br/>反对禁建或外推中东，主张效仿曲速行动（OWS）打通审批瓶颈本土扩建绿电与算力"]

    A --> B --> C --> D
```

### 核心论战坐标
- **正面主张**：将自由主义从“通过补贴需求与叠加程序限制防止伤害”重构为“建设型自由主义（a liberalism that builds）”，在 Gary Gerstle“政治秩序（新政秩序 → 新自由主义秩序）”更替窗口期以供给扩张击败右翼排外稀缺政治。
- **直接批驳的两翼靶子**：
  1. **左翼去增长派（Degrowth，点名 Jason Hickel *Less Is More*）与程序环保派**：认为能源配给与限产在民主选举中必引发类似法国“黄背心”或 2022–2023 各国能源通胀倒阁的反噬（转引 Erik Voeten 研究指承担气候政策成本者流向极右翼）；
  2. **1970 年代以来的“程序恋物癖（Procedure Fetish）”**：援引 Paul Sabin、Nicholas Bagley、Robert Kagan（“对抗式法制主义”）、Mancur Olson 与 J. B. Ruhl / James Salzman，指出早年用于遏制污染公路与炼油厂的诉讼否决权，如今同等地阻滞风电场、输电线与平价住房。
- **方法论盲区与左翼/劳工反批评接口**：
  - 将《芯片与科学法案》中的建筑工人托育、弱势群体培训与项目劳工协议（PLA）以及洛杉矶平价房的通行工资（prevailing wage，+20%–30% 人工）归入推高成本的“什锦百吉饼自由主义（everything-bagel liberalism）”，淡化了资本垄断、公私外包寻租与劳工保护底线之间的阶级冲突；
  - 在 AI 数据中心章节（`ch07_5_deploy.md#L293-L308`）直接采信 Leopold Aschenbrenner《Situational Awareness》（2024）关于“数年内建成数字核弹级超级智能、绝不能让算力落入中东专制政权”的安全化叙事，未检验生成式 AI 的实际生产率上限（对照 Acemoglu 2024 Hulten 上界与 Bender & Hanna 2025 反炒作批判），亦未处理 PJM 容量拍卖中既有居民被迫先行替科技巨头垫付电网成本的分配机制。

---

## 二、核心论断与一字不差原文直引

### 1. “被选择的稀缺”与自由派治理的程序异化
- **定位**：`ch02_introduction_beyond_scarcity.md#L27-L28` 及 `ch04_2_build.md#L287, #L300-L301`
> "After World War II, an explosion of housing and infrastructure enriched the country. But without regulations for clean air and water, the era’s builders despoiled the environment. In response, the US passed a slew of environmental regulations. But these well-meaning laws to protect nature in the twentieth century now block the clean energy projects needed in the twenty-first. Laws meant to ensure that government considers the consequences of its actions have made it too difficult for government to act consequentially." `[Intro, ch02#L27]`

> "Over the course of the twentieth century, America developed a right that fought the government and a left that hobbled it. Debates over the size of government obscured the diminishing capacity of government." `[Intro, ch02#L28]`

> "Nader and his Raiders believed in government. They defended it from conservative assault. When they criticized it—when they fought it, sued it, restrained it—they did so to try to make it better. But those same laws and processes were available for anyone else to use, too. You can bog clean energy projects down in environmental reviews. You can use a process meant to stop the government from building a highway through your town to keep a nonprofit developer from building affordable housing down the block." `[Ch. 2, ch04#L300]`

### 2. “什锦百吉饼自由主义（Everything-Bagel Liberalism）”对公共项目的拖累
- **定位**：`ch05_3_govern.md#L99-L104`
> "One problem liberals are facing at every level where they govern is that they often add too many goals to a single project. A government that tries to accomplish too much all at once often ends up accomplishing nothing at all. ... Call this “everything-bagel liberalism.” ... When the government adds the right number of goals, standards, and rules, much can be accomplished. When it adds too many, the project can collapse under its own weight, as has happened to high-speed rail in California." `[Ch. 3, ch05#L101-L104]`

### 3. 反去增长论（Anti-Degrowth）与能源价格反噬警告
- **定位**：`ch04_2_build.md#L36-L37, #L47-L48`
> "If you cannot imagine convincing people to change their desires in the presence of energy abundance, how do you imagine convincing them to accept the rapid, collective scarcity that degrowth demands?" `[Ch. 2, ch04#L36-L37]`

> "The cost of trying and failing to implement the degrowth vision would not merely be missing our climate targets by a few tenths of a percentage point. It is to deliver a future of populist authoritarians who drill and burn their way back to a false prosperity. It is to discredit parties that care about climate change and empower strongmen who will give people what they have always wanted: the gift of abundant energy." `[Ch. 2, ch04#L48]`

### 4. AI 数据中心能耗激增、电价压力与本土扩建能源/算力的地缘论据
- **定位**：`ch07_5_deploy.md#L294-L304, #L308`
> "For all the uncertainties about AI’s larval potential, one thing is very certain: its development will require a gigantic amount of energy. The computational intensity of training artificial intelligence consumes significantly more power than other computer systems. Data centers that house AI hardware are projected to triple their share of total American energy use in the next decade, and AI is already “wreaking havoc” on US power systems, Bloomberg reported in 2024." `[Ch. 5, ch07#L294]`

> "The AI revolution makes the cause of energy abundance even more urgent. In the last few decades, US energy infrastructure projects have been slowed by all the challenges we’ve described: a lack of productivity in construction, permitting blockages, extended environmental reviews, and long interconnection queues. These bottlenecks are largely self-made, and if we don’t make it easier for AI companies to build in America, we should expect them to build data centers abroad. Some AI executives have met with Gulf states leaders about siting data centers in the Middle East." `[Ch. 5, ch07#L296]`

> "As new data centers demand more energy, electricity prices would rise for consumers, in the absence of supply growth. ... An abundance of cheap and clean electricity would provide broad benefits, even if AI didn’t pan out. Abundant energy would reduce electricity bills for households. ... Simply put, energy abundance might be the single most important technological bottleneck of our time." `[Ch. 5, ch07#L299, #L301-L304]`

---

## 三、关键转引统计口径与边界核对表

| 议题维度 | 书中转引数值与分母 | 原书定位与使用边界 |
| :--- | :--- | :--- |
| **蓝州人口净流出与住房审批（2023）** | `2023` 年净国内/总人口流失：加州净减 **`342,000` 人**、纽约州 **`284,000` 人**、伊利诺伊州 **`115,000` 人**；`2023` 年新房许可：旧金山都会区约 `7,500` 套、波士顿 `10,500` 套、纽约-纽瓦克-泽西市合计 `<40,000` 套 vs 无传统区划法的休斯敦都会区近 **`70,000` 套**；旧金山 Tahanan 模块化私人捐资项目 `<3 年 / <$40 万/套` vs 常规公资平价房 `6+ 年 / $60 万–$70 万/套` | `ch02#L137`, `ch05#L10-L15, #L49-L55`。系转引人口普查与 Terner Center 等二手报告，对比未控制地形与存量密度差异 |
| **电网脱碳规模、输电瓶颈与审批体制** | 2022 年美国发电约 **`60%`** 来自化石燃料；Jesse Jenkins 估算 2020–2050 每 15 年须重建一倍全美电网容量，风光占地或达 `590,000` 平方公里；美国单年新建输电线从未超过 **`4,100` 英里**；Ruhl & Salzman 统计联邦层面逾 **`60` 个**基础设施审批项目；Zachary Liscow 指并网排队申请容量中 **`95%`** 为太阳能、储能或风电（对比 1969 年电力供应 `81%` 石化、`19%` 零碳） | `ch04#L117-L145, #L357-L366`。`95%` 分母为寻求并网队列容量（作者自注为不完美指标，因大量排队项目最终撤回） |
| **1970s 环保诉讼对象与联邦执法诉讼率** | Paul Sabin 统计：Sierra Club Legal Defense Fund（`1971–1973`）`77` 项法律成果中约 **`70` 项**旨在阻拦政府行动或介入许可；EDF（`1972`）`65` 案中 `>60` 案针对政府许可或项目、`<5` 案直接起诉私企；联邦法律执行诉讼率由 `1967` 年每十万人 **`3` 案**升至 `1976` 年 `13` 案、`2014` 年 **`40` 案**；Pew 联邦政府信任度由 `1964` 年 `77%` 跌至 `2023` 年 **`16%`** | `ch04#L287, #L329, #L338`。作者明言政府信任度暴跌并非主要归因于繁琐程序，仅提示程序扩张未能换来公众信任 |
| **AI 数据中心能源预测与核电采购协议** | 转引 Bloomberg（2024）称 AI 数据中心未来十年占全美总能耗比重预计**翻三倍（triple）**；列举 `2024-03` 亚马逊采购宾州 Susquehanna 核电站电力、`2024-09` 微软包购宾州三里岛（Three Mile Island）核电站重启机组全部电力 | `ch07#L294-L295`。系 2024 年行业预测与企业购电协议（PPA）新闻口径，非既成实际发电量 |
