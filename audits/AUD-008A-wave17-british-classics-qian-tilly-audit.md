# AUD-008A · Wave 17 英国经典史学、钱乘旦与蒂利专卷异源审计

审计方为 OpenAI 模型家族。按任务所给来源，本批被审文件由 Gemini 撰写。范围为 6 张实体与理论卡、2 张学者卡、20 张论断卡、专题编年、对应台账记录与表 18 前五行，并抽查钱乘旦、Randall、Tilly 和 Berg 的相关量化札记。

| 严重级别 | 缺陷数 | 涉及文件数 | 替换片段数 |
| :--- | ---: | ---: | ---: |
| P0 | 26 | 25 | 79 |
| P1 | 9 | 14 | 31 |
| P2 | 1 | 1 | 2 |
| 合计（文件去重） | 36 | 29 | 112 |

Python 逐条核对 112 个 Target 在原文件和按报告顺序模拟替换的状态中均精确命中一次。替换后的 8 张卡片 [T1] 为 99–132 个非空白字符。全台账 185 条记录均通过 json.loads，ID 及记录条数保持一致。

直引以本地章节为底本，合并行尾断词及 OCR 页间切分，并核对显式删节、转引和原作者。钱乘旦引文页码按章节 PDF 页签重算，采用 PDF p. = Book p. + 9。附录一只据现有 OCR 逐项核数，原印页面与名册未纳入本次核验。

## P0

### P0-01 纺织机器出口禁令的法定废除日为 1843-08-22

Berg 第 9 章 `ch10_ch09#L284-L290` 写 1844。《海关修正法》原件题签为 1843-08-22，第 I 条规定除明示例外外随通过生效，第 XXIV 条及附表废除列明的纺织机器、工具等出口禁令。法定事件应按原件排序，Berg 年份保留为文献异文。台账下列替换保留既有记录 ID。 [1843 年制定法原件](https://www.legislation.gov.uk/ukpga/Vict/6-7/84/pdfs/ukpga_18430084_en.pdf)

[timeline/events_ledger.jsonl:73](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:73>)

**Target**

```text
"date_ns": "1844-01-01", "date_os": null, "precision": "year"
```

**Replacement**

```text
"date_ns": "1843-08-22", "date_os": null, "precision": "day"
```

[timeline/events_ledger.jsonl:73](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:73>)

**Target**

```text
英国最终废除机器出口禁令，确立资本品制造部门自由贸易范式
```

**Replacement**

```text
英国《海关修正法》废除附表列明的纺织机器与工具出口禁令
```

[timeline/events_ledger.jsonl:73](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:73>)

**Target**

```text
Berg（1980）第9章明载旧禁令至1844年方告最终废除且未标月日，本条严格依原书口径定年精度锚1844-01-01（另注：英国议会海关修法在制定法史亦见1843年8月条款口径，本地尚未入库该制定法原件，故从Berg原书口径）。标志政策话语从“内嵌工匠技能”转向“独立资本品产业”。
```

**Replacement**

```text
1843年8月22日《海关修正法》（6 & 7 Vict. c. 84，第I、XXIV条及附表）废除所列纺织机器、工具等的出口禁令。Berg（1980）第9章记1844年，并将辩论的重心变化概括为由工匠技能转向资本品部门。
```

[timeline/events_ledger.jsonl:73](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:73>)

**Target**

```text
"sources": ["reading-notes/RN-berg-1980-machinery-question-deep-breakdown.md — Ch. 9（Book pp. 203–225）", "sources/monographs/berg_1980_machinery_question/ch10_ch09_the_export_of_machinery.md#L288-L290"]}
```

**Replacement**

```text
"sources": ["https://www.legislation.gov.uk/ukpga/Vict/6-7/84/pdfs/ukpga_18430084_en.pdf — 6 & 7 Vict. c. 84, ss. I, XXIV and Schedule", "reading-notes/RN-berg-1980-machinery-question-deep-breakdown.md — Ch. 9（Book pp. 203–225）", "sources/monographs/berg_1980_machinery_question/ch10_ch09_the_export_of_machinery.md#L288-L290"]}
```

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:78](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:78>)

**Target**

```text
| 1844 | 威斯敏斯特与罗奇代尔，英国废除机器出口禁令与罗奇代尔先锋合作社 | 继 1841 年特别委员会顺应分化泄气的纺织厂主建议废禁后，**Berg（1980）第 9 章明载英国至 1844 年最终废除机器出口禁令**（不补造月日），标志英国正式从保护“内嵌工匠技能”转向打造“独立资本品制造部门”（依托机床与高薪工程技工“工人贵族”）。同年罗奇代尔先锋合作社成立，标志工厂工运经济支流定型。 | Berg Ch. 9（Book pp. 203–225，`ch10_ch09#L288-L290`）；钱乘旦结束语（Book p. 243） |
```

**Replacement**

```text
| 1843-08-22 | 威斯敏斯特，废除附表列明的纺织机器与工具出口禁令 | 1841 年特别委员会建议废禁。1843 年《海关修正法》第 I、XXIV 条及附表废除所列纺织机械与工具等出口禁令。Berg 将议会辩论的重心变化概括为由工匠技能转向资本品部门，原书记废禁于 1844 年。 | [6 & 7 Vict. c. 84](https://www.legislation.gov.uk/ukpga/Vict/6-7/84/pdfs/ukpga_18430084_en.pdf)；Berg Ch. 9（`ch10_ch09#L284-L290, L310-L338`） |
| 1844 | 罗奇代尔，先锋合作社成立 | 钱乘旦将其视为工厂工人经济斗争支流的标志之一。 | 钱乘旦结束语（Book p. 243） |
```

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:94](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:94>)

**Target**

```text
1844 废除机器出口禁令确立资本品部门霸权
```

**Replacement**

```text
1843 年制定法废除所列机器出口禁令（Berg 原书记 1844），Berg 以这场辩论分析资本品部门在政策话语中的地位
```

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:102](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:102>)

**Target**

```text
- **1844 英国废除机器出口禁令年份**：严格依 `RN-berg-1980-machinery-question-deep-breakdown.md` 与 Berg Ch. 9 原书（`Book p. 209`, `ch10_ch09#L290`）明载之 **1844 年**入账年锚，不凭未入库外部制定法擅改日期。
```

**Replacement**

```text
- **机器出口废禁年份**：制定法 `6 & 7 Vict. c. 84` 第 I、XXIV 条及附表支持 1843-08-22 法定日期。Berg Ch. 9（`Book p. 209`, `ch10_ch09#L290`）记 1844 年，作为文献异文保留。
```

[data/DATA-01-luddism-wages-and-automation-series.md:346](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:346>)

**Target**

```text
至 `1843/1844` 最终废禁［Berg 原书记 `1844`］
```

**Replacement**

```text
`1843-08-22` 制定法废除所列机器出口禁令［`6 & 7 Vict. c. 84` 第 I、XXIV 条及附表；Berg 原书记 `1844`］
```

[historiography/claims/CLM-berg-1980-machinery-export-repeal-and-handloom-commissions.md:42](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-berg-1980-machinery-export-repeal-and-handloom-commissions.md:42>)

**Target**

```text
最终于 1844 年全面废禁
```

**Replacement**

```text
1843 年 8 月 22 日《海关修正法》第 XXIV 条废除附表所列机器等的出口禁令，Berg 原书记 1844 年
```

[reading-notes/RN-berg-1980-machinery-question-deep-breakdown.md:49](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-berg-1980-machinery-question-deep-breakdown.md:49>)

**Target**

```text
最终于 **1844 年**完成修法废禁
```

**Replacement**

```text
Berg 记至 **1844 年**才废禁。制定法 `6 & 7 Vict. c. 84` 第 I、XXIV 条及附表所载废除日期为 **1843-08-22**
```

### P0-02 伦敦讲习所倡议大会与正式成立混为同一天

Birkbeck 保存的首次大会公告支持 11 月倡议，机构档案将正式成立系于 1823-12-02。台账可保留 11 月 11 日作为倡议大会的日期和记录 ID。 [Birkbeck 两日对照](https://www.bbk.ac.uk/news/birkbeck-celebrates-its-200th-anniversary)

[timeline/events_ledger.jsonl:52](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:52>)

**Target**

```text
伦敦技工讲习所成立引发霍奇斯金与布鲁厄姆—普莱斯路线之争
```

**Replacement**

```text
伦敦技工讲习所筹建大会与工人自治之争
```

[timeline/events_ledger.jsonl:52](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:52>)

**Target**

```text
1823年11月11日伦敦皇冠与锚酒馆大会创立伦敦技工讲习所（本地Berg Ch. 7与钱乘旦 Ch. 2均系年于1823年/11月，此处按公历创立大会日锚定）。
```

**Replacement**

```text
1823年11月11日伦敦皇冠与锚酒馆举行筹建大会。伦敦技工讲习所于同年12月2日正式成立（Birkbeck机构档案）。
```

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:58](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:58>)

**Target**

```text
1823-11-11 | 伦敦与工业城镇，伦敦技工讲习所成立与“有用的知识”争夺战
```

**Replacement**

```text
1823-11-11 至 1823-12-02 | 伦敦，11 月 11 日举行技工讲习所筹建大会，12 月 2 日正式成立（据 Birkbeck 机构档案）
```

### P0-03 奥利弗卡的档案引文跨页，且菲茨威廉转述被当成其个人指控

Hammond `ch12#L95, L101` 分别保存 5 月 31 日密信的上下半段。该章 L143 中菲茨威廉写的是他所报告的普遍看法。1817 年军方释放奥利弗及约克案出庭结局本身不能证明揭发直接使被告脱罪。

[cards/people/PER-oliver-the-spy.md:54](<C:/Users/lsaax/.t3/projects/luddite/cards/people/PER-oliver-the-spy.md:54>)

**Target**

```text
ch12_ch12_adventures_of_oliver_the_spy.md#L95
```

**Replacement**

```text
ch12_ch12_adventures_of_oliver_the_spy.md#L95-L101
```

[cards/people/PER-oliver-the-spy.md:28](<C:/Users/lsaax/.t3/projects/luddite/cards/people/PER-oliver-the-spy.md:28>)

**Target**

```text
致信内政部直指奥利弗为“一切动荡的总发条”
```

**Replacement**

```text
致信内政部称，地方广泛将近期动荡归因于奥利弗的介入
```

[cards/people/PER-oliver-the-spy.md:35](<C:/Users/lsaax/.t3/projects/luddite/cards/people/PER-oliver-the-spy.md:35>)

**Target**

```text
遭《利兹水星报》揭穿致约克案全员脱罪
```

**Replacement**

```text
6月14日遭《利兹水星报》揭穿；7月相关被捕者陆续获释或获判无罪
```

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:47](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:47>)

**Target**

```text
揭穿奥利弗，致 7 月约克案全员无罪
```

**Replacement**

```text
揭穿奥利弗；7 月约克相关被告获释或获判无罪
```

[timeline/events_ledger.jsonl:46](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:46>)

**Target**

```text
7月约克法庭遂判哈德斯菲尔德案全员无罪
```

**Replacement**

```text
7月约克相关被捕者陆续获释或获判无罪
```

### P0-04 梅勒卡将钱乘旦直引的首字留在引用范围之外

钱乘旦 `ch04#L364` 的行末是下一句首字“这”，本句余下文字在 L365–367。现有摘引应扩大至 L364。

[cards/people/PER-mellor-george.md:63](<C:/Users/lsaax/.t3/projects/luddite/cards/people/PER-mellor-george.md:63>)

**Target**

```text
#L365-L367
```

**Replacement**

```text
#L364-L367
```

### P0-05 钱乘旦附录一的可见职业条目差额成因未经校验，台账又混用两个分母

钱乘旦 `ch10#L9-L34` 原标 347 名会员并说职业条目总人次超过 347。按 OCR 分组，较高人数各组共 277 人次，逐个数出 69 个单人条目，共 346 人次。只能确认文本不闭合，漏录及其原因待查看影印件。237/346=68.5%，2/346=0.6%，11/17=64.7%。附录二把 Pearce 列为讼师。

[reading-notes/RN-qian-1988-part1-and-appendices-deep-breakdown.md:165](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-qian-1988-part1-and-appendices-deep-breakdown.md:165>)

**Target**

```text
差额系 1 人组印刷或 OCR 漏录极少数单项所致（如 `制工`、`皮子` 疑有缺字）
```

**Replacement**

```text
差额来源待据影印本和名册复核，`制工`、`皮子` 等词在现有 OCR 中疑有缺字
```

[cards/organizations/ORG-london-corresponding-society-and-hampden-clubs.md:60](<C:/Users/lsaax/.t3/projects/luddite/cards/organizations/ORG-london-corresponding-society-and-hampden-clubs.md:60>)

**Target**

```text
LCS 347 名已知职业会员，含兼业重报逐项合计 346 人次
```

**Replacement**

```text
原标 LCS 347 名会员；现有 OCR 可核列 346 职业人次，低于原注所称的超过 347
```

[cards/organizations/ORG-london-corresponding-society-and-hampden-clubs.md:61](<C:/Users/lsaax/.t3/projects/luddite/cards/organizations/ORG-london-corresponding-society-and-hampden-clubs.md:61>)

**Target**

```text
小知识分子/书贩/文员 3 人（Joseph Burks、John Pearce 及充任总委副书记的政府卧底 James Powell）
```

**Replacement**

```text
讼师 1 人（John Pearce），书贩兼簿记员 1 人（Joseph Burks），簿记员 1 人（任副书记的政府卧底 James Powell）
```

[data/DATA-01-luddism-wages-and-automation-series.md:343](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:343>)

**Target**

```text
原标 `347` 人（多职业重报逐项核加 `346` 人次）中手工工匠/传统劳工
```

**Replacement**

```text
原标 `347` 名会员；现有 OCR 核加 `346` 职业人次，原注称总人次超过 `347`。按可见职业人次归类，手工工匠/传统劳工
```

[timeline/events_ledger.jsonl:6](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:6>)

**Target**

```text
钱乘旦核验347名已知职业会员中手工工匠与传统劳工占68.5%（大工场机械工仅0.6%），20名历任核心领袖中传统工匠占64.7%
```

**Replacement**

```text
钱乘旦附录原标347名会员，原注称职业人次超过347。现有OCR可核列346职业人次，其中按二次分类手工工匠与传统劳工占68.5%、机械相关工种占0.6%。20名核心领袖中17人职业已知，其中11人归入传统工匠或传统劳工（64.7%）
```

### P0-06 附录四将双股线纺工并入后误写成原书人数异文

钱乘旦 `ch08#L348-L354` 和 `ch10#L248-L252` 都列纺纱工 10；`ch10#L285` 另列 1 名双股线纺工，合并才是 11。分组和可复算为 582+45+44+45+52+85=853，二次分类 727/853=85.2%，38/853=4.5%，11/853=1.3%，原类 10/853=1.2%。从名单职业归类无法逐一核定厂工身份。

[data/DATA-01-luddism-wages-and-automation-series.md:343](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:343>)

**Target**

```text
其中纺纱工仅 **`11` 人（`1.3%`）**（第 6 章正文略记 `10` 人、附录四实加 `11` 人，存两说）
```

**Replacement**

```text
其中原列纺纱工 **`10` 人（`1.2%`）**，另列双股线纺工 `1` 人，两类合计 `11` 人（`1.3%`）
```

[historiography/claims/CLM-qian-1988-four-strata-working-class-and-artisan-leadership.md:54](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-qian-1988-four-strata-working-class-and-artisan-leadership.md:54>)

**Target**

```text
其中纺纱工仅 11 人即 1.3%
```

**Replacement**

```text
其中附录原列纺纱工 10 人，另列双股线纺工 1 人，合计 11 人即 1.3%
```

[historiography/scholars/SCH-qian-chengdan.md:20](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-qian-chengdan.md:20>)

**Target**

```text
而棉纺工仅 11 人（**1.3%**）
```

**Replacement**

```text
而附录原列纺纱工 10 人、双股线纺工 1 人（合计 **1.3%**）
```

[reading-notes/RN-qian-1988-part1-and-appendices-deep-breakdown.md:239](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-qian-1988-part1-and-appendices-deep-breakdown.md:239>)

**Target**

```text
**2A. 现代纺纱工厂工人**
```

**Replacement**

```text
**2A. 纺纱相关职业（两项合计）**
```

[reading-notes/RN-qian-1988-part1-and-appendices-deep-breakdown.md:162](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-qian-1988-part1-and-appendices-deep-breakdown.md:162>)

**Target**

```text
纺纱工仅 11 人（1.3%）
```

**Replacement**

```text
纺纱工 10 人另有双股线纺工 1 人（合计 1.3%）
```

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:75](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:75>)

**Target**

```text
大工业纺纱工仅 10、矿工 10、机器制造/机械师合计仅 9
```

**Replacement**

```text
钱乘旦正文列纺纱工 10、矿工 10、机械师 4、机匠 2、机器制造工 3。附录另列双股线纺工 1 人
```

### P0-07 1826 年贸易部一律拒批的范围被扩张到车床

Berg `ch10_ch09#L893-L917` 区分纺织准备机械一律拒批与车床、雕刻机等工具审批更严。14 至 133 件与 20%–30% 是贸易部申请和拒批数据。

[historiography/claims/CLM-berg-1980-machinery-export-repeal-and-handloom-commissions.md:42](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-berg-1980-machinery-export-repeal-and-handloom-commissions.md:42>)

**Target**

```text
此后一律拒批纺织准备机械与车床
```

**Replacement**

```text
此后一律拒批纺织准备机械，并收紧车床等工程工具的审批
```

[reading-notes/RN-berg-1980-machinery-question-deep-breakdown.md:56](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-berg-1980-machinery-question-deep-breakdown.md:56>)

**Target**

```text
此后一律拒批纺织准备机械与车床/工程工具
```

**Replacement**

```text
此后一律拒批纺织准备机械，并收紧车床等工程工具的审批
```

[data/DATA-01-luddism-wages-and-automation-series.md:346](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:346>)

**Target**

```text
`1826` 后一律拒批纺织准备机械与车床
```

**Replacement**

```text
`1826` 后一律拒批纺织准备机械，并收紧车床等工程工具的审批
```

### P0-08 彼得卢把两部专著的死亡数当成伤亡全口径

Tilly `ch14#L147-L150` 记 11 死、600 伤，钱乘旦另有伤者口径。英国国家档案馆现行档案导览估计 18 死、最多 700 伤。台账并将亨特于 1820 年 5 月被判刑写成直接触发同年 2 月密谋的原因。 [英国国家档案馆彼得卢馆藏导览](https://www.nationalarchives.gov.uk/explore-the-collection/explore-by-time-period/georgians/the-peterloo-massacre/)

[timeline/events_ledger.jsonl:48](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:48>)

**Target**

```text
致11人死亡、数百人受伤（Tilly Ch. 6记600人受伤，钱乘旦 Ch. 4·三记400余人受伤且死伤全为工人；保留异数）
```

**Replacement**

```text
Tilly Ch. 6记11人死亡、600人受伤，钱乘旦 Ch. 4·三记11人死亡、400余人受伤；英国国家档案馆估计18人死亡、至多700人受伤
```

[timeline/events_ledger.jsonl:48](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:48>)

**Target**

```text
亨特判监30个月，直接触发1820年卡图街密谋案并引发战后大众抗争短暂退潮
```

**Replacement**

```text
1820年2月卡图街密谋被挫败，亨特于5月因非法煽动性集会被判监30个月
```

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:48](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:48>)

**Target**

```text
致 **11 死、数百伤**（Tilly 记 600 伤，钱乘旦记 400 余伤且全为工人）
```

**Replacement**

```text
Tilly 记 **11 死、600 伤**，钱乘旦记 **11 死、400 余伤**；英国国家档案馆估计 **18 死、至多 700 伤**
```

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:99](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:99>)

**Target**

```text
- **彼得卢伤亡口径**：死亡均为 11 人，受伤人数 Tilly Ch. 6 记 **600 人**，钱乘旦 Ch. 4·三记 **400 余人**（且指出死伤全为工人），本卷并存不择一。
```

**Replacement**

```text
- **彼得卢伤亡口径**：Tilly Ch. 6 记 11 死、600 伤；钱乘旦 Ch. 4·三记 11 死、400 余伤；英国国家档案馆估计 18 死、至多 700 伤。
```

### P0-09 1826 年伯里证词的厂外集结人数被当成入厂人数

Tilly `ch14#L231-L233` 转引 Hamer 证词，约 200 人抵厂，约 40–50 人入内、约十分钟后离开。源文称其为人群，证词本身未清点职业。

[timeline/events_ledger.jsonl:54](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:54>)

**Target**

```text
前日下午约200名织工10分钟内定点砸毁动力织机
```

**Replacement**

```text
前日下午约200人抵厂，其中约40–50人入内，约10分钟后出来并称已砸毁动力织机
```

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:60](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:60>)

**Target**

```text
现场 200 名织工 10 分钟定点砸毁动力织机
```

**Replacement**

```text
约 200 人抵厂，其中约 40–50 人入内，约 10 分钟后出来并称已砸毁动力织机
```

[historiography/claims/CLM-tilly-1995-1826-powerloom-discipline-and-swing-arson-cycle.md:39](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tilly-1995-1826-powerloom-discipline-and-swing-arson-cycle.md:39>)

**Target**

```text
200 名武装织工围厂后
```

**Replacement**

```text
约 200 人抵厂，多数携带武器，随后
```

### P0-10 蒂利的税额增幅与税负占比被并到同一终点

Tilly `ch11#L233-L242` 所列商品产值税负约 35% 对应约 1810 年，法国低于 15% 的估算涵盖 1720–1810 年的大部分时期。英国名义税收 1790 至 1815 年是约 1,700 万英镑至近 8,000 万英镑，371% 仅为以取整数计算的近似值。

[data/DATA-01-luddism-wages-and-automation-series.md:344](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:344>)

**Target**

```text
（增幅 **`371%`**，占商品产值约 **`35%`** vs 同期法国 **`<15%`**）
```

**Replacement**

```text
（以取整数计算，约增 **`370%`**）；英国税收约 `1810` 年达商品产值的 **`35%`**，法国在 `1720–1810` 年的大部分时期低于 **`15%`**
```

[historiography/claims/CLM-tilly-1995-from-donkeying-to-demonstrating-and-citizenship.md:38](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tilly-1995-from-donkeying-to-demonstrating-and-citizenship.md:38>)

**Target**

```text
（增幅 371%，约占商品总产出 35%）
```

**Replacement**

```text
（按取整数约增 370%）；税收占商品总产出约 35% 对应约 1810 年
```

[historiography/claims/CLM-tilly-1995-capitalist-proletarianization-and-fiscal-military-state.md:37](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tilly-1995-capitalist-proletarianization-and-fiscal-military-state.md:37>)

**Target**

```text
由 15–20% 跃至 1810 年的 **35%**（法国 <15%）
```

**Replacement**

```text
由 1790 年代近 25% 升至约 1810 年的 **35%**（法国在 1720–1810 年的大部分时期低于 15%）
```

### P0-11 脱粒机赔偿条款省去成立要件

1832 年年份与 Tilly `ch18#L42` 一致。制定法第 I 条限定为滋事聚众以重罪方式损毁，受损补偿也及于同时毁坏的机器附属设施，第 III 条排除苏格兰、爱尔兰。 [1832 年制定法原件](https://www.legislation.gov.uk/ukpga/Will4/2-3/72/pdfs/ukpga_18320072_en.pdf)

[reading-notes/RN-tilly-1995-ch03-04-proletarianization-and-appendices-breakdown.md:231](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-tilly-1995-ch03-04-proletarianization-and-appendices-breakdown.md:231>)

**Target**

```text
《脱粒机法》规定百户区居民对脱粒机损毁承担集体赔偿责任
```

**Replacement**

```text
1832 年 8 月 1 日 `2 & 3 Will. IV c. 72` 规定百户区等对滋事聚众以重罪方式造成的脱粒机及相关设施损毁承担赔偿责任，苏格兰和爱尔兰除外
```

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:62](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:62>)

**Target**

```text
1832 年《脱粒机法》设百户区集体赔付连坐
```

**Replacement**

```text
1832 年《脱粒机法》规定百户区等对滋事聚众以重罪方式造成的脱粒机及相关设施损毁承担赔偿责任
```

### P0-12 附录二沿用蒂利把内政大臣建制提前到 1780 年的记法

Tilly `ch18#L13` 将戈登骚乱后的治安措施与单一内政大臣的创设合列为 1780 年。政府部门建制记录将内政部设立系于 1782-03-27。 [英国内政部建制档案](https://cdn.nationalarchives.gov.uk/documents/information-management/home-office-appraisal-report-1953-2016-draft..pdf)

[reading-notes/RN-tilly-1995-ch03-04-proletarianization-and-appendices-breakdown.md:208](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-tilly-1995-ch03-04-proletarianization-and-appendices-breakdown.md:208>)

**Target**

```text
设立单一**内政大臣（Home Secretary）**专司国内治安
```

**Replacement**

```text
Tilly 同列内政大臣建制；内政部建制记录定于 1782 年 3 月 27 日
```

[reading-notes/RN-tilly-1995-ch03-04-proletarianization-and-appendices-breakdown.md:258](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-tilly-1995-ch03-04-proletarianization-and-appendices-breakdown.md:258>)

**Target**

```text
从 1780 设内政大臣
```

**Replacement**

```text
从 1780 戈登骚乱后的治安调整与 1782 年内政部建制
```

### P0-13 将 1833 年工厂法的年龄保护写成一般女工保护

1833 年正文的对象是童工与青少年。附录二简表的 women and children 不宜当成法条原意。 [1833 年工厂法](https://www.legislation.gov.uk/ukpga/Will4/3-4/103/contents/enacted)

[reading-notes/RN-tilly-1995-ch03-04-proletarianization-and-appendices-breakdown.md:232](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-tilly-1995-ch03-04-proletarianization-and-appendices-breakdown.md:232>)

**Target**

```text
《工厂法》限制女工与童工劳动
```

**Replacement**

```text
1833 年《工厂法》限制童工与青少年劳动（`3 & 4 Will. IV c. 103`）
```

### P0-14 斯皮塔菲尔德治安辖区与管制对象缩窄，平息街头冲突也写成绝对结论

1824 年废止法的前言复述 1773 年规则，列伦敦市、米德尔塞克斯、威斯敏斯特、伦敦塔辖区，且超付、少付或索取超出核定费率的金额均可受罚。Tilly `ch12#L311-L312` 仍记录保护期内因续法产生的动员。 [1824 年废止法及其前言](https://www.legislation.gov.uk/ukpga/Geo4/5/66/pdfs/ukpga_18240066_en.pdf)

[timeline/events_ledger.jsonl:2](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:2>)

**Target**

```text
法案确立伦敦与米德尔塞克斯治安官固定工价及对违约雇主处£50罚金之制（1792与1811年两度扩及混纺与女工），使斯皮塔菲尔德维持逾50年和平并退出街头毁机，直至1824年废法后割布与罢工再起
```

**Replacement**

```text
法案授权伦敦市、米德尔塞克斯、威斯敏斯特及伦敦塔辖区按各自程序核定丝织工价，雇主和织工偏离核定费率均可受罚。1792和1811年修法再扩充工种和计价范围。Tilly认为定薪给予织工约半世纪的保护，仍可见保法动员；1824年废法后割布与罢工再起
```

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:24](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:24>)

**Target**

```text
授权伦敦与米德尔塞克斯治安官固定丝织工资并对违约雇主罚 £50（7 月 8 日首次核价）。法案保护丝织工逾 50 年并终止街头毁机，构成“有法可依则止暴”的制度对照样本（直至 1824 年废法后割布再起）
```

**Replacement**

```text
授权伦敦市、米德尔塞克斯、威斯敏斯特及伦敦塔辖区依法核定丝织工价（米德尔塞克斯季审法庭 7 月 8 日核价），劳资双方偏离核定价均可受罚。Tilly 认为法案保护丝织工约半世纪，其间仍有保法动员；1824 年废法后割布再起
```

### P0-15 兰开夏每次毁机均与军方流血交战的断言被同列实例反驳

Thompson `ch20_05#L90-L108` 区分米德尔顿交战与威斯特霍顿工厂被焚、军队赶到时袭击者已散。两次不能并列作每次流血的证据。

[historiography/claims/CLM-thompson-1963-three-county-luddite-organizational-differentiation.md:45](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-thompson-1963-three-county-luddite-organizational-differentiation.md:45>)

**Target**

```text
使小股夜袭完全失效，每次攻击（如 4.20–21 米德尔顿 Burton 厂、4.24 威斯特霍顿厂）必成大规模强攻并与军方正面流血冲突
```

**Replacement**

```text
限制了中部式小队夜袭的适用性。米德尔顿袭击发生流血冲突，威斯特霍顿工厂被焚后军队赶到时袭击者已散
```

### P0-16 钱乘旦段落的 OCR 校读和增补未如实标示

钱乘旦 `ch05#L189-L193` 的英文括注 OCR 作 `HenryHunt）`，`追使` 是规整文本的字样。组织卡静默改为 `迫使` 并整理括注，论断卡只标了后者中的汉字校读。

[cards/organizations/ORG-london-corresponding-society-and-hampden-clubs.md:64](<C:/Users/lsaax/.t3/projects/luddite/cards/organizations/ORG-london-corresponding-society-and-hampden-clubs.md:64>)

**Target**

```text
亨特（Henry Hunt）居间调停
```

**Replacement**

```text
亨特〔英文括注整理为 Henry Hunt〕居间调停
```

[cards/organizations/ORG-london-corresponding-society-and-hampden-clubs.md:64](<C:/Users/lsaax/.t3/projects/luddite/cards/organizations/ORG-london-corresponding-society-and-hampden-clubs.md:64>)

**Target**

```text
迫使他在口头上表示支持。”
```

**Replacement**

```text
追〔疑为“迫”〕使他在口头上表示支持。”
```

[historiography/claims/CLM-qian-1988-hampden-club-1817-revolt-and-plebeian-autonomy.md:54](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-qian-1988-hampden-club-1817-revolt-and-plebeian-autonomy.md:54>)

**Target**

```text
亨特（Henry Hunt）居间调停
```

**Replacement**

```text
亨特〔英文括注整理为 Henry Hunt〕居间调停
```

### P0-17 蒂利理论卡把两种样本压缩成单一地理分母

Tilly `ch17#L10-L26` 的早期 1,204 起为东南四郡散年，晚期 6,884 起为大不列颠七年。`ch16#L17` 的可见正文对晚期暴力比例写约 15%，`ch15#L135` 的 75.4% 是全样本公开会议。`ch15#L292-L295` 中 620 是 285 起斯温集会行进路线上的地点数。

[cards/theories/THE-contentious-repertoire-and-wunc.md:66](<C:/Users/lsaax/.t3/projects/luddite/cards/theories/THE-contentious-repertoire-and-wunc.md:66>)

**Target**

```text
   | 暴力大平息与会议化 | 暴力事件 **~75% → ~10%**；公开会议 **15%–20% → >80%**；人口校正频次 **×4** | 东南四郡 1750s vs. 1830s；全英 1828–1834 公开会议占 75.4% | 1780、1801、1830 存在阶段回摆；报刊伤亡为严格下界值 |
```

**Replacement**

```text
   | 暴力事件占比与公开会议 | 暴力事件由早期约 **75%** 降至 1830 年代约 **15%**；1828–1834 年全境样本中公开会议占 **75.4%** | 早期为英格兰东南四郡抽样，1828–1834 年为大不列颠全境样本 | 保留前后抽样范围，暴力事件比例见 Tilly `ch16#L17`，公开会议比例见 `ch15#L135` |
```

[cards/theories/THE-contentious-repertoire-and-wunc.md:68](<C:/Users/lsaax/.t3/projects/luddite/cards/theories/THE-contentious-repertoire-and-wunc.md:68>)

**Target**

```text
1830 斯温 **285 起 CGs（620 地）**
```

**Replacement**

```text
1830 斯温 **285 起 CGs（路线共涉 620 个地点）**
```

[historiography/claims/CLM-tilly-1995-from-donkeying-to-demonstrating-and-citizenship.md:37](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tilly-1995-from-donkeying-to-demonstrating-and-citizenship.md:37>)

**Target**

```text
在 1758–1834 年逾 8,000 起抗争性聚集（CGs）中
```

**Replacement**

```text
在 8,088 起抗争性聚集（CGs）样本中（1758–1820 年东南四郡 13 个采样年 1,204 起，1828–1834 年大不列颠全境 6,884 起）
```

[historiography/scholars/SCH-tilly-charles.md:12](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-tilly-charles.md:12>)

**Target**

```text
以 8,088 起“抗争性集会”事件目录揭示英国抗争剧目由狭隘直接行动向全国化、模块化与议会化的转型
```

**Replacement**

```text
以东南四郡散年与大不列颠七年合计 8,088 起集会分析剧目的模块化与议会化
```

### P0-18 斯温编年将 924 起短期对勘目录与跨两年的毁机合计焊接

Tilly `ch17#L227-L259` 将 285 起和 924 起限定于 1830-08-29 至 12-31。相关系数和起始星期来自可确切定日事件。至少 387 台脱粒机来自 Hobsbawm 与 Rudé 跨至 1832 年的另一统计。纵火比较见 `ch15#L278-L282`，指标为占比。

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:62](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:62>)

**Target**

```text
东肯特 Lower Hardres 首毁脱粒机起，Tilly 录 285 起斯温 CGs（遍及 620 地），Hobsbawm & Rudé 录 924 起事件（两目录逐日相关 `r = .95`，约 45% 始于周一/二，共毁至少 387 台脱粒机）
```

**Replacement**

```text
Hobsbawm 与 Rudé 从东肯特 Lower Hardres 起计毁机，至 1832 年 9 月的序列合计至少 387 台脱粒机。另以 1830 年 8 月 29 日至 12 月 31 日比较，Tilly 录 285 起 CGs（路线涉 620 地），Hobsbawm 与 Rudé 录 924 起事件；可定日起点的事件逐日相关 `r = .95`，约 45% 始于周一或周二
```

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:62](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:62>)

**Target**

```text
高发于镇压风险最高的两端
```

**Replacement**

```text
在公开行动高峰前后的事件中占比较高
```

### P0-19 赫利克的 18 岁是被捕时年龄，确切生日仍有冲突

Randall `ch06_ch05#L1631` 明确把 18 岁限定为 1802 年被捕时。地方纪念传统记行刑当天为 19 岁生日；Randall 后来在 ODNB 提供了 1783 年 5 月 17 日受洗的记录。受洗日期本身已早于纪念叙事隐含的 1784 年出生日期，须分列年龄口径并删去无保留的生日断言。 [Randall 的 ODNB 条目](https://academic.oup.com/oxford-dictionary-of-national-biography/reference/63486/reference-article-abstract/580641292) [Semington 地方纪念叙事](https://semingtonparish.gov.uk/our-village/heritage-and-history/thomas-helliker-and-littleton-mill)

[historiography/claims/CLM-randall-1991-brief-institution-and-1802-wiltshire-outrages.md:42](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-randall-1991-brief-institution-and-1802-wiltshire-outrages.md:42>)

**Target**

```text
18 岁学徒 Thomas Helliker（1802.8.3 被捕，1803.3 受绞）
```

**Replacement**

```text
学徒 Thomas Helliker（Randall 记 1802 年 8 月 3 日被捕时 18 岁，1803 年 3 月 22 日受绞；地方纪念文本记受绞时 19 岁，确切生日存疑）
```

[cards/events/EVT-1802-wiltshire-shearmen-outrages.md:27](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-1802-wiltshire-shearmen-outrages.md:27>)

**Target**

```text
（被捕时 18 岁，家谱多拼作 Hilliker）
```

**Replacement**

```text
（Randall 记被捕时 18 岁，家谱多拼作 Hilliker）
```

[cards/events/EVT-1802-wiltshire-shearmen-outrages.md:27](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-1802-wiltshire-shearmen-outrages.md:27>)

**Target**

```text
19 岁生日当天在索尔兹伯里受绞
```

**Replacement**

```text
在索尔兹伯里受绞。地方纪念叙事称行刑时 19 岁且逢生日；Randall 后据教区记录将受洗系于 1783 年 5 月 17 日，生日说待核
```

### P0-20 德比审判卡使用 1817 年的电报传唤

Hammond `ch12#L167` 叙述的是书信指示和待命。L161 的 400 人指扩大召集的陪审候选人名单。

[cards/people/PER-oliver-the-spy.md:52](<C:/Users/lsaax/.t3/projects/luddite/cards/people/PER-oliver-the-spy.md:52>)

**Target**

```text
精选 400 名保守农民陪审员
```

**Replacement**

```text
扩大召集至 400 名陪审候选人，并将召集重点置于较少受起义影响的地区
```

[cards/people/PER-oliver-the-spy.md:52](<C:/Users/lsaax/.t3/projects/luddite/cards/people/PER-oliver-the-spy.md:52>)

**Target**

```text
10 月 15 日电召奥利弗
```

**Replacement**

```text
10 月 15 日致信召奥利弗
```

### P0-21 1795 年集会法的告知条件被写成一律禁止，1799 年两部法律混称

1795 年 `36 Geo. III c. 8` 对逾 50 人的特定请愿、议政集会有事前公告条件与官方召集等例外。1799 年点名查禁伦敦通讯会是 `39 Geo. III c. 79`《非法社团法》，与针对劳工的《反结社法》分属不同立法。 [1795 年制定法汇编](https://upload.wikimedia.org/wikipedia/commons/6/62/Pickering_-_The_Statutes_at_Large_-_Vol_40%2C_Part_2_%281795%2C_36_George_III%29.pdf) [1799 年条文](https://vlex.co.uk/vid/unlawful-societies-act-1799-808113257)

[historiography/claims/CLM-qian-1988-lcs-jury-buffer-and-underground-oscillation.md:47](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-qian-1988-lcs-jury-buffer-and-underground-oscillation.md:47>)

**Target**

```text
定“思想罪”并禁止 50 人以上集会
```

**Replacement**

```text
限制言论并要求逾 50 人的特定议政、请愿集会事先公告，官方召集等情形例外
```

[historiography/claims/CLM-qian-1988-lcs-jury-buffer-and-underground-oscillation.md:47](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-qian-1988-lcs-jury-buffer-and-underground-oscillation.md:47>)

**Target**

```text
1799 年 7 月《结社法》指名取缔
```

**Replacement**

```text
1799 年 7 月《非法社团法》（`39 Geo. III c. 79`）指名取缔
```

[cards/organizations/ORG-london-corresponding-society-and-hampden-clubs.md:27](<C:/Users/lsaax/.t3/projects/luddite/cards/organizations/ORG-london-corresponding-society-and-hampden-clubs.md:27>)

**Target**

```text
1795 年 12 月《两项法案》禁绝 50 人以上集会、1798 年大逮捕及 1799 年 7 月《结社法》指名取缔
```

**Replacement**

```text
1795 年 12 月的立法要求逾 50 人的特定议政、请愿集会事先公告，并设官方召集等例外；1798 年发生大逮捕，1799 年 7 月《非法社团法》点名查禁通讯会
```

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:30](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:30>)

**Target**

```text
强推《两项法案》禁 50 人以上集会
```

**Replacement**

```text
通过限制集会的立法，对逾 50 人的特定议政、请愿集会设告知要求和例外
```

[timeline/events_ledger.jsonl:6](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:6>)

**Target**

```text
1799年7月《结社法》
```

**Replacement**

```text
1799年7月《非法社团法》（39 Geo. III c. 79）
```

### P0-22 Hammond 兰开夏论断将菲茨威廉报告的传闻归给本人

Hammond `ch12#L143` 的引信首先报告地方舆情，随后用被动语态概括奥利弗作为动荡总发条的看法。

[historiography/claims/CLM-hammond-1919-lancashire-yorkshire-magistrates-and-informer-system.md:42](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-hammond-1919-lancashire-yorkshire-magistrates-and-informer-system.md:42>)

**Target**

```text
致信指认其为“总发条”
```

**Replacement**

```text
致信转述地方广泛将奥利弗视作动荡的‘总发条’
```

### P0-23 只属 8/9 的成年男性减少比例被写成全部岗位的累计损失

Randall `ch03_ch02#L1628-L1638` 写 27 名男工的工作由 3 名男工加 2 名男童完成。8/9 是成年男性口径（24/27），将男童也计作工作岗位则是 22/27，约 81%。整体周产 12 匹的 659→165→128 与单匹劳力指数为两种统计，原表第 5 表可从各性别年龄列核算复现。

[data/DATA-01-luddism-wages-and-automation-series.md:342](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:342>)

**Target**

```text
累计淘汰 **`8/9`**
```

**Replacement**

```text
成年男工需求减少 **`8/9`**
```

[historiography/claims/CLM-randall-1991-superfine-broadcloth-displacement-and-gig-mill.md:39](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-randall-1991-superfine-broadcloth-displacement-and-gig-mill.md:39>)

**Target**

```text
累计淘汰 8/9
```

**Replacement**

```text
成年男工需求减少 8/9
```

### P0-24 霍奇斯金的直接引语与 Berg 的阐释被合并

Berg `ch08_ch07#L1294-L1302` 是霍奇斯金引文，L1303–1306 是 Berg 转入正文后所作的解释。现卡把闭引号放在解释之后。

[historiography/claims/CLM-berg-1980-mechanics-institutes-hodgskin-vs-brougham.md:48](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-berg-1980-mechanics-institutes-hodgskin-vs-brougham.md:48>)

**Target**

```text
imagine themselves to be very productive persons.
```

**Replacement**

```text
imagine themselves to be very productive persons."
```

[historiography/claims/CLM-berg-1980-mechanics-institutes-hodgskin-vs-brougham.md:49](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-berg-1980-mechanics-institutes-hodgskin-vs-brougham.md:49>)

**Target**

```text
> The division of labour and the introduction of machinery were neither to be stopped nor tempered in Hodgskin’s system. Rather, since skill had been transferred to the machine, the worker had a right to the ownership of the physical embodiment of his skill."
```

**Replacement**

```text
> — Thomas Hodgskin (1827), *Popular Political Economy*, p. 251，由 Berg 引录（`ch08_ch07_the_scientific_movement.md#L1294-L1302`）。

> The division of labour and the introduction of machinery were neither to be stopped nor tempered in Hodgskin’s system. Rather, since skill had been transferred to the machine, the worker had a right to the ownership of the physical embodiment of his skill.
```

[historiography/claims/CLM-berg-1980-mechanics-institutes-hodgskin-vs-brougham.md:50](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-berg-1980-mechanics-institutes-hodgskin-vs-brougham.md:50>)

**Target**

```text
 (quoting Hodgskin, *Popular Political Economy*, 1827, p. 251)
```

**Replacement**

```text
（Berg 对霍奇斯金的阐释）
```

[historiography/claims/CLM-berg-1980-mechanics-institutes-hodgskin-vs-brougham.md:50](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-berg-1980-mechanics-institutes-hodgskin-vs-brougham.md:50>)

**Target**

```text
#L1294-L1306
```

**Replacement**

```text
#L1303-L1306
```

### P0-25 用斜杠把织机台数与手织工人数拼成同一终值

钱乘旦 `ch01#L546-L564` 表四的单位是万台，1861 年列 0.3 万台手织机；`ch09#L48-L53` 另述 1820 年代约 24 万手织工降至 1862 年不足 3,000 人。跨两个年份、两种计量的值不可共用一个小于号。

[data/DATA-01-luddism-wages-and-automation-series.md:343](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:343>)

**Target**

```text
棉手织工/机 `1820s` `24` 万 → `1861/1862` `<3,000`
```

**Replacement**

```text
棉业手织工 `1820s` 约 `24` 万人 → `1862` 年 `<3,000` 人（结语）；表四另列 `1861` 年手织机 `0.3` 万台
```

### P0-26 编年将 7 月 22 日起点用于包含 7 月 15 日的风潮

Randall `ch06_ch05#L494-L508, L545-L553` 先记录 7 月 14 日对 Staverton 的袭击及翌夜 Clifford 火灾，后记 7 月 22 日夜 Littleton 一案。台账条目可继续以 Littleton 为代表事件，专卷区间需包含自身所述的更早行动。

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:32](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:32>)

**Target**

```text
1802-07-22 至 1803-03-22
```

**Replacement**

```text
1802-07-14 至 1803-03-22
```

## P1

### P1-01 梅勒的个人复仇动机由事后供词推出

Thompson `ch20_05#L120-L124` 引用线人所述谈话，至多能说明他报告的发言与当时两人已死这一背景。Hammond `ch11#L59` 对事后心境是作者解释。遇刺日期在 Thompson 中译本与 Hammond 间有异文。

[historiography/claims/CLM-thompson-1963-mellor-rawfolds-horsfall-and-moral-consensus.md:38](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-thompson-1963-mellor-rawfolds-horsfall-and-moral-consensus.md:38>)

**Target**

```text
梅勒因挚友布思之死决定放弃毁机、转而枪毙顽抗雇主，于 4 月 27 日伏杀霍斯福尔
```

**Replacement**

```text
据汤普森引述的一名线人，罗福尔兹伤亡后梅勒主张改以袭击雇主施压。汤普森中译本记霍斯福尔 4 月 27 日遇刺，Hammond 记 4 月 28 日
```

[cards/people/PER-mellor-george.md:25](<C:/Users/lsaax/.t3/projects/luddite/cards/people/PER-mellor-george.md:25>)

**Target**

```text
受布思之死与守厂开枪流血刺激，梅勒在伍德作坊主张放弃单纯砸机、改以枪杀顽抗雇主
```

**Replacement**

```text
据汤普森所引线人转述，罗福尔兹伤亡后梅勒在伍德作坊主张转向袭击雇主
```

[cards/people/PER-mellor-george.md:31](<C:/Users/lsaax/.t3/projects/luddite/cards/people/PER-mellor-george.md:31>)

**Target**

```text
挚友布思重伤拒供身亡直接促其转向刺杀雇主
```

**Replacement**

```text
布思等伤亡后，据线人转述，梅勒主张袭击雇主
```

### P1-02 把汤普森的内阁动机推断和庭审推测写成档案定论

`ch21_04#L127-L130` 区分辩律师自行提出的证据规则理由、检方避用奥利弗的文件证据，以及当局对辩方施压的假设。`#L81-L95` 对政府意图是作者解读；公开揭发影响舆论，与数案无罪之间不能据时间先后推定单一原因。

[historiography/claims/CLM-thompson-1963-oliver-spy-and-pentrich-provocation-controversy.md:39](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-thompson-1963-oliver-spy-and-pentrich-provocation-controversy.md:39>)

**Target**

```text
西德默思与诺丁汉镇公所书记长自 6 月 7 日起即掌握全部计划却按兵不动、静候暴动发生
```

**Replacement**

```text
汤普森据诺丁汉与内政部掌握的情报推断，当局预知暴动计划并容其发生
```

[historiography/claims/CLM-thompson-1963-oliver-spy-and-pentrich-provocation-controversy.md:39](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-thompson-1963-oliver-spy-and-pentrich-provocation-controversy.md:39>)

**Target**

```text
借精选顺从陪审团与诉讼程序规则迫使辩方（Cross 与 Denman）避谈奥利弗
```

**Replacement**

```text
辩方（Cross 与 Denman）没有传唤奥利弗；登曼后来援引证据规则解释此举，汤普森另提出政府或曾向辩方施压
```

[historiography/claims/CLM-thompson-1963-oliver-spy-and-pentrich-provocation-controversy.md:41](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-thompson-1963-oliver-spy-and-pentrich-provocation-controversy.md:41>)

**Target**

```text
直接促成沃森叛国案、弗利会堂案、格拉斯哥案及伍勒/霍恩诽谤案接连获陪审团无罪释放
```

**Replacement**

```text
汤普森将此后的若干无罪裁决放在公众对密探制度的质疑中理解
```

[timeline/events_ledger.jsonl:46](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:46>)

**Target**

```text
Hammond视奥利弗为起义“总发条”，Thompson与钱乘旦则证实北方此前已有无产阶级武装密谋、政府借奥利弗借势诱爆
```

**Replacement**

```text
Hammond强调奥利弗的挑唆作用，并引菲茨威廉报告地方流行的‘总发条’看法；Thompson与钱乘旦认为部分北方激进派已有起义筹划，汤普森另推断当局有意放任行动发生
```

### P1-03 1817 年一次代表大会被外推为战后改革领导权的总裁决

钱乘旦 `ch05#L182-L204` 从这场大会论证工人代表的纲领自主。对照 Tilly `ch14#L263-L266` 可见卡特莱特和伯德特在组织、递呈请愿方面仍发挥作用。请愿签名 60 万至 100 万在钱书为传称数量。

[historiography/claims/CLM-qian-1988-hampden-club-1817-revolt-and-plebeian-autonomy.md:62](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-qian-1988-hampden-club-1817-revolt-and-plebeian-autonomy.md:62>)

**Target**

```text
揭示 1811–1816 年卢德“学校”培养出的手织工与织袜工骨干如何无缝转入 1816–1819 年的工人汉普登俱乐部与彼得卢请愿浪潮
```

**Replacement**

```text
钱乘旦据部分工匠骨干在战后改革活动中的经历提出“卢德学校”解释，借以说明卢德运动与后续工人政治之间的人员联系
```

[cards/organizations/ORG-london-corresponding-society-and-hampden-clubs.md:19](<C:/Users/lsaax/.t3/projects/luddite/cards/organizations/ORG-london-corresponding-society-and-hampden-clubs.md:19>)

**Target**

```text
1792–1819年英国手工工匠主导的激进议会改革社团双峰。伦敦通讯会以“成员不限、周费1便士”开创大众工匠政治，1795–1799遭禁后潜流汇入卢德“学校”；战后北方平民汉普登俱乐部于1817-01-28代表大会推翻房产选举权妥协、确立普选纲领，证成英国工人激进主义独立传统。
```

**Replacement**

```text
1792–1819年英国激进议会改革社团。伦敦通讯会以成员不限、周费一便士吸纳工匠。钱乘旦以“卢德学校”解释部分工匠进入战后改革运动。1817年汉普登俱乐部大会采纳工人代表力争的普选与年度议会纲领。
```

[cards/organizations/ORG-london-corresponding-society-and-hampden-clubs.md:33](<C:/Users/lsaax/.t3/projects/luddite/cards/organizations/ORG-london-corresponding-society-and-hampden-clubs.md:33>)

**Target**

```text
全英旋即征集 **527 份请愿书、60–100 万签名**，决定性地证伪了“中等阶级领导战后改革”成说
```

**Replacement**

```text
钱乘旦称各地递交 **527 份请愿书**，据称有 **60–100 万签名**，并以大会结果论证工人代表在纲领上的自主性
```

[historiography/scholars/SCH-qian-chengdan.md:22](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-qian-chengdan.md:22>)

**Target**

```text
（527 份请愿、60–100 万签名），决定性证伪“资产阶级领导战后改革”成说
```

**Replacement**

```text
（各地提交 527 份请愿，签名据称 60–100 万），以此论证工人代表在此次大会选择纲领时的自主性
```

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:46](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:46>)

**Target**

```text
全国旋呈 527 份请愿书（60–100 万人签名），证伪“资产阶级领导战后改革”说
```

**Replacement**

```text
钱乘旦据此强调工人代表的纲领自主；各地递交 527 份请愿书，据称有 60–100 万签名
```

[timeline/events_ledger.jsonl:44](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:44>)

**Target**

```text
随后全国递交527份请愿书（60–100万人签名），证伪“中等阶级领导战后改革”成说
```

**Replacement**

```text
钱乘旦以此说明工人代表在大会上的纲领自主。据其记载，各地递交527份请愿书，签名人数据称60–100万
```

### P1-04 斯温纵火被写成严格周期规律，时序又被用作新济贫法的因果证据

Tilly `ch15#L277-L282` 比较纵火占事件比例，并举出同批行动者在公开高峰期兼用毁机与纵火的例子。`#L295` 的毁机样本早在 1831 年已低位，`#L105` 关于 1834 年济贫改革的记载不能单独解释先前变化。

[historiography/claims/CLM-tilly-1995-1826-powerloom-discipline-and-swing-arson-cycle.md:36](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tilly-1995-1826-powerloom-discipline-and-swing-arson-cycle.md:36>)

**Target**

```text
1830 年斯温暴动中隐蔽纵火与公开毁机随镇压风险呈严格的反相交替周期
```

**Replacement**

```text
在 1830 年斯温暴动中，蒂利观察到纵火占比在公开抗争高峰前后较高，部分行动也并用两种手段
```

[historiography/claims/CLM-tilly-1995-1826-powerloom-discipline-and-swing-arson-cycle.md:36](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tilly-1995-1826-powerloom-discipline-and-swing-arson-cycle.md:36>)

**Target**

```text
是高压镇压重构（大都会新警察、死刑流放、百户区集体赔付、《新济贫法》）与合法制度通道成熟（1824 废除《反结社法》后的工会存续、分厂罢工、公开集会与全国社团）共同作用下的**制度替代机制**所致
```

**Replacement**

```text
蒂利将可见毁机的减少置于警政强化和工会、集会等渠道变化的背景下；目录展示的是可见行动，无法单独识别各项制度的因果效应
```

[historiography/claims/CLM-tilly-1995-1826-powerloom-discipline-and-swing-arson-cycle.md:40](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tilly-1995-1826-powerloom-discipline-and-swing-arson-cycle.md:40>)

**Target**

```text
1830 斯温暴动中“公开毁机 vs 隐蔽纵火”的严格反相替代律
```

**Replacement**

```text
1830 年斯温暴动中公开抗争与纵火占比的时序
```

[historiography/claims/CLM-tilly-1995-1826-powerloom-discipline-and-swing-arson-cycle.md:42](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tilly-1995-1826-powerloom-discipline-and-swing-arson-cycle.md:42>)

**Target**

```text
同时 1834 年《新济贫法》以收容取代救济，瓦解了农工动员基础
```

**Replacement**

```text
1834 年《新济贫法》改变了救济制度；1831 年起目录中所见毁机已十分罕见
```

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:62](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:62>)

**Target**

```text
斯温农业抗议与“公开毁机—隐蔽纵火”反相律
```

**Replacement**

```text
斯温农业抗议中公开行动与纵火的时序
```

### P1-05 把钱乘旦对宪章派主流的产权解释普遍化

钱乘旦 `ch08#L522-L537, L635-L645` 将主流的独立生产者理想与部分宪章派的土地见解联系起来。命题对奥布莱恩、1851 年纲领以及欧文派的政策与行动分歧须保留人物、时段和所主张资产的差别。

[historiography/claims/CLM-qian-1988-chartist-radical-property-ethic-vs-utopian-socialism.md:35](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-qian-1988-chartist-radical-property-ethic-vs-utopian-socialism.md:35>)

**Target**

```text
# 核心论断：宪章运动是以手工工匠为载体的非社会主义激进主义，捍卫劳动小私有独立性并与欧文社会主义、工厂工会呈三重张力
```

**Replacement**

```text
# 核心论断：钱乘旦从手工工匠的劳动财产权观解释宪章运动主流，并比较欧文派与早期工会的主张
```

[historiography/claims/CLM-qian-1988-chartist-radical-property-ethic-vs-utopian-socialism.md:39](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-qian-1988-chartist-radical-property-ethic-vs-utopian-socialism.md:39>)

**Target**

```text
**本质上并非现代意义上的社会主义运动，也不应被贬低为资产阶级激进主义的附庸**
```

**Replacement**

```text
在钱乘旦的解释中，以争取政治权和保障独立劳动者的利益为主流目标
```

[historiography/claims/CLM-qian-1988-chartist-radical-property-ethic-vs-utopian-socialism.md:39](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-qian-1988-chartist-radical-property-ethic-vs-utopian-socialism.md:39>)

**Target**

```text
其从领袖、地方骨干到地理重心的社会主体皆为濒临工业革命排挤的**手工工匠与外作工**，而非大厂无产阶级；这一阶级定位决定了其理论核心是与马克思反向而驰的
```

**Replacement**

```text
已知职业的领袖和地方骨干中，手工工匠与外作工占优势。钱乘旦据此将这支激进传统的理论核心概括为
```

[historiography/claims/CLM-qian-1988-chartist-radical-property-ethic-vs-utopian-socialism.md:47](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-qian-1988-chartist-radical-property-ethic-vs-utopian-socialism.md:47>)

**Target**

```text
其法理基础依然是私有制下的严格二分：**劳动创造的财富属于劳动者神圣私产，唯非劳动产物的上帝赐予自然资源（土地）不得垄断私占**
```

**Replacement**

```text
钱乘旦将这些公有主张与保障劳动成果私有的思路并读，以土地并非劳动产品解释两者何以并存
```

[historiography/scholars/SCH-qian-chengdan.md:21](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-qian-chengdan.md:21>)

**Target**

```text
宪章派及早期工人激进主义本质上是非社会主义的**小生产者劳动财产权伦理**
```

**Replacement**

```text
宪章派主流及早期工人激进主义所体现的**小生产者劳动财产权伦理**
```

### P1-06 用两部著作的不同解释推出英国始终不可能革命

Tilly `ch09#L350-L354` 区分特定时期是否出现革命与哪套剧目更革命。钱乘旦侧重合法途径及 1850 年左右阶级载体更替。书中机制不能外推至英国本土所有时期。

[cards/theories/THE-contentious-repertoire-and-wunc.md:48](<C:/Users/lsaax/.t3/projects/luddite/cards/theories/THE-contentious-repertoire-and-wunc.md:48>)

**Target**

```text
钱乘旦与蒂利在“英国本土始终未进入不可逆革命死胡同”的宏观结论上高度呼应，但切入机制形成精妙互补
```

**Replacement**

```text
两位作者分别解释各自时段内的抗争与制度变化。蒂利讨论何以未形成全国性的革命局势，钱乘旦讨论工人运动的合法路径及其社会构成
```

[historiography/scholars/SCH-tilly-charles.md:22](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-tilly-charles.md:22>)

**Target**

```text
并催生抗争“全国化与议会化”（WUNC 计分板）
```

**Replacement**

```text
并使议会成为全国性抗争日益重要的诉求对象
```

### P1-07 L2 首段把多个著者的分期拼成单线必然演进

Tilly `ch09#L354` 明言没有 1800 年或任何一年突然断裂；钱乘旦 `ch09#L44-L65` 的 1850 年断裂指英国工人运动中两支力量的消长。

[timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:3](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1758_1850_british_repertoire_and_radicalism.md:3>)

**Target**

```text
本卷贯通 1758–1850 年近一个世纪的大不列颠民众抗争史，追踪英国底层集体行动如何从 18 世纪“狭隘、分叉、特殊”的民众报复与工匠护法毁机（斯皮塔菲尔德割布与定薪、1779 诺丁汉与威根毁机、1802 威尔特郡剪绒工风潮、1809 废法、1811–1816 卢德运动、1826 兰开夏动力织机起义、1830 斯温暴动），逐步跃迁为“全国化、模块化、自主”的专门政治社团、技工讲习所反政治经济学、议会化 WUNC 公开示威与宪章运动，并最终在 1850 年前后因工业革命消灭手工工人而发生向现代工厂工会主义的结构更替。
```

**Replacement**

```text
本卷叙述 1758–1850 年大不列颠的劳工与政治抗争。按蒂利的解释，地方报复、行业直接行动与集会、请愿及专门社团长期并存，后者逐步在全国政治中取得更大分量。钱乘旦则以工匠政治激进主义与工会、合作社两支力量的消长解释 1850 年前后的工运更替。
```

### P1-08 把个案中机器破坏与工会强度的关系推广到各地

Randall `ch06_ch05#L1717-L1728` 的反驳范围是 1802 年西部和 1812 年的剪绒业。他同时区分地方组织强度与中央委员会是否下令，不能从城镇关联推得同一组织在所有场合指挥。

[historiography/claims/CLM-randall-1991-brief-institution-and-1802-wiltshire-outrages.md:35](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-randall-1991-brief-institution-and-1802-wiltshire-outrages.md:35>)

**Target**

```text
彻底驳斥 Malcolm Thomis、Duncan Bythell、E. H. Hunt 与 John Stevenson 将“机器破坏/工业暴力”归因于缺乏成熟工会的进化论史观
```

**Replacement**

```text
以剪绒业个案质疑将机器破坏和工业暴力归因于成熟工会缺位的解释
```

[timeline/events_ledger.jsonl:12](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:12>)

**Target**

```text
Randall据此证伪“暴力仅生于弱工会”之说
```

**Replacement**

```text
Randall据此指出三处工会组织较强的城镇也是这一轮暴动的中心
```

### P1-09 将 1832 年与宪章时期的威胁策略差异写成必然失效

钱乘旦 `ch08#L1189-L1205, L1250-L1252` 对多数领导人策略作出判断。其书随后列出新港和地方密谋；对领袖意图的解释不可反推所有行动者。

[historiography/claims/CLM-qian-1988-1832-reform-crisis-and-chartist-threat-tactics.md:46](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-qian-1988-1832-reform-crisis-and-chartist-threat-tactics.md:46>)

**Target**

```text
道义派与实力派的真实分野及威胁策略失效的必然性
```

**Replacement**

```text
钱乘旦对两派分歧与威胁策略成效的解释
```

[historiography/claims/CLM-qian-1988-1832-reform-crisis-and-chartist-threat-tactics.md:48](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-qian-1988-1832-reform-crisis-and-chartist-threat-tactics.md:48>)

**Target**

```text
实力派又毫无革命意图，威胁政策遂彻底失灵
```

**Replacement**

```text
钱乘旦认为多位实力派领袖将武力语言用于施压，而有产者联盟使这项策略难以奏效
```

[timeline/events_ledger.jsonl:60](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:60>)

**Target**

```text
钱乘旦指出工人助推改革却一无所得的“被出卖感”叠加1834《新济贫法》直接引爆宪章运动
```

**Replacement**

```text
钱乘旦将改革排斥工人参政所造成的失望视为后来宪章运动的背景之一，1834年《新济贫法》也成为后续抗争的对象
```

## P2

### P2-01 理论卡的两段蒂利 2004 直引缺行级定位

两段可在本地 `tilly_2004_social_movements_en` 找到；标出的范围剔除页眉且保留原卡的省略号。

[cards/theories/THE-contentious-repertoire-and-wunc.md:59](<C:/Users/lsaax/.t3/projects/luddite/cards/theories/THE-contentious-repertoire-and-wunc.md:59>)

**Target**

```text
Ch. 1, pp. 3–4 / PDF pp. 17–18
```

**Replacement**

```text
Ch. 1, pp. 3–4 / PDF pp. 17–18, ch00_pages_1-25.md#L279-L287, #L292-L294
```

[cards/theories/THE-contentious-repertoire-and-wunc.md:61](<C:/Users/lsaax/.t3/projects/luddite/cards/theories/THE-contentious-repertoire-and-wunc.md:61>)

**Target**

```text
Ch. 2, pp. 25, 27 / PDF pp. 39, 41
```

**Replacement**

```text
Ch. 2, pp. 25, 27 / PDF pp. 39, 41, ch01_pages_26-50.md#L592-L593, #L693-L695
```

## 其余核查对象

- `historiography/claims/CLM-hammond-1919-nottingham-hosiers-cut-ups-and-parliamentary-betrayal.md` · 无 P0/P1 缺陷
- `historiography/claims/CLM-randall-1991-weavers-statute-campaign-and-1806-committee.md` · 无 P0/P1 缺陷
- `historiography/claims/CLM-qian-1988-dual-stream-radicalism-vs-factory-unionism.md` · 无 P0/P1 缺陷
- `historiography/claims/CLM-tilly-1995-wilkes-spitalfields-and-popular-vengeance-mutations.md` · 无 P0/P1 缺陷
- `cards/organizations/ORG-mechanics-institutes.md` · 无 P0/P1 缺陷
- `reading-notes/RN-qian-1988-part2-ch05-06-chartism-and-1850-rupture-breakdown.md` · 无 P0/P1 缺陷
- `reading-notes/RN-randall-1991-before-the-luddites-deep-breakdown.md` · 无 P0/P1 缺陷
