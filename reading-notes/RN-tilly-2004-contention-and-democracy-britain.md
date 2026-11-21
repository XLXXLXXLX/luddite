---
id: RN-tilly-2004-contention-and-democracy-britain
type: reading-note
source_tier: A
author: Charles Tilly
scholar: SCH-tilly-charles
work_title: "Contention and Democracy in Europe, 1650–2000"
publication_year: 2004
publisher: "Cambridge University Press"
local_source_dir: "sources/monographs/tilly_2004_contention_and_democracy_en"
coverage: "连续整章精读第 5 章《The British Isles》（ch12_5_the_british_isles.md 全文 1,522 行，原书 pp. 133–167 / PDF pp. 148–182）及版权页（ch05_copyright.md）"
reading_date: "2026-11-22"
related_debates:
  - DEB-luddism-economic-vs-political
  - DEB-rural-vs-industrial-luddism
related_claims:
  - CLM-tilly-2004-british-state-capacity-and-contention
  - CLM-tilly-2004-trust-networks-and-public-politics
---

# 精读札记：Charles Tilly, *Contention and Democracy in Europe, 1650–2000* (2004) — Ch. 5 "The British Isles"

> **文献定位与社会学坐标**：本书是 Charles Tilly 晚年将“抗争政治”与“比较民主化/去民主化”理论深度合流的核心专著（剑桥大学出版社 2004 年版）。第 5 章《不列颠群岛》（pp. 133–167 / PDF pp. 148–182）刻意打破以英格兰为中心的辉格渐进民主神话，**将爱尔兰的殖民征服、宗教排斥与持久武装反抗置于分析焦点**，通过“国家能力（capacity）—受保护协商（protected consultation）”二维空间与民主化三大机制组合（**隔离类别性不平等**、**整合地方信任网络**、**改造公共政治内部广度/平等性/约束力/保护度**），系统重释 1650–2000 年（尤其是 1750–1832 年关键转折百年）英国战争财政、抗争剧目转型、天主教解放、1832 议会改革与英法比较路径。
>
> **本地文本锚点说明**：本地 PDF 含完整书页编码与 PDF 页码双重锚点（`书页 p. = PDF p. - 15`，即原书 pp. 133–167 对应 PDF pp. 148–182），下文全部精确标注原书页码、PDF 页码及 `ch12_5_the_british_isles.md#Lx-Ly` 行号。

---

## 一、第 5 章整体论证结构图（pp. 133–167 / PDF pp. 148–182）

```mermaid
flowchart TD
    Q["核心问题：为何不列颠群岛的民主化并非和平渐进共识，而是从激烈抗争中产生？<br/>英格兰/威尔士、苏格兰与爱尔兰为何在国家能力与民主化轨迹上剧烈分岔？"]
    Q --> S1["17世纪内战、爱尔兰殖民与革命情境统计 (pp. 133–143)<br/>1600–1699不列颠群岛27个革命情境年（超法国23年，Table 5.1）<br/>克伦威尔征服爱尔兰：天主教土地60%(1641)→9%(1660)→20%<br/>强制/资本/承诺三要素空间分异 + Figure 5.1能力—保护四区轨迹"]
    Q --> S2["光荣革命的去民主化悖论与财政军事国家 (pp. 144–149)<br/>1689–94确立议会至上+英格兰银行+国债，提升国家能力<br/>但短期反而去民主化：宗教誓言+高财产门槛把类别不平等刻入公共政治<br/>迫使被排斥群体“屏蔽其信任网络”<br/>长期伏笔：18世纪战争军费暴涨→批税议会权力扩张→选举与代表权成为争夺靶心"]
    Q --> S3["天主教解放(1828–29)作为抗争性民主化范本 (pp. 149–158)<br/>1780戈登暴动(275死)→1798爱尔兰起义→1801联合王国合并<br/>奥康奈尔借鉴卫理公会与1816–19激进动员，建天主教协会+月费1便士租金<br/>1828–29大不列颠CGs(反141>支99)与请愿(反2,169>支1,001)，凭爱尔兰不可治理危机倒逼妥协<br/>确立群众会费社团与WUNC社会运动合法性，直接赋能1830–32改革政治联盟"]
    Q --> S4["1750–1850十二步因果链与1832阶级重划 (pp. 158–164)<br/>战争军费→议会扩权→中产/议员结盟大众→政治企业家实验→社会运动制度化<br/>1832改革将英格兰排斥线从“宗教”重划为“阶级”，削减部分自治市工人选权→激发1838–48宪章运动<br/>爱尔兰信任网络未能整合→1840s废除合并协会→芬尼安→1916/1919–23内战(7,500+伤亡)→北爱冲突"]
    Q --> S5["英法强国家民主化比较与理论自省 (pp. 164–167)<br/>法国(废间接统治+征兵→革命突进与反复逆转) vs 英国(保留治安官/教士间接统治→渐进扩权)<br/>共同强国家路径：军费依赖议会反倒提前消除军人干政；抑制私人武装(爱尔兰例外)<br/>身份与剧目大转型：行会/教区/宗族嵌入式身份→社团/工会/政党；狭隘直接行动→模块化社会运动<br/>自我修正：有组织宗教在英法民主化/去民主化中的权重远超导论原设"]
```

---

## 二、逐节核心论证与关键经验材料

### 1. 17 世纪内战、殖民爱尔兰与“强制—资本—承诺”分异（pp. 133–143 / PDF pp. 148–158，`#L7-L494`）
- **从霍布斯与克伦威尔切入**：引用 Thomas Hobbes《巨兽》（*Behemoth*）与 John Aubrey 对《利维坦》（1651）的记载，揭示 1642–1660 年英格兰内战阵亡约 85,000 人，而克伦威尔（1649–50）及艾尔顿在爱尔兰的焦土征伐致约 40% 人口死于屠杀、饥荒与疫病，天主教徒土地占比由 1641 年的 **60%** 剧降至 1660 年的 **9%**（王政复辟后仅回升至 **20%**），使爱尔兰此后两百余年以“无种族界线但以宗教分治”的殖民地形态运作（pp. 134–137）。
- **革命情境长时段台账（Table 5.1, p. 138 / PDF p. 153）**：按“武装分裂双方各自有效控制领土/机构并获可观民意支持逾一个月”的严格标准，17 世纪不列颠群岛竟有 **27 个革命情境年**（超过法国的 23 年）。此后苏格兰最后一次革命情境为 1745–46 年雅各宾派起义，英格兰与威尔士自 1689 年后再无真正意义上的革命情境；唯有爱尔兰持续爆发反殖民革命情境（1798–1803 联合爱尔兰人起义、1916 复活节起义、1919–23 独立内战、1969–94 北爱游击战）。
- **三要素（Coercion, Capital, Commitment）与四区“能力—保护”轨迹（Figure 5.1, pp. 139–143）**：
  - 1650 年后全英强制力高度集中于中央政府、资本以伦敦为核心爆发式积聚，而民众互助信任网络（bottom-up commitment）起初高度地域碎片化；
  - 英格兰—威尔士在 18 世纪至拿破仑战争期间呈现**“国家能力急升而受保护协商持续下降”**，拿破仑战后才进入充满抗争的持续民主化轨道（p. 143）；
  - 与路易十四后直接铲除地方自治与打击新教的法国不同，1690 年后的英国长期依赖治安官（JPs）、郡长、地主与教士实行**间接统治（indirect rule）**，并将政治权利直接刻入宗教类别之中（引 Hugh Kearney 1989）。

### 2. 光荣革命的去民主化悖论与战争财政议会化（pp. 144–149 / PDF pp. 159–164，`#L495-L726`）
- **高能力却去民主化的 1689–1690 体制**：尽管 1689《权利法案》、洛克《政府论》与 1694 英格兰银行建立（议会控制国债、伦敦金融家投资国债）确立了立法至上并大幅提升了国家能力，但在短期内却全面**抑制了民主化**：将天主教徒彻底逐出三王国公职与议会（强制签署反教皇与反变质说四重誓言），在英格兰/威尔士排斥异见新教徒，并叠加苛刻财产资格。这一体制同时恶化了民主化的三大维度——把类别性不平等刻入公共政治、剥夺大比例人口的受保护协商、并**给予绝大多数民众强烈动机去“将自身信任网络屏蔽在政府干预与公共政治之外”（shielding their trust networks）**（pp. 145–146）。
- **长期反转机制**：18 世纪持续扩张的对外战争（七年战争、北美战争、法国大革命与拿破仑战争）迫使国家不断向议会申请批税与举债，决定性地把实权从王室行政移向议会（引 John Brewer 1989, Stone 1994, Tilly 1997）。原本由精英自上而下划定的地域选区，意外成了大众代议与争权夺利的制度模板；1770s 末为北美战争征兵豁免天主教士兵反教皇誓言，引发 1780 年戈登暴动（伦敦 **275 人死亡**，主要死于清场军队枪下，p. 148），使暴力反天主教在统治阶层眼中蒙上非理性污名；1798 年爱尔兰起义又促使小皮特于 1801 年取消爱尔兰议会、组建联合王国，反令天主教解放成为 1801–1829 年最棘手的全国危机。

### 3. 天主教解放（1828–1829）：社会运动剧目与抗争性民主化范本（pp. 149–158 / PDF pp. 164–173，`#L691-L1098`）
- **组织创新源自英国本土经验**：爱尔兰律师丹尼尔·奥康奈尔（Daniel O'Connell）于 1823–1829 年打造的群众性**天主教协会（Catholic Association）**，并非凭空出世，而是“具有讽刺意味且意义重大地借鉴自卫理公会模式，以及英国激进派与改革派在 **1816–1819 年大动员中实验过的组织形式**”（p. 150 / PDF p. 165）。协会向成千上万农民与工人征收每月 1 便士的“天主教租金（Catholic rent）”，每遭查禁即更名重组；1828 年在蒂珀雷里甚至组织逾 40,000 人穿统一绿衣、自选军官、按正规军操练但严禁携械与醉酒的准军事大检阅（p. 151）。
- **1828–1829 定量记分板与“世界首个全国社会运动”**：Tilly 调用其大不列颠 CGs 目录统计 1828–1829 年抗争态势（1829 年 3 月单月即有 153 起围绕天主教权利的 CGs，pp. 152–155）：
  - **1828 年大不列颠**：支持解放 16 起 CGs / 732 份请愿 vs 反对解放 21 起 CGs / 333 份请愿（分歧 4 起）；
  - **1829 年大不列颠**：支持解放 99 起 CGs / 1,001 份请愿 vs **反对解放 141 起 CGs / 2,169 份请愿**（分歧 2 起）。
  - 结论极为冷峻：若仅凭英伦本土民意投票，天主教解放必败无疑；迫使威灵顿公爵与罗伯特·皮尔妥协的，是**爱尔兰本土在群众动员下已实质陷入不可治理的危机**。
- **谨慎妥协却开启民主化闸门**：1829 年法案附带严苛反制（禁止天主教徒任摄政/大法官/国教大学职位、将爱尔兰选民财产门槛由 40 先令猛提至 10 镑从而剥夺奥康奈尔大批底层支持者选权、强制解散天主教协会），但与 1828 年废除《宣誓与市镇法》合力打破了国教对公职的垄断，**正式确立了群众会费政治社团与全国化/模块化/自主 WUNC 社会运动剧目的政治合法性**（甚至连爱丁堡与布伦瑞克反天主教保守派都采用请愿签数、互相指责“水票”来比拼 WUNC，pp. 153–156）。紧接着，议会改革派有意识地照搬这一模板组建政治联盟，推动了 1832 年改革。同时，托克维尔 1835 年访爱尔兰时记录的 Carlow 学院院长访谈表明，天主教徒获权反而诱发新教地主猛烈反扑驱逐佃农，推动爱尔兰土地冲突彻底政治化（pp. 157–158）。

### 4. 1750–1850 英国民主化 12 步因果链、1832 阶级重划与英法强国家比较（pp. 158–167 / PDF pp. 173–182，`#L1099-L1522`）
- **1750–1850 英国民主化的 12 步机制总括（pp. 158–159 / PDF pp. 173–174）**：七年战争起军费暴涨→批税议会杠杆大增→议会立法直涉普通人福祉→王室庇护边缘化→窄选民基础下议会辩论仍不断激起大众回应→中产扩张促地方参与→国教有产男性垄断导致体制外群体常受政策威胁→部分议员为制衡土地派系而与大众领袖结盟→有组织大众发现可借“展示支持+威胁扰乱精英政治常规”获权→民粹政治企业家持续试探体制软肋与创新战术→申诉者、对象、当局与下议院反复互动催生社会运动标准形态→1820–1832 全国运动锁定社会运动政治与下议院中心地位（而在爱尔兰则反向催生反英动员）。Tilly 特别警示：**社会运动与民主化并无必然绑定关系**（20 世纪二三十年代欧洲法西斯同样娴熟运用社会运动策略），二者在 1750–1850 年英国的正向共振是特定历史互动的产物（p. 159）。
- **1832 改革的阶级排斥与宪章运动**：1832 改革并未简单线性扩权——在英格兰与威尔士，它在接纳商业资产阶级与新兴工业城镇的同时，**在许多自治市反而削减了 1750 年后发展起来的工人参政权**，将 1830–32 年积极动员的多数工人拒之门外。于是 1828–1832 三大法案**将政治排斥界线从“宗教”重划为“阶级”**（有产纳税人获权，工人整体被排斥），直接催生了 1838–1848 年几乎纯政治纲领的宪章运动（Chartism，六点宪章直到近一世纪后的 1918/1928 才完全成法，p. 163）。相比之下，苏格兰 1832 独立改革法使选民激增逾十倍、形成本土自由派霸权，而爱尔兰则在 1840 废除合并协会（1843 年集会逾 150 万人）失败后转向芬尼安秘密武装、1916 起义与 1919–23 内战（逾 7,500 人死伤）。
- **信任网络整合的阶层与区域梯次（pp. 164–166）**：地主、商人、专业人士在全岛都比工业与农业工人更早投资于国家体制或与政府相连的组织；英格兰、威尔士与苏格兰的信任网络整合远早于且深于爱尔兰（后者主流民众只能通过反英民族主义进入公共政治）。
- **英法强国家路径比较与自我修正（pp. 164–167）**：
  - 两国同走**强国家民主化路径**：对外战争打造出庞大军事与财税官僚机器，而庞大军队对议会拨款与行政后勤的高度依赖反而**更早且更有效地压制了军队直接干政**（p. 167）；同时国家遏制私人武装（爱尔兰至今因多方民兵林立而受阻）与 19 世纪跨阶级联盟（资产阶级+工人）共同加速了**嵌入式身份（教区、行会、宗族）向社团/工会/政党成员身份的跃迁**，以及抗争剧目从“狭隘、特殊、分叉”向“全国化、模块化、自主”的转型（p. 166）。
  - 差异在于法国 1789–93 废除间接统治并实行普遍征兵，导致革命突进与自上而下逆转交替；英国长期保留教士与治安官的间接统治，表现为“冲突后的渐进妥协”；且农业资本主义在英国早已挤垮自耕农，令英格兰农业雇工在阶级斗争中的比重远小于法国农民。
  - **罕见自我修正（pp. 166–167）**：Tilly 坦承有组织宗教在英法民主化与去民主化中的历史权重远高于本书导论初设模型——以宗教身份排斥整类人群，会**同时强化其屏蔽信任网络的动机并将类别性不平等直接刻入公共政治**，构成民主化的双重障碍。

---

## 三、核心原文直引摘录（含精确原书页与 PDF 页锚点）

1. **光荣革命短期去民主化与信任网络屏蔽机制**（p. 146 / PDF p. 161, `#L559-L573`）：
   > "Within the realm of public politics, these changes reduced the share of the population exercising binding consultation over government and reduced the protection of a significant population segment – especially Catholics – from arbitrary action by governmental agents, while exacerbating inequality in the rights and obligations connecting citizens to governmental agents. They inscribed existing categorical inequalities even more decisively into public politics. Across all three kingdoms, they gave the bulk of the population strong incentives for shielding their trust networks from governmental intervention and public politics."

2. **1829 天主教解放与“世界首个全国社会运动”之谨慎妥协性质**（pp. 155–156 / PDF pp. 170–171, `#L957-L966, #L996-L1000, #L1033-L1036`）：
   > "never before had the full panoply of social-movement organization, complete with mass-membership associations, come into play at a national scale (Tilly 1982). ... we might even be able to call the Catholic Emancipation campaign the world’s first national social movement. In the British Isles, only antislavery (whose national organization of 1787 marks it as an early riser) competes for the title."
   >
   > "Only the virtual ungovernability of Ireland itself under the impact of Catholic Association mobilization moved the Duke of Wellington and Robert Peel, reluctant parliamentary midwives of Emancipation, to persuade an even more reluctant king that he had to keep the peace by making concessions."
   >
   > "Despite all the restrictions on Irish mobilization laid down by Wellington and Peel, their settlement ratified the legitimacy of mass-membership political associations and social-movement tactics."

3. **1832 议会改革重划“宗教 → 阶级”排斥线**（p. 163 / PDF p. 178, `#L1323-L1339`）：
   > "In England and Wales, the 1832 reform expanded the franchise modestly overall, bringing a significant portion of the property-holding bourgeoisie into the polity. But in many boroughs, it actually reduced the widespread participation of workers that had grown up after 1750. ... In the meantime, the combination of Test and Corporation repeal, Catholic Emancipation, and the Reform Act redrew the English-Welsh lines of political inclusion and exclusion from religion to class: the propertied taxpayer now exercised national political rights, while workers in general did not."

4. **嵌入式地方/行会身份向社团/工会身份及模块化剧目的转型**（p. 166 / PDF p. 181, `#L1457-L1468`）：
   > "The processes we have been following in France and Britain produced decisive shifts in political identities. On balance, embedded identities such as being a member of a local congregation, craft, or lineage gave way to memberships in associations, unions, parties, federations, and movement-style fronts. Correspondingly, performances within the prevailing repertoires of contention shifted from the parochial, particular, bifurcated forms characteristic of undemocratic Europe to the cosmopolitan, modular, autonomous forms so familiar in democratic polities. Meetings, marches, petitions, specialized associations, lobbying, strikes, pamphleteering, election campaigns, and appeals to mass media crowded out shaming ceremonies, local seizures of food, attacks on residences, and other once common varieties of direct action."

5. **强国家军费依赖议会反而抑制军人干政**（p. 167 / PDF p. 182, `#L1497-L1509`）：
   > "Despite their differences, France and Britain both followed relatively strong state paths to democracy. ... In both the French and British cases, the buildup of central military power in the course of foreign war making fortified the government’s fiscal and administrative apparatus. Ironically and consequentially, the increased dependence of bulky military establishments on parliamentary funding and administrative support reduced direct military intervention in public politics far earlier and more effectively than in most of Europe. That process, in turn, gave civilian rulers the means of extending their power over the population at large. It also made control of the government worth fighting for, and hence helped set the stakes of struggles over democracy."

---

## 四、定量数据与比较指标核查表

| 指标类别 | 具体统计数值 | 时空与口径 | 出处（书页 / PDF页） |
| :--- | :--- | :--- | :--- |
| **革命情境年数（1600–1699）** | 不列颠群岛 **27 年**（高于法国 23 年）；1689 后英格兰/威尔士 0 次，1746 后苏格兰 0 次 | 双重主权持续 ≥1 个月；Table 5.1 | pp. 137–138 / PDF pp. 152–153 (`#L205-L265`) |
| **内战与殖民爱尔兰代价** | 1642–60 英格兰战死约 **85,000 人**；克伦威尔/艾尔顿征爱尔兰或致 **40%** 人口死亡、逾 30,000 战士流亡；爱尔兰天主教土地占比 **60% (1641) → 9% (1660) → 20% (复辟后)** | 英格兰与爱尔兰（引 Outram 2002, Russell 1971, Foster 1989） | pp. 134–136 / PDF pp. 149–151 (`#L66-L68, L113, L150-L157`) |
| **1780 戈登暴动死亡数** | **275 人死亡**（主要死于恢复秩序的军队枪下） | 伦敦，1780 年 6 月（引 Tilly 1995: 160–61） | p. 148 / PDF p. 163 (`#L667-L669`) |
| **1828–1829 天主教解放 CG 与请愿记分板** | 1828：支持 16 CGs / 732 请愿 vs 反对 21 CGs / 333 请愿；1829：支持 99 CGs / 1,001 请愿 vs 反对 **141 CGs / 2,169 请愿**（1829.3 单月 153 起 CGs） | 仅计大不列颠（英/苏/威），不含爱尔兰；7 种全国报刊 CG 口径 | pp. 152, 155 / PDF pp. 167, 170 (`#L835-L837, L968-L991`) |
| **1917–1923 爱尔兰独立战争伤亡** | 逾 **7,500 人**死伤（1798 年以来爱尔兰最血腥冲突）；1998 耶稣受难日协议当年北爱仍有 55 人死于暴力 | 爱尔兰，1917.1–1923.6（引 Hart 1997: 142） | pp. 160, 162 / PDF pp. 175, 177 (`#L1213-L1215, L1296-L1304`) |

---

## 五、已提炼原子论断卡索引

- `CLM-tilly-2004-british-state-capacity-and-contention`（战争财政、强国家强制能力与 1750–1832 英国抗争格局的民主化/去民主化轨迹）
- `CLM-tilly-2004-trust-networks-and-public-politics`（地方信任网络的“屏蔽 vs 整合”、类别不平等重划与英国公共政治/结社剧目转型）
