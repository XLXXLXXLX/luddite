---
id: RN-ricardo-1821-on-machinery
type: reading_note
scholar: SCH-ricardo-david
work_title: "On the Principles of Political Economy and Taxation (3rd ed.), Advertisement, Ch. XXVI 'On Gross and Net Revenue' & Ch. XXXI 'On Machinery'"
publication_year: 1821
source_tier: S
local_sources:
  - "sources/monographs/ricardo_1821_principles_political_economy/ch04_advertisement_to_the_third_edition.md"
  - "sources/monographs/ricardo_1821_principles_political_economy/ch30_chapter_xxvi_on_gross_and_net_revenue.md"
  - "sources/monographs/ricardo_1821_principles_political_economy/ch35_chapter_xxxi_on_machinery1.md"
related_claims:
  - CLM-ricardo-1821-machinery-reduces-gross-produce-and-labor
  - CLM-ricardo-1821-fixed-capital-conversion-and-luddite-vindication
perspectives:
  - quantitative-cliometric
  - historical-comparative
  - marxist-labor-process
  - weberian-institutional
updated_at: "2026-11-24"
---

# 精读札记：David Ricardo (1821), *On the Principles of Political Economy and Taxation* (3rd ed.), Ch. XXVI & Ch. XXXI ("On Machinery")

- **版本与文献定位**：本精读对象为大卫·李嘉图（David Ricardo）《政治经济学及赋税原理》**1821 年第 3 版**（Sraffa 编校全集第 1 卷，Online Library of Liberty 公有领域清洁文本，`source_tier: S`）。逐章连续顺读三份核心章节：《第三版声明》（`ch04`, `PDF p. 44`, 34 行）、第 26 章《论总收入和纯收入》（`ch30`, `PDF pp. 223–225`, 113 行）以及第 3 版全新补入的第 31 章《论机器》（`ch35`, `PDF pp. 246–252`, 328 行）。
- **核心学术位置**：第 31 章《论机器》是古典政治经济学史上最富戏剧性的“自我反转”文本。李嘉图在 1821 年 3 月 26 日声明中专门新增此章，推翻自身在第 1–2 版及此前议会/通信中支持的“机器普惠论”，以严格的资本结构算例证明：**将流动资本（工资基金）转化为固定资本（机器）可在维持甚至增加纯收入（地租+利润）的同时，大幅削减总产值与劳动力需求**，从而在正统政治经济学核心内部首次公开平反了劳动阶级反对机器损害自身利益的判断；与此同时，李嘉图在章末又以四重反向论证坚决反对国家禁止或阻挠机器使用，构成了此后两百年“机器问题”（Maxine Berg 1980）与“生产力大篷车”争论（Acemoglu & Johnson 2024）的原典枢纽。

---

## 一、三章贯通论证结构图

```mermaid
flowchart TD
    A["1. 第三版声明（ch04, 1821-03-26, PDF p. 44）— 正式增补《论机器》评估机械改良对各阶级利益的影响"]
    B["2. 第26章 总收入 vs 纯收入（ch30, PDF pp. 223-225）— 反驳亚当·斯密偏重总产值；资本家有2万镑资本与2千镑利润时对雇100人或1000人无所谓；国家税源取决于纯收入"]
    C["3. 第31章前半：自我推翻与固定资本转化算例（ch35#L10-L196, PDF pp. 246-249）— 推翻旧“普遍福祉论”；£20,000（£7,000固定+£13,000流动）建£7,500机器后，流动资本缩至£5,500，总产值£15,000跌至£7,500，纯收入£2,000不变；四命题平反工人判断"]
    D["4. 第31章中段：纯收入支出结构、战后复员与马匹替代（ch35#L197-L268, PDF pp. 249-251）— 奢侈品消费 vs 雇佣仆役；战后£500税款撤出军费致人口过剩；马匹代50农工致总/纯产值同增而人手被逐"]
    E["5. 第31章末段：反对国家禁止机器的四重政策限定（ch35#L269-L323, PDF pp. 251-252）— 现实渐进投资、工资涨价诱导、年储蓄再积累、禁止机器致资本外逃与国际贸易“两日换一日”恶化"]

    A --> B
    B --> C
    C --> D
    D --> E
```

---

## 二、逐章连续顺读细目与精确锚点

### 1. 《第三版声明》（`ch04_advertisement_to_the_third_edition.md`, `PDF p. 44`, `#L8-L29`）
- 落款日期 **1821 年 3 月 26 日**（`#L29`）。李嘉图开篇交代第 3 版三大修订：扩充第 1 章价值论、专门插入新章《论机器》以考察“机器改良对国家各阶级利益的影响”（`#L11-L12`）、审视萨伊第 4 版关于价值与财富的学说，并强调国家偿付国债固定货币税负的能力取决于个人收入相对其常耗商品价格的购买力，而非名义总产值（`#L13-L28`）。

### 2. 第 26 章《论总收入和纯收入》（`ch30_chapter_xxvi_on_gross_and_net_revenue.md`, `PDF pp. 223–225`, `#L8-L108`）
- **批判亚当·斯密的“总产值偏爱”（`#L10-L18`, `PDF p. 223`）**：引述斯密认为农业资本推动最多生产性劳动、制造业次之、出口贸易最少，指出斯密并非出于人口规模或幸福感，而是误以为国家财政与国防实力取决于总产值（`#L42-L48`）。
- **资本家对就业规模的无差异命题（`#L22-L41`, `PDF p. 223`）**：社会总产值分为工资、利润、地租三部分，唯有后二者（纯收入）能提供税收与储蓄，工资属必要生产费用。李嘉图给出极具穿透力的算例：一名拥有 **£20,000** 资本、年获 **£2,000** 利润的资本家，只要利润不低于 £2,000，其资本究竟雇佣 **100 人还是 1,000 人**、商品究竟卖 **£10,000 还是 £20,000**，对他而言**完全无所谓**（`#L26-L29`）。进而推论国家供养海陆军与征税的能力取决于纯收入（如 500 万人产出够 1,000 万人衣食，与 700 万人产出够 1,200 万人衣食，纯收入同为 500 万人的衣食，多雇 200 万人无益于征税或扩军，`#L34-L41`）。
- **富国资本向机器密集部门的自动分流（`#L59-L67`, `PDF p. 224`）**：在自由贸易下，穷国（粮食廉价）资本自然流向雇用大量国内劳动的行业；而富国（粮食昂贵）资本则流向国内用工最少的行业，包括转运贸易、远洋贸易以及**需要昂贵机器的行业——即利润与资本额成比例、而非与雇用劳动量成比例的行业**（`#L62-L67`）。
- **反驳斯密“国内贸易 vs 对外贸易推动资本量”谬误（`#L68-L108`, `PDF pp. 224–225`）**：以苏格兰 £1,000 亚麻与英格兰 £1,000 丝绸改与德法交易为例，证明对外贸易并未减少本国资本所推动的国内劳动量。

> **精读枢纽注记**：第 26 章已写下资本家对“雇用 100 人还是 1,000 人”的冷酷无差异，这是李嘉图在第 31 章发现“纯收入增而总收入减”从而击碎自身旧“机器普惠论”的直接理论铺垫。

### 3. 第 31 章《论机器》（`ch35_chapter_xxxi_on_machinery1.md`, `PDF pp. 246–252`, `#L8-L323`）

#### （1）公开推翻旧立场与失误根源解剖（`#L10-L73`, `PDF pp. 246–247`）
- **早年“普遍福祉论”回顾（`#L20-L63`）**：李嘉图坦承，自研习政治经济学以来一直以为省力机器是“普遍福祉（general good）”，仅伴随资本与劳力转业时的短暂不便。地主与资本家（在竞争将价格压回生产成本后）作为消费者以同等货币收入买到更多廉价商品；此前他误以为工人同样受益，因为即便改良机器令同等劳动的织袜产量翻两番（4 倍）而需求仅翻一番（2 倍，导致部分织袜工被解雇），原雇佣工人的资本依然存在，在亚当·斯密“人的胃口有限但对建筑、服饰、家具等便利品欲望无穷”的法则下，该资本必将转向其他有用商品，故总劳动需求与工资不会下降（`#L41-L63`）。
- **核心反转与诊断（`#L64-L73`, `PDF p. 247`）**：对地主与资本家的判断维持不变，但如今确信**“用机器替代人类劳动往往非常损害劳动阶级的利益”**（`#L65-L66`）。失误根源在于假定纯收入增加必然伴随总收入增加；而实际上，地主和资本家赖以取得收入的基金（net income）可以增加，同时劳动阶级主要依赖的基金（gross income）却可以缩减，同一原因可同时令纯收入增长与人口变得过剩（redundant）、恶化工人处境（`#L67-L73`）。

#### （2）固定资本转化严密算例（`#L74-L173`, `PDF pp. 247–249`）

| 期次 / 情境 | 固定资本 | 流动资本（工资/生活资料基金） | 总资本 | 总产值（Gross Produce） | 纯产值/利润（Net Produce, 10%） | 劳动力需求变动与算例机制 |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **第 1 年（基准年）** (`#L74-L88`) | £7,000 | £13,000 | £20,000 | **£15,000** | **£2,000** | 资本家兼营农场与必需品制造；支付 £13,000 工资并向工人售出 £13,000 必需品，年末收回 £15,000，消费 £2,000 利润。 |
| **第 2 年（造机过渡年）** (`#L88-L100`) | £7,000 + **£7,500（新机）** | 期末余 **£5,500**（£7,500 必需品扣 £2,000 利润） | £20,000 | 机器 £7,500 + 必需品 £7,500 = £15,000 | **£2,000** | 抽调**一半工人**造机器、一半照常生产必需品；当年仍发 £13,000 工资，但年末只产出半数必需品（£7,500），扣除资本家消费 £2,000 后，次年流动资本骤降至 **£5,500**。 |
| **第 3 年起（机器投产年）** (`#L100-L124`) | **£14,500** | **£5,500** | £20,000 | **£7,500**（降幅 **50%**） | **£2,000**（不变，实际购买力上升） | 雇工基金从 **£13,000 跌至 £5,500**（降幅 **57.7%**），原由 **£7,500** 流动资本供养的全部劳动力成为**过剩人口**；只要机器助少数学徒/工人扣维修费后产出 £7,500，即可维持 £2,000 利润，资本家对总产值跌去一半毫不介意。 |

- **部分再吸纳条件（`#L125-L136`, `PDF p. 248`）**：商品降价使资本家凭同等纯收入满足既有欲求后有更强储蓄能力，将部分收入转化为新资本以重新雇佣部分失业者；但只有当机器令产出大增到“纯产值所含实物必需品量 ≥ 原总产值所含必需品量”时，方不必然出现人口过剩。
- **向制造业部门推广（`#L141-L173`, `PDF pp. 248–249`）**：改以呢绒商（clothier）或棉纺商为例结论完全相同——呢绒商雇工大减后不再向农场主采购大量谷物，原为换布而生产必需品的农场主被迫转产呢绒或借出资本，全社会生活资料供给与劳动需求随之同步萎缩。

#### （3）四项正式推论与“平反工人阶级意见”（`#L174-L196`, `PDF p. 249`）
1. 机器发现与有用应用恒增加实物纯产值（短暂间隔后未必增其价值）。
2. 纯产值增加与总产值（无论实物量或价值）减少完全兼容；只要增加纯产值，资本家就有充分动机引机，哪怕总产值大幅萎缩。
3. **经典命题（`#L183-L185`）**：劳动阶级认为使用机器往往损害其利益的意见，**并非出于偏见与错误，而是符合政治经济学的正确原则**。
4. 仅当机器使实物纯产值极大幅度增加以至于**不减少实物总产值**时，全社会各阶级方同步改善（工人经由仆役需求增加、储蓄刺激与消费品低价三重渠道受益）。

#### （4）非机器情境的三大补充：收入支出结构、战后复员与马匹替代（`#L197-L268`, `PDF pp. 249–251`）
- **奢侈品 vs 家仆支出（`#L210-L227`, `PDF p. 250`）**：拥有 £10,000 收入的地主/资本家若如古代男爵般用于雇佣家仆随从（menial servants），比购买华服、家具、马车等奢侈品创造多得多的额外劳动需求（前者除生产衣食外还叠加雇佣家仆本身）。
- **战争开支与战后复员冲击（`#L228-L246`, `PDF p. 250`）**：若战争由当年收入（如 £500 税收）而非侵蚀资本支付，除生产军需外还新增水兵陆军岗位，促进人口增长；战争结束税收退还、富人转购酒类与家具等奢侈品时，战时催生的人口骤然过剩、压低工资、严重恶化劳工境遇（隐指 1815 年拿破仑战后英国复员萧条）。
- **马匹替代人力（`#L247-L268`, `PDF pp. 250–251`）**：农场主将原雇 100 人中 50 人的口粮转喂马匹，若扣除购马资本利息后原料总产出更大，则**纯产值与总产值双双上升**，而人力需求反而下降（劳动者彻底被逐出农业，除非总收入大增使其转入制造业或家仆业）。

#### （5）章末政策转向：反对国家禁止或阻挠机器的四重反论（`#L269-L323`, `PDF pp. 251–252`）
- **明确声明政策边界（`#L269-L270`）**：李嘉图刻意声明，上述论证绝不应被推论为“不应鼓励机器”。
- **第一重限定：现实渐进性与新增储蓄导向（`#L270-L274`）**：算例假设机器骤然发明并大规模转换现有流动资本仅为阐明原理；现实中发明是渐进的，主要决定**新增储蓄与积累资本**的投向，而非直接抽离在岗流动资本。
- **第二重限定：粮价—工资诱导竞争与递减比率（`#L275-L287`）**：资本与人口增长推高粮食生产难度与工资，迫使储蓄资本更高比例流向机器——**“机器与劳动处于持续竞争之中，前者往往要等到劳动涨价后才能投入使用”**（`#L278-L280`）；对比粮食廉价的美国与粮价高昂的英格兰（`#L281-L283`）。资本增加仍会增加劳动需求，但按**递减比率（diminishing ratio）**增长（`#L285-L287`）。
- **第三重限定：年度储蓄的复利补偿（`#L288-L294`）**：实物纯收入增长带来的年度新储蓄会较快形成大于最初损失总产值的基金，从而恢复并改善就业与生活。
- **第四重限定：资本外逃与国际贸易条件惩罚（`#L295-L323`, `PDF pp. 251–252`）**：国家绝不能安全地阻挠机器使用——若资本在本国无法借机器获取最大纯收入，就会外逃国外；国内投资机器只是削弱劳动需求的渐进增速（机器的制造与运转仍需人力），资本外逃却会**彻底消灭**国内劳动需求（`#L295-L303`）。此外，若他国采用机器而本国拒用，本国将被迫输出货币压低物价，并在国际交换中以**国内两日劳动换取国外一日劳动**（`#L315-L323`）。

---

## 三、核心原文直引摘录

> “To an individual with a capital of 20,000l., whose profits were 2000l. per annum, it would be a matter quite indifferent whether his capital would employ a hundred or a thousand men, whether the commodity produced sold for 10,000l., or for 20,000l., provided, in all cases, his profits were not diminished below 2000l.” `[Ch. XXVI, PDF p. 223, ch30#L26-L29]`

> “These were my opinions, and they continue unaltered, as far as regards the landlord and the capitalist; but I am convinced, that the substitution of machinery for human labour, is often very injurious to the interests of the class of labourers. My mistake arose from the supposition, that whenever the net income of a society increased, its gross income would also increase; I now, however, see reason to be satisfied that the one fund, from which landlords and capitalists derive their revenue, may increase, while the other, that upon which the labouring class mainly depend, may diminish, and therefore it follows, if I am right, that the same cause which may increase the net revenue of the country, may at the same time render the population redundant, and deteriorate the condition of the labourer.” `[Ch. XXXI, PDF p. 247, ch35#L64-L73]`

> “3dly. That the opinion entertained by the labouring class, that the employment of machinery is frequently detrimental to their interests, is not founded on prejudice and error, but is conformable to the correct principles of political economy.” `[Ch. XXXI, PDF p. 249, ch35#L183-L185]`

> “The employment of machinery could never be safely discouraged in a State, for if a capital is not allowed to get the greatest net revenue that the use of machinery will afford here, it will be carried abroad, and this must be a much more serious discouragement to the demand for labour, than the most extensive employment of machinery... By investing part of a capital in improved machinery, there will be a diminution in the progressive demand for labour; by exporting it to another country, the demand will be wholly annihilated.” `[Ch. XXXI, PDF p. 251, ch35#L295-L303]`

---

## 四、内在张力与跨文献学术对勘

1. **李嘉图文本自身的结构性张力（严格反单面化）**：
   - 第 31 章前半（`#L64-L185`）在纯理论层面彻底击碎了“纯产值增长必带就业增长”的古典补偿神话，成为后世马克思（1867）、Maxine Berg（1980）与 Acemoglu & Johnson（2024）证伪“生产力大篷车”的最强古典原典；
   - 然而章末（`#L269-L323`）李嘉图又立即以“渐进积累+资本外逃+国际竞争力”筑起自由放任防波堤，拒绝任何国家禁机政策。更深一层看，David Noble（1995）指出，20 世纪后期跨国资本自由流动恰恰利用李嘉图末尾的“资本外逃”逻辑反噬其前半的补偿希望——资本既在本国引入省力机器又同时将新储蓄外流海外，使李嘉图的“年度储蓄国内再吸纳”假设失灵。
2. **与马克思（1867）、Berg（1980）、Acemoglu & Johnson（2024）及 Frey（2019）的对勘**：
   - **Marx (1867)** 在《资本论》第 15 章第 5 节两度直引本章（“机器与劳动处于持续竞争之中”及纯收入增长与过剩人口并存），以此构建固定资本（不变资本）挤压可变资本的资本有机构成提高理论；同时马克思将“马匹替代人力”与手织工慢性凌迟结合，驳斥李嘉图章末“渐进性即缓和痛苦”的安慰；
   - **Maxine Berg (1980)** 指出，李嘉图 1821 年转向在正统经济学界引发地震（McCulloch 震惊反击、Senior 改采防御性“科学”界定），确立了 1815–1848 年“机器问题”从斯密分工论跃向固定资本论的枢纽地位；
   - **Acemoglu & Johnson (2024) / Acemoglu & Restrepo (2019)** 以现代任务模型重述李嘉图洞见：李嘉图的“总产值下跌、纯产值上升”在当代对应“替代效应（压低劳动边际产出与份额）压倒生产率效应”，从而直接证伪“生产力大篷车”，但任务模型指出只要制度引导“新任务复归效应”，即可突破李嘉图“要么忍受失业、要么资本外逃”的二选一僵局。

---

## 五、产出论断卡与待建档学者
- **产出原子论断卡**：
  - `CLM-ricardo-1821-machinery-reduces-gross-produce-and-labor`
  - `CLM-ricardo-1821-fixed-capital-conversion-and-luddite-vindication`
- **待建档学者外键**：`SCH-ricardo-david`（大卫·李嘉图，David Ricardo, 1772–1823）。
