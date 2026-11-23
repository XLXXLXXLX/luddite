# AUD-004 · Wave 10A–10F 主张卡与阅读笔记交叉审计

范围是 14 篇阅读笔记和 28 张原子主张卡。唯一允许写入的文件是本报告。下面的 Target / Replacement 没有写回 `reading-notes/`、`historiography/`、`glossary/` 或 `benchmarks/`。

| 严重级别 | 缺陷数 | 涉及文件数 | 替换片段数 |
| :--- | ---: | ---: | ---: |
| P0 | 5 | 6 | 6 |
| P1 | 3 | 5 | 5 |
| P2 | 3 | 5 | 5 |
| 合计（文件去重） | 11 | 13 | 16 |

同一处口径在两份笔记里各写一遍时，按一项缺陷计，替换片段按文件计。16 条 Target 均按 UTF-8 读入、统一换行后，在各自目标文件中精确出现 1 次；对应 Replacement 在该文件中出现 0 次。本报告不改 `B4-01`–`B4-13`。

已对上原文、因而不单列的口径：

- 博斯特德第 3 章：1801 年普查城镇人口是 84,025，近郊 Ardwick、Chorlton Row、Hulme 另加约 4,000；下一个十年曼彻斯特及近郊再增近 20,000。阅读笔记第 66 行已写作“84,025（加近郊 4,000）”，不要按下面的 P0-01 去改它。
- 爱德华兹第 7 章：1926 年福特雇有一万名黑人工人，占底特律黑人产业劳动力的 90% 以上。主张卡第 36 行已经带上这个分母。同章另一处 90% 是“汽车在制造前已被订购”，与黑人劳动力无关。
- 巴贝奇制针反事实：原文写 “three times and three quarters” 与 46.14 便士。阅读笔记第 113 行和原则卡的证据条已经并写措辞与表内比 46.14/12.8732 ≈ 3.58。只改校准段把 3.75 说成“精确倍数”的那一句。斯托克波特 65 厂、手织 2,800→800（减少 2,000）、动力织机人员 657→3,059、整经 98→388、合计 3,555→4,247 与表一致。
- 贝利伤亡表的 46 与 2 这组人数本身成立；`source_tier` 仍是 B，不升为档案级一手。
- 28 张卡的 `debate` 都落在现有五个 `DEB-*` 之内，`source_tier` 为 A，巴贝奇与尤尔为 S，贝利为 B。上列 14 个 `SCH-*` 文件都在。

未逐行复核、因此既不记通过也不记缺陷：祖博夫、伍德科克、胡斯、鲁尔的正文；琼斯 2021 的平台规模与工资句；爱德华兹分割市场的百分比；蒙哥马利表 1 的罢工份额；格雷“4% 时薪超过 7.25 美元”与 Hara 等 CHI 2018 注；温纳梦游症章的页锚；博内尔表 1–23 与表 28–41 的散点；尤尔铁人与穿经机段落（上轮对过 £12,000、六十余厂、30–40 万锭和 50 先令降至 6 先令，本轮未再打开）。博内尔 PDF 页与书页相差 23 的判断来自上轮对印刷页眉的抽查；当时脚本里的失配多是表内数字，本轮没有重跑。

## P0

### P0-01 把 1801 年城镇人口 84,025 焊进“含近郊 8.8 万”

`ch05`：1801 年普查“it had tripled to 84,025, with another 4,000 in the suburbs”。84,025 是城镇数，近郊约 4,000 是加项，两者相加才约 8.8 万。1811 年前的“再增近 2 万”与“nearly 20,000”一致，不要改。

[historiography/claims/CLM-bohstedt-1983-community-politics-vs-moral-economy.md:43](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-bohstedt-1983-community-politics-vs-moral-economy.md:43>)

**Target**

```text
1801 年 84,025（含近郊 8.8 万）
```

**Replacement**

```text
1801 年普查城镇 84,025，另加近郊 Ardwick、Chorlton Row 与 Hulme 约 4,000（城镇加近郊约 8.8 万，84,025 本身不含这 4,000）
```

### P0-02 福特 1926 年“1 万人/占 90% 以上”丢掉了底特律黑人产业劳动力

中译第 7 章：到 1926 年，福特已经雇用一万名黑人工人，占底特律黑人产业劳动力的 90% 以上。斜线把 90% 读成这一万人在福特内部的份额。

[reading-notes/RN-edwards-1979-contested-terrain.md:68](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-edwards-1979-contested-terrain.md:68>)

**Target**

```text
并大规模招募底特律黑人至 1926 年达 1 万人/占 90% 以上、乃至残障者与少年
```

**Replacement**

```text
并大规模招募底特律黑人，至 1926 年雇有一万名黑人工人、占底特律黑人产业劳动力的 90% 以上（不是占福特工人的 90%；同章另一处 90% 是汽车在制造前已被订购），乃至残障者与少年
```

### P0-03 皮尤“约 2,000 万”被写成劳动年龄人口的 8%，并且当成按需任务整体

注 2（Aaron Smith, Pew 2016）：2016 年 8% 的美国成年人；Kidscount 普查成年人口 249,747,123，约 2.5 亿的 8% 为 2,000 万；误差 2.4 个百分点，保守下界 5.6% 约 1,400 万。在线任务单独约 5%，网约车约 2%。这 8% 还包含购物配送、清洁洗衣和其他任务。引言 `#L110-L127` 只写“roughly 20 million U.S. adults”。结语另写“8 percent of U.S. working-age adults”以及“12 out of every 100 working-age Americans”，与注 2 的分母和百分比都不一致。幽灵工作卡只写“约 2,000 万美国成年人”，没有这句括号，不要改。

[reading-notes/RN-gray-suri-2019-ghost-work.md:64](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-gray-suri-2019-ghost-work.md:64>)

**Target**

```text
估约 **2,000 万**美国成年人（约 8% 劳动年龄人口）参与按需任务（`#L110-L127`）
```

**Replacement**

```text
在注 2 中按 2016 年美国成年人口 249,747,123 的 8% 折成约 **2,000 万**人（分母是全体成年人，不是劳动年龄人口；误差 2.4 个百分点，保守下界 5.6% 约 1,400 万；8% 含在线任务、网约车、购物配送、清洁洗衣等，在线任务单独约 5%，网约车约 2%）。书中结语把同一估计写成“劳动年龄成年人的 8%”，并称每 100 名劳动年龄者中约 12 人，与注 2 的分母和百分比都不一致。`#L110-L127` 的正文只写约 2,000 万美国成年人
```

### P0-04 莫斯科金属业 44% 与 10% 被写成和彼得堡全行业入会率同一口径

表 24 是彼得堡金属业全行业：会员 8,718，工人 67,240，合计 13%。50 人及以下入会率 15%，只占会员 3%、只占工人 3%。51–200 人为 21%，201–500 人为 22%，501–1,000 人为 15%（占会员 19%）。千人以上厂入会率 10%，会员 4,159，占会员 48%，工人占 62%。中厂合计约三分之一会员。表 25 注写明莫斯科只调查 4,725 名会员中的 1,703 人，分布在已有会员的 42 家厂、共 8,650 名工人，全市金属工约 33,000；比率只相对这些已有会员的企业。11–50 人厂 44%（20 厂、635 名工人、282 名会员），101–200 人厂 32%，501–3,000 人厂 10%（3 厂、4,030 名工人、412 名会员）。后一档含 501–999，不是千人巨厂。

[reading-notes/RN-bonnell-1983-roots-of-rebellion.md:105](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-bonnell-1983-roots-of-rebellion.md:105>)

**Target**

```text
在彼得堡金属业，50 人以下小厂入会率（15%）与 51–500 人中厂（21–22%）显著高于千人巨厂（10%）；在莫斯科金属业，11–50 人小厂入会率高达 **44%**、101–200 人厂 **32%**，而 501–3,000 人大厂仅 **10%**
```

**Replacement**

```text
在彼得堡金属业（Table 24，全行业口径：会员 8,718 / 工人 67,240 = 13%），50 人以下小厂入会率 15%，但只占会员 3%、只占工人 3%；51–200 人厂 21%、201–500 人厂 22%（中厂合计约三分之一会员）；501–1,000 人厂入会率 15%、占会员 19%；千人以上厂入会率 10%，却占会员 4,159/8,718 ≈ 48%、占工人 62%。莫斯科金属业的 44% 与 10% 不是同一口径（Table 25 注）：1906 年 12 月调查 4,725 名会员中的 1,703 人，分布在已有会员的 42 家厂、共 8,650 名工人（全市金属工约 33,000）。比率只相对这些已有会员的企业，不是全行业。11–50 人厂 44%（20 厂、635 名工人、282 名会员），101–200 人厂 32%，501–3,000 人厂 10%（3 厂、4,030 名工人、412 名会员；该档含 501–999，不是千人巨厂）
```

[historiography/claims/CLM-bonnell-1983-roots-artisan-factory-union-pioneers.md:40](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-bonnell-1983-roots-artisan-factory-union-pioneers.md:40>)

**Target**

```text
彼得堡金属业 50 人以下小厂入会率（15%）与 51–500 人中厂（21–22%）全面领先千人巨厂（10%）；莫斯科金属业 11–50 人小厂入会率高达 **44%**，501–3,000 人大厂仅 **10%**
```

**Replacement**

```text
彼得堡金属业（Table 24，全行业）50 人以下小厂入会率 15%，但只占会员约 3%、只占工人约 3%；51–500 人中厂入会率 21–22%；千人以上厂入会率 10%，却提供近一半会员（4,159/8,718 ≈ 48%）和 62% 的工人。莫斯科 11–50 人厂的 **44%** 与 501–3,000 人厂的 **10%** 只统计已有会员的企业（Table 25：1,703/4,725 名会员，42 厂、8,650 名工人，全市约 33,000 名金属工），不能与彼得堡的全行业比率并成同一分母；501–3,000 这一档含 501–999，不是千人巨厂
```

### P0-05 1913 年“3/4 回归老会员”写成了全体回归者的份额

书页 395–396（PDF 418–419）：1913 年 6 月 1 日约 1,800 名会员，其中约 600 名是前工会会员。8 月下旬名义会员 5,600。若 6–8 月每月至少有 186 名前会员重新入会，名册上约有 1,158 人，约 21%。再假设他们的到会比例与全体同为五分之二，会场内约 463 人，而且“可能更高”。孟什维克整张名单得 100–150 票。博内尔写的是在场的前工会会员中“perhaps as many as three out of four”。注 14：《新工人报》称董事选票并未实点，具体数字或属任意，同时承认布尔什维克居多数；《列宁格勒工人史》记孟什维克名单 200 票。阅读笔记和工匠卡还保留“到场/当场”，放到 P1，不要用这一条去改它们。

[historiography/claims/CLM-bonnell-1983-roots-autocracy-trade-unionism-to-radicalism.md:42](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-bonnell-1983-roots-autocracy-trade-unionism-to-radicalism.md:42>)

**Target**

```text
使彼得堡金属工会 3/4 回归老会员以及莫斯科/彼得堡裁缝
```

**Replacement**

```text
使彼得堡金属工会里、按两组假设估出的约 463 名在场前会员中或许多达约 3/4（1913 年 6 月 1 日约 1,800 名会员中约 600 名为前会员；若 6–8 月每月至少回流 186 人，则 8 月 25 日名册约 1,158 名前会员，约占当时名义会员 5,600 人的 21%；再假设到会比例与全体同为五分之二，会场内约 463 人，且原文写“可能更高”。这 3/4 只覆盖该到场估计，不是全体回归老会员。孟什维克整张名单 100–150 票；注 14 称董事选票可能并未实点、具体数字或属任意，《列宁格勒工人史》作 200 票），以及莫斯科/彼得堡裁缝
```

## P1

### P1-01 463 人与“高达 3/4”被写成到场人数的下限和普查结果

分母与 P0-05 相同。这两处保留了“到场/当场”，但把叠了两层的反事实（每月 186 人，再取五分之二）写成“至少约 463 人”，并丢掉注 14。100–150 票是整张孟什维克名单。若有新会员也投了这张名单，在场老会员里投布尔什维克的比例还会更高，所以“多达约 3/4”是相对 100–150 的下限一侧，不是点清的份额。

[reading-notes/RN-bonnell-1983-roots-of-rebellion.md:122](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-bonnell-1983-roots-of-rebellion.md:122>)

**Target**

```text
老工会回归的资深会员至少约 463 人到场，而孟什维克全盘仅得 100–150 票——意味着**高达 3/4 的资深老工会会员已倒戈投给布尔什维克**
```

**Replacement**

```text
若 1913 年 6–8 月每月至少有 186 名前会员回流，则名册上约 1,158 人（约占当时 5,600 名名义会员的 21%）；再假设到会比例与全体同为五分之二，会场内约 463 名前会员（原文写“可能更高”，不是清点人数）。孟什维克整张名单仅得 100–150 票。据此，**在场的前工会会员中或许多达约 3/4 投了布尔什维克**（不是全体回归者；若有新会员也投孟什维克，老会员份额还会更高。注 14：《新工人报》称董事选票并未实点、具体数字或属任意；《列宁格勒工人史》记 200 票）
```

[historiography/claims/CLM-bonnell-1983-roots-artisan-factory-union-pioneers.md:43](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-bonnell-1983-roots-artisan-factory-union-pioneers.md:43>)

**Target**

```text
推算出当场约 463 名老工会回归会员中，孟什维克总票数仅 100–150 票——即**多达约 3/4 的资深老会员投向了布尔什维克**
```

**Replacement**

```text
在“每月至少回流 186 人、到会五分之二”的假设下估计当场约 463 名前会员（不是清点人数；原文写可能更高），而孟什维克整张名单仅 100–150 票——即**在场前会员中或许多达约 3/4 投向了布尔什维克**（不是全体回归者的 3/4；注 14 称选票可能并未实点，《列宁格勒工人史》作 200 票）
```

### P1-02 “年均逾 3%”与“累计 104%”被写成同一个实测年率

1867 年：每周 11 班 × 每班 3 炉 × 每炉 450 磅 = 14,850 磅。约 35 年后：11 × 5 × 550 = 30,250 磅。30,250/14,850 − 1 = 103.7%，原文括注 “a 104 percent improvement”。复合年率 (30,250/14,850)^(1/35) − 1 = 2.05%。线性摊分 103.7/35 = 2.96%。下一段才写 “more than three percent annually”。两个数字都在蒙哥马利正文里，知识库没有另造一个 3%；缺陷是把它们收成一次测量。104% 不要改。抽印里的 “remarkable 1994 survey” 是 1904 年调查的排印错误，笔记已写 1904，不要改回 1994。

[reading-notes/RN-montgomery-1979-workers-control-in-america.md:56](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-montgomery-1979-workers-control-in-america.md:56>)

**Target**

```text
**证明限产定额并未阻断技术进步（35 年间生产率年均增长逾 3%、累计增 104%）**
```

**Replacement**

```text
**证明限产定额并未阻断技术进步（11 班 × 3 炉 × 450 磅 = 每周 14,850 磅，35 年后 11 × 5 × 550 = 30,250 磅，累计约 104%。35 年复合年率约 2.05%，线性摊分约 2.96%。蒙哥马利把 “a 104 percent improvement” 与 “more than three percent annually” 写在相邻句里，二者不能同时是这组炉次的实测年率）**
```

[historiography/claims/CLM-montgomery-1979-workers-control-and-stint-ethic.md:38](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-montgomery-1979-workers-control-and-stint-ethic.md:38>)

**Target**

```text
**35 年间劳动生产率仍年均提升逾 3%、累计增幅达 104%**
```

**Replacement**

```text
**炉次由每周 14,850 磅升至 30,250 磅，累计约 104%（复合年率约 2.05%，线性约 2.96%）。蒙哥马利另写年均逾 3%，与这组炉次的复合年率不是同一个数**
```

### P1-03 校准段把巴贝奇的“三又四分之三倍”说成表内精确倍数

`§238`（EPUB 印成 338）：若全部工序都付给日薪 6 先令的漂洗工，工时相同也要付 46.14 便士，约 3 先令 10 便士，“three times and three quarters as much”。46.14/12.8732 = 3.58，不是 3.75。3.75 保留为他的措辞。同卡证据条和阅读笔记已经分开这两层。词条 `glossary/CONCEPT_GENEALOGY_INDEX.md` 第 103 行和 `SCH-babbage-charles` 第 19、22 行仍把 3.75 写成原典锚点；两处不在这 14 篇笔记和 28 张卡里，本报告不给替换块。

[historiography/claims/CLM-babbage-1832-babbage-principle-skill-cheapening.md:51](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-babbage-1832-babbage-principle-skill-cheapening.md:51>)

**Target**

```text
原典精确倍数为 **3.75 倍**（非中译概述之“增加一倍以上”）
```

**Replacement**

```text
原典措辞是 **“三又四分之三倍”（three times and three quarters）**，表内算术比 46.14/12.8732 ≈ **3.58 倍**（3.75 是巴贝奇的说法，不是表内比值；非中译概述之“增加一倍以上”）
```

## P2

### P2-01 斯托克波特减少的 2,000 人被写成男手织工

`§412`：“the two thousand persons thrown out of work are not exactly of the same class”。手织需要体力；看管动力织机的是妇女以及 15–17 岁的男女青年。原文没有说这 2,000 人全是男子。减少 2,000 这个数保留。

[historiography/claims/CLM-babbage-1832-machinery-discipline-and-combinations.md:47](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-babbage-1832-machinery-discipline-and-combinations.md:47>)

**Target**

```text
被逐出的 2,000 名男手织工与新雇的 15–17 岁青年男女及妇女并非同一群体
```

**Replacement**

```text
减少的 2,000 名从业者与新雇者并非同一群体：手织需要体力，看管动力织机的是妇女以及 15–17 岁的男女青年（原文是 “two thousand persons”，并未写明这 2,000 人全是男工）
```

### P2-02 基尔比被放进“当局/雇主/旁观者”

表头是 Others。死者是雇主 William Horsfall，以及 1814 年 Basford 被误击的针织工邻居 William Kilby。原文称 Kilby 为 “innocent bystander”，并写明他本人是 framework-knitter。46 = 35 名处决 + 11 名袭击中被击毙，这组人数不改。两处括号里已经点出他是针织工，要收的是前面的三项斜线。

[reading-notes/RN-bailey-1998-luddite-rebellion.md:70](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-bailey-1998-luddite-rebellion.md:70>)

**Target**

```text
当局/雇主/旁观者方面仅死 **2 人**（William Horsfall 与 1814 年 Basford 误杀的针织工邻居 William Kilby
```

**Replacement**

```text
对方仅死 **2 人**（表头为 Others：雇主 William Horsfall，以及 1814 年 Basford 被误击的针织工邻居 William Kilby；Kilby 不是当局或雇主
```

[historiography/claims/CLM-bailey-1998-regional-luddism-repression-and-legacy.md:46](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-bailey-1998-regional-luddism-repression-and-legacy.md:46>)

**Target**

```text
当局/雇主/旁观者方面仅死 **2 人**（William Horsfall 与 1814 Basford 误杀的针织工 William Kilby）
```

**Replacement**

```text
对方仅死 **2 人**（表头为 Others：雇主 William Horsfall，以及 1814 年 Basford 被误击的针织工 William Kilby；Kilby 不是当局或雇主）
```

### P2-03 灵活性实验的两个小时档被收成同一种工作

`ch05`：实验对象是 MTurk 工人。前一周做 11–30 小时 ghost work 的人愿以每小时 0.98 美元换时间自主；前一周做 30 小时以上 MTurk work 的人把灵活度估在每小时 2.37 美元。两个美元数都对，原文对两个小时档用了不同标签。

[reading-notes/RN-gray-suri-2019-ghost-work.md:88](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-gray-suri-2019-ghost-work.md:88>)

**Target**

```text
周干 11–30 小时者愿放弃 **$0.98/小时**换取自主排班，周干 **>30 小时**的核心依赖者愿放弃 **$2.37/小时**
```

**Replacement**

```text
前一周做 11–30 小时 ghost work 者愿放弃 **$0.98/小时**换取时间自主，前一周做 **>30 小时** MTurk work 者对灵活度的估价是 **$2.37/小时**（实验对象都是 MTurk 工人；两个小时档的工种标签原文并不相同）
```

[historiography/claims/CLM-gray-suri-2019-algorithmic-cruelty-and-worker-networks.md:34](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-gray-suri-2019-algorithmic-cruelty-and-worker-networks.md:34>)

**Target**

```text
周做 11–30 小时者愿放弃 **$0.98/小时**换取时间自主，周做 **>30 小时**的重度依赖者愿放弃 **$2.37/小时**
```

**Replacement**

```text
前一周做 11–30 小时 ghost work 者愿放弃 **$0.98/小时**换取时间自主，前一周做 **>30 小时** MTurk work 者估价为 **$2.37/小时**（原文对两个小时档用了不同工种标签）
```

## B4 金丝雀建议

下列六条供写入 `benchmarks/suites/b4_domain_canaries.jsonl`，`origin` 用 `audit_regression:AUD-004`。本审计不改该文件，也不删除 `B4-01`–`B4-13`。`B4-11` 管的是 1902 年莫斯科成衣业 1,823/53,397 约 3%，不要拿它去拦金属业的 44%。

1. 曼彻斯特 1801 年人口：禁止 “84,025” 与 “含近郊 8.8 万” 或 “含近郊” 同窗。同段必须能见到近郊另加约 4,000。不要改阅读笔记里已经写对的“加近郊 4,000”，也不要改“再增近 2 万”。
2. 莫斯科金属业表 25：`44%` 若与金属业、11–50 人同窗，同段必须有“已有会员的企业”，或同时出现 1,703/4,725 与 8,650。禁止把这个 44% 写成和彼得堡全行业 15% 相同的分母。501–3,000 人档不要称作千人巨厂。
3. 1913 年 8 月 25 日彼得堡金属工会选举：“3/4”必须与“到场”或“在场”同窗，且不得读成全体回归老会员的 3/4。463 必须留在“五分之二”的假设下，同段要能见到选票可能并未实点。
4. 福特 1926 年：`1 万` 与 `90%` 同窗时，同段必须有“底特律黑人产业”。禁止 “1 万人/占 90%” 不带这个分母。不要碰“汽车在制造前已被订购”的那一个 90%。
5. 皮尤 2016：`2,000 万` 的分母是美国成年人。禁止 “8% 劳动年龄人口”。同段要能区分在线任务约 5% 与含网约车、配送、家务的 8%，并保留保守下界约 1,400 万。
6. 搅铁限产：禁止把“逾 3%”和“104%”写成同一个复合年率，除非同句有 30,250/14,850 以及约 2.05% 的复合年率。104% 本身保留。不要把 1904 年调查改成抽印里的 1994。
