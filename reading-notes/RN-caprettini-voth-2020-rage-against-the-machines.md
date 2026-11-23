---
id: RN-caprettini-voth-2020-rage-against-the-machines
type: reading_note
scholar: SCH-caprettini-bruno
coauthors: ["Hans-Joachim Voth"]
work_title: "Rage against the Machines: Labor-Saving Technology and Unrest in Industrializing England"
journal: "American Economic Review: Insights, Vol. 2, No. 3 (September 2020), pp. 305–320"
publication_year: 2020
source_tier: A
source_dir: "sources/articles/caprettini_voth_2020_rage_against_the_machines"
chapters_read: "ch00–ch06 (7/7 chapters, 1,196 lines, full continuous read)"
perspectives:
  - quantitative-cliometric
  - contentious-politics
updated_at: "2026-11-22"
---

# 精读札记：Caprettini & Voth (2020), *Rage against the Machines: Labor-Saving Technology and Unrest in Industrializing England*

> **文献定位**：计量经济史（Cliometrics）与政治经济学交叉的顶刊短论（*AER: Insights*, 2020, 2[3]: 305–320；DOI: `10.1257/aeri.20190385`）。全文共 7 个规整章节文件（`ch00` 引言与摘要、`ch01` 历史背景、`ch02` 数据、`ch03` 实证分析、`ch04` 加剧与缓解因素、`ch05` 结论、`ch06` 参考文献），已全部连续顺读完毕（`needs_ocr: false`）。

---

## 一、论证结构图

- **核心研究问题**：节约劳动型新技术（labor-saving technology）的采用是否会直接引发社会不稳定与暴力骚乱？以 1830–1832 年英格兰历史上规模最大的骚乱潮——**“斯温船长”骚乱（Captain Swing riots）**——为自然实验场域进行因果识别（`ch00#L13-L36`, `[p. 305 / PDF p. 1]`）。
- **理论预设与对话靶子**：
  1. 承接马克思（1867）、凯恩斯（1931）、列昂惕夫（1952）关于技术性失业引发社会政治动荡的古典预言，弥补现有实证文献虽证实省力技术压低工资（Acemoglu & Autor 2011）却缺乏其政治与社会后果因果检验的空白（`ch00#L29-L36`）。
  2. 将“技术变迁”文献与“经济冲击引发冲突”文献统一起来：传统冲突经济学大多关注**负向收入冲击**，而本文揭示的是一种**正向生产率/产出冲击**（机器提升地主利润、减少同等产出所需劳动）通过**分配效应**（压低劳动收入份额，呼应 Dal Bó & Dal Bó 2011、Dube & Vargas 2013）引发暴动（`ch05#L39-L45`, `[p. 317 / PDF p. 13]`）。
  3. 引入赫希曼（Hirschman 1970）的**“退出 vs 呼吁”（Exit vs. Voice）**框架解释空间异质性：面临机器冲击的农业工人若邻近制造业中心拥有替代就业（“退出”渠道），骚乱显著减弱；若早期圈地已剥夺其公地生计缓冲，骚乱效应被大幅放大（`ch01#L36-L41`, `ch04#L36-L70`）。
- **核心因果链与识别策略**：
  - **OLS 基准模型**（公式 1）：以教区为观测单元（最大样本 **N = 9,674** 个教区），将 1830–1832 年斯温骚乱次数对 1800–1829 年脱粒机观测台数回归，控制 1801 年人口密度、农业劳动力占比、性别比、至最近报刊城镇距离、至首次骚乱地埃尔汉姆（Elham）距离及英格兰四农业区加威尔士的区域固定效应（`ch03#L12-L198`）。
  - **工具变量（IV / 2SLS）识别**：因 OLS 存在三重偏误（① 农场主在骚乱高风险区可能主动回避装机→向下偏误；② 遗漏变量；③ 报刊与农调仅捕捉到全部在用脱粒机的极小部分导致严重衰减偏误），作者以教区**重质粘土占比（share of heavy, clay-rich soils）**作为脱粒机采用的外生工具变量。其农学机制在于：英国的粘土多为紧实蓄水的非肥沃重土，不利于小麦耕作（轻土更宜种小麦），而**小麦是唯一能用早期脱粒机盈利加工的谷物**（燕麦与大麦人工连枷脱粒更便宜，引 Hobsbawm & Rudé 1969）；同时重土占比与“所有谷物综合适宜度”（FAO ECOCROP 指数）及 1830 年前历史骚乱、济贫率、职业结构均无显著相关性（`ch03#L410-L491`, `[pp. 312–313 / PDF pp. 8–9]`）。
- **样本与计量假设边界（作者明确自陈）**：
  1. **测量误差导致 IV 系数远大于 OLS**：在 320 个发生直接袭击脱粒机事件的教区中，仅有 36 个（11%）此前在报刊广告中出现过脱粒机提及（`ch03#L441-L442`, fn.12），严重衰减偏误与内生回避共同解释为何 2SLS 系数（6.361–6.557）远高于 OLS（0.353–0.389）。
  2. **子样本弱工具变量退化**：在第 IV 节探讨“替代就业”与“圈地”调节效应时，加入区域固定效应后，近工业城镇子样本一阶段 F 统计量跌至 **2.3**，高圈地子样本跌至 **2.6**（弱工具变量导致标准推断失效，引 Stock, Wright, and Yogo 2002），故该部分**仅能报告 OLS 分组回归作为启发性证据（suggestive）**，不宣称因果识别（`ch04#L32-L48`, fn.15）。
  3. **未能直接控制的竞争假说**：作者承认缺乏足够教区级数据在回归中直接控制“对济贫法不满”与“爱尔兰移民冲击”（`ch03#L208, L398`）；且圈地数据仅可观测至“登记区（registration district）”层级而非教区层级（N = 6,715），中位数处 107 个教区划入低圈地组（`ch05#L48-L52`, fn.17）。
  4. **计数变量偏态与当代外推边界**：86% 教区零骚乱、94.7% 教区零观测脱粒机（在线附录 Table 12 做非线性稳健检验）；且作者强调 1830 脱粒机属于**迅速、区域集中、摧毁绝对多数农业劳工冬季主收入、且不创造高技能新岗位（仅以马匹、妇女和男童替代成年男工）**的极端冲击，与现代较渐进且常伴随高技能岗位扩张的技术变迁存在结构差异（`ch05#L45-L47`, `ch06#L10-L22`, `[pp. 317–318 / PDF pp. 13–14]`）。

---

## 二、分章顺读细目与核心论断

### 1. 引言与历史背景（`ch00`, `ch01`, `ch02#L1-L24`, `[pp. 305–307 / PDF pp. 1–3]`）
- **斯温骚乱体量**：1830 年 8 月首爆于肯特郡（Elham），迅速蔓延至 **45 个郡、超过 3,000 起**纵火、劫掠、袭击当局与毁机事件；仅 1830 年下半年即有 **514 台**脱粒机遇袭（引 Holland 2005）；参与者全系乡村劳工或地方工匠（引 Stevenson 1979）；最终由陆军镇压，特别法庭判处 **252 例死刑**（引 Hobsbawm & Rudé 1969），并间接推动 1832 年改革法案等制度变迁（引 Aidt & Franck 2015）（`ch01#L10-L11, L49`, `ch02#L18-L24`）。
- **脱粒机的生计冲击**：1786 年由 Andrew Meikle 发明，1810 年后因降价与可靠性提升加速普及；马拉脱粒机使人均生产率提高 **5 倍**、水力脱粒机提高 **10 倍**（`ch02#L10-L15`）。机械化前，冬季连枷手打脱粒占乡村劳工**冬季收入高达 50%**（引 Clark 2001；脚注 2 引 Hammond & Hammond 1920 坎特伯雷地主证词：无脱粒机教区 23 座谷仓可让至少 15 名男工打谷至次年五月，`ch01#L47-L52`）。
- **冬季失业率对照（结合 1834 济贫法调查）**：脱粒机普及教区 1834 年冬季失业率为 **7.6%**，未受影响教区为 **5.5%**；而夏季失业率不受机器影响（$\beta = -0.001, p = 0.868$）（`ch02#L15-L17, L49-L52`, fn.3）。

### 2. 数据建构与统计口径（`ch02`, `ch03#L16-L185`, `[pp. 307–310 / PDF pp. 3–6]`）
- **核心自变量（脱粒机扩散，1800–1830）**：
  1. 检索 1800 年 1 月至 1830 年 7 月间 **60 种地方报纸、118,758 期**（British Newspaper Archive 全量）中的 `"threshing machine"`，得 **466 个教区的 549 条广告**（含带脱粒机农场的买卖/出租启事及厂商客户名录，`ch02#L27-L31`）；
  2. 补充农业委员会（Board of Agriculture）《农业总览》（*General Views of Agriculture*，1810 年后各卷专章记录脱粒机技术与分布），按教区加总两类来源的脱粒机数。
  3. 分布高度右偏：9,674 个教区中 **94.7%** 观测为 0 台，**4.6%** 为 1 台，仅 **0.75%** ≥ 2 台；均值 **0.062**，标准差 0.289，最大值 5（`ch02#L199-L201`, `ch03#L36-L41`）。
- **核心因变量（骚乱）**：
  1. **1830–1832 斯温骚乱**：取自 FACHRS 数据库（Holland 2005，依托司法档案与报刊）。9,674 个教区中 **86%** 零骚乱，**11%** 发生 1–2 起，**3.5%** 发生 ≥ 3 起；均值 **0.308**，标准差 1.107，最大值 26（`ch02#L39-L41, L196-L198`, `ch03#L29-L34`）。
  2. **1758–1829 历史骚乱（前趋势检验）**：检索 1750–1829 年 BNA 全部报纸中 `"arson"`（6,392 篇全量人工判读）与 `"machine attack"`（15,986 篇抽取 35% 随机样本判读），空间定位得 **610 起真实纵火事件**与 **69 起真实袭机事件**（均值 0.067，标准差 0.687，`ch02#L41-L48`, `ch03#L23-L28`）。
- **工具变量与协变量**：
  - **重质粘土占比**：2007 年大不列颠地质图（Lawley 2009a, b）$1 \times 1\text{ km}$ 网格母质层（parent soil material），范围 0–100%，均值 **0.517**（SD 0.364）（`ch02#L170-L177`, `ch03#L111-L116`）。
  - **人口普查（1801–1831）**：人口密度均值 248.5、农业工人占比均值 **0.386**、贸易工人 0.117、其他工人 0.497、性别比 0.994（`ch03#L43-L72`）。
  - **农业与谷物数据**：1801 年谷物申报（Turner 1982，N = 3,859，谷物耕地占比均值 0.837）；1820s 市场城镇小麦/燕麦销售额与销量比（Brunt & Cannon 2013，N = 9,562）；FAO ECOCROP 全谷物适宜度指数（基于 1960–1990 气候，均值 0.634）；1830 年春夏异常降水与秋季异常气温（偏离 1800–1828 均值）。
  - **圈地与济贫法**：1820 年前公地圈占比例（Gonner 1912，登记区级，N = 6,715，均值 2.723%，最大 28.46%）；1803 年人均济贫税（英镑/人，取自 1832 济贫法皇家委员会报告除以 1801 人口，N = 1,251，均值 0.695）（`ch03#L142-L185`）。

### 3. 实证结果与因果识别（`ch03`, `ch04#L1-L27`, `[pp. 310–315 / PDF pp. 6–11]`）
- **无条件概率对照**：无脱粒机观测的教区斯温骚乱发生概率为 **13.6%**；有脱粒机扩散的教区高达 **26.1%**（近乎翻倍，`ch01#L25-L27`）。
- **Table 2 核心回归系数（N = 9,674，括号内为稳健标准误）**（`ch03#L210-L391`, `[p. 311 / PDF p. 7]`）：
  - **OLS（脱粒机台数 → 斯温骚乱次数）**：含全部控制变量 Col.(1) = **0.389** `[0.071]`；并加入英格兰四农业区加威尔士的区域固定效应 Col.(2) = **0.353** `[0.071]`（$R^2 = 0.064$）。Oster (2019) / Altonji-Elder-Taber 检验显示，不可观测选择须达到可观测选择的 **54.8%** 方可消除显著性（`ch03#L403-L408`）。
  - **一阶段（重土占比 → 脱粒机台数）**：无条件 binscatter $\beta = -0.037\ (0.007)$，重土占比从 0% 增至 100% 时脱粒机渗透率减半；加控制 Col.(3) = **-0.034** `[0.008]`（**F = 17.7**）；加区域 FE Col.(4) = **-0.033** `[0.008]`（**F = 15.9**）。
  - **简化式（重土占比 → 斯温骚乱次数）**：无条件 binscatter $\beta = -0.206\ (0.025)$，重土占比从 0% 升至 100% 时骚乱概率从逾 40% 降至不足 20%；加控制 Col.(5) = **-0.218** `[0.026]`；加区域 FE Col.(6) = **-0.214** `[0.027]`。
  - **2SLS 因果估计（脱粒机台数 → 斯温骚乱次数）**：加控制 Col.(7) = **6.361** `[1.616]`；加区域 FE Col.(8) = **6.557** `[1.768]`（Rubin-Anderson 检验 $p = 0.000$）。即因土地特征外生多装 1 台观测脱粒机，对应 1830–1832 年多发生 **6.4–6.6 起**骚乱（`ch04#L20-L23`）。
  - **其余控制变量发现**：1801 人口密度显著为正（0.099–0.101，人多利于集体行动）；1801 性别比（男/女）显著为负（-0.181 至 -0.193，解释为 1801 男性留存多→派往拿破仑战场退伍老兵少→1830 骚乱少，呼应 Griffin 2012）；至 Elham 距离显著为负（-0.217 至 -0.325，印证空间传染效应，呼应 Aidt, Leon & Satchell 2017）（`ch03#L202-L208`）。
- **工具变量排他性检验（Figure 2 Panels B–C）**：重土占比与 1803 人均济贫税、至 Elham 距离、职业结构、1801 人口密度、性别比、总谷物耕地占比及 1758–1829 年骚乱均实现统计平衡；教区×十年面板回归（公式 2）显示重土占比在 1800 前、1801、1811、1821 四个时期对骚乱的交互系数均微小且不显著，仅在 1831 年骤转为巨大且显著的负值（即轻土小麦区暴发骚乱）（`ch03#L461-L479, L538-L576`）。

### 4. 加剧与缓解机制（`ch04`, `ch05`, `[pp. 315–318 / PDF pp. 11–14]`）
- **缓解因素——替代性非农就业（制造业中心邻近度）**：计算各教区至英格兰 **15 个制造业中心**（分布于 Cheshire, Lancashire, Middlesex, Norfolk, Warwickshire, Yorkshire West Riding；中位教区为牛津郡 Waterstock，距 Blackburn **74 公里**，`ch04#L70-L72`, fn.16）的距离。OLS 分组回归（Figure 3 左图）显示：远离制造业中心的 **4,785 个教区**中脱粒机对骚乱的正向效应极强；靠近制造业中心的另一半教区虽仍显著异于零，但**系数规模仅为远离组的三分之一**，且两组差异在所有设定下均统计显著（`ch04#L57-L63`）。
- **加剧因素——1820 年前议会圈地**：按登记区 1820 年前公地圈占比例中位数分组（Figure 3 右图），高圈地教区脱粒机与骚乱的正向关联强劲且精确，低圈地教区效应显著更小——因圈地剥夺了农业劳工在公地放牧牛羊的生计缓冲（引 Neeson 1996, Mingay 2014），使省力技术冲击更为致命（`ch04#L64-L69`, `ch05#L10-L15`）。

### 5. 核心原文直引
> "In parishes without threshing machines, the riot probability was 13.6 percent; in places where they had spread, it was twice as high (26.1 percent). ... To identify the causal effect of new technology, we instrument threshing machine adoption with soil composition. We use the share of heavy, clay-rich soils, which predicts wheat cultivation—the only crop that could be processed profitably with early threshing machines. We obtain strong IV results, confirming the link between labor-saving technology adoption and unrest." `[p. 306 / PDF p. 2, ch01#L25-L35]`

> "The IV estimates in Table 2 suggest that one extra machine, installed because of land characteristics, translated into 6.4–6.6 more riots during 1830–1832. These numbers are significantly larger than OLS estimates for the reasons we discussed in Section IIIB." `[p. 315 / PDF p. 11, ch04#L20-L23]`

> "Where workers could easily find alternative employment, labor-saving technologies did not lead to social unrest—workers chose 'exit' and not 'voice' in the parlance of Hirschman (1970). ... Solid black dots show that adoption of threshing machines was associated with significantly more riots in the 4,785 parishes that lie far away from manufacturing centers. The relationship is still significantly different from 0 for the other, closer half of the sample, but the coefficient is only one-third in size." `[pp. 315–316 / PDF pp. 11–12, ch04#L37-L62]`

> "Our findings unify the literatures on technological change and the economic determinants of unrest, providing evidence for an additional channel—the distributional effect of the new technology. The current literature on income and unrest overwhelmingly focuses on negative shocks. In contrast, new technologies represent a positive shock to output and productivity. Threshing machines are labor saving, producing the same output with less work. This increased profits for landowners but reduced the share of income going to labor." `[p. 317 / PDF p. 13, ch05#L39-L45]`

---

## 三、核心概念、操作化定义与统计口径记录

| 概念 / 指标 | 本篇操作化定义与来源 | 样本口径 / 分母 / 警示 |
| :--- | :--- | :--- |
| **省劳力技术采用 (`Machines_p`)** | 1800–1830 年 60 份地方报刊（118,758 期）含 `"threshing machine"` 的 549 条广告（466 教区）+ *General Views of Agriculture* 教区脱粒机计数之和 | N = 9,674 教区；均值 0.062；**严重低估真实存量**（320 个发生毁机教区仅 11% 有广告记录），导致 OLS 衰减偏误与 2SLS 尺度放大 |
| **斯温骚乱 (`Riots_p`)** | Holland (2005) FACHRS 数据库 1830–1832 年教区骚乱计数（含纵火、毁机、劫掠、袭官等） | N = 9,674；86% 教区为 0；均值 0.308，最大 26 |
| **工具变量 (`Share heavy soil`)** | Lawley (2009) 1km×1km 地质母质层归类为“重土/粘土”的面积占教区总面积比例 | N = 9,674；均值 0.517；**方向为负**：英国粘土紧实积水不宜种小麦，故重土越多→小麦越少→脱粒机越少→骚乱越少 |
| **替代就业缓冲** | 教区质心至英格兰 15 大制造业中心最近距离（中位数 = 74 km，牛津郡 Waterstock） | 仅以 OLS 分组检验（近工业子样本一阶段 F = 2.3，不满足强 IV） |
| **圈地放大效应** | Gonner (1912) 1820 年前公地圈占比例 | **登记区层级赋值**而非教区级，N = 6,715；高圈地子样本一阶段 F = 2.6，仅报告 OLS |
| **季节性失业差** | 1834 年济贫法调查冬季与夏季乡村失业率差（均值 5.5 个百分点） | N = 574–613 教区（小样本），脱粒机普及区冬季失业 7.6% vs 未普及区 5.5% |

---

## 四、经验事实、时间锚点收获与对知识库争鸣的推进

- **关键时间锚点（公历 ISO）**：
  - `1786`：Andrew Meikle 发明首台脱粒机；
  - `1810` 后：脱粒机价格下降、可靠性提高，普及加速；
  - `1830-08`：肯特郡 Elham 爆发首起斯温船长骚乱；1830 下半年 514 台脱粒机遇袭；
  - `1830–1832`：45 郡爆发 3,000+ 起骚乱，特别法庭判处 252 例死刑。
- **对知识库争鸣的推进**：
  1. **推进 `DEB-rural-vs-industrial-luddism`**：以近万教区的严格因果计量补齐了 Navickas (2011) 与 Roberts (2017) 对乡村机械化、圈地（`POL-enclosure-acts`）与生计收缩触发农村毁机与纵火的质性/区域史论断，首次以工具变量证明脱粒机普及与 1830 斯温暴动之间存在强因果链，同时定量验证了圈地的危机放大效应。
  2. **推进 `DEB-automation-productivity-bandwagon`**：在经济学主流顶刊内以硬核历史计量印证李嘉图（`PER-ricardo-david`）与阿西莫格鲁等对“生产力大篷车”的批判——即**正向生产率冲击若纯属劳力替代型且缺乏替代就业/新岗位恢复机制，会压低劳动份额并触发剧烈政治不稳定**；同时为当代 AI 与自动化冲击的政策缓冲（区域迁移、替代岗位、社会安全网）提供清晰的历史边界条件。
- **产出论断卡**：
  - `CLM-caprettini-voth-2020-threshing-machines-and-swing-riots`
  - `CLM-caprettini-voth-2020-alternative-employment-and-unrest-buffer`
- **待建档新学者**：`SCH-caprettini-bruno`（兼记合作者 Hans-Joachim Voth）。
