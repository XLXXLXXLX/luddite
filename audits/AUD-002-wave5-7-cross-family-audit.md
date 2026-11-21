# AUD-002 · Wave 4–7 异源交叉审计

| 严重级别 | 缺陷数 | 涉及文件数 | 替换片段数 |
| :--- | ---: | ---: | ---: |
| P0 | 22 | 19 | 36 |
| P1 | 28 | 25 | 80 |
| P2 | 9 | 7 | 14 |
| 合计（文件去重） | 59 | 37 | 130 |

同源错误在多卡传播时按一项缺陷计。所有 Target 按 UTF-8 读取并统一换行后在目标文件中精确唯一匹配。时间线新增项使用原有整行作为插入锚点。替换文本沿用台账的排序和日期精度。此次对勘覆盖指定的 15 张论断卡、DATA-01 的七张表、五张争鸣卡、Wave 5B/7B 更新实体、12 张学者或机构卡、概念词条 #1–#25 及时间线。Peel 引语中的 OCR 误字按现有可见转写核对。表 3 的 1817 年剪绒工就业异文仍需原始议会表裁定。

## P0

### P0-01 随机占优公式方向须按分布函数定义表达

`ch02_theory_automation_and_labor_market_disto.md#L278-L298` 的文字结论与其抽取文本中的 `>` 在标准 CDF 读法下矛盾。用标准 CDF 改写时，高租金组在同一阈值之下的概率应更小。命题还要求两类任务子集均有正测度。

[historiography/claims/CLM-acemoglu-restrepo-rent-dissipation-good-jobs.md:23](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-acemoglu-restrepo-rent-dissipation-good-jobs.md:23>)

**Target**

```text
企业的成本最小化筛选（Eq. 4）必然使实际被自动化任务集合 $A_g$ 的租金分布一阶随机占优于原有任务集合：$F_g(\mu \mid A_g) > F_g(\mu \mid T_g), \forall \mu > 1$。
```

**Replacement**

```text
在假设 2 成立且可自动化但未采用的任务与已采用任务均有正测度时，实际自动化任务 $A_g$ 的租金分布在一阶随机意义上占优于原任务集合 $T_g$。若 $F_g$ 表示标准累积分布函数，则 $F_g(\mu\mid A_g)\le F_g(\mu\mid T_g)$。
```

### P0-02 净 TFP 观测值与模型贡献在跨卡传播中混写

NBER 修订稿 Table 1 第一列的 TFP 观测对照是 +35%，正文脚注 32 另用约 +30%。基准 +0.304% 是模型归因的累计对数变化，不能在词条或争鸣表中写成美国经济本身的净 TFP 增长。`ch04#L444-L487` 与 `ch05#L825-L864`。

[glossary/CONCEPT_GENEALOGY_INDEX.md:60](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:60>)

**Target**

```text
1980–2016 全美净 TFP 仅 +0.30%、非大学男性实际工资 -8.0%
```

**Replacement**

```text
1980–2016 年基准模型估计自动化贡献为净 TFP 约 +0.30%、非大学男性实际工资 -8.0%
```

[historiography/debates/DEB-automation-productivity-bandwagon.md:39](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-automation-productivity-bandwagon.md:39>)

**Target**

```text
36 年净 TFP 仅 +0.30%
```

**Replacement**

```text
基准模型归因于自动化的 36 年净 TFP 增益为 +0.304%
```

[historiography/claims/CLM-acemoglu-restrepo-automation-wage-inequality-evidence.md:34](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-acemoglu-restrepo-automation-wage-inequality-evidence.md:34>)

**Target**

```text
同期美国实际 TFP 增长达 30%–35%，说明几乎全部生产率跃升皆源自非自动化技术（注 32）。
```

**Replacement**

```text
同期美国 TFP 实际增幅在注 32 中概述为 30%，Table 1 的观测对照为 35%。作者据模型推断，该段增长主要来自其他技术。
```

### P0-03 期刊定稿已出版

本地引用为 2025 年 10 月修订稿，2026 年 5 月期刊版已经出版。保留工作论文页码和版本，用期刊信息说明评审状态。[NBER 版本记录](https://www.nber.org/papers/w32536) [期刊定稿](https://doi.org/10.1093/qje/qjag006)

[historiography/claims/CLM-acemoglu-restrepo-automation-wage-inequality-evidence.md:44](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-acemoglu-restrepo-automation-wage-inequality-evidence.md:44>)

**Target**

```text
也系 NBER 工作论文（2025 年 10 月修订版），尚未完成期刊最终审稿定稿。
```

**Replacement**

```text
本卡数值与页码采用 NBER WP 32536 的 2025 年 10 月修订稿。期刊定稿发表于《Quarterly Journal of Economics》141(2)，2026 年 5 月，pp. 1521–1579，DOI 10.1093/qje/qjag006。
```

[historiography/claims/CLM-acemoglu-restrepo-rent-dissipation-good-jobs.md:37](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-acemoglu-restrepo-rent-dissipation-good-jobs.md:37>)

**Target**

```text
Acemoglu & Restrepo 最新工作论文（NBER WP 32536，2024 年 6 月初版、2025 年 10 月修订版）
```

**Replacement**

```text
Acemoglu & Restrepo 的 NBER WP 32536（2024 年 6 月初版、2025 年 10 月修订，本卡定位所据版本，期刊定稿发表于 2026 年）
```

[historiography/scholars/SCH-acemoglu-daron.md:17](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-acemoglu-daron.md:17>)

**Target**

```text
本库全文精读：`RN-acemoglu-restrepo-automation-rent-dissipation`，`A级`工作论文
```

**Replacement**

```text
本库精读 NBER 修订稿 `RN-acemoglu-restrepo-automation-rent-dissipation`。同行评议定稿见 *Quarterly Journal of Economics* 141(2), 2026, pp. 1521–1579, DOI 10.1093/qje/qjag006
```

### P0-04 蒂利晚期暴力占比为约 15%

`ch16_popular_contention_in_great_britain_1758.md#L15-L21` 的概述为从约 75% 降至 1830 年代约 15%。

[data/DATA-01-luddism-wages-and-automation-series.md:66](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:66>)

**Target**

```text
| 暴力抗争性集会占比 | 约 `75%` | 约 `10%` |
```

**Replacement**

```text
| 暴力抗争性集会占比 | 约 `75%` | 1830 年代约 `15%` |
```

### P0-05 公开集会和请愿占比的两端缺乏对应分组

原 EPUB 的 Table 8.1（原书 pp. 342–343，`OPS/images/tab8_1.jpg`、`tab8_1a.jpg`）分别列获授权集会、协会会议、其他公众集会与选举会议。1819 年获授权集会是 66.4%。1834 年前三类各为 42.0%、6.4%、26.9%，合计 75.3%，加入选举会议 5.9% 才达 81.2%。表中并无合并的‘公开集会/请愿’类别或表格现称两时段的同口径值。第 8 章另报全目录逾 5,800 起预定集会（`ch16#L107`）。

[data/DATA-01-luddism-wages-and-automation-series.md:67](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:67>)

**Target**

```text
| 公开集会/请愿形式占比 | `15%–20%` | `> 80%` | 体现抗争剧目向全国化、模块化、议会化转型 |
```

**Replacement**

```text
| 预定集会与请愿 | — | — | 全目录 `8,088` 起中逾 `5,800` 起为预定集会，常以决议或请愿提出诉求。Table 8.1 逐年区分获授权集会、协会会议、其他公众集会与选举会议。1819 年获授权集会为当年目录的 `66.4%` |
```

### P0-06 19 世纪农业和工业劳动收入份额终点错置

Acemoglu & Restrepo 2019 `ch01_conceptual_framework.md#L366-L381` 给出农业增加值内的劳动份额 1850–1910 年从 33% 至 17%，工业增加值内的劳动份额从 1850 年 47% 至 1890 年 55%。本段没有把就业人数比例作为替代效应大小。

[data/DATA-01-luddism-wages-and-automation-series.md:78](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:78>)

**Target**

```text
| `1850–1910` 美国农业机械化 | 农业就业份额由 `~50%+` 持续下降 | 工业与新兴城镇服务部门创造大量新任务 | 农业劳动份额由 `33%` 降至 `17%`，工业由 `47%` 升至 `55%` | 依赖跨部门结构扩张，非农业内部自动吸纳 |
```

**Replacement**

```text
| 美国农业机械化与工业扩张 | 农业增加值中劳动报酬份额 `33%`（`1850`）→ `17%`（`1910`） | 工业增加值中劳动报酬份额 `47%`（`1850`）→ `55%`（`1890`） | 就业与增加值向劳动份额较高的工业转移，作者将其解释为构成效应 | 两行业的年份与分母各异。数据提供历史例证，未将就业占比换算为替代或复归效应 |
```

### P0-07 Bolton 工资降幅倒推 1811–1812 卢德行动

Hobsbawm 第二章第 3 节把战后萧条、手织工资和商农同情并列在一段时期综论里。1793 年以后战争条件可加速后续出口扩张，1815 年后利润压力和 1829–1834 年工资低点也不能反作 1811–1812 年卢德或此前同情的原因。`ch04_第二章_工业革命.md#L23-L78`。

[historiography/claims/CLM-hobsbawm-1962-cotton-takeoff-and-early-industrial-crisis.md:25](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-hobsbawm-1962-cotton-takeoff-and-early-industrial-crisis.md:25>)

**Target**

```text
英国工业革命在 1780 年代的“起飞”并非源于科学或教育领先，而是商业政体、圈地农业转型与 1793–1815 年战争垄断下的殖民棉纺织出口扩张耦合的结果；但 1815 年拿破仑战争结束后，棉纺业迅速遭遇周期性萧条、边际利润率急剧下滑与资本过剩的首次资本主义普遍危机，迫使制造商主攻压缩工资（以低薪妇童和机器竞赛替代熟练工、推进织布机械化），在制造 50 万手织工饥荒并激发跨阶层同情卢德派的同时，直至 1835–1847 年“铁路狂热”吸纳过剩资本并拉动煤铁重工业后才渡过首轮增长瓶颈。
```

**Replacement**

```text
霍布斯鲍姆把英国工业革命的 1780 年代起飞置于商业政体、农业转型与棉纺出口扩张之中，并把 1793–1815 年战争下的贸易优势作为后续条件。他将 1815 年后的周期萧条、利润空间收窄、压薪与织布机械化放在同一分析中；博尔顿工资序列延至 1829–1834 年。地方商农对卢德行动的同情另属较早的社会冲突叙述。铁路投资热后来提供了过剩资本的投资出口。
```

### P0-08 细纱差额和扣费后利润不具同一算术口径

中译第二章第 69 行将 1832 年写作售价 11.25d.、原料 7.5d.、扣除其他费用仍余 4d.。两价相减仅 3.75d.，因此 4d. 只能暂记为引文报告值，且 1784 与 1812 两点是可直接复算的价差。并无同口径利润率。

[data/DATA-01-luddism-wages-and-automation-series.md:91](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:91>)

**Target**

```text
| 英国一磅细纱售价与原料差价（毛利空间） | `8s. 11d.` (`1784`, 售 `10s. 11d.` / 原料 `2s.`) | `1s.` (`1812`, 售 `2s. 6d.` / 原料 `1s. 6d.`) | `4d.` (`1832`, 售 `11.25d.` / 原料 `7.5d.`，扣除他费) | 名义英镑先令便士口径，未作通用 CPI 平减；反映 1815 后战时通胀退潮与竞争引发的边际利润挤压 |
```

**Replacement**

```text
| 一磅细纱售价减原料价及原文报告利润 | `8s. 11d.` (`1784`, 售 `10s. 11d.` / 原料 `2s.`) | `1s.` (`1812`, 售 `2s. 6d.` / 原料 `1s. 6d.`) | `3.75d.` 可复算价差（`1832`, 售 `11.25d.` / 原料 `7.5d.`），中译另记扣除他费后利润 `4d.` | 名义金额。1832 年 `4d.` 暂列为原文报告值，须核原英文及原始引证的舍入或费用口径 |
```

[historiography/claims/CLM-hobsbawm-1962-cotton-takeoff-and-early-industrial-crisis.md:32](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-hobsbawm-1962-cotton-takeoff-and-early-industrial-crisis.md:32>)

**Target**

```text
1832 年更仅余 4d
```

**Replacement**

```text
1832 年售价减原料价约余 3.75d.，中译另报扣除他费后利润 4d.，存在舍入或转引口径待核
```

### P0-09 电气化比例分母错写为电量

Acemoglu & Johnson `ch12#L68-L72` 描述 1889 至 1919 年电力占工厂全部动力，并非独立电动机占厂用电。

[historiography/claims/CLM-acemoglu-johnson-2023-countervailing-powers-shared-prosperity.md:27](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-acemoglu-johnson-2023-countervailing-powers-shared-prosperity.md:27>)

**Target**

```text
独立电动机（占厂用电比例由 1889 年 1% 升至 1919 年 >50%）
```

**Replacement**

```text
独立电动机的普及（电力占工厂全部动力的比例由 1889 年约 1% 升至 1919 年逾 50%）
```

### P0-10 悬赏公告日期被用作毁机事件日期

HO 42/119 f.135，PDF 第 8 页正文称上周四夜，落款 1812-01-25 为星期六，前一个星期四为 1812-01-23。原件另记 Ball 遭殴打。TNA 同页题签的 3 台与正文 5 台相冲突。[TNA 原件及转写](https://www.nationalarchives.gov.uk/education/teaching-resources/why-did-the-luddites-protest/)

[historiography/claims/CLM-tna-ho42-luddite-primary-demands-and-surveillance.md:23](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tna-ho42-luddite-primary-demands-and-surveillance.md:23>)

**Target**

```text
`HO 42/119 f.135`，1812-01-25，`#L503-L558`）**：Lenton 村针织工 George Ball 家中 **5 台针织机**
```

**Replacement**

```text
`HO 42/119 f.135`，公告 1812-01-25，`#L503-L558`）**：据公告，上周四夜（按落款推为 1812-01-23）Lenton 针织工 George Ball 遭殴打，其住宅附属工场的 **5 台针织机**
```

### P0-11 TNA 导语将剪绒作坊改写为动力织布的指控缺乏文本依据

PDF 第 1–2 页以手织工拒绝动力织机概述背景，第 3–4 页教学说明对 Linthwaite 使用 cloth dresser 和 equipment。原件证词列举十副剪具和一部刷绒机。确有误导的另一条导语是把 1812 年特定针织毁坏成为死罪泛写为一切毁机，并立即接约克 17 人处决。应维持 AUD-001 的案件与法条界限。

[historiography/claims/CLM-tna-ho42-luddite-primary-demands-and-surveillance.md:35](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tna-ho42-luddite-primary-demands-and-surveillance.md:35>)

**Target**

```text
将 Source 1 的剪绒工具泛化为动力织机
```

**Replacement**

```text
地区背景概述未区分对动力织机与剪绒设备的抗议，并笼统将毁机死刑化与次年约克 17 人处决相接
```

[historiography/scholars/SCH-tna-archives.md:20](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-tna-archives.md:20>)

**Target**

```text
（2）将 Source 1 约克郡呢绒整理商（clothdresser）与剪绒大剪/刷绒机泛化为手织工与动力织机
```

**Replacement**

```text
（2）概述约克郡时笼统提到手织工和动力织机。Source 1 的教学说明称当事人为呢绒整理商，原件另明确所毁为十副剪具和一部刷绒机。通论也将毁机死刑化概述与次年约克 17 人处决相接，个案法条应与起诉案由分开校核
```

### P0-12 Peel 把八月七日集会和前后发动过程分开记述

`ch50#L30-L44` 将 8 月 7 日定位于 Mottram Moor 的八千至一万人集会。Bayley Brothers 随后的起源回叙只说停工扩展后超过五千人，其中约三分之一为女性，未给两者同一日期和分母。

[historiography/claims/CLM-peel-1880-plug-riots-continuity.md:22](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-peel-1880-plug-riots-continuity.md:22>)

**Target**

```text
1842 年 8 月 7 日 Stalybridge 因 Bayley Brothers 降薪爆发 5,000 人停工（其中三分之一为女性）
```

**Replacement**

```text
据 Peel，Stalybridge 的 Bayley Brothers 降薪争议引发停工，队伍扩展至逾 5,000 人（约三分之一为女性）；8 月 7 日 Mottram Moor 集会则据报有 8,000–10,000 人
```

### P0-13 Peel 的枪支出处与手工业工资证词被写成硬事实

`ch05#L342-L370` 说枪是 Mellor 从海上带回，另称他曾在俄国工作。Walker 自报 24–25 先令并声称 Mellor 周薪 35 先令。两项不能都用档案确认的口气。

[historiography/claims/CLM-thompson-1968-peel-oral-tradition-historiography.md:27](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-thompson-1968-peel-oral-tradition-historiography.md:27>)

**Target**

```text
仍撒谎称听说 Mellor 用俄国手枪换了鸽子
```

**Replacement**

```text
仍声称听说 Mellor 把从海上带回的手枪换了鸽子，Thompson 将此理解为避重就轻
```

[historiography/claims/CLM-thompson-1968-peel-oral-tradition-historiography.md:27](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-thompson-1968-peel-oral-tradition-historiography.md:27>)

**Target**

```text
供词同时证实二人属高薪精英工匠（Walker 周薪 24–25 先令，Mellor 周薪 35 先令且传闻积蓄 £100）。
```

**Replacement**

```text
Thompson 指出 Walker 周薪为 24–25 先令。Mellor 周薪 35 先令系 Walker 所称，另有 Mellor 积蓄 £100 的传闻。
```

[cards/events/EVT-1812-rawfolds-mill.md:63](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-1812-rawfolds-mill.md:63>)

**Target**

```text
王座法庭供词核实核心行动者属高薪精英工匠（Mellor 周薪 35 先令、Walker 周薪 24–25 先令）
```

**Replacement**

```text
王座法庭供词显示 Walker 的周薪为 24–25 先令，并记载他声称 Mellor 周薪 35 先令
```

### P0-14 Rawfolds 死伤与 Horsfall 受袭日期在人物卡回退

AUD-001 明确采用 Rawfolds 的 11 日夜至 12 日凌晨与 Horsfall 的 28 日受枪伤、30 日死亡。卡特赖特卡摘要把两名伤者写成被当场击毙，正文再用 28 日被枪杀压平后一个区分。

[cards/people/PER-cartwright-william.md:19](<C:/Users/lsaax/.t3/projects/luddite/cards/people/PER-cartwright-william.md:19>)

**Target**

```text
并在4月11日夜袭中武装击退约150名袭击者、击毙两人
```

**Replacement**

```text
并在4月11日夜至12日凌晨击退约150名袭击者，两名袭击者伤重后死亡
```

[cards/people/PER-cartwright-william.md:25](<C:/Users/lsaax/.t3/projects/luddite/cards/people/PER-cartwright-william.md:25>)

**Target**

```text
威廉·霍斯福尔则于 4 月 28 日在克罗斯兰荒原被梅勒等人枪杀。
```

**Replacement**

```text
威廉·霍斯福尔则于 4 月 28 日在克罗斯兰荒原遭伏击枪击，4 月 30 日伤重去世。
```

### P0-15 Tilly 引文的首处定位落在入口范围外

`ch12_5_the_british_isles.md#L430-L434` 对应保护性协商轨迹。另一引文在 `#L1335` 起，最后一处在 `#L1500` 起。以章内 L1100 起作为唯一入口将漏读第一处。

[historiography/claims/CLM-tilly-2004-british-state-capacity-and-contention.md:8](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tilly-2004-british-state-capacity-and-contention.md:8>)

**Target**

```text
ch12_5_the_british_isles.md#L1100-L1510
```

**Replacement**

```text
ch12_5_the_british_isles.md#L430-L1510
```

[historiography/claims/CLM-tilly-2004-british-state-capacity-and-contention.md:38](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tilly-2004-british-state-capacity-and-contention.md:38>)

**Target**

```text
`[Ch. 5, p. 143 / PDF p. 158]`
```

**Replacement**

```text
`[Ch. 5, p. 143 / PDF p. 158, ch12_5_the_british_isles.md#L430-L435]`
```

[historiography/claims/CLM-tilly-2004-british-state-capacity-and-contention.md:40](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tilly-2004-british-state-capacity-and-contention.md:40>)

**Target**

```text
`[Ch. 5, p. 163 / PDF p. 178]`
```

**Replacement**

```text
`[Ch. 5, p. 163 / PDF p. 178, ch12_5_the_british_isles.md#L1335-L1339]`
```

[historiography/claims/CLM-tilly-2004-british-state-capacity-and-contention.md:42](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tilly-2004-british-state-capacity-and-contention.md:42>)

**Target**

```text
`[Ch. 5, p. 167 / PDF p. 182]`
```

**Replacement**

```text
`[Ch. 5, p. 167 / PDF p. 182, ch12_5_the_british_isles.md#L1500-L1506]`
```

### P0-16 Tilly 的军人干预减少被转述为干预归零

《Contention and Democracy》将政治结果写成减少军人直接干预的相对比较，卡片正文两次把减少变成排除或消除，丢失机制边界。`ch12#L1497-L1510`。

[historiography/claims/CLM-tilly-2004-british-state-capacity-and-contention.md:29](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tilly-2004-british-state-capacity-and-contention.md:29>)

**Target**

```text
提前排除了军人直接干政
```

**Replacement**

```text
比欧洲多数地区更早且更有效地减少了军人直接干预公共政治
```

[historiography/claims/CLM-tilly-2004-british-state-capacity-and-contention.md:33](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tilly-2004-british-state-capacity-and-contention.md:33>)

**Target**

```text
反而比欧洲多数地区更早消除了军人直接干政
```

**Replacement**

```text
反而比欧洲多数地区更早且更有效地减少了军人直接干预公共政治
```

### P0-17 兰开夏摘要移植 1813 年全国织机存量

Acemoglu & Johnson 2024 棉业章第 54–56 行的 2,400 台是 1813 年英国估计，无法提供 1812 年春兰开夏同口径的计数或上界。

[cards/locations/LOC-lancashire.md:19](<C:/Users/lsaax/.t3/projects/luddite/cards/locations/LOC-lancashire.md:19>)

**Target**

```text
1812年春动力织机尚不足2,400台，抗争由手织工贫困、饥荒粮价与激进政治改革交织驱动
```

**Replacement**

```text
1812年春，手织工生计、粮价与激进改革交织。约2,400台是1813年英国动力织机估计
```

### P0-18 技术学者误把资本密集度论述署为病虫害例证

Acemoglu & Johnson `ch14#L227-L230` 特别交代 Stewart 更重视技术对资本稀缺与就业需求的不适配，农业病虫害只是作者自己的并列例子。IRRI 育种记录显示 IR8 是从亲本交配后 F4 选得的育种系，可译为杂交选育品种，避免读作商业 F1 杂交稻。[IRRI 育种史](https://ricetoday.irri.org/changing-the-world-with-seeds-the-breeding-history-of-ir8/)

[historiography/claims/CLM-acemoglu-johnson-2023-ai-illusion-and-machine-usefulness.md:32](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-acemoglu-johnson-2023-ai-illusion-and-machine-usefulness.md:32>)

**Target**

```text
援引 Frances Stewart 不适当技术理论（西方农业生物技术忽视非洲害虫）对照绿色革命（IR8 杂交稻）
```

**Replacement**

```text
援引 Frances Stewart 关于资本密集技术与资本稀缺、就业需要不匹配的分析，再以不适合当地病虫害和气候的作物及杂交选育的半矮秆稻 IR8 对照
```

### P0-19 医师引文把停止培训改为停止招聘

2023 年书第九章 `ch14#L129-L133` 引 Hinton 2016 年建议停止培训放射科医师。Musk 的预测发表于 2019 年，设定期限为 2020 年底。

[historiography/claims/CLM-acemoglu-johnson-2023-ai-illusion-and-machine-usefulness.md:30](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-acemoglu-johnson-2023-ai-illusion-and-machine-usefulness.md:30>)

**Target**

```text
辛顿 2016 年“停招放射科医生”与特斯拉 2020 年百万无人出租车预言
```

**Replacement**

```text
辛顿 2016 年“停止培训放射科医师”的建议与马斯克 2019 年提出的“2020 年底前上路百万辆无人出租车”预测
```

### P0-20 Baker 的引号把相隔句子拼为单句

HO 42/120 f.3–4 转写 `#L583-L593` 在 London Market 和 leading feature 之间存在段落与句中转折。用明确删节和原句起点恢复对应关系。应用现有 TNA 转写时，括号中的现代解释无需纳入引文。

[historiography/claims/CLM-tna-ho42-luddite-primary-demands-and-surveillance.md:28](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tna-ho42-luddite-primary-demands-and-surveillance.md:28>)

**Target**

```text
at the London Market... resentment against those hosiers who paid the under-price has been the leading feature up to the present day.
```

**Replacement**

```text
at the London Market. […] Though in the course of these outrages instances have occurred for which no motive can be traced – resentment against those hosiers who paid the under-price has been the leading feature up to the present day.
```

### P0-21 Tilly 学者档将四列天主教解放统计写成跨年合计

《Contention and Democracy》本地 `ch12#L968-L992` 表把 1828、1829 年及 CG/请愿分列。141、2,169、99、1,001 均只属 1829 年，大不列颠口径不含爱尔兰。英格兰和威尔士的阶级重划也不能用于概括苏格兰与爱尔兰。

[historiography/scholars/SCH-tilly-charles.md:23](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-tilly-charles.md:23>)

**Target**

```text
以 1828–1829 天主教解放（大不列颠反 141 CGs / 2,169 请愿 > 支 99 CGs / 1,001 请愿，靠爱尔兰不可治理危机倒逼妥协）与 1832 改革将英国排斥线从“宗教”重划为“阶级”
```

**Replacement**

```text
以天主教解放说明大不列颠和爱尔兰的动员差异（1829 年大不列颠反对方 141 起集会、2,169 份请愿，支持方 99 起、1,001 份；爱尔兰动员促成妥协），并以 1828–1832 年改革说明英格兰和威尔士参政排斥的重心由宗教转向阶级
```

### P0-22 霍布斯鲍姆文章初刊与收入文集版混称

《19 世纪工业中的习惯、工资与工作量》初刊于 1960 年 Essays in Labour History，1964 年收入 Labouring Men 第 17 章。[爱丁堡大学作者书目](https://hobsbawm.shca.ed.ac.uk/category/labour-history)

[historiography/scholars/SCH-hobsbawm-eric.md:12](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-hobsbawm-eric.md:12>)

**Target**

```text
《19世纪工业中的习惯、工资与工作量》（1964）
```

**Replacement**

```text
《19世纪工业中的习惯、工资与工作量》（1960 年初刊，1964 年收入文集）
```

[historiography/scholars/SCH-hobsbawm-eric.md:16](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-hobsbawm-eric.md:16>)

**Target**

```text
"Custom, Wages and Work-Load in Nineteenth-Century Industry"（1964；
```

**Replacement**

```text
"Custom, Wages and Work-Load in Nineteenth-Century Industry"（1960 年初刊于 *Essays in Labour History*，1964 年收入本集；
```

## P1

### P1-01 工作论文的竞争性基础工资不是剔除工人租金的另一次模拟

`ch04_general_equilibrium_effects_of_automatio.md#L363-L438` 与 Table 1 的 +4.54% 是含租金市场模型中的基础工资分量。此值也出现在各情景列；没有以另一个无租金经济的重新求解作为对照。同时 −4.08、−2.4、−5.6 等都是累计对数变动的分量。

[data/DATA-01-luddism-wages-and-automation-series.md:107](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:107>)

**Target**

```text
无租金消散时原可增 `+4.54%`，但租金消散（`-4.08%`）几乎将其完全吞噬
```

**Replacement**

```text
基准模型基础工资分量 `+4.54%`，组租金分量 `-4.08%`，合计（按未四舍五入值）`+0.456%`
```

[historiography/claims/CLM-acemoglu-restrepo-automation-wage-inequality-evidence.md:33](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-acemoglu-restrepo-automation-wage-inequality-evidence.md:33>)

**Target**

```text
全美平均实际工资涨幅从无租金时的 **+4.54%** 骤缩至 **+0.456%**
```

**Replacement**

```text
基准模型下，全美平均实际工资的 **+4.54%** 基础工资分量与 **−4.08%** 组租金分量合计为 **+0.456%**
```

### P1-02 码头谈判、长期组织后果与工伤分母被混为协议单项效果

Acemoglu & Johnson 第七章把工作管辖权表述为 1956 年谈判委员会主张，把运量与需求增长写成其历史解释。Noble 的 Fairley 直接表态与 Fairley 转述 Bridges 的态度有别，且 Noble 描述的是长期组织后果。Mueller 的 92.3% 是雇主报告的美国码头赔偿案件数，不能用于推出协议造成的工伤发生率，亦不能与全国劳动份额互相证伪。工作规则与保障的合同口径见司法案情和劳资记录。[美国最高法院案情](https://www.govinfo.gov/content/pkg/USREPORTS-390/pdf/USREPORTS-390-261.pdf) [ILWU 工会史](https://www.ilwu.org/history/the-ilwu-story/)。本地 `Power and Progress ch12#L224-L231`、Noble `ch05#L411-L475, L905-L912`、Mueller `ch09#L189-L197`。 BLS 同时期统计还记西岸工时由 1960 年 2,350 万降至 1970 年 1,960 万，A/B 类会员由 1960 年初 14,490 降至 1971 年初 12,277。它们给“增岗”提供了可比较的长期反证，亦不是劳动需求的同一定义。[BLS 1715 号公报，第 8–9 页](https://fraser.stlouisfed.org/title/improving-productivity-labor-management-approaches-4747/fulltext)

[historiography/debates/DEB-automation-productivity-bandwagon.md:64](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-automation-productivity-bandwagon.md:64>)

**Target**

```text
   - **制度经济学共享繁荣典范论（Acemoglu & Johnson 2023, Ch. 7）**：在论证战后“抗衡力量”成功驾驭自动化时，Acemoglu & Johnson 明确将 ILWU 主席 Harry Bridges 领导的西海岸码头集装箱化谈判（连同 1960–61 UAW 与通用费雪车身厂数控仲裁）奉为正面范例，强调工会借主动接纳集装箱化换取工作管辖权与货运扩张下的高薪增岗，体现了宏观劳动份额稳定的制度成功（`CLM-acemoglu-johnson-2023-countervailing-powers-shared-prosperity`）。
```

**Replacement**

```text
   - **Acemoglu & Johnson（2023，第 7 章）**：以西海岸码头与费雪车身厂两例说明工会如何影响自动化的采用。其所引管辖权与最低配员是 1956 年谈判委员会的主张。两位作者将太平洋港口集装箱化后的运量与装卸需求增长作为历史解释。同期 BLS 的较长期统计显示，西岸装卸工时由 1960 年 2,350 万降至 1970 年 1,960 万，A/B 类工会会员也减少。1960 年 M&M 协议让资方取得放宽工作规则的空间，工会争取既有注册工人的收入、就业及退休保障（`CLM-acemoglu-johnson-2023-countervailing-powers-shared-prosperity`）。
```

[historiography/debates/DEB-automation-productivity-bandwagon.md:65](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-automation-productivity-bandwagon.md:65>)

**Target**

```text
   - **批判技术史与劳动过程去权/工伤微史证伪（Noble 1995; Mueller 2021）**：该论断正面撞击了 Noble 与 Mueller 的一线劳工档案——Noble（1995）指出，ILWU 在 1960 年《机械化与现代化协议（M&M）》中以现金基金换取放弃班组自主权、公平派工所控制与劳动强度规则，最终瓦解了码头工人团结并开启代际双轨分化，连 **Harry Bridges 本人与工会研究主管 Lincoln Fairley 事后均公开追悔**；Mueller（2021）更进一步揭示，放弃 2,100 磅限重等现场保护后，**美国码头集装箱化期间雇主报告的工人赔偿案件数在 1958–1967 年增长 92.3%**（`CLM-noble-1995-postwar-labor-subordination-and-union-paralysis`, `CLM-mueller-2021-actually-existing-automation-and-control`）。这一正面冲突清晰表明：**宏观行业工资/劳动份额指标与车间控制权、工伤安全及工运长期组织韧性之间可能存在严重背离**，绝不可单凭单一口径定论“协议成功”。
```

**Replacement**

```text
   - **Noble（1995）与 Mueller（2021）**：Noble 着重考察班组自主、派工与后续劳动力分层。Fairley 写明自己改变态度，并转述 Bridges 亦认为计划有误。Mueller 转引 1958–1967 年美国码头雇主报告的工人赔偿案件数增加 92.3%。该数缺少工人数或工时分母，也无法单独识别 1960 年协议的因果效应。运量、装卸劳动需求、注册工人的保障与车间自主权可分别检验（`CLM-noble-1995-postwar-labor-subordination-and-union-paralysis`, `CLM-mueller-2021-actually-existing-automation-and-control`）。
```

[historiography/claims/CLM-acemoglu-johnson-2023-countervailing-powers-shared-prosperity.md:29](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-acemoglu-johnson-2023-countervailing-powers-shared-prosperity.md:29>)

**Target**

```text
谈判接纳集装箱化换取工作管辖权与增运扩岗
```

**Replacement**

```text
支持在争取管辖权和最低配员的条件下采用机械化，并据作者叙述伴随货运扩张和装卸劳动需求增加
```

[historiography/scholars/SCH-acemoglu-daron.md:27](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-acemoglu-daron.md:27>)

**Target**

```text
  - **与 David F. Noble（1995）及 Gavin Mueller（2021）的跨学科汇聚与尖锐交锋**：三方均彻底否定“生产力大篷车”与算法监控，且 Acemoglu & Restrepo（2024/2025）“租金消散”机制在计量一般均衡框架内独立抵达了与劳动过程学派“资本定向自动化打击高薪强议价工会核心工种且无实质效率跃升”高度同构的经验判断；但双方在**1960 年美国西海岸码头工会（ILWU）机械化与现代化协议（M&M）**及战后工会角色上直接交锋——Acemoglu & Johnson（2023, Ch. 7）将 Harry Bridges 主导的 ILWU 集装箱谈判与 1960–61 UAW 数控仲裁奉为“抗衡力量实现高薪减负共享繁荣”的成功范本，而 Noble（1995）与 Mueller（2021）则针锋相对地指出 1960 ILWU M&M 协议摧毁了班组自主权与公平派工所、令 Lincoln Fairley 与 Bridges 本人事后公开懊悔，且美国码头雇主报告的工人赔偿案件数在 1958–1967 年增长 92.3%。在规范路径上，Acemoglu 坚持依托 19 世纪中叶后英国多阶段选举权扩大、工会制度化与定向税收研发政策实施制度改良，拒绝 Mueller 的政治减速主义与反资本主义决裂，且在租金消散模型中仍将工人租金建模为市场外生楔子。
```

**Replacement**

```text
  - **与 Noble（1995）及 Mueller（2021）的比较**：Acemoglu & Johnson（2023，第 7 章）着重工会谈判、集装箱化与太平洋港口运量及装卸需求。Noble 考察工作规则放宽、班组自主权与后续用工分层，引用 Fairley 自述及其对 Bridges 态度的转述。Mueller 转引 1958–1967 年美国码头雇主报告的工人赔偿案件数增加 92.3%，缺少事故率分母及单项协议的反事实。Acemoglu & Restrepo 的租金消散模型与两位批判技术史作者讨论的职场权力问题可以对照，各自的机制和识别口径仍须标明。
```

### P1-03 匿名劝谕的童工论述被当成雇主自供和实际替代统计

HO 40/1/1 f.108，PDF pp. 11–12。传单确以儿童可借机器谋生、受雇人数变为四倍的说法替机械化辩护。既无署名者实身份，也无基期、岗位结构或雇佣总量的独立统计。可用来研究辩护修辞，不能证明何种成人岗位已被置换。

[historiography/claims/CLM-tna-ho40-1812-old-weaver-machinery-apologetics.md:25](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tna-ho40-1812-old-weaver-machinery-apologetics.md:25>)

**Target**

```text
4. **文本裂缝暴露的去技能化与童工替代真相（`#L628-L631`）**：传单在反驳纺纱工与织布工时宣称他们“最无权抱怨”，理由是机器发明后雇佣人数增至四倍——紧接着自曝其原因在于“**因为你们年幼的孩子，借助机器的帮助，可以自己谋生，养家变得容易了**”。这一辩辞恰恰以雇主方一手自供的方式，印证了手织工与熟练工匠反抗机械化并非盲目仇视技术，而是直面成年男性熟练劳动被非熟练廉价童工置换、家庭生计被迫依赖童工卷入工厂体制的结构剧痛。
```

**Replacement**

```text
4. **以儿童就业为机械化辩护**（`#L628-L631`）：传单声称机器发明后受雇人数达先前四倍，并以幼童借机器谋生、家庭更易维持解释。这反映了当时一种为童工和机械化辩护的说辞。成人岗位被替代的范围、规模及家庭收入后果需要另以就业或厂档核验。
```

[historiography/claims/CLM-tna-ho40-1812-old-weaver-machinery-apologetics.md:35](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tna-ho40-1812-old-weaver-machinery-apologetics.md:35>)

**Target**

```text
极可能系棉纺厂主或地方效忠派人士伪托老工人名义刊印的舆论战文本
```

**Replacement**

```text
可以提出厂主或其他拥护机械化者参与刊印的假说，现有材料无法确定作者身份
```

[cards/institutions/INS-home-office.md:56](<C:/Users/lsaax/.t3/projects/luddite/cards/institutions/INS-home-office.md:56>)

**Target**

```text
以“泰晤士新桥 vs 暴乱老渡船夫”替机器辩护却自供童工替代成年男工
```

**Replacement**

```text
以泰晤士新桥和渡船夫为喻，借儿童可以工作和扩大就业的主张为机械化辩护
```

[cards/concepts/CON-deskilling-labor-process.md:32](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-deskilling-labor-process.md:32>)

**Target**

```text
在替机器辩护时竟以“借助机器，你们年幼的孩子也能自食其力”自曝廉价童工去技能化置换成年熟练工匠的底牌
```

**Replacement**

```text
以儿童借机器谋生及雇佣上升为机械化辩护，所述雇佣数量和成人岗位替代需另证
```

[cards/concepts/CON-deskilling-labor-process.md:44](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-deskilling-labor-process.md:44>)

**Target**

```text
1812《致织工同胞！》传单自供童工替代成年工匠
```

**Replacement**

```text
1812《致织工同胞！》传单以儿童可借机器谋生为机械化辩护
```

[cards/concepts/CON-deskilling-labor-process.md:48](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-deskilling-labor-process.md:48>)

**Target**

```text
1812 `HO 40/1/1` 传单自供童工替代成年男工
```

**Replacement**

```text
1812 `HO 40/1/1` 传单以儿童就业为机械化辩护
```

[cards/concepts/CON-deskilling-labor-process.md:39](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-deskilling-labor-process.md:39>)

**Target**

```text
熟练剪绒工、手织工与针织工抵抗童工替代、技艺圈占与工厂纪律，构成经典卢德运动的核心结构动因
```

**Replacement**

```text
熟练剪绒工、手织工与针织工在各地区的工资、技艺自主和用工规则上有不同争议，童工替代须以分行业用工材料核验
```

[historiography/claims/CLM-tna-ho40-1812-old-weaver-machinery-apologetics.md:19](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tna-ho40-1812-old-weaver-machinery-apologetics.md:19>)

**Target**

```text
存藏于英国内政部案卷的 1812 年 3 月曼彻斯特铅印传单《致织工同胞！》（`HO 40/1/1, f.108`，托名“一位老织工 / An Old Weaver”）构成了工业革命现场最早成型的**“生产力大篷车”雇主反宣传原型**：文本系统运用跨工序降本增需论、消费者低价福利论以及“泰晤士河新桥 vs 暴乱老渡船夫”的现代性寓言，将卢德毁机污名化为少数特权行会阻挡廉价商品走向世界的“无理骚乱”；然而其炫耀“机器发明后就业增至四倍”的核心论据——**“借助机器，你们年幼的孩子也能自食其力”**——却不自觉地坐实了机械化以廉价非熟练童工替代成年熟练工匠、压缩家庭养家工资的去技能化现实。
```

**Replacement**

```text
1812 年 3 月曼彻斯特传单《致织工同胞！》（`HO 40/1/1, f.108`）署名“一位老织工”，真实作者待考。传单以跨工序降本增需、消费者低价福利和泰晤士新桥为机械化辩护，并以幼童可以借机器谋生来支持其雇佣人数增至四倍的说法。该材料直接记录了这套论辩，童工与成年工岗位的实际结构仍需以雇佣记录校核。
```

### P1-04 治安官函与足价海报被扩展成统计事实和行动者声明

Baker 是由内政部派到诺丁汉协助的 Bow Street 治安官，比例是他对动乱前若干地方的回顾。归还者及带走的原因未明，不能加“错拿”或指定同一人归还。Lenton 海报在被毁后公开声明付足价，只能说明该标准被公告作者援引，不能证明所有目标实际压价或其论述获地方一致认可。TNA `ch00#L503-L558, L573-L607`，以及 Roberts `ch00#L269-L275`。

[historiography/claims/CLM-tna-ho42-luddite-primary-demands-and-surveillance.md:23](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tna-ho42-luddite-primary-demands-and-surveillance.md:23>)

**Target**

```text
反向证明卢德“专惩压价袜商”的道德经济规范已深入地方舆论，连受害资本家与市政委员会都必须按此标准公开自辩清白以换取举报
```

**Replacement**

```text
显示悬赏发布者认为公开申辩足价有意义。公告出自受害方和当局语境，对实际工价和毁机者动机须另求互证
```

[historiography/claims/CLM-tna-ho42-luddite-primary-demands-and-surveillance.md:22](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tna-ho42-luddite-primary-demands-and-surveillance.md:22>)

**Target**

```text
30 余名涂黑面部的闯入者
```

**Replacement**

```text
30 人或更多，面部涂黑或另作伪装的闯入者
```

[historiography/claims/CLM-tna-ho42-luddite-primary-demands-and-surveillance.md:22](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tna-ho42-luddite-primary-demands-and-surveillance.md:22>)

**Target**

```text
10 把剪绒大剪与 1 台刷绒机
```

**Replacement**

```text
10 副剪绒大剪与 1 台刷绒机
```

[historiography/claims/CLM-tna-ho42-luddite-primary-demands-and-surveillance.md:24](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tna-ho42-luddite-primary-demands-and-surveillance.md:24>)

**Target**

```text
治安官 Robert Baker 致函内政部（提及内政大臣 Ryder），冷静勾勒动乱经济根源——动乱前夕多地已有**五分之一针织工失业**
```

**Replacement**

```text
派驻诺丁汉的治安官 Robert Baker 致函内政部并提及 Ryder。他报告动乱前夕不少地方约有**五分之一针织工失业**
```

[historiography/debates/DEB-rural-vs-industrial-luddism.md:42](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-rural-vs-industrial-luddism.md:42>)

**Target**

```text
诺丁汉治安官 Robert Baker 致内政部原函证实动乱前夕多地已有五分之一针织工失业
```

**Replacement**

```text
派驻诺丁汉的治安官 Robert Baker 在致内政部函中估述，动乱前不少地方有五分之一针织工失业
```

[historiography/debates/DEB-rural-vs-industrial-luddism.md:56](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-rural-vs-industrial-luddism.md:56>)

**Target**

```text
毁机者次日小心送还错拿布匹
```

**Replacement**

```text
有毁机者带走布匹而布匹于次日被送还
```

[cards/institutions/INS-home-office.md:26](<C:/Users/lsaax/.t3/projects/luddite/cards/institutions/INS-home-office.md:26>)

**Target**

```text
Clifton 错拿布匹次日送还
```

**Replacement**

```text
Clifton 被带走的布匹次日获送还
```

[cards/institutions/INS-home-office.md:55](<C:/Users/lsaax/.t3/projects/luddite/cards/institutions/INS-home-office.md:55>)

**Target**

```text
Clifton 毁机者次日小心送还错拿布匹
```

**Replacement**

```text
Clifton 一名毁机者带走的布匹次日获送还
```

### P1-05 Rawfolds 的 25 鞭与赠金币被误作双源互证

Thompson 1968 导言 `ch05#L273-L289` 说 Roberson 的画像有信函佐证，Cartwright 的记录涉及护厂和士兵拒绝开火。25 鞭停刑和 Abraham Jackson 赠金币见 Peel `ch25#L31-L67`，现有导言未把两项细节归给 Cartwright 或 Radcliffe MSS。

[cards/events/EVT-1812-rawfolds-mill.md:28](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-1812-rawfolds-mill.md:28>)

**Target**

```text
Radcliffe MSS 与卡特赖特本人记述印证了一名守厂士兵因拒射“兄弟”遭军法判鞭笞 300 下，后在围观乡邻怒斥压力下于 25 鞭叫停并获 Hightown 富商 Abraham Jackson 暗赠 1 几尼金币
```

**Replacement**

```text
Thompson 引 Cartwright 的记述印证有守厂士兵拒绝向同胞开枪。军法原判 300 鞭、25 鞭后停刑及 Abraham Jackson 赠一几尼金币是 Peel 的叙述，仍须逐项另核
```

[cards/events/EVT-1812-rawfolds-mill.md:63](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-1812-rawfolds-mill.md:63>)

**Target**

```text
Thompson（1968）以 `Radcliffe MSS` 与卡特赖特本人记述互证了 Peel 所载 Hammond Roberson 与拒射士兵受鞭 25 下停刑的史实
```

**Replacement**

```text
Thompson（1968）以 Roberson 的信函和 Cartwright 本人的记述分别校核 Roberson 的形象及守厂士兵拒射。25 鞭后停刑系 Peel 的叙述
```

### P1-06 蒂利的两段地理抽样和毁机计数被压成一条普查

Tilly 附录 `ch17#L7-L32` 明列东南四郡 13 个散年 1,204 起，加大不列颠 1828–1834 年 6,884 起。前期并非连续取样并剔除个别年份。`ch15#L295` 的 5/4,484 位于大不列颠目录中，含两起农业毁机，覆盖公开、达参加者门槛的事件，因而不宜称全英发生频次。

[data/DATA-01-luddism-wages-and-automation-series.md:62](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:62>)

**Target**

```text
- **采样口径与盲区警示**：全库共编码 **`8,088`** 起公开“抗争性集会（Contentious Gatherings, CGs，10 人及以上公开集体诉求）”。**关键盲区**：`1828` 年之前仅抽取东南四郡（Middlesex/Surrey/Kent/Sussex）部分样本年份且**跳过 `1812–1818` 年**；依赖公开报刊与议会记录，系统低估北方工业区骚乱与乡村夜间隐蔽纵火/毁机。
```

**Replacement**

```text
- **采样口径与盲区**：`8,088` 起为两组资料合计。东南四郡在 1758–1820 年 13 个散年共 `1,204` 起，含 1811、1819 和 1820 年。1828–1834 年大不列颠共 `6,884` 起，含英格兰、威尔士和苏格兰。目录以指定报刊和议会刊物为来源，纳入至少十名非政府参与者在公众可进入场所提出涉及群体外他方利益的诉求。该方法容易漏记北方工业抗争与未进入公共记录的小规模或隐蔽行动。
```

[data/DATA-01-luddism-wages-and-automation-series.md:68](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:68>)

**Target**

```text
毁机行动在全英 CGs 中的出现频次
```

**Replacement**

```text
毁机出现在大不列颠 CG 目录中的频次
```

[data/DATA-01-luddism-wages-and-automation-series.md:68](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:68>)

**Target**

```text
反映 1830 年斯温镇压后公开毁机作为常规剧目迅速边缘化
```

**Replacement**

```text
五起含两起农业毁机。只能描述此公开集合中的毁机频次
```

[glossary/CONCEPT_GENEALOGY_INDEX.md:46](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:46>)

**Target**

```text
Tilly 证实 1831–34 公开毁机骤降至 0.11%
```

**Replacement**

```text
Tilly 的大不列颠目录在 1831–1834 年录得 5/4,484 起涉及毁机（约 0.11%）
```

### P1-07 棉织食物购买力配到错误的端点

Acemoglu & Johnson 的本地中译 `ch05#L105-L113, L151-L167` 分别呈现 1835 年议会证词与 Wood 周薪。议会报告为多种食物购买力折算的平均，终点是 1818–1825 年的区间，并非 Wood 1820 的同一观测。

[data/DATA-01-luddism-wages-and-automation-series.md:39](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:39>)

**Target**

```text
另据 1835 议会报告，食物购买力由 `281` 磅跌至 `103` 磅
```

**Replacement**

```text
1835 年议会报告另记多种食物购买力折算的平均值由 `281` 磅降至 `103` 磅，后一值属 `1818–1825`，不可与 Wood 的 `1820` 端点对齐
```

[data/DATA-01-luddism-wages-and-automation-series.md:35](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:35>)

**Target**

```text
#L47-L138
```

**Replacement**

```text
，第 4 节，尤其第 54–113、134–167 行
```

### P1-08 任务分解缺少工资总额与人口分母

2019 `ch02#L95-L123, L265-L284, L393-L408`。战后分解以实质工资总额除以人口为被分解量，1947–1987 使用 43 个可追踪私营行业。30% 是制造业的替代分量，10% 是总体任务内容变动，不能互换。

[data/DATA-01-luddism-wages-and-automation-series.md:79](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:79>)

**Target**

```text
基于美国行业级劳动份额与 GDP 分解口径
```

**Replacement**

```text
以实际工资总额除以人口为劳动需求指标，使用 43 个可追踪的私营行业
```

[data/DATA-01-luddism-wages-and-automation-series.md:80](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:80>)

**Target**

```text
任务内容变化累计拖累总劳动需求约 `10%`
```

**Replacement**

```text
任务内容变化累计使以实际工资总额除以人口度量的劳动需求降低约 `10%`
```

### P1-09 棉业专利与哈勒职业分组被缩窄

Hobsbawm `ch04#L73-L75` 给出棉纺等领域新专利数，未说申请数。`ch13#L44` 的 46% 分母还包括雇工。报告可保留史家对政治参与的解释，单城按职业的投票率本身只说明参与程度。

[data/DATA-01-luddism-wages-and-automation-series.md:84](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:84>)

**Target**

```text
## 表 6：`1784–1834` 英国棉纺细纱利润率挤压、博尔顿手织工周薪崩塌与 1848 职业政治参与对照（Hobsbawm 1962）
```

**Replacement**

```text
## 表 6：1784–1840 年代英国棉纺细纱价差、博尔顿手织工周薪与 1848 年哈勒投票率（Hobsbawm 1962）
```

[data/DATA-01-luddism-wages-and-automation-series.md:94](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:94>)

**Target**

```text
英国棉纺新专利申请数量（十年期/二十年期）
```

**Replacement**

```text
英国棉纺等领域的新专利数（十年期/二十年期）
```

[data/DATA-01-luddism-wages-and-automation-series.md:95](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:95>)

**Target**

```text
工厂/铁路/代工 `46%`
```

**Replacement**

```text
工厂工人、铁路工人、雇工和家庭代工 `46%`
```

[data/DATA-01-luddism-wages-and-automation-series.md:95](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:95>)

**Target**

```text
用于佐证早期工厂无产阶级较成熟工匠更易陷入政治冷漠，不可直接外推为英国全境比例
```

**Replacement**

```text
反映该城各职业组参与投票的差异。Hobsbawm 将其用于讨论政治参与，比例本身无法确定不投票的动机，也无法外推至英国
```

### P1-10 表 7 缺对数单位说明且敏感性情景被称为估计错误

论文 Table 1 列的是 dln 变化，20% 和 50% 为参数敏感性设定，无须称低估或高估。同比较还需明确实际列包括所有因素，而模型列只归因于自动化。总消费与工资同值为该模型结果。

[data/DATA-01-luddism-wages-and-automation-series.md:104](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:104>)

**Target**

```text
| 经济指标（`1980–2016` 美国累计变动） | 美国实际数据 |
```

**Replacement**

```text
| 经济指标（`1980–2016` 美国累计变动，工资及总量采用论文的 `dln` 口径） | 美国实际数据（全因素对照） |
```

[data/DATA-01-luddism-wages-and-automation-series.md:110](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:110>)

**Target**

```text
（高估 `>100%`）
```

**Replacement**

```text
（`ρ=50%` 敏感性情景下超过 `100%`）
```

[data/DATA-01-luddism-wages-and-automation-series.md:111](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:111>)

**Target**

```text
36 年间自动化对总消费与平均工资的净贡献趋近于零，揭示“自动化即生产率主引擎”迷思
```

**Replacement**

```text
基准模型归因于自动化的累计消费增益为 `+0.456%`，与同口径的平均工资变动在模型中相等，敏感性情景可改变方向
```

[historiography/claims/CLM-acemoglu-restrepo-automation-wage-inequality-evidence.md:34](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-acemoglu-restrepo-automation-wage-inequality-evidence.md:34>)

**Target**

```text
低估 $\rho=20\%$ 时抵消 60%
```

**Replacement**

```text
设定 $\rho=20\%$ 的敏感性情景中抵消约 60%
```

[historiography/claims/CLM-acemoglu-restrepo-automation-wage-inequality-evidence.md:34](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-acemoglu-restrepo-automation-wage-inequality-evidence.md:34>)

**Target**

```text
高估 $\rho=50\%$ 时净 TFP 转负
```

**Replacement**

```text
设定 $\rho=50\%$ 的敏感性情景中净 TFP 转负
```

### P1-11 B 级评论从机制预测升级成已经观测的报酬下滑

Merchant 2023 后记第 113 行的商业插画段落使用 will。2023 年罢工的记述与作者的佣金预测应分开。Jones 的逆向构词诊断也有时代对象，个别公开讨论不能证明整场当代运动已经定型。

[historiography/claims/CLM-merchant-2023-generative-ai-and-new-luddite-repoliticization.md:35](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-merchant-2023-generative-ai-and-new-luddite-repoliticization.md:35>)

**Target**

```text
未经从业者同意便拉低整个商业插画佣金
```

**Replacement**

```text
Merchant 据此预测，依赖编辑委托和企业委托的画师将面临佣金下行压力
```

[glossary/CONCEPT_GENEALOGY_INDEX.md:64](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:64>)

**Target**

```text
Merchant（`B级`）指出生成式 AI 以质量逊于熟手但廉价**“凑合够用（good enough）”**产出压低创意劳工报酬
```

**Replacement**

```text
Merchant（`B级`）以部分画师的商业委托为例，预测廉价且被购买方视为**“凑合够用（good enough）”**的生成式 AI 产出会向佣金施压
```

### P1-12 Donovan 被改写成谴责一切技术抵制并仅靠教育

Donovan 第 1 章 `ch06#L202-L223, L330-L335` 所说的现代卢德是借偏见破坏人力资本的行为者，另专门讥评机器人税。他在第 11 章提出教育、改变叙事、扩大接触、改良候选人遴选等多种办法。Routledge 标 2021 年版权，2020 年 12 月已有作者访谈，双年标识应注明不同含义。[出版社资料](https://www.routledge.com/Profit-and-Prejudice-The-Luddites-of-the-Fourth-Industrial-Revolution/Donovan/p/book/9781003098898) [UBS 履历](https://www.ubs.com/content/dam/assets/wma/us/shared/documents/Paul_Donovan_Bio.pdf)

[glossary/CONCEPT_GENEALOGY_INDEX.md:64](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:64>)

**Target**

```text
坚称第四次工业革命借涟漪效应增岗增利，把抵制者贴为破坏人力资本的“现代卢德偏见”，主张单靠适应性教育与去偏见释放企业利润
```

**Replacement**

```text
以人力资本配置和转型涟漪效应解释工业革命，将通过偏见排斥人才的行为类比为“现代卢德”，并提出教育、接触、叙事和扩大候选池等反偏见措施
```

[historiography/scholars/SCH-donovan-paul.md:22](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-donovan-paul.md:22>)

**Target**

```text
**市场自由主义六策与反福利/反机器人税立场**
```

**Replacement**

```text
**反偏见政策主张与对机器人税的批评**
```

[historiography/scholars/SCH-donovan-paul.md:22](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-donovan-paul.md:22>)

**Target**

```text
明确反对“机器人税”与单纯现金福利救济
```

**Replacement**

```text
批评“机器人税”，并区分收入补偿与仅靠现金转移难以应对的地位焦虑
```

### P1-13 对 Anderson 的早熟命题加入外部输入论与史实断语

Anderson 1964 pp. 33–34、41–42 的主张是行动高峰遇上系统化社会主义理论最不易获得的时期，并用 corporate 意识描述在给定社会总体内追求自身目标。其文直接比较镇压兵力与半岛战争，应明列为 Anderson 的说法，比较的时点和兵力口径见 Thomis。本地 `ch00_pages_1-25.md#L348-L394, L814-L839`。

[historiography/claims/CLM-anderson-1964-premature-proletariat-corporate-consciousness.md:41](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-anderson-1964-premature-proletariat-corporate-consciousness.md:41>)

**Target**

```text
此种把社会主义理论预设为“必须由非工人阶级知识分子从外部输入”的列宁—葛兰西结构框架
```

**Replacement**

```text
安德森强调组织化社会主义思想的可用性与社会围困，这一结构解释
```

[historiography/claims/CLM-anderson-1964-premature-proletariat-corporate-consciousness.md:41](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-anderson-1964-premature-proletariat-corporate-consciousness.md:41>)

**Target**

```text
缺乏外部成熟马克思主义理论而在 1848 年后彻底断层
```

**Replacement**

```text
当时系统性社会主义思想有限，许多早期斗争经验在 1848 年后未能累积地传入后继组织
```

[glossary/CONCEPT_GENEALOGY_INDEX.md:36](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:36>)

**Target**

```text
法团（行会/职业本位）阶级意识 vs 霸权意识形态
```

**Replacement**

```text
法团阶级意识（在既定社会总体内追求本阶级目标）与霸权意识形态
```

[glossary/CONCEPT_GENEALOGY_INDEX.md:63](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:63>)

**Target**

```text
**“法团/行会阶级意识（corporate class-consciousness）”**
```

**Replacement**

```text
**“法团阶级意识（corporate class-consciousness）”**
```

### P1-14 蒂利的公开社会运动剧目被概述成 1824 年硬分界

Tilly 2004 `Social Movements` 第一章第 280–311 行强调持续公共运动、剧目与 WUNC 的组合。在 1995 年第八章和 2004 年历史叙述中，反奴、天主教解放等较早的全国动员与早期直接行动并存，1824 废改只改变部分组织条件。WUNC 是把诉求呈现给公众的协同展示，不能用是否完全非暴力取代编码。

[glossary/CONCEPT_GENEALOGY_INDEX.md:61](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:61>)

**Target**

```text
至 1824 废法后方与旧式直接破坏彻底剥离
```

**Replacement**

```text
其组合在英国逐步成形并长期与其他剧目并存，1824 年废法改变了结社条件
```

[glossary/CONCEPT_GENEALOGY_INDEX.md:61](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:61>)

**Target**

```text
WUNC 偏重公开非暴力展演口径
```

**Replacement**

```text
WUNC 着眼于公开协调的展演
```

### P1-15 四层次提出者与编者名单混同

1986 年合集由 Katznelson 和 Zolberg 主编。第一章第二节由 Katznelson 本人提出四层次。政体属于连接条件之一。将其称为预设的首要决定变量会压平正文所列组织与生活方式等条件。`ch02_第一章_工人阶级形成_建构个案与比较.md#L88-L145`。

[glossary/CONCEPT_GENEALOGY_INDEX.md:62](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:62>)

**Target**

```text
艾拉·卡茨内尔森 & 佐尔伯格（1986《工人阶级的形成》）：拆解
```

**Replacement**

```text
艾拉·卡茨内尔森（1986 年与佐尔伯格合编《工人阶级的形成》，卡茨内尔森执笔第一章）：拆解
```

[glossary/CONCEPT_GENEALOGY_INDEX.md:62](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:62>)

**Target**

```text
强调**国家政体形态**为决定英美法德分化的首要宏观变量
```

**Replacement**

```text
把国家政体、工作与社区关系及组织条件列为解释英美法德分化的变量
```

### P1-16 拆机器和非毁损性停工在核心摘要合并

1842 相关材料可以比较机械停摆与物理毁坏的策略差异，不能从并列图谱关系推出二者是同一类型或英国各地沿单一序列演化。Reid & Reid 1979 基于斯托克波特，Peel（1888/1895 第 40 章，B 级）兼有地方记录和事后回忆。

[cards/concepts/CON-machine-breaking.md:27](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-machine-breaking.md:27>)

**Target**

```text
劳动者针对特定生产机器、工具或雇主固定资产实施的有组织物理破坏或功能瘫痪行动。在 17–19 世纪英国涵盖织机、起绒/剪切机与农业脱粒机，须严分“反特定降薪/去技能化应用”与“盲目反技术”，并在当代延伸至数字怠工与破坏。
```

**Replacement**

```text
指劳动者以破坏特定生产机器或工具施压的行动。17–19世纪英国案例因行业、目标与组织条件而异。1842年停止蒸汽动力而保全机器的停工战术，以及数字职场的抵抗，可与毁机比较。
```

[glossary/CONCEPT_GENEALOGY_INDEX.md:59](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:59>)

**Target**

```text
相比卢德在分散工坊砸机施压，1842 年面对集中蒸汽动力厂房转以低损停摆规避重刑
```

**Replacement**

```text
部分地点以拔塞停产降低设备毁损与法定风险。1842 年仍有其他形式的财产冲突，跨时期战术联系须按地区检验
```

### P1-17 乡村抗争摘要预置圈地因果，压平济贫基线缺失

Roberts 2017 第二章规整第 377–405、430–437 行以地方材料重建权宜生计，明言无法判断 1811–1812 年其济贫额相对十年前的升降。郡级圈地总量也不足以回答单户收入反事实。

[historiography/debates/DEB-rural-vs-industrial-luddism.md:33](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-rural-vs-industrial-luddism.md:33>)

**Target**

```text
圈地引发的“权宜生计经济收缩”
```

**Replacement**

```text
圈地、济贫和家庭“权宜生计”变化
```

[cards/institutions/INS-home-office.md:19](<C:/Users/lsaax/.t3/projects/luddite/cards/institutions/INS-home-office.md:19>)

**Target**

```text
下辖高度分裂的地方治安官（如菲茨威廉、拉德克利夫、弗莱彻）及计件取酬密探网
```

**Replacement**

```text
通过郡守、地方治安官（如拉德克利夫、弗莱彻）及密探汇集情报
```

### P1-18 TNA 机构档的馆藏年份被当作全宗起止

本地选编档案仅跨 1808–1812。HO 40 与 HO 42 系列覆盖年份远超选件，机构卡将 1808–1817 归给全宗容易误检或漏检。[TNA 教学选件](https://www.nationalarchives.gov.uk/education/teaching-resources/why-did-the-luddites-protest/)

[historiography/scholars/SCH-tna-archives.md:13](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-tna-archives.md:13>)

**Target**

```text
英国国家档案馆（Kew，原公共档案馆 PRO）所藏 1808–1817 年内政部国内治安与骚乱一手档案全宗（`HO 40 / HO 42`，`S级`核心档案源）
```

**Replacement**

```text
英国国家档案馆（Kew）所藏内政部 `HO 40 / HO 42` 系列。本库教学选编中的一手档案跨 1808–1812 年
```

### P1-19 Sale 的行动者纲领与历史论述缺并列定级

Sale 的纲领可用于确定其本人立场，关于十九世纪的推论是 B 级公共历史综合。争鸣矩阵对 Peel、Merchant 和 Donovan 明示 B 级，对 Sale 的表头和正文有所遗漏，读者独立取用时容易越级。

[historiography/debates/DEB-luddism-to-neo-luddism-continuity.md:35](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-luddism-to-neo-luddism-continuity.md:35>)

**Target**

```text
| 生态新卢德 / 文明反叛纲领派 | Kirkpatrick Sale (1995), *Rebels Against the Future*; Chellis Glendinning (1990) |
```

**Replacement**

```text
| 生态新卢德 / 文明反叛纲领派 | Kirkpatrick Sale (1995), *Rebels Against the Future*（历史综述 `B级`，兼载作者纲领）；Chellis Glendinning (1990) 的行动者宣言 |
```

[historiography/debates/DEB-luddite-ideology-and-rhetoric.md:65](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-luddite-ideology-and-rhetoric.md:65>)

**Target**

```text
Sale（1995）把 1811–1813 卢德升格为“向未来反叛”的规范跃迁
```

**Replacement**

```text
Sale（1995，`B级`）把 1811–1813 卢德写成“向未来反叛”的行动者诠释
```

### P1-20 同一档号下的 Baines 案材料与战歌须按文书分辨

`ch05#L266-L305, L390-L416`：Thompson 在注 18 引 Baines 案的控方评语，在注 30 则将战歌系于 *Rex v. C. Milnes & W. Blakeborough* 的 brief。两处都标 T.S. 11.813.2673，档号相同不能合成同一份起诉书和作者认定。Thompson 称 Baines 为潘恩派是史家判断。

[historiography/claims/CLM-thompson-1968-peel-oral-tradition-historiography.md:25](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-thompson-1968-peel-oral-tradition-historiography.md:25>)

**Target**

```text
国库律师档案 `PRO TS 11/813/2673` 证实老帽商 John Baines 确系“臭名昭著反政府”的潘恩派雅各宾，并留存与 Peel 所录同风格的卢德战歌（*Rex v. C. Milnes & W. Blakeborough*）
```

**Replacement**

```text
Thompson 引 `PRO TS 11/813/2673` 中 Baines 案的控方评价，并将 Baines 理解为潘恩派雅各宾。他在同一档号下另引保存战歌的 *Rex v. C. Milnes & W. Blakeborough* 案材料（导言注 18、30）
```

[historiography/scholars/SCH-thompson-ep.md:22](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-thompson-ep.md:22>)

**Target**

```text
`PRO TS 11/813/2673`（John Baines 潘恩派起诉书与战歌）
```

**Replacement**

```text
`PRO TS 11/813/2673`（分别参 Baines 案控方材料与 Milnes、Blakeborough 案所存战歌）
```

[cards/locations/LOC-west-riding.md:26](<C:/Users/lsaax/.t3/projects/luddite/cards/locations/LOC-west-riding.md:26>)

**Target**

```text
国库律师档案 `PRO TS 11/813/2673` 证实哈利法克斯老帽商 John Baines 确系“臭名昭著反政府”的潘恩派雅各宾并留存卢德战歌
```

**Replacement**

```text
Thompson 从 `PRO TS 11/813/2673` 中 Baines 案控方材料讨论哈利法克斯帽商 John Baines 的政治背景。同一档号下另一案保存卢德战歌
```

### P1-21 Saltsjöbaden 译名与宏观政策机制口径

Acemoglu & Johnson `ch12#L145-L162` 用瑞典谈判说明工资标准、条件协商如何改变技术激励。Saltsjöbaden 是地名，采用萨尔特舍巴登并保留英文，避免误指地理实体。该书的机制解释不能升格成每家企业均受相同禁裁条款。

[historiography/claims/CLM-acemoglu-johnson-2023-countervailing-powers-shared-prosperity.md:24](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-acemoglu-johnson-2023-countervailing-powers-shared-prosperity.md:24>)

**Target**

```text
以瑞典 1938 年《盐湖巴登协定》
```

**Replacement**

```text
以瑞典 1938 年萨尔特舍巴登协定（Saltsjöbaden）
```

[historiography/claims/CLM-acemoglu-johnson-2023-countervailing-powers-shared-prosperity.md:28](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-acemoglu-johnson-2023-countervailing-powers-shared-prosperity.md:28>)

**Target**

```text
**1938 年《盐湖巴登协定》**确立行业级集体议价——既禁止企业靠大规模裁员压薪竞争、倒逼其投资提高劳动边际生产率的亲劳动技术
```

**Replacement**

```text
**1938 年萨尔特舍巴登协定（Saltsjöbaden）**奠定瑞典劳资关系中的集体谈判安排。按作者的机制解释，行业工资与雇佣条件协商降低了企业靠裁员压低成本的空间，增强投资劳动增效技术的激励
```

[historiography/scholars/SCH-acemoglu-daron.md:23](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-acemoglu-daron.md:23>)

**Target**

```text
1938 瑞典盐湖巴登协定
```

**Replacement**

```text
瑞典 1938 年萨尔特舍巴登协定（Saltsjöbaden）
```

[historiography/debates/DEB-automation-productivity-bandwagon.md:38](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-automation-productivity-bandwagon.md:38>)

**Target**

```text
（瑞典 1938《盐湖巴登协定》、
```

**Replacement**

```text
（瑞典 1938 年萨尔特舍巴登协定（Saltsjöbaden）、
```

[historiography/debates/DEB-automation-productivity-bandwagon.md:58](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-automation-productivity-bandwagon.md:58>)

**Target**

```text
瑞典 1938《盐湖巴登协定》/美国
```

**Replacement**

```text
瑞典 1938 年萨尔特舍巴登协定（Saltsjöbaden）与美国
```

### P1-22 四区的制度路径被归并为英国各地同步

Tilly `ch12#L415-L438, L1320-L1359` 分别标出英格兰—威尔士、苏格兰、爱尔兰轨迹。第 1331 行说工人被排除在选举之外促成宪章运动，非单一直接原因。

[historiography/claims/CLM-tilly-2004-british-state-capacity-and-contention.md:29](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tilly-2004-british-state-capacity-and-contention.md:29>)

**Target**

```text
而是在 1689 光荣革命至拿破仑战争期间经历了
```

**Replacement**

```text
而是在英格兰和威尔士，1689 光荣革命至拿破仑战争期间呈现出
```

[historiography/claims/CLM-tilly-2004-british-state-capacity-and-contention.md:35](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-tilly-2004-british-state-capacity-and-contention.md:35>)

**Target**

```text
直接引爆 1838–1848 年宪章运动
```

**Replacement**

```text
成为随后宪章运动动员的一项条件
```

### P1-23 农业历史例证与战后任务分解被写成连续序列

`#17` 的农业历史材料与战后行业分解具有不同数据结构。`ch02#L95-L123, L402-L409` 没有一个 1850–2017 连续估计，更无法给出这一连续序列共同的样本限制。

[glossary/CONCEPT_GENEALOGY_INDEX.md:56](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:56>)

**Target**

```text
引用 1850–2017 计量分解时须注明其排除自雇收入、假定竞争性市场（未剥离买方垄断与加成率）且同业 5 年窗口下替代与复归均为下界估计
```

**Replacement**

```text
分别引用十九世纪农业与工业部门劳动份额的历史例证，以及 1947–1987、1987–2017 行业工资总额分解。后者用工资总额除以人口，并受任务变化可识别性和模型假设限制
```

### P1-24 请愿的非市区签名被统一写成纯乡村

Roberts `ch01_pages_26-50.md#L9-L23` 给出的后一集合是诺丁汉其余全郡，其中有村镇。计数反映该份请愿的签名分布，不能独立衡量整个时期城市与乡村的集团动员能力。

[data/DATA-01-luddism-wages-and-automation-series.md:29](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:29>)

**Target**

```text
市区 `2,629` vs 乡村 `2,078`
```

**Replacement**

```text
诺丁汉城 `2,629`，其余诺丁汉郡 `2,078`
```

[data/DATA-01-luddism-wages-and-automation-series.md:29](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:29>)

**Target**

```text
反映城市宪政请愿动员强于乡村，但未控制城乡从业人口基数
```

**Replacement**

```text
为该份请愿的绝对签名数。其余全郡包含村镇，未按针织从业人口或框架数归一
```

[data/DATA-01-luddism-wages-and-automation-series.md:17](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:17>)

**Target**

```text
`ch01_pages_26-50.md#L377-L451`
```

**Replacement**

```text
`ch01_pages_26-50.md#L9-L23, L377-L451`
```

### P1-25 农业家庭分组和济贫新款口径漏注

Roberts `ch00#L326-L338` 的农业户统计以主要从事农业分类。`ch01#L398-L409` 用语为 new money spent per recipient，不能不加限定地外推到全部实物、旧款或每名贫民。分母为实际领取的受济者。

[data/DATA-01-luddism-wages-and-automation-series.md:26](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:26>)

**Target**

```text
农业户占比（全涉案教区 vs 三高频村）
```

**Replacement**

```text
以农业为主要生计的家庭占比（有资料的涉案村镇与三高频村）
```

[data/DATA-01-luddism-wages-and-automation-series.md:28](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:28>)

**Target**

```text
Hucknall Torkard 每名受济者年均支出
```

**Replacement**

```text
Hucknall Torkard 每名受济者年均新款支出（Roberts 的 new money 口径）
```

### P1-26 技术决定论摘要将研究门类和技术叙事混称

社会塑形文献将技术独立决定社会的论断、对技术政治后果的描述分开。Acemoglu、Johnson 与 Restrepo 本身也属主流经济学，将该群体整体列为乐观决定论会覆盖同卡引用的反例。MacKenzie & Wajcman 1999 和 Acemoglu & Johnson 2023 第九章。

[cards/concepts/CON-technological-determinism.md:27](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-technological-determinism.md:27>)

**Target**

```text
认为技术沿着自主、线性、不可避免的内在逻辑演进，并单向决定社会制度、经济分配与文化变迁的认识论范式；既表现为硅谷与主流经济学的乐观“生产力大篷车”与左翼生产力决定论，也反转折射为悲观型新卢德的技术宿命恐惧。
```

**Replacement**

```text
技术决定论以技术自主发展或技术单向决定社会为核心假定。自动化会普遍带来繁荣的乐观叙事，以及技术必然造成失业、失权或社会崩溃的悲观叙事，都可能采用此假定。技术的实际影响须结合制度及设计选择检验。
```

### P1-27 Tilly 的 50,875 行动记录被表述成统计事件动词

Tilly 附录第 30–40 行依单位区分 8,088 个事件、27,184 个参与组态与 50,875 条行动记录。学者卡称 51,000 个动作动词，并把早期四郡来源称全国报刊，两个统计单位应恢复。

[historiography/scholars/SCH-tilly-charles.md:21](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-tilly-charles.md:21>)

**Target**

```text
从当代全国报刊统一编码 8,088 起“抗争性集会”（≥10 人公开集会提诉求；含 1758–1820 东南四郡 13 采样年与 1828–1834 全英 6,884 起连续年），编码 51,000 个动作动词
```

**Replacement**

```text
从指定报刊与议会刊物编码 8,088 起公开抗争性集会（至少十名非政府参与者），含 1758–1820 年东南四郡 13 个散年 1,204 起与 1828–1834 年大不列颠 6,884 起，并记录 50,875 条行动
```

### P1-28 组间工资回归的解释份额与非大学男性工资变动混用

一般均衡估计的 52% 是对组间工资不平等增量的模型解释份额。基准模型的 −8.0% 是自动化贡献，实际非大学男性 −6.5%，两者差异不能解读为个体工资跌幅被完整识别。组间增量的租金贡献约 10 个百分点，约占模型所解释增量的五分之一。

[historiography/scholars/SCH-acemoglu-daron.md:25](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-acemoglu-daron.md:25>)

**Target**

```text
自动化共解释 52% 组间工资不平等（竞争通道 42 pp + 不可转嫁租金消散 10 pp）、完整解释非大学学历男性实际工资崩跌（预测 -8.0%，其中租金消散占 -5.6%）
```

**Replacement**

```text
基准模型将组间工资不平等增量的约 52% 归于自动化（基础工资和涟漪约 42 个百分点、租金消散约 10 个百分点）。非大学男性实际工资变动的自动化贡献估计为 −8.0%，其中租金分量为 −5.6%，实际变动为 −6.5%
```

## P2

### P2-01 学者档使用赞誉性头衔和无指代的编者表述

Anderson 官方刊目可用编辑职务与特定论争表述学术角色，“灵魂主编”不是头衔。Katznelson 单人卡的‘二人’没有先行对象。1986 年两人的共同身份是编者。

[historiography/scholars/SCH-anderson-perry.md:12](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-anderson-perry.md:12>)

**Target**

```text
第二代《新左派评论》（*New Left Review*）灵魂主编
```

**Replacement**

```text
曾任《新左派评论》（*New Left Review*）主编
```

[historiography/scholars/SCH-katznelson-ira.md:13](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-katznelson-ira.md:13>)

**Target**

```text
二人合编《工人阶级的形成》（1986）
```

**Replacement**

```text
与阿里斯蒂德·佐尔伯格合编《工人阶级的形成》（1986）
```

### P2-02 Table 3 的跨版异文欠引原文裁定位置

Thomis `ch06#L684-L693` 的英文确是 1,170 totally employed、1,445 partially employed。Thompson 本地中译的失业写法应该继续标版本差异。以 3,378 − 1,445 − 1,170 得到 763 人仅为算术余数，现阶段不能给另一类贴就业标签。

[data/DATA-01-luddism-wages-and-automation-series.md:55](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:55>)

**Target**

```text
严禁单边采信 |
```

**Replacement**

```text
待以原始议会表核对两个版本。余数 `763` 仅为算术结果，其就业类别也待核 |
```

### P2-03 Peel 关于 Cleckheaton 的直引默改 OCR 文本

本地 `ch50#L217-L221` 呈 Cleokheaton 和 oposition。卡片使用校读拼写可提高可读性，但应注明，避免将机械比对失败误判为原版引文有意改动。

[historiography/claims/CLM-peel-1880-plug-riots-continuity.md:35](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-peel-1880-plug-riots-continuity.md:35>)

**Target**

```text
`[ch50_chapter_xl_the_plug_riots.md#L216-L221]`
```

**Replacement**

```text
`[ch50_chapter_xl_the_plug_riots.md#L216-L221；Cleckheaton、opposition 为本地转写的校读拼写]`
```

### P2-04 补入 1808 年最低工资争议与 Royton 声明

Navickas `CLM-navickas-2009-1808-minimum-wage-crisis-and-ritual-subversion` 将 5 月 24–25 日的 St George’s Fields 集会与月底跨镇行动分开。本次建议按日录可确证落款的 Royton 声明，摘要挂接早前集会，拒绝把该传单当作所有织工的立场。

[timeline/events_ledger.jsonl:6](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:6>)

**Target**

```text
{"id": "TL-1809-01-01-horbury-enclosure", "date_ns": "1809-01-01", "date_os": null, "precision": "year", "level": 2, "era": "E01", "title": "霍伯里圈地法", "summary": "Foster家族获沿路土地，1810年习惯路径封堵，1811年出现拆墙冲突；圈地与攻厂相关但不能逐案等同。", "actors": [], "cards": ["POL-enclosure-acts", "CON-task-scape", "LOC-west-riding"], "debates": [], "sources": ["reading-notes/RN-navickas-2011-luddism-taskscapes.md — ch00#L498-L553，PDF pp. 19–21"]}
```

**Replacement**

```text
{"id":"TL-1808-05-30-royton-handbill","date_ns":"1808-05-30","date_os":null,"precision":"day","level":1,"era":"E01","title":"兰开夏最低工资抗争与 Royton 声明","summary":"5月下旬最低工资争议在圣乔治草场引发织工集会。5月30日落款的Royton传单把困顿归因于战争，倡议合宪行动并劝返工，体现行动路径的分歧。","actors":[],"cards":["LOC-lancashire","INS-home-office"],"debates":["DEB-luddism-economic-vs-political"],"sources":["sources/primary/tna_why_did_the_luddites_protest/ch00_pages_1-14.md#L674-L699 — HO 42/95 f.375","historiography/claims/CLM-navickas-2009-1808-minimum-wage-crisis-and-ritual-subversion.md"]}
{"id": "TL-1809-01-01-horbury-enclosure", "date_ns": "1809-01-01", "date_os": null, "precision": "year", "level": 2, "era": "E01", "title": "霍伯里圈地法", "summary": "Foster家族获沿路土地，1810年习惯路径封堵，1811年出现拆墙冲突；圈地与攻厂相关但不能逐案等同。", "actors": [], "cards": ["POL-enclosure-acts", "CON-task-scape", "LOC-west-riding"], "debates": [], "sources": ["reading-notes/RN-navickas-2011-luddism-taskscapes.md — ch00#L498-L553，PDF pp. 19–21"]}
```

[timeline/L1_milestones/L1_1750_2030_milestones.md:12](<C:/Users/lsaax/.t3/projects/luddite/timeline/L1_milestones/L1_1750_2030_milestones.md:12>)

**Target**

```text
| 1809 | 毛呢保护法规废除与霍伯里圈地并行：行业法权和土地使用权同时承受压力，但不是可以互换的单一原因。 | D，pp. 72–75；N，PDF pp. 19–21 |
```

**Replacement**

```text
| 1808-05-30 | 兰开夏最低工资争议引发织工集会。Royton 同日落款传单以反战与合宪行动回应争议。 | Navickas 2009, pp. 187–189；HO 42/95 f.375 |
| 1809 | 毛呢保护法规废除与霍伯里圈地并行：行业法权和土地使用权同时承受压力，但不是可以互换的单一原因。 | D，pp. 72–75；N，PDF pp. 19–21 |
```

### P2-05 补入 1842 年拔塞跨地区节点

8 月 11 日斯托克波特有 Reid & Reid 的地方研究。Peel 的第 40 章可为西约克郡另加注记，军民对峙、组织形态与政治诉求均须注明所在地区。

[timeline/events_ledger.jsonl:36](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:36>)

**Target**

```text
{"id": "TL-1849-01-01-shirley", "date_ns": "1849-01-01", "date_os": null, "precision": "year", "level": 1, "era": "E04", "title": "夏洛蒂勃朗特出版雪莉", "summary": "小说塑造父权同情与进步叙事，成为后世卢德接受史的重要中介；不作为1812年逐日事实的独立档案。", "actors": [], "cards": ["CON-luddism", "CON-technological-determinism"], "debates": [], "sources": ["reading-notes/RN-jones-2006-against-technology.md — 第五章，原书pp. 142–155"]}
```

**Replacement**

```text
{"id":"TL-1842-08-11-stockport-plug-drawing","date_ns":"1842-08-11","date_os":null,"precision":"day","level":1,"era":"E03","title":"1842 年拔塞停工进入斯托克波特","summary":"斯托克波特棉纺厂遭跨镇拔塞和停工压力，工资与宪章诉求发生分歧。Peel 第40章可供比较同月西约克郡的地方动员。","actors":[],"cards":["LOC-lancashire","LOC-west-riding","CON-machine-breaking"],"debates":["DEB-luddism-economic-vs-political"],"sources":["historiography/claims/CLM-reid-1979-plug-drawing-tactical-evolution.md","sources/primary/peel_1880_risings_of_the_luddites/ch50_chapter_xl_the_plug_riots.md#L56-L130"]}
{"id": "TL-1849-01-01-shirley", "date_ns": "1849-01-01", "date_os": null, "precision": "year", "level": 1, "era": "E04", "title": "夏洛蒂勃朗特出版雪莉", "summary": "小说塑造父权同情与进步叙事，成为后世卢德接受史的重要中介；不作为1812年逐日事实的独立档案。", "actors": [], "cards": ["CON-luddism", "CON-technological-determinism"], "debates": [], "sources": ["reading-notes/RN-jones-2006-against-technology.md — 第五章，原书pp. 142–155"]}
```

[timeline/L1_milestones/L1_1750_2030_milestones.md:34](<C:/Users/lsaax/.t3/projects/luddite/timeline/L1_milestones/L1_1750_2030_milestones.md:34>)

**Target**

```text
## E04｜1849–1960：卢德记忆、机器纪律与自动化
```

**Replacement**

```text
1842-08-11，跨镇拔塞停工进入斯托克波特。Reid & Reid 分析当地工资与宪章诉求的分歧。Peel 第 40 章提供同月西约克郡的地方对照。

## E04｜1849–1960：卢德记忆、机器纪律与自动化
```

### P2-06 补入 1960 年码头机械化与现代化协议

美国劳工统计局材料记签署日为 1960-10-18。协议变化与 1958–1967 赔偿件数应各留自身分母和时间窗。[BLS 1715 号公报](https://fraser.stlouisfed.org/title/improving-productivity-labor-management-approaches-4747/fulltext) [最高法院案情](https://www.govinfo.gov/content/pkg/USREPORTS-390/pdf/USREPORTS-390-261.pdf)

[timeline/events_ledger.jsonl:38](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:38>)

**Target**

```text
{"id": "TL-1960-01-01-ilo-office", "date_ns": "1960-01-01", "date_os": null, "precision": "year", "level": 2, "era": "E04", "title": "国际劳工组织报告办公室机器劳损", "summary": "白领抱怨机器操作造成肌肉疲劳与背痛，为办公室技术劳动史节点；不将所有白领抱怨等同于自称新卢德。", "actors": [], "cards": ["CON-deskilling-labor-process"], "debates": [], "sources": ["reading-notes/RN-mueller-2021-breaking-things-at-work.md — ch10#L58，转引ILO 1960报告"]}
```

**Replacement**

```text
{"id": "TL-1960-01-01-ilo-office", "date_ns": "1960-01-01", "date_os": null, "precision": "year", "level": 2, "era": "E04", "title": "国际劳工组织报告办公室机器劳损", "summary": "白领抱怨机器操作造成肌肉疲劳与背痛，为办公室技术劳动史节点；不将所有白领抱怨等同于自称新卢德。", "actors": [], "cards": ["CON-deskilling-labor-process"], "debates": [], "sources": ["reading-notes/RN-mueller-2021-breaking-things-at-work.md — ch10#L58，转引ILO 1960报告"]}
{"id":"TL-1960-10-18-ilwu-pma-mm","date_ns":"1960-10-18","date_os":null,"precision":"day","level":1,"era":"E04","title":"美国西海岸 ILWU 与 PMA 签订 M&M 协议","summary":"工会与雇主以放宽机械化工作规则换取对既有注册劳动力的保障和分享部分节省。长期工伤和用工分层另按独立资料核查。","actors":[],"cards":["CON-deskilling-labor-process"],"debates":["DEB-automation-productivity-bandwagon"],"sources":["https://fraser.stlouisfed.org/title/improving-productivity-labor-management-approaches-4747/fulltext — BLS Bulletin 1715","https://www.govinfo.gov/content/pkg/USREPORTS-390/pdf/USREPORTS-390-261.pdf — 390 U.S. 261, pp. 264–266"]}
```

[timeline/L1_milestones/L1_1750_2030_milestones.md:40](<C:/Users/lsaax/.t3/projects/luddite/timeline/L1_milestones/L1_1750_2030_milestones.md:40>)

**Target**

```text
## E05｜1961–2005：史学重估、反文化与新卢德自我命名
```

**Replacement**

```text
1960-10-18，ILWU 与太平洋海事协会签订机械化与现代化协议，放宽技术采用限制并为现有注册工人安排就业、收入与退休保障。协议后的劳动需求、现场控制与安全后果各有不同证据。

## E05｜1961–2005：史学重估、反文化与新卢德自我命名
```

### P2-07 补正霍斯福尔台账死亡日期与 L1 的范围

L2 和修订后 Rawfolds 卡已保留 4 月 30 日死亡。L1 与台账目前只有 28 日受袭和概括性文句。可沿用同一事件 ID 补足死亡时点，避免把事件重复计数。

[timeline/events_ledger.jsonl:24](<C:/Users/lsaax/.t3/projects/luddite/timeline/events_ledger.jsonl:24>)

**Target**

```text
此为受袭日，不据简写推定当日死亡。
```

**Replacement**

```text
4月28日为受袭日。上院秘密委员会报告记其4月30日伤重去世。
```

[timeline/L1_milestones/L1_1750_2030_milestones.md:22](<C:/Users/lsaax/.t3/projects/luddite/timeline/L1_milestones/L1_1750_2030_milestones.md:22>)

**Target**

```text
1812-04-09—1812-04-28 | 霍伯里攻厂、Rawfolds失败与Horsfall枪击；27日Ottiwells夜袭和28日枪击分列。
```

**Replacement**

```text
1812-04-09—1812-04-30 | 霍伯里攻厂，Rawfolds 11日夜至12日凌晨攻厂失败，27日Ottiwells夜袭另列。Horsfall于28日遭枪击、30日伤重去世。
```

### P2-08 Paul Thompson 机构头衔可精确至荣休职务

斯特灵大学把他列为荣休教授，履历列斯克莱德大学组织分析教授及更早爱丁堡大学职务。[斯特灵大学人员档案](https://www.stir.ac.uk/people/257502)

[historiography/scholars/SCH-thompson-paul.md:12](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-thompson-paul.md:12>)

**Target**

```text
曾任教于思克莱德大学与斯特灵大学
```

**Replacement**

```text
曾任思克莱德大学组织分析教授，现为斯特灵大学荣休教授
```

### P2-09 全经济工资表核查出处缺脚注 43

表 2 的 1770–1833 四组增幅可从论文的脚注逐一定位。该来源补上后，读者不必在棉纺段落里找全经济的对照值。

[data/DATA-01-luddism-wages-and-automation-series.md:35](<C:/Users/lsaax/.t3/projects/luddite/data/DATA-01-luddism-wages-and-automation-series.md:35>)

**Target**

```text
札记 `RN-acemoglu-johnson-2024-ricardo-thompson.md`
```

**Replacement**

```text
全经济四组涨幅另见 `ch09_学术脚注部分_footnotes.md#L188-L194`；札记 `RN-acemoglu-johnson-2024-ricardo-thompson.md`
```

## B4 回归金丝雀建议

- **TNA 题签与档案原件**。HO 42/119 f.135 应保留公告 1812-01-25、推得事发 1812-01-23、5 台含 4＋1 的关系。HO 40/1/1 part 2 f.6 属剪绒设备证词。HO 40/1/1 f.108 是作者身份未明的辩护传单，四倍是传单声称的雇佣量。
- **历史时间窗与统计分母**。Rawfolds 仅计一次，时点为 11 日夜至 12 日凌晨。Horsfall 在 28 日遭枪击、30 日死亡。Tilly 的 8,088＝东南四郡散年 1,204＋大不列颠七年 6,884，5/4,484 属 1831–1834 年公开目录。表 5 农业 17% 到 1910 年，工业 55% 到 1890 年。
- **码头协议和职业安全**。1956 工会管辖权主张、1960-10-18 合同及 1960–1970 工时序列各有证据。92.3% 匹配 1958–1967 雇主报告赔偿案件数，错误注入应覆盖工伤率、每人风险及“协议造成”三种越界。
- **租金消散模型与出版版**。检验累积分布函数方向、51.87%（41.79%＋约 10.08 个百分点）、基准 TFP +0.304% 与观测列 +35%、20%／50% 为敏感性参数。NBER 2024/2025 与 2026 年 QJE 定稿分别保留页码。
- **跨期类比的来源界限**。1842 年 Stalybridge 停工扩至逾 5,000 人与 8 月 7 日 Mottram Moor 集会 8,000–10,000 人不可互换。Merchant 的未来佣金压力与已观测工资、Donovan 的歧视性人力资本排除与技术抵抗者需分别断言。
