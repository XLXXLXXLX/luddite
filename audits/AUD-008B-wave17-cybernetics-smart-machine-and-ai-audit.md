# AUD-008B · Wave 17 控制论、智能机器民族志、全球技术批判与 AI 专著异源审计

审计方为 OpenAI 模型家族。按委托说明，被审文件由 Gemini 模型家族撰写。覆盖 Slice B 的 2 张实体卡、11 张论断卡、11 张学者卡、5 张争鸣卡、11 份对应札记以及数表、概念系谱和台账中的指定条目。

| 严重级别 | 缺陷数 | 涉及文件数 | 替换片段数 |
| :--- | ---: | ---: | ---: |
| P0 | 22 | 23 | 75 |
| P1 | 16 | 17 | 47 |
| P2 | 1 | 1 | 3 |
| 合计（文件去重） | 39 | 28 | 125 |

按本地文件物理换行定位 60 段英法文直引，保留 EPUB 章段标识并复核 Zuboff 的 PDF 页与印刷页对应关系。引文对照忽略抽取导致的折行断词、页眉、独立注号及等价引号字形。原资料为电子版时沿用相应章段位置。档案事实以 Noble 所录原信片段和注释为据。其正文没有交代 Reuther 的直接复信，1955 年决议与来信的关系属 Noble 的历史判断。

125 条 Target 在原文件及模拟执行时各精确命中一次。两张实体卡和十一张学者卡的摘要模拟后为 95–125 个非空白字符，上限 150。台账 185 条均经 json.loads 解析，事件 ID 序列一致。五张争鸣卡正文 T2 总长度均未增加。使用仓库原生编译器在内存中复算 B2-01，52,200 → 52,200 字符，上限 53,500。

## P0

### P0-01 旧 Mill 章节锚点失效

表 14 的算例跨 Ashley 版第 94–95 页。重切后的第 27 行起算，第 34 行给出 1,500 夸脱及总资本利润率 25%。

`data/DATA-01-luddism-wages-and-automation-series.md`，第 283 行

**Target**

```text
ch02_introduction.md#L2721-L2728
```

**Replacement**

```text
ch04_book1_ch06_circulating_and_fixed_capital.md#L27-L34
```

### P0-02 Bender 与 Hanna 引文缺失起始行

Ch. 5 的 We can’t 在第 332 行末，余句在第 333 行。按物理换行计数，其他四条直引原有锚点无需迁移。

`historiography/claims/CLM-bender-hanna-2025-training-data-theft-and-science-hype.md`，第 41 行

**Target**

```text
#L333]
```

**Replacement**

```text
#L332-L333]
```

### P0-03 维纳引文改写与通信事实合并

Noble ch08#L155 将维纳话语拆为两段，中间是 Noble 的叙述。ch08#L188 只有 Alger 被明确写为到访。ch08#L190 区分无雇员工厂预期与十至二十年内出现危局的推测，ch08#L196 将是否压制构想留给 Reuther。ch24#L1444 确认 1949-08-13。

`cards/people/PER-wiener-norbert.md`，第 60 行

**Target**

```text
There is one quality more important than 'know-how' and we cannot accuse the U.S. of any undue amount of it. This is 'know-what,' by which we determine not only how to accomplish our purposes, but what our purposes are to be.
```

**Replacement**

```text
there is one quality more important than 'know-how' and we cannot accuse the U.S. of any undue amount of it. This is 'know-what,' […] by which we determine not only how to accomplish our purposes, but what our purposes are to be.
```

`cards/people/PER-wiener-norbert.md`，第 64 行

**Target**

```text
Wiener proposed to Reuther that 'you show a sufficient interest in the very pressing menace of the large-scale replacement of labor by machine, on the level not of energy, but of judgment, to be willing to formulate a policy towards this problem.' ... Or, 'it may be, on the other hand, that you think the complete suppression of these ideas is in order.'
```

**Replacement**

```text
you show a sufficient interest in the very pressing menace of the large-scale replacement of labor by machine, on the level not of energy, but of judgment, to be willing to formulate a policy towards this problem. […] it may be, on the other hand, that you think the complete suppression of these ideas is in order.
```

`historiography/claims/CLM-noble-1984-wiener-cybernetics-and-reuther-warning.md`，第 42 行

**Target**

```text
GE 斯克内克塔迪与林恩两厂工程师先后登门向维纳请教伺服机构与工业控制，均遭无条件拒绝。
```

**Replacement**

```text
GE 斯克内克塔迪的 Philip Alger 到访请教伺服机构并邀讲，林恩的 Edward Lynch 随后另行邀讲，维纳均拒绝。
```

`historiography/claims/CLM-noble-1984-wiener-cybernetics-and-reuther-warning.md`，第 42 行

**Target**

```text
将在 **10–20 年内**造就“无雇员工厂”，在
```

**Replacement**

```text
会催生“无雇员工厂”，估计 **10–20 年内**会出现就业危局，并警告机器将在
```

`cards/people/PER-wiener-norbert.md`，第 26 行

**Target**

```text
将在 **10–20 年内**催生“无雇员工厂（factory without employees）”，在
```

**Replacement**

```text
会催生“无雇员工厂（factory without employees）”；他推测 **10–20 年内**将出现就业危局，并警告机器将在
```

`timeline/events_ledger.jsonl`，第 100 行

**Target**

```text
将在10–20年内催生“无雇员工厂”，在“判断力而非体力层面”
```

**Replacement**

```text
会催生“无雇员工厂”，估计10–20年内会出现就业危局，并警告机器将在“判断力而非体力层面”
```

`reading-notes/RN-noble-1984-cybernetics-and-wiener-deep-breakdown.md`，第 76 行

**Target**

```text
将在 **10 至 20 年内**催生“无雇员工厂（factory without employees）”并在既有工业体制下制造灾难性失业
```

**Replacement**

```text
将催生“无雇员工厂（factory without employees）”，并估计现行工业体制下 **10 至 20 年内**将出现就业危局
```

`timeline/events_ledger.jsonl`，第 100 行

**Target**

```text
维纳愿无偿协助工会抢占技术先机乃至“彻底压制这些构想”
```

**Replacement**

```text
维纳请Reuther考虑工会是否应推动劳工受益的技术政策，或寻求压制构想，并承诺无偿支持其决定
```

### P0-04 两处办公室的部门人数等同于女性受访样本

Zuboff ch05#L141–154 的 65 是该办公室福利分析师岗位总人数，年轻女性居多。ch05#L182–193 的约 70 人合计过户助理与录入员，中年女性居多。这两个数是部门构成，并非完成访谈的人数。

`historiography/claims/CLM-zuboff-1988-clerical-abstraction-and-cost-of-boredom.md`，第 32 行

**Target**

```text
65 名年轻女福利分析师
```

**Replacement**

```text
65 名福利分析师，以年轻女性为主
```

`historiography/claims/CLM-zuboff-1988-clerical-abstraction-and-cost-of-boredom.md`，第 32 行

**Target**

```text
约 70 名中年女性过户助理及录入员
```

**Replacement**

```text
约 70 名过户助理及录入员，以中年女性为主
```

`cards/theories/THE-automate-vs-informate.md`，第 65 行

**Target**

```text
65 名女性牙科理赔分析师
```

**Replacement**

```text
65 名牙科理赔分析师，以年轻女性为主
```

`cards/theories/THE-automate-vs-informate.md`，第 66 行

**Target**

```text
约 70 名中年女性过户助理
```

**Replacement**

```text
约 70 名过户助理及录入员，以中年女性为主
```

`data/DATA-01-luddism-wages-and-automation-series.md`，第 347 行

**Target**

```text
**`65` 名**女性福利分析师
```

**Replacement**

```text
**`65` 名**福利分析师，以年轻女性为主
```

`data/DATA-01-luddism-wages-and-automation-series.md`，第 347 行

**Target**

```text
约 **`70` 名**中年女性过户助理
```

**Replacement**

```text
约 **`70` 名**过户助理及录入员，以中年女性为主
```

`data/DATA-01-luddism-wages-and-automation-series.md`，第 347 行

**Target**

```text
系单企业后台部门追踪样本
```

**Replacement**

```text
为各自后台部门的人员规模
```

`historiography/debates/DEB-automation-productivity-bandwagon.md`，第 165 行

**Target**

```text
65 名女理赔员生产率
```

**Replacement**

```text
65 名理赔员所在部门生产率
```

`historiography/debates/DEB-automation-productivity-bandwagon.md`，第 165 行

**Target**

```text
70 名女过户员减员近
```

**Replacement**

```text
约 70 名过户助理和录入员所在部门减员近
```

### P0-05 105% 是生产率增幅

Zuboff ch05#L442–453 明写 productivity，未给出该期间总产或案件量增长 105% 的独立数字。

`timeline/events_ledger.jsonl`，第 122 行

**Target**

```text
Consolidated Underwriters两年增产105%的牙科理赔中心
```

**Replacement**

```text
Consolidated Underwriters两年生产率提高105%的牙科理赔中心
```

### P0-06 Jarrige 法语引文漏掉末尾标点所在行

EPUB 的注号拆出一行，句末点号及部分内层引号落在下一行。Riesel 段的原文引语在问句后还有下半句，应明示节引。

`historiography/claims/CLM-jarrige-2016-colonial-and-gendered-global-machine-refusals.md`，第 45 行

**Target**

```text
> « Il arrive aussi que des femmes défendent leur droit au travail contre l’invasion des machines : en septembre 1831, des ouvrières découpeuses de châles se rassemblent et sèment le désordre dans le quartier du Sentier à Paris. Elles « crièrent à la porte d’une fabrique, s’indignant qu’on voulût faire, à l’aide d’une mécanique, ce qui, de temps immémorial, était l’office des femmes ». » `[Ch. 2, EPUB: text/part0008.html, sources/monographs/jarrige_2016_technocritiques_fr/ch13_chapitre_2.md#L184-L185]`
```

**Replacement**

```text
> « Il arrive aussi que des femmes défendent leur droit au travail contre l’invasion des machines : en septembre 1831, des ouvrières découpeuses de châles se rassemblent et sèment le désordre dans le quartier du Sentier à Paris. Elles « crièrent à la porte d’une fabrique, s’indignant qu’on voulût faire, à l’aide d’une mécanique, ce qui, de temps immémorial, était l’office des femmes ». » `[Ch. 2, EPUB: text/part0008.html, sources/monographs/jarrige_2016_technocritiques_fr/ch13_chapitre_2.md#L184-L186]`
```

`historiography/claims/CLM-jarrige-2016-colonial-and-gendered-global-machine-refusals.md`，第 49 行

**Target**

```text
> « À l’inverse, « la machine, dangereuse, fige les postes de travail, en régularise l’intensité et nécessite souvent un travailleur “standard” capable de tenir le rythme ». » `[Ch. 2, EPUB: text/part0008.html, sources/monographs/jarrige_2016_technocritiques_fr/ch13_chapitre_2.md#L337-L338]`
```

**Replacement**

```text
> « À l’inverse, « la machine, dangereuse, fige les postes de travail, en régularise l’intensité et nécessite souvent un travailleur “standard” capable de tenir le rythme ». » `[Ch. 2, EPUB: text/part0008.html, sources/monographs/jarrige_2016_technocritiques_fr/ch13_chapitre_2.md#L337-L339]`
```

`historiography/claims/CLM-jarrige-2016-colonial-and-gendered-global-machine-refusals.md`，第 53 行

**Target**

```text
> « Cette anecdote révèle à quel point les « techniques du corps » propres au maniement de la brouette sont étrangères aux paysans égyptiens, et combien « l’objet technique ne porte pas en lui l’usage qui en est fait, encore moins les gestes qui lui sont associés ». » `[Ch. 7, EPUB: text/part0014.html, sources/monographs/jarrige_2016_technocritiques_fr/ch18_chapitre_7.md#L86-L87]`
```

**Replacement**

```text
> « Cette anecdote révèle à quel point les « techniques du corps » propres au maniement de la brouette sont étrangères aux paysans égyptiens, et combien « l’objet technique ne porte pas en lui l’usage qui en est fait, encore moins les gestes qui lui sont associés ». » `[Ch. 7, EPUB: text/part0014.html, sources/monographs/jarrige_2016_technocritiques_fr/ch18_chapitre_7.md#L86-L88]`
```

`historiography/claims/CLM-jarrige-2016-colonial-and-gendered-global-machine-refusals.md`，第 57 行

**Target**

```text
> « À Usak, dans l’ouest du pays, une vaste émeute populaire, largement composée de femmes, éclate en 1908 contre le nouveau matériel, qui remet en cause la répartition traditionnelle des rôles sexués. » `[Ch. 7, EPUB: text/part0014.html, sources/monographs/jarrige_2016_technocritiques_fr/ch18_chapitre_7.md#L212-L213]`
```

**Replacement**

```text
> « À Usak, dans l’ouest du pays, une vaste émeute populaire, largement composée de femmes, éclate en 1908 contre le nouveau matériel, qui remet en cause la répartition traditionnelle des rôles sexués. » `[Ch. 7, EPUB: text/part0014.html, sources/monographs/jarrige_2016_technocritiques_fr/ch18_chapitre_7.md#L212-L215]`
```

`historiography/claims/CLM-jarrige-2016-colonial-and-gendered-global-machine-refusals.md`，第 61 行

**Target**

```text
> « Il s’élève d’ailleurs contre ceux qui l’accusent de vouloir « détruire toutes les machines » : « Mon objectif n’est pas de détruire la machine mais de lui imposer des limites », c’est-à-dire d’en contrôler les usages pour qu’elle n’affecte ni les environnements naturels, ni la situation des plus pauvres. » `[Ch. 7, EPUB: text/part0014.html, sources/monographs/jarrige_2016_technocritiques_fr/ch18_chapitre_7.md#L327-L328]`
```

**Replacement**

```text
> « Il s’élève d’ailleurs contre ceux qui l’accusent de vouloir « détruire toutes les machines » : « Mon objectif n’est pas de détruire la machine mais de lui imposer des limites », c’est-à-dire d’en contrôler les usages pour qu’elle n’affecte ni les environnements naturels, ni la situation des plus pauvres. » `[Ch. 7, EPUB: text/part0014.html, sources/monographs/jarrige_2016_technocritiques_fr/ch18_chapitre_7.md#L327-L329]`
```

`historiography/claims/CLM-jarrige-2016-interwar-rationalization-and-postwar-technocritique.md`，第 46 行

**Target**

```text
> « Dans ses Thèses sur la philosophie de l’histoire, publiées en 1940, il conteste les illusions du monde ouvrier à l’égard de la technologie : « Rien ne fut plus corrupteur pour le mouvement ouvrier allemand que la conviction de nager dans le sens du courant. Il tint le développement technique pour la pente du courant, le sens où il croyait nager. » » `[Ch. 8, on Walter Benjamin, EPUB: text/part0015.html, sources/monographs/jarrige_2016_technocritiques_fr/ch19_chapitre_8.md#L199-L202]`
```

**Replacement**

```text
> « Dans ses Thèses sur la philosophie de l’histoire, publiées en 1940, il conteste les illusions du monde ouvrier à l’égard de la technologie : « Rien ne fut plus corrupteur pour le mouvement ouvrier allemand que la conviction de nager dans le sens du courant. Il tint le développement technique pour la pente du courant, le sens où il croyait nager. » » `[Ch. 8, on Walter Benjamin, EPUB: text/part0015.html, sources/monographs/jarrige_2016_technocritiques_fr/ch19_chapitre_8.md#L199-L203]`
```

`historiography/claims/CLM-jarrige-2016-interwar-rationalization-and-postwar-technocritique.md`，第 62 行

**Target**

```text
Lors du procès d’Agen, après la destruction de maïs transgéniques en 1998, René Riesel réinscrit d’ailleurs son action dans la tradition des ouvriers brisant des machines au début du XIXe siècle : « Ils
```

**Replacement**

```text
Ils
```

`historiography/claims/CLM-jarrige-2016-interwar-rationalization-and-postwar-technocritique.md`，第 62 行

**Target**

```text
Où est la différence ? » »
```

**Replacement**

```text
Où est la différence ? […] »
```

`historiography/claims/CLM-jarrige-2016-interwar-rationalization-and-postwar-technocritique.md`，第 64 行

**Target**

```text
在 1998 年捣毁转基因玉米后的阿让审判中，勒内·里塞尔特意把自己的行动重新纳入 19 世纪初工人捣毁机器的传统之中：‘他们
```

**Replacement**

```text
‘他们
```

### P0-07 法国 OGM 抗争的时间窗和人数口径错接

Jarrige ch24#L272–279 区分 1997 年首次割除、1998 年玉米事件、1999–2010 年约 160 项试验被毁、2005 年约 5,000 人表示愿意参与违法行动。

`historiography/claims/CLM-jarrige-2016-interwar-rationalization-and-postwar-technocritique.md`，第 43 行

**Target**

```text
**1997–2010 年法国农民与 5,000 名志愿割草者捣毁约 160 块转基因（OGM）试验田**（1998 年阿让审判中 René Riesel 明确将其衔接 19 世纪里昂丝织工毁机）
```

**Replacement**

```text
法国 **1999–2010 年约 160 项转基因田间试验被毁**，2005 年约 5,000 人表示愿意参与违法行动。René Riesel 在就 1998 年玉米事件举行的阿让审判中援引 19 世纪初工人毁机
```

`historiography/debates/DEB-luddism-to-neo-luddism-continuity.md`，第 103 行

**Target**

```text
1998 阿让审判 René Riesel 以里昂丝织工自况
```

**Replacement**

```text
阿让审判中 René Riesel 援引毁机工人
```

### P0-08 电子书文件、阅读器与电子废物预测混为一谈

Jarrige ch23#L205–216 的高排放比较紧接 liseuses，边界包含设备制造和回收及文件存储。7,400 万吨写作预测，与书中 2009 年约 4,000 万吨估计属于不同证据。

`historiography/claims/CLM-jarrige-2016-interwar-rationalization-and-postwar-technocritique.md`，第 40 行

**Target**

```text
电子书全周期碳排 **240 kg**（纸书仅 **1 kg**）、全球电子垃圾逼近 **7,400 万吨**并向亚非倾倒
```

**Replacement**

```text
Jarrige 转引的电子阅读器及文件存储估算为 **240 kg CO₂**（纸书每册约 **1 kg CO₂**）；2009 年全球电子垃圾约 **4,000 万吨**，另有 **7,400 万吨**预测，书中并记录欧美电子垃圾出口至亚非
```

### P0-09 恩格斯停顿的产出分母与世纪口径错写

Frey ch11#L38 用 output per worker。ch17#L43 中 the 1900s 指整个二十世纪，且作者明确说最大幅降发生在后半世纪。

`data/DATA-01-luddism-wages-and-automation-series.md`，第 348 行

**Target**

```text
英国人均产出 **`+46%`**
```

**Replacement**

```text
英国每名劳动者产出 **`+46%`**
```

`historiography/scholars/SCH-frey-carl.md`，第 20 行

**Target**

```text
人均产出 +46%
```

**Replacement**

```text
每名劳动者产出 +46%
```

`reading-notes/RN-frey-2019-technology-trap-deep-breakdown.md`，第 58 行

**Target**

```text
英国人均产出增长 **46%**
```

**Replacement**

```text
英国每名劳动者产出增长 **46%**
```

`reading-notes/RN-frey-2019-technology-trap-deep-breakdown.md`，第 135 行

**Target**

```text
人均产出 **+46%**
```

**Replacement**

```text
每名劳动者产出 **+46%**
```

`historiography/claims/CLM-frey-2019-electrification-enabling-wave-vs-computer-reversal.md`，第 27 行

**Target**

```text
1900 年代计算真实成本
```

**Replacement**

```text
20 世纪计算真实成本
```

`reading-notes/RN-frey-2019-technology-trap-deep-breakdown.md`，第 102 行

**Target**

```text
1900 年代计算真实成本
```

**Replacement**

```text
20 世纪计算真实成本
```

### P0-10 哈布斯堡政体时代错置

Frey ch08#L136 原文将弗朗茨一世称为奥匈皇帝，属原书误称。奥地利帝国于 1804 年建立，奥匈二元君主国始于 1867 年。相关例证的 1802 年仍属其神圣罗马皇帝在位期。[奥地利国家档案馆](https://www.oesta.gv.at/dam/jcr%3A7f315a30-b0d6-435f-bfe4-4d7763399c4f/Nachlese-Themenarchiv-90-Jahre-Republik.pdf)

`historiography/claims/CLM-frey-2019-guild-political-equilibrium-vs-british-fiscal-state.md`，第 24 行

**Target**

```text
奥匈皇帝弗朗茨一世
```

**Replacement**

```text
时任神圣罗马皇帝弗朗茨二世（1804 年起兼称奥地利皇帝弗朗茨一世）
```

`historiography/scholars/SCH-frey-carl.md`，第 20 行

**Target**

```text
（罗马、奥匈、沙俄、清代公所、1789 法国）
```

**Replacement**

```text
（罗马、哈布斯堡领地、沙俄、清代公所、1789 法国）
```

### P0-11 英国作者协会的 26% 与 37% 都是插画师分母

Bender & Hanna ch07#L76–80 把两比例写成全部受访职业的结果，原调查分别为插画师 26% 和 37%，译者 36% 和 43%。失去部分工作或委托不能写成失业。[Society of Authors 调查](https://societyofauthors.org/2024/04/11/soa-survey-reveals-a-third-of-translators-and-quarter-of-illustrators-losing-work-to-ai/)

`historiography/claims/CLM-bender-hanna-2025-training-data-theft-and-science-hype.md`，第 26 行

**Target**

```text
英国作者协会（Society of Authors）调查显示 **26%** 作家、译者与插画师因生成式 AI 失活，**37%** 收入下滑
```

**Replacement**

```text
英国作者协会（Society of Authors）原调查显示，受访插画师中 **26%** 报告因生成式 AI 失去工作机会，**37%** 报告工作收入下降；受访译者的相应比例为 **36%** 和 **43%**
```

`reading-notes/RN-bender-narayanan-2024-2025-remaining-chapters-breakdown.md`，第 39 行

**Target**

```text
**26%** 的作家、译者与插画师因生成式 AI 失去工作，**37%** 收入下降
```

**Replacement**

```text
受访插画师 **26%** 报告因生成式 AI 失去工作机会、**37%** 报告收入下降；受访译者相应为 **36%** 与 **43%**，以协会原调查为准
```

`reading-notes/RN-bender-narayanan-2024-2025-remaining-chapters-breakdown.md`，第 102 行

**Target**

```text
**26%** 创作者失活、**37%** 减收
```

**Replacement**

```text
受访插画师 **26%** 报告失去工作机会、**37%** 报告减收
```

`data/DATA-01-luddism-wages-and-automation-series.md`，第 349 行

**Target**

```text
英国作者协会 **`26%`** 创作者失活、**`37%`** 减收
```

**Replacement**

```text
英国作者协会受访插画师 **`26%`** 报告失去工作机会、**`37%`** 报告减收（译者分别为 `36%` 与 `43%`）
```

`data/DATA-01-luddism-wages-and-automation-series.md`，第 349 行

**Target**

```text
英国作者协会比例限受访创作者样本
```

**Replacement**

```text
英国作者协会比例按受访职业分别统计
```

`historiography/debates/DEB-luddism-to-neo-luddism-continuity.md`，第 104 行

**Target**

```text
英国作者协会 `26%` 失活/`37%` 减收
```

**Replacement**

```text
英国作者协会受访插画师 `26%` 失去工作机会/`37%` 减收
```

### P0-12 科研复现审计的纳入分母被写成全部抽样论文

Gundersen 与 Kjensmo（2018）表 1 和结果段显示，AAAI、IJCAI 四届共抽取 400 篇，325 篇实证论文进入文档变量分析。指标均值约 20%–30%，没有逐篇重跑。书中 ch10#L184–188 将全过程压缩为 400 篇，并把均值表述成多数论文表现。[原研究](https://cdn.aaai.org/ojs/11503/11503-13-15031-1-2-20201228.pdf)

`historiography/claims/CLM-narayanan-kapoor-2024-content-moderation-limits-and-hype-pipeline.md`，第 30 行

**Target**

```text
Gundersen & Kjensmo（2018）审查 400 篇顶会 AI 论文发现 **0 篇**完全满足可复现标准
```

**Replacement**

```text
Gundersen & Kjensmo（2018）从 AAAI、IJCAI 抽取 400 篇，其中 325 篇实证论文进入文档审查，**无一篇**记录全部复现所需变量
```

`reading-notes/RN-bender-narayanan-2024-2025-remaining-chapters-breakdown.md`，第 91 行

**Target**

```text
Gundersen & Kjensmo（2018）审查 400 篇顶会论文发现**无一篇**完全满足可复现标准（多数仅达 20%–30%）
```

**Replacement**

```text
Gundersen & Kjensmo（2018）从 AAAI、IJCAI 抽取 400 篇，纳入 325 篇实证论文，无一记录全部复现所需变量，各文档指标均值约 20%–30%
```

`reading-notes/RN-bender-narayanan-2024-2025-remaining-chapters-breakdown.md`，第 104 行

**Target**

```text
400 篇顶会 AI 论文 **0 篇**全达复现标准
```

**Replacement**

```text
抽取 400 篇，纳入 325 篇实证论文，无一记录全部复现所需变量
```

`data/DATA-01-luddism-wages-and-automation-series.md`，第 349 行

**Target**

```text
审 **`400`** 篇顶会 AI 论文 **`0` 篇**完全满足可复现标准（多数仅 `20%–30%`）
```

**Replacement**

```text
自 AAAI、IJCAI 抽 **`400`** 篇，纳入 **`325`** 篇实证研究，无一记录全部复现所需变量（各文档指标均值约 `20%–30%`）
```

`data/DATA-01-luddism-wages-and-automation-series.md`，第 349 行

**Target**

```text
`400` 篇顶会论文复现审计系 `2018` 年前机器学习文献基准
```

**Replacement**

```text
复现文档审计样本来自 `2013–2016` 年间四届 AAAI、IJCAI
```

`historiography/debates/DEB-automation-productivity-bandwagon.md`，第 166 行

**Target**

```text
Gundersen & Kjensmo 审 `400` 篇顶会 AI 论文 `0` 篇全可复现
```

**Replacement**

```text
Gundersen & Kjensmo 抽 `400` 篇，纳入 `325` 篇实证论文，无一记录全部复现变量
```

### P0-13 Epic 的 0.63 是 AUROC

Narayanan 与 Kapoor ch10#L23–26 将指标定义为对一对有、无败血症患者的风险排序能力。密歇根大学回顾性队列报告住院全程 AUROC 0.63（95% CI 0.62–0.64）。[独立验证论文](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/2781307)

`historiography/claims/CLM-narayanan-kapoor-2024-content-moderation-limits-and-hype-pipeline.md`，第 29 行

**Target**

```text
自称准确率 **76%–83%**
```

**Replacement**

```text
自报 AUROC **0.76–0.83**
```

`historiography/claims/CLM-narayanan-kapoor-2024-content-moderation-limits-and-hype-pipeline.md`，第 29 行

**Target**

```text
揭穿其真实相对准确率仅 **63%**（略胜抛硬币）
```

**Replacement**

```text
得到住院全程 AUROC **0.63**（95% CI 0.62–0.64）
```

`data/DATA-01-luddism-wages-and-automation-series.md`，第 349 行

**Target**

```text
Epic 败血症模型自称 `76%–83%` vs 密歇根大学独立评估 **`63%`**
```

**Replacement**

```text
Epic 败血症模型自报 AUROC `0.76–0.83`，密歇根大学独立评估住院全程 AUROC **`0.63`**
```

`historiography/debates/DEB-automation-productivity-bandwagon.md`，第 166 行

**Target**

```text
Epic 败血症模型独立准确率仅 `63%`
```

**Replacement**

```text
Epic 败血症模型独立验证 AUROC `0.63`
```

`reading-notes/RN-bender-narayanan-2024-2025-remaining-chapters-breakdown.md`，第 105 行

**Target**

```text
Epic 自称准确率 **76%–83%**，独立评估仅 **63%**
```

**Replacement**

```text
Epic 自报 AUROC **0.76–0.83**，独立评估住院全程 AUROC **0.63**
```

### P0-14 TSA SPOT 整体支出被写成购买算法及零效度

Crawford ch17#L267–269 区分 Ekman 出售测谎技巧和 TSA 开展项目。GAO 将约 9 亿美元列为自 2007 财年部署以来的项目累计支出，并指出证据不足以支持指标效度。94 项是原行为指标清单。Crawford 未列明确反恐成效。[GAO-14-159](https://www.gao.gov/products/gao-14-159)

`historiography/claims/CLM-crawford-2021-training-data-capture-and-ekman-affect-myth.md`，第 31 行

**Target**

```text
Ekman 卖给 TSA 的机场微表情反恐项目 **SPOT** 耗资 **9 亿美元**，经 GAO 审计无任何明确科学效度且助长种族定性
```

**Replacement**

```text
TSA 在 **SPOT** 行为观察项目中采用了 Ekman 出售的测谎技巧；GAO 2013 年报告称自 2007 财年部署以来项目约支出 **9 亿美元**，当时证据不足以支持其指标效度，Crawford 并指出其种族定性风险
```

`data/DATA-01-luddism-wages-and-automation-series.md`，第 349 行

**Target**

```text
美 TSA SPOT（`94` 项指标）耗资 **`$9` 亿**经 GAO 审计无科学效度与反恐战果
```

**Replacement**

```text
美 TSA SPOT 初版按行为指标筛查（`94` 项）；GAO 2013 年报告称自 2007 财年部署以来累计约 **`$9` 亿**，证据不足以支持其指标效度
```

`historiography/debates/DEB-automation-productivity-bandwagon.md`，第 166 行

**Target**

```text
`$9` 亿零效度 TSA SPOT
```

**Replacement**

```text
TSA SPOT（累计约 `$9` 亿，效度证据不足）
```

`reading-notes/RN-crawford-2021-atlas-of-ai-deep-breakdown.md`，第 66 行

**Target**

```text
经美国政府问责局（GAO）与民权组织审计**无任何明确科学效度与反恐战果**
```

**Replacement**

```text
GAO 2013 年报告称当时证据不足以支持行为指标的效度；Crawford 记述未见明确反恐成效
```

### P0-15 Crawford 转述将 1965 年智利争议与阿连德时期叠合

ch17#L109–123 引 Ekman 回忆，讨论 1965 年会面及经费，随后把 Hough 的经费动机关联到智利。1965 年 Project Camelot 争议已有当年外交电报，阿连德 1970 年才当选。保留回忆的归属及时间界线。[1965 年外交电报](https://history.state.gov/historicaldocuments/frus1964-68v31/d279) · [国务院史料索引](https://history.state.gov/historicaldocuments/frus1969-76v21/sources)

`historiography/claims/CLM-crawford-2021-training-data-capture-and-ekman-affect-myth.md`，第 30 行

**Target**

```text
1965 年美国防部 ARPA 官员 Lee Hough 因智利秘密项目遭参议员 Frank Church 质询，急于转移经费而亲自替毫无跨文化经验的 Ekman 撰写申请书，批出约 **100 万美元**（折合今逾 800 万美元）资助其巴布亚新几内亚 Fore 族研究
```

**Replacement**

```text
Ekman 于 1965 年会见美国国防部 ARPA 官员 Lee Hough。据 Ekman 回忆，Hough 代拟申请，ARPA 资助约 **100 万美元**（Crawford 以写作时币值折为逾 800 万美元），支持其跨文化表情研究。Crawford 将资助动机与智利争议相联系，其对阿连德政府的时间描述需要独立佐证
```

`reading-notes/RN-crawford-2021-atlas-of-ai.md`，第 83 行

**Target**

```text
（用以规避美国参议院对智利反阿连德秘密经费调查）
```

**Replacement**

```text
（Crawford 将经费动机与智利争议相联系，1965 年会面早于阿连德执政）
```

### P0-16 Tilly 的早期调查覆盖地域被写成单一农业口径

Tilly ch11#L42–46 把 Colquhoun 数放在农业及其他第一产业的分类下，并明确数据来自其调查估计。

`historiography/debates/DEB-rural-vs-industrial-luddism.md`，第 80 行

**Target**

```text
1815 年联合王国农业无地雇工达 `3,154,142` 人
```

**Replacement**

```text
据 Colquhoun 估计，拿破仑战争末期联合王国农业及其他第一产业的劳工为 `3,154,142` 人
```

### P0-17 Tilly 的集会分母误作全英事件普查

Tilly ch15#L295 的五起以目录里的 4,484 起 CG 为分母。原书 ch10 对报刊选源与十人门槛有明确限制。目录样本不能改写为全英所有事件。

`historiography/debates/DEB-rural-vs-industrial-luddism.md`，第 49 行

**Target**

```text
1831–1834 全英 4,484 起 CGs 仅 5 起毁机（0.11%）
```

**Replacement**

```text
1831–1834 目录中 4,484 起 CGs 仅 5 起涉毁机
```

### P0-18 造纸厂操作工的学历口径

Zuboff ch03#L1388–1390 描述完成一或两年大学学习，并未给出取得学位的人数。

`historiography/claims/CLM-zuboff-1988-pulp-mills-action-centered-to-intellective-skill.md`，第 40 行

**Target**

```text
近半具 1–2 年大学学历
```

**Replacement**

```text
近半完成一至两年的大学学习
```

`data/DATA-01-luddism-wages-and-automation-series.md`，第 347 行

**Target**

```text
近半具 `1–2` 年大学学历
```

**Replacement**

```text
近半完成 `1–2` 年大学学习
```

### P0-19 CalGang 婴儿记录被并入 23% 抽样口径

Crawford ch13#L256 将抽检数百条记录中 23% 缺入库依据的计算，与库中发现 42 名婴儿分开。此处不能把第二项说成第一项的子集。

`data/DATA-01-luddism-wages-and-automation-series.md`，第 349 行

**Target**

```text
CalGang 审计 `23%` 无依据（含 `42` 名婴儿）
```

**Replacement**

```text
CalGang 被抽检的数百条记录中 `23%` 缺入库依据；库中另发现 `42` 名婴儿
```

### P0-20 Frey 高中毕业率锚点未覆盖统计

ch15_8 第 231 行是技能供求。第 233 行才给 1910 年 9% 与 1935 年 40%。

`data/DATA-01-luddism-wages-and-automation-series.md`，第 348 行

**Target**

```text
`ch15_8#L90, L231`
```

**Replacement**

```text
`ch15_8#L90, L231-L233`
```

### P0-21 两次 Cedar Bluff 事故被串为同一因果链

Zuboff ch03#L475–487 是两段叙述。停电取消报警的案例中操作工没看读数，水槽耗空致泵损坏；另一次是消化工段溢流，操作工相信正常读数。

`cards/theories/THE-automate-vs-informate.md`，第 26 行

**Target**

```text
Cedar Bluff 曾因停电屏蔽报警与盲信电脑读数导致锅炉给水泵干烧与储罐溢流
```

**Replacement**

```text
Cedar Bluff 曾在停电后未收到报警，水槽耗空导致给水泵损坏；另一次，操作工相信正常读数而未发现储罐溢流
```

`historiography/claims/CLM-zuboff-1988-pulp-mills-action-centered-to-intellective-skill.md`，第 38 行

**Target**

```text
发生因停电屏蔽报警导致锅炉给水泵干烧报废、储罐溢流而操作工坚信“电脑显示液位正常”的真实事故
```

**Replacement**

```text
记录了两次事故：一次停电后报警取消，操作工未看读数，水槽耗空导致给水泵损坏；另一次消化工段储罐溢流，操作工仍相信电脑显示的正常液位
```

### P0-22 Frey 电气化与危险职业数据未明示计量分母

Frey ch13#L48 的 80% 是工厂机械动力由电机提供的份额；世纪初的原文是蒸汽和水力超过 95%。ch15#L90 的 63.1% 和 9.0% 是工作人口中从事体力要求高且危险的职业者所占比重。

`historiography/claims/CLM-frey-2019-electrification-enabling-wave-vs-computer-reversal.md`，第 23 行

**Target**

```text
工厂电力机械驱动占比从 1900 年不足 5% 飙升至 1929 年 **80%**
```

**Replacement**

```text
美国工厂机械动力在 20 世纪初逾 95% 来自蒸汽和水力，1929 年已有 **80%** 由电动机提供
```

`historiography/claims/CLM-frey-2019-electrification-enabling-wave-vs-computer-reversal.md`，第 25 行

**Target**

```text
1870–1970 年美国高危重体劳占比自
```

**Replacement**

```text
1870–1970 年美国就业人口中从事体力要求高且危险职业的比例自
```

`data/DATA-01-luddism-wages-and-automation-series.md`，第 348 行

**Target**

```text
美国工厂电力驱动 `1900` `<5%` → **`1929` `80%`**；高强度危险体劳占比
```

**Replacement**

```text
美国工厂机械动力在 20 世纪初逾 `95%` 来自蒸汽和水力，**`1929` 年 `80%`** 来自电动机；从事体力要求高且危险职业者占就业人口之比
```

`historiography/debates/DEB-automation-productivity-bandwagon.md`，第 166 行

**Target**

```text
`1929` 美国工厂电力驱动 `80%`、重危体劳 `63.1%→9.0%`
```

**Replacement**

```text
`1929` 年美国工厂电机提供机械动力的 `80%`、高危重体力职业就业份额 `63.1%→9.0%`
```

## P1

### P1-01 私人来信备选方案被写成公开倡议

Noble ch08#L188–197 记为私人致函。ch18#L307–310 分别记载 Noble 对维纳遭视作古怪的概括，以及编辑对 Parsons 可能被读者视为发疯的警告。两例的证据形式不同。

`cards/people/PER-wiener-norbert.md`，第 35 行

**Target**

```text
公开提出不排除“彻底压制”失控自动化构想而遭主流污名为“古怪/发疯”
```

**Replacement**

```text
私下请 Reuther 考虑是否压制自动化构想，据 Noble 记述遭视为古怪
```

`historiography/claims/CLM-noble-1984-wiener-cybernetics-and-reuther-warning.md`，第 43 行

**Target**

```text
无论是维纳提出“压制构想”还是数控先驱 John Parsons 呼吁暂停技术开发，均被主流界打为“古怪”或“发疯”
```

**Replacement**

```text
Noble 将维纳被视为古怪与数控先驱 John Parsons 呼吁暂停技术开发后被编辑警告可能被读者视为发疯并置
```

`historiography/debates/DEB-luddism-to-neo-luddism-continuity.md`，第 102 行

**Target**

```text
愿无偿助工会抢占技术先机乃至“彻底压制这些构想”；连维纳与数控先驱 John Parsons 呼吁暂停都被进步意识形态贴上“古怪/发疯”污名
```

**Replacement**

```text
请 Reuther 考虑工会应争取技术主动权还是压制构想，并承诺无偿支持；Noble 将维纳被视为古怪与 Parsons 呼吁暂停后被编辑警告可能遭读者视为发疯并置
```

### P1-02 Cedar Bluff 夜班曲线从经理判断升级为实证

Zuboff ch09#L937–969 是战略经理画出的技能分布示意及访谈评价。没有显示日夜班比较的测量设计、样本或显著性检验。

`historiography/claims/CLM-zuboff-1988-concentric-authority-vs-hierarchical-defense.md`，第 37 行

**Target**

```text
Cedar Bluff 战略经理亲手绘制的三条智力掌握度曲线证实，**夜班无经理在场时操作工的智力技能水平显著高于日班**
```

**Replacement**

```text
Cedar Bluff 战略经理用三条曲线示意现状与未来需求，并判断夜班经理缺席时操作工更能运用和发展智力技能
```

`cards/theories/THE-automate-vs-informate.md`，第 28 行

**Target**

```text
Cedar Bluff 战略经理曲线证实夜班无经理在场时工人智力水平高于日班
```

**Replacement**

```text
Cedar Bluff 战略经理判断夜班经理缺席时工人更能发挥智力技能
```

`cards/theories/THE-automate-vs-informate.md`，第 64 行

**Target**

```text
夜班智力技能曲线高于日班
```

**Replacement**

```text
经理认为夜班工人更能发挥智力技能
```

`data/DATA-01-luddism-wages-and-automation-series.md`，第 347 行

**Target**

```text
战略经理绘制之智力技能分布曲线证实**夜班（经理缺席）显著高于日班**
```

**Replacement**

```text
战略经理用曲线示意其判断：夜班经理缺席时，工人更能发挥智力技能
```

`historiography/debates/DEB-automation-productivity-bandwagon.md`，第 165 行

**Target**

```text
夜班智力曲线高于日班
```

**Replacement**

```text
经理判断夜班更利于发挥智力技能
```

`glossary/CONCEPT_GENEALOGY_INDEX.md`，第 189 行

**Target**

```text
忽视屏幕数据 / 夜班智力优势 / 900 吨不作为怠工
```

**Replacement**

```text
忽视屏幕数据 / 900 吨不作为怠工
```

### P1-03 把主题相似写成维纳到 Zuboff 的思想传承

两书支持对照判断力与学习条件。引用的 Zuboff 论断未建立承接维纳的思想史链条。

`cards/theories/THE-automate-vs-informate.md`，第 39 行

**Target**

```text
| `intellectual-predecessor` | 1949 对照 1988 | 承接维纳对机器侵入“判断力层面”与封闭控制排斥人类反馈的预警，并将其展开为工厂与办公室民族志解剖 |
```

**Replacement**

```text
| `conceptual-bridge` | 1949 对照 1988 | 可与维纳的判断力替代预警对读：Zuboff 以工厂与办公室民族志追踪自动化后判断力与学习条件的变化 |
```

### P1-04 乌沙克参与构成与法国大镰刀局部案例被扩大

Jarrige ch18#L212–214 写乌沙克暴动参与者多为女性。ch13#L285–289 将约 1890 年前镰刀并存限定在 Foix，且大镰刀 1840 年已引入。

`historiography/claims/CLM-jarrige-2016-colonial-and-gendered-global-machine-refusals.md`，第 38 行

**Target**

```text
主要由女性发动的大规模暴动
```

**Replacement**

```text
参与者多为女性的大规模暴动
```

`historiography/debates/DEB-luddite-ideology-and-rhetoric.md`，第 89 行

**Target**

```text
女性主导反机械地毯厂暴动
```

**Replacement**

```text
女性占多的反机械地毯设备暴动
```

`reading-notes/RN-jarrige-2016-technocritiques-deep-breakdown.md`，第 98 行

**Target**

```text
女性主导反机械地毯厂大暴动
```

**Replacement**

```text
反机械地毯设备暴动（参与者多为女性）
```

`historiography/claims/CLM-jarrige-2016-colonial-and-gendered-global-machine-refusals.md`，第 34 行

**Target**

```text
法国农民拒用效率高两三倍的大镰刀（*faux*）直至 1890 年代，是因为大镰刀剃净麦茬剥夺了贫家妇女的拾穗权
```

**Replacement**

```text
法国富瓦一带约到 1890 年仍保留小镰收割，大镰刀（*faux*）1840 年即已传入；小镰收割有助于维持贫穷妇女的拾穗机会
```

`historiography/debates/DEB-rural-vs-industrial-luddism.md`，第 82 行

**Target**

```text
法国农民拒用大镰刀（*faux*）直至 1890s 以保全贫妇拾穗
```

**Replacement**

```text
法国富瓦一带约到 1890 年仍用小镰，涉及贫穷妇女的拾穗机会
```

`historiography/debates/DEB-rural-vs-industrial-luddism.md`，第 82 行

**Target**

```text
固定岗位、只容标准化壮劳力
```

**Replacement**

```text
固定岗位、往往需能跟上节奏的工人
```

### P1-05 内容审核的机制与证据被写成全称判断

Narayanan 与 Kapoor ch09#L309–324 记录公开投诉及其验证限制。L425–431 讨论用户仍能识别暗语而审核模型难以识别的场合。审核型 AI 政策缺陷、生成式 AI 的事实约束及预测型 AI 的验证问题分别讨论。

`historiography/claims/CLM-narayanan-kapoor-2024-content-moderation-limits-and-hype-pipeline.md`，第 25 行

**Target**

```text
发现数以万计自动封号且申诉无门导致生计毁灭的投诉
```

**Replacement**

```text
在部分企业看到数以万计关于难以申诉的账号停用公开投诉，其中有投诉称停用影响生计，研究团队未能逐一核实
```

`historiography/claims/CLM-narayanan-kapoor-2024-content-moderation-limits-and-hype-pipeline.md`，第 25 行

**Target**

```text
**以互动率为目标的推荐算法永远压倒审核算法**
```

**Replacement**

```text
**依赖互动行为的推荐算法仍可放大审核模型漏过的内容**
```

`historiography/debates/DEB-automation-productivity-bandwagon.md`，第 166 行

**Target**

```text
社媒推荐算法结构性压倒审核算法
```

**Replacement**

```text
社媒推荐算法可放大审核漏过的内容
```

`historiography/claims/CLM-narayanan-kapoor-2024-content-moderation-limits-and-hype-pipeline.md`，第 27 行

**Target**

```text
逾 **90%** 美国程序员用 AI 辅助编码
```

**Replacement**

```text
所引一项调查中，逾 **90%** 美国程序员受访者报告用 AI 辅助工作
```

### P1-06 材料预测的子集复核被推广到全部发现

Bender 与 Hanna ch07#L373–380 讨论经细查的一部分候选结构。GNoME 论文以计算稳定性分别报告约 220 万结构（相对原数据库）和约 38.1 万新结构（更新后的凸包）。材料学复核考察新颖性、可信性与用途，相关判断需保留抽样范围与具名归属。[GNoME 原论文](https://doi.org/10.1038/s41586-023-06735-9) · [Cheetham 与 Seshadri](https://doi.org/10.1021/acs.chemmater.4c00643)

`historiography/debates/DEB-automation-productivity-bandwagon.md`，第 166 行

**Target**

```text
DeepMind 新晶体遭材料学家证伪
```

**Replacement**

```text
材料学家复核 DeepMind 部分晶体候选并质疑其用途
```

`reading-notes/RN-bender-narayanan-2024-2025-remaining-chapters-breakdown.md`，第 103 行

**Target**

```text
材料学家核查 DeepMind 候选晶体不实用
```

**Replacement**

```text
材料学家复核 DeepMind 的部分候选晶体，质疑其用途
```

`historiography/claims/CLM-bender-hanna-2025-training-data-theft-and-science-hype.md`，第 31 行

**Target**

```text
DeepMind 实则是用前景不明的候选物淹没了科研检索空间
```

**Replacement**

```text
据 Bender 与 Hanna 的评价，数量庞大的候选物把验证负担留给了研究者
```

### P1-07 同行评议中的模型估算被转述为确认生成

Bender 与 Hanna ch07#L310–313 转述针对选定会议评议文本的估算，合并可能由 LLM 生成或大幅修改两类，不能当作已确认的逐份鉴定。

`historiography/claims/CLM-bender-hanna-2025-training-data-theft-and-science-hype.md`，第 32 行

**Target**

```text
含明显 LLM 生成或大幅改写文本
```

**Replacement**

```text
估计含 LLM 生成或大幅改写文本
```

`reading-notes/RN-bender-narayanan-2024-2025-remaining-chapters-breakdown.md`，第 44 行

**Target**

```text
包含明显由 LLM 生成或大幅改写的文本
```

**Replacement**

```text
估计含 LLM 生成或大幅改写的文本
```

`reading-notes/RN-bender-narayanan-2024-2025-remaining-chapters-breakdown.md`，第 103 行

**Target**

```text
顶会审稿含 LLM 生成文本
```

**Replacement**

```text
选定会议的审稿估计含 LLM 生成或大幅改写文本
```

`data/DATA-01-luddism-wages-and-automation-series.md`，第 349 行

**Target**

```text
顶会审稿 `6.5%–16.9%` 含 LLM 生成文本
```

**Replacement**

```text
选定会议审稿估计 `6.5%–16.9%` 含 LLM 生成或大幅改写文本
```

`historiography/debates/DEB-automation-productivity-bandwagon.md`，第 166 行

**Target**

```text
顶会审稿 `6.5%–16.9%` 含 LLM
```

**Replacement**

```text
选定会议审稿估计 `6.5%–16.9%` 含 LLM 生成或大幅改写文本
```

### P1-08 把匿名病例自述写成已核实的特定平台事故

Bender 与 Hanna ch07#L168–185 分开叙述亚马逊的伪书与 Reddit 用户所称在一家大型线上零售商购书后的住院事件。

`historiography/claims/CLM-bender-hanna-2025-training-data-theft-and-science-hype.md`，第 26 行

**Target**

```text
亚马逊 AI 伪蘑菇采摘书致读者全家住院
```

**Replacement**

```text
另有 Reddit 用户自述在一家大型线上零售商购买疑似 AI 生成的蘑菇指南后，全家中毒住院
```

`reading-notes/RN-bender-narayanan-2024-2025-remaining-chapters-breakdown.md`，第 39 行

**Target**

```text
亚马逊充斥冒名 AI 伪书，甚至有毒蘑菇采集伪书（内含“如还需协助请告诉我”等聊天机器人痕迹）致 Reddit 用户全家住院一周（`#L81-L132`）
```

**Replacement**

```text
书中记录亚马逊上的冒名伪书，另引一名 Reddit 用户自述在一家大型线上零售商买到疑似 AI 生成的蘑菇指南后全家住院一周（`#L81-L185`）
```

### P1-09 把 Zuboff 自己的理论定位写成别家定论

相关 Jarrige 卡是生态政治与宏观技术史对读，未提供 Jarrige 直接批评 Zuboff 同心圆方案的论证。理论卡有明示 1988/2019 概念边界，但将两种研究的对比写成了直接交锋。

`cards/theories/THE-automate-vs-informate.md`，第 45 行

**Target**

```text
但劳动过程派与技术批判史（如 Jarrige 2016）反过来指出，Zuboff 样本偏重资本极度密集、工艺未知数多的连续流纸浆厂，且将“同心圆”变革过度寄望于管理层远见，低估了股东逐利、低利润率竞争与资本积累规律对纯自动化监控的结构性锁定
```

**Replacement**

```text
从劳动过程与技术批判史的角度，可追问连续流纸浆厂的学习条件能否外推，以及资本积累和企业竞争如何制约“同心圆”组织方案
```

### P1-10 用单一地方案例宣告 Thomis 的解释被证伪

Randall 的 1802 年威尔特郡案例说明行业请愿与毁机可在同一地区和时期并存。它可用于检验两类行动相互排斥的说法，不能据此把不同暴动参与者全部等同于会员，或把地方案例上升为全局证明。

`historiography/debates/DEB-luddism-economic-vs-political.md`，第 109 行

**Target**

```text
1802 威尔特强工会暴动直接证伪 Thomis“分块论”
```

**Replacement**

```text
1802 威尔特郡案例对 Thomis“分块论”的挑战
```

`historiography/debates/DEB-luddism-economic-vs-political.md`，第 109 行

**Target**

```text
正面证伪 Thomis 将合法工会/请愿与暴力毁机人为切割的“分块论”，亦校准 Hobsbawm“尚无正式工会故以暴动谈判”的前提
```

**Replacement**

```text
这一并置挑战了把合法工会请愿与暴力毁机截然分开的解释，也限定了 Hobsbawm 强调非正式谈判的解释范围
```

### P1-11 Frey 的分配框架与机器人选票反事实应具名限定

Frey ch19 的选票估计基于 Frey、Berger 与 Chen 的研究。研究的三州反事实依赖模型估计。Pew 问项限定为超越人类的机器人，且是受访者意见。

`historiography/debates/DEB-automation-productivity-bandwagon.md`，第 66 行

**Target**

```text
驱动 2016 美铁锈带三州倒向特朗普（85% 民意支持限机）
```

**Replacement**

```text
据模型估计可能影响 2016 年三州选举结果
```

`historiography/claims/CLM-frey-2019-electrification-enabling-wave-vs-computer-reversal.md`，第 19 行

**Target**

```text
20 世纪前四分之三的第二次工业革命
```

**Replacement**

```text
Frey 将 20 世纪前四分之三的美国机械化
```

`historiography/claims/CLM-frey-2019-electrification-enabling-wave-vs-computer-reversal.md`，第 19 行

**Target**

```text
总体表现为**赋能型技术浪潮**
```

**Replacement**

```text
概括为以**赋能型技术**为主的浪潮
```

`historiography/claims/CLM-frey-2019-electrification-enabling-wave-vs-computer-reversal.md`，第 19 行

**Target**

```text
**计算机革命与当代 AI 浪潮并非 20 世纪机械化的延续，而是其历史逆转**
```

**Replacement**

```text
**计算机革命改变了此前美国机械化主要赋能的格局**，这是 Frey 讨论当代 AI 就业风险的历史参照
```

### P1-12 Metro Tel 派单上限写成无条件给每班额外任务

Zuboff ch10#L1066–1076 引一名设计师解释程序可派最多 8.5 小时的工单。受访者的话用于分析冲突如何经接口被缓冲。

`cards/theories/THE-automate-vs-informate.md`，第 28 行

**Target**

```text
WFSS 算法派单强派 8.5 小时超额工单
```

**Replacement**

```text
WFSS 据设计师说可派最多 8.5 小时的工单
```

`cards/theories/THE-automate-vs-informate.md`，第 67 行

**Target**

```text
强派 8.5 小时工单
```

**Replacement**

```text
可派最多 8.5 小时工单
```

`historiography/debates/DEB-automation-productivity-bandwagon.md`，第 63 行

**Target**

```text
Metro Tel WFSS 以算法超额派单，底气是工人“没法对着电脑吼叫”
```

**Replacement**

```text
Metro Tel 设计师称 WFSS 可多派工单，工人“没法对着电脑吼叫”
```

### P1-13 劳工自述与经理对减产的推断混作因果实测

Zuboff ch12#L1120–1152 有工人扬言、随后产量回落，以及管理层将回落归因于不运用数据。没有独立识别的因果估计，也未说不曾有误操作。

`historiography/claims/CLM-zuboff-1988-concentric-authority-vs-hierarchical-defense.md`，第 43 行

**Target**

```text
不犯错却停止观察、思考与探索，使日产跌破 900 吨而经理束手无策，直到改革薪酬方告恢复
```

**Replacement**

```text
日产从逾 900 吨回落，经理发现的误操作极少，将回落归因于操作工不再充分利用数据。新薪酬和晋升方案获多数票后，产量再度上升
```

`data/DATA-01-luddism-wages-and-automation-series.md`，第 347 行

**Target**

```text
因薪酬封顶实施数月“不作为怠工”致日产跌破 **`900` 吨**阈值
```

**Replacement**

```text
薪酬与晋升争议期间日产从逾 **`900` 吨**回落，管理者将回落归因于操作工的“不作为”
```

### P1-14 Bender 与 Hanna 对版权的指控被写成无归属裁断

ch07 的数据盗窃是作者批判用语。该章同时叙述诉讼与合理使用抗辩。案例证据可呈现双方主张和生计后果。

`historiography/claims/CLM-bender-hanna-2025-training-data-theft-and-science-hype.md`，第 19 行

**Target**

```text
依托无偿盗窃创意劳动与隐形低薪标注运行
```

**Replacement**

```text
据 Bender 与 Hanna 的批判，依赖未经同意的训练数据与低薪标注劳动运行
```

`historiography/claims/CLM-bender-hanna-2025-training-data-theft-and-science-hype.md`，第 28 行

**Target**

```text
自证其商业模式建立在无偿盗窃之上
```

**Replacement**

```text
作者据此认为相关商业模式仰赖低成本取得训练数据；书中同时讨论了合理使用抗辩
```

### P1-15 教育与家庭生产估算被写成无条件因果份额

Frey ch13#L121–144 分开讨论 Ramey 的户均家庭生产工时估算和 Greenwood 等的结构模型，两个结果依赖不同计量对象和方法。

`historiography/claims/CLM-frey-2019-electrification-enabling-wave-vs-computer-reversal.md`，第 24 行

**Target**

```text
家电革命令美国家庭户均家务工时（1900–2005）下降 **38%**，单独解释 1900–80 年女性劳动参与率飙升 **51 个百分点**中的 **55%**（Greenwood et al.）
```

**Replacement**

```text
据 Ramey 估算，1900–2005 年美国户均家庭生产工时减少 **38%**；Greenwood 等的模型估计家电扩散可解释 1900–80 年女性劳动参与率上升 **51 个百分点**中的 **55%**
```

### P1-16 法国农机引语中的通常要求被转述为唯一定员

Jarrige ch13#L337–339 所引 souvent 意为往往，标准须能跟上节奏，未进一步限定为强壮劳工。

`historiography/claims/CLM-jarrige-2016-colonial-and-gendered-global-machine-refusals.md`，第 35 行

**Target**

```text
**打谷机将岗位刚性化、匀速化，只容纳“标准化强壮劳工”**
```

**Replacement**

```text
**机械打谷固定岗位、使劳动强度规律化，往往需要能跟上节奏的“标准”工人**
```

`reading-notes/RN-jarrige-2016-technocritiques-deep-breakdown.md`，第 32 行

**Target**

```text
机器“固定岗位、强迫匀速，只容标准化的强壮劳工”
```

**Replacement**

```text
机器“固定岗位、使劳动强度规律化，往往需要能跟上节奏的‘标准’工人”
```

## P2

### P2-01 Zuboff 理论卡三个直引缺本地行锚

现有书页正确。为可逐字定位补入三个连续行锚点。

`cards/theories/THE-automate-vs-informate.md`，第 50 行

**Target**

```text
[Introduction, Book pp. 9–10 / PDF pp. 33–34]
```

**Replacement**

```text
[Introduction, Book pp. 9–10 / PDF pp. 33–34, ch01_introduction_dilemmas_of_transformation.md#L286-L303]
```

`cards/theories/THE-automate-vs-informate.md`，第 56 行

**Target**

```text
[Ch. 8, Book p. 301 / PDF p. 325]
```

**Replacement**

```text
[Ch. 8, Book p. 301 / PDF p. 325, ch09_ch08_limits_of_hierarchy_in_informated_org.md#L700-L702]
```

`cards/theories/THE-automate-vs-informate.md`，第 58 行

**Target**

```text
[Ch. 9, Book p. 336 / PDF p. 360]
```

**Replacement**

```text
[Ch. 9, Book p. 336 / PDF p. 360, ch10_ch09_the_information_panopticon.md#L1071-L1076]
```

## 其余文件

- `historiography/scholars/SCH-bender-emily.md`　无 P0/P1 缺陷
- `historiography/scholars/SCH-berg-maxine.md`　无 P0/P1 缺陷
- `historiography/scholars/SCH-crawford-kate.md`　无 P0/P1 缺陷
- `historiography/scholars/SCH-hammond-jl.md`　无 P0/P1 缺陷
- `historiography/scholars/SCH-jarrige-francois.md`　无 P0/P1 缺陷
- `historiography/scholars/SCH-narayanan-arvind.md`　无 P0/P1 缺陷
- `historiography/scholars/SCH-noble-david.md`　无 P0/P1 缺陷
- `historiography/scholars/SCH-randall-adrian.md`　无 P0/P1 缺陷
- `historiography/scholars/SCH-thompson-ep.md`　无 P0/P1 缺陷
- `historiography/scholars/SCH-zuboff-shoshana.md`　无 P0/P1 缺陷
- `reading-notes/RN-frey-2019-technology-trap.md`　无 P0/P1 缺陷
- `reading-notes/RN-jarrige-2016-technocritiques.md`　无 P0/P1 缺陷
- `reading-notes/RN-noble-1984-forces-of-production.md`　无 P0/P1 缺陷
- `reading-notes/RN-zuboff-1988-age-of-smart-machine.md`　无 P0/P1 缺陷
- `reading-notes/RN-zuboff-1988-smart-machine-deep-breakdown.md`　无 P0/P1 缺陷
