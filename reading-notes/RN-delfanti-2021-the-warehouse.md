---
id: RN-delfanti-2021-the-warehouse
type: reading_note
title: "精读札记：Alessandro Delfanti, *The Warehouse: Workers and Robots at Amazon* (2021)"
updated_at: "2026-12-01"
---

# 精读札记：Alessandro Delfanti, *The Warehouse: Workers and Robots at Amazon* (2021)

- **文献编号 / 书目信息**：Alessandro Delfanti, *The Warehouse: Workers and Robots at Amazon* (London: Pluto Press, 2021)
- **信源等级**：`A级`（学术专著；民族志 + 专利文本分析 + 工会/网评材料；作者为多伦多大学传播学者，立场声明站在工人一边）
- **本地来源目录**：`sources/monographs/delfanti_2021_the_warehouse/`（`needs_ocr: false`，PDF 转换文本，章节文件内含 `[PDF p. xx]` 页码标注；所有引文锚定“章节文件 + 行号 `#Lx-Ly` + PDF 页码”）
- **连续顺读范围（本次实际顺读）**：
  - `toc.md`（全书 13 个文件，193 页）
  - A note on methods（`ch03_a_note_on_methods.md#L1-L41`，PDF p. 8）
  - 1. Relentless（`ch05_1_relentless.md#L1-L1201`，PDF pp. 12–40）
  - 2. Work hard（`ch06_2_work_hard.md#L1-L1052`，PDF pp. 41–65）
  - 3. Have fun（`ch07_3_have_fun.md#L1-L1223`，PDF pp. 66–95）
  - 5. Reimagine now（`ch09_5_reimagine_now.md#L1-L1157`，PDF pp. 123–152）
  - 6. Make history（`ch10_6_make_history.md#L1-L644`，PDF pp. 153–168）
- **未读范围（须在引用时声明）**：`ch04_acknowledgements.md`、`ch08_4_customer_obsession.md`（第 4 章 Customer obsession，PDF pp. 96–122）、`ch11_notes.md`（脚注；所有外部统计的来源与分母均未核对）、`ch12_index.md`。因此本札记**不覆盖第 4 章**（顾客导向与末端配送）论证，也无法核对任何脚注号对应的原始文献。
- **直引转录规则**：保持原文用词与标点；跨行拼接时仅合并换行并恢复行末连字符断词，删除上标脚注数字；多行引文标注首尾行号。

---

## 一、论证结构图

```mermaid
flowchart TD
    M["方法与立场（Note on methods）<br/>2017–2021 访谈 + 数以万计匿名网评 + 现场参访 + 专利/招聘/股东信文本<br/>主场域：意大利 Piacenza 的 MXP5；立场：站在工人一边"]
    C1["Ch.1 Relentless<br/>仓库=数字工厂：旧式专制 + 算法组织<br/>双轨雇佣、预备军、重塑 Piacenza 的劳动力构成"]
    C2["Ch.2 Work hard<br/>扫描枪=任务拆解与节奏器<br/>混沌存储=机器剥夺；Kiva 提速且更危险"]
    C3["Ch.3 Have fun<br/>管理 by fun + management by stress<br/>全景监控、TOT、ADAPT、游戏化、反工会情报"]
    C5["Ch.5 Reimagine now<br/>re:MARS 与专利：人机共存而非全自动<br/>人=机器的传感器与训练者；‘增强’专制的未来"]
    C6["Ch.6 Make history<br/>组织化、罢工、瓶颈与冗余<br/>个体抵抗与退出的限度；counterlogistics"]
    M --> C1 --> C2 --> C3 --> C5 --> C6
    C1 -. 工人主义 Alquati / Tronti / Panzieri .-> C6
    C3 -. Burawoy 工厂专制与 making out .-> C6
```

### 理论预设与方法论边界
- **理论底座**：意大利工人主义（operaismo：Alquati、Tronti、Panzieri，ch05#L1135-L1161）、劳动过程理论（Braverman，ch06#L974-L978；Taylor，ch06#L97-L110）、Burawoy 的 factory despotism 与 making out（ch07#L481-L496, #L1078-L1079）、Foucault 全景敞视（ch07#L566-L591）、Gramsci 强制 + 同意（ch07#L1188-L1191）、数字资本主义/监控资本主义（Zuboff，ch06#L986-L995）。
- **核心靶子**：资本主义技术中性与“颠覆式创新”神话（ch05#L698-L766 “myth of redemption”）、认为自动化将很快消灭仓库工作的“全自动化/lights-out”叙事（ch09#L169-L181）、“员工即所有者”与“fun”的企业文化修辞（ch05#L779-L789；ch07#L1201-L1209）。
- **经验边界**：以意大利 MXP5 为主，辅以美国、加拿大、德国、西班牙材料；多数材料为化名/合成人物的访谈与匿名网评（ch03#L23-L27）；专利仅是意图线索，不是已部署技术（ch09#L229-L265）；脚注来源（ch11）未读。

---

## 二、核心论断与一字不差原文直引

### 1. 仓库是“数字工厂”：新旧专制并存（Ch.1）
- **定位**：`ch05_1_relentless.md#L1120-L1127`（PDF p. 38）
> “Like in a factory, workers must be convinced and motivated, and to this end Amazon relies on a despotic and paternalistic workplace environment. But management is augmented by the use of digital surveillance to monitor labor and control workers’ performance, and by organizational techniques built upon the myth of progress offered by the high-tech corporation. The clockwork has been replaced by the algorithm, but workers still have to synchronize with the rhythms of work dictated by machinery.” `[Ch.1, ch05#L1120-L1127]`

### 2. 技术承担控制功能，而不仅是后勤功能（Ch.2）
- **定位**：`ch06_2_work_hard.md#L88-L95`（PDF p. 43）
> “Technology, in sum, makes fulfillment and delivery possible—not only by enabling logistics, but also by enabling Amazon’s control over its workers.” `[Ch.2, ch06#L93-L95]`

### 3. 混沌存储 = 机器剥夺 + 劳动可替换
- **定位**：`ch06_2_work_hard.md#L344-L348`, `#L484-L486`, `#L496-L501`（PDF pp. 49, 52）
> “Inventory in the pick tower is based on so-called “organized disorder” or “chaotic storage” logics. Instead of storing items by category on dedicated shelves—phone covers here, toilet paper rolls there—Amazon stores them in seemingly random locations, and any given cell may contain any combination of different items.” `[Ch.2, ch06#L344-L348]`

> “Thus, chaotic storage and the monopoly it gives Amazon over warehouse inventory information is a form of worker dispossession by machine.” `[Ch.2, ch06#L484-L486]`

> “Amazon replaces this arrangement with a complex process that involves hundreds of stowers generating a chaotic, algorithmically managed form of inventory that no human being can know in its entirety. So, labor becomes more disposable and easier to squeeze and exploit in subsequent processes like picking.” `[Ch.2, ch06#L496-L501]`

### 4. 机器人提速、提高伤害率，仍不能替代人
- **定位**：`ch06_2_work_hard.md#L884-L885`, `#L937-L944`（PDF pp. 61, 63）
> “Because Kiva robots are used to speed up work, workers find themselves trying to catch up with quotas that may be up to four times higher than in a non-robotized fulfillment center. For instance, pickers have reported increasing their rate from 100 to 400 items per hour after robots were introduced.” `[Ch.2, ch06#L937-L942]`

### 5. 监控、TOT 与结果的不确定性（Ch.3）
- **定位**：`ch07_3_have_fun.md#L560-L565`, `#L902-L907`（PDF pp. 79, 87）
> “Hundreds of ubiquitous security cameras record footage from the entire building, and supervisors and spies are tasked with spotting collective organizing and union activity.” `[Ch.3, ch07#L559-L562]`

> “At JFK8 in New York City, termination based on TOT was rare, but workers did not know: the goal, as per leaked internal guidelines, was to “create an environment [where] associates know we are auditing for TOT,” thus increasing anxiety to the point that workers would track their breaks in a notebook, just in case.” `[Ch.3, ch07#L902-L907]`

### 6. 乐趣与压力是一体两面
- **定位**：`ch07_3_have_fun.md#L92-L94`, `#L1055-L1057`（PDF pp. 68, 91）
> “But for the firm, there is no contradiction. From Amazon’s perspective, both fun and stress are effective.” `[Ch.3, ch07#L92-L94]`

> “The coexistence of management by fun and management by stress is far from paradoxical. It is the product of Amazon’s dream of broadening and tightening its control over workers.” `[Ch.3, ch07#L1055-L1057]`

### 7. 未来：人机共存下的“增强”专制（Ch.5）
- **定位**：`ch09_5_reimagine_now.md#L175-L181`, `#L545-L548`, `#L589-L591`（PDF pp. 127, 136–137）
> “But Amazon isn’t actually planning the elimination of workers from the warehouse. Despite the hype Amazon and its futurists build around automation, the company is actually much more pragmatic about the continued need for human labor. Workers will remain because they are cheaper and easier to control and discard than robots. What Amazon is dreaming of are new ways to squeeze value out of them. To treat them like robots.” `[Ch.5, ch09#L175-L181]`

> “This technology has the potential to further augment workplace despotism, making warehouse workers and their labor further transparent to management.” `[Ch.5, ch09#L589-L591]`

> “Power relations between labor and capital are even more important. The future is not just a top-down imposition: it can be struggled over. Capital’s plan, in sum, is not omnipotent.” `[Ch.5, ch09#L1144-L1147]`

### 8. 高流动、组织化与退出的限度（Ch.6）
- **定位**：`ch10_6_make_history.md#L432-L436`, `#L443-L446`, `#L451-L452`（PDF p. 163）
> “Actually, high turnover rates represent a concrete barrier to organizing, as many disgruntled workers quit instead of fighting within Amazon. As I was told by the West coast organizer, “the moment they are agitated enough to get involved, they are also agitated enough to quit.”” `[Ch.6, ch10#L432-L436]`

> “Finally, quitting may play into Amazon’s hands, since the company does not exactly shy away from worker turnover. Rather, it treats it as a core feature of its business model, going so far as to engender planned employee obsolescence.” `[Ch.6, ch10#L443-L446]`

### 9. 罢工与瓶颈：counterlogistics
- **定位**：`ch10_6_make_history.md#L489-L495`, `#L502-L504`, `#L525-L529`（PDF pp. 164–165）
> “MXP5 has gone on strike around Black Friday, and even before the first strike in 2017, workers had started declaring a state of agitation during peaks to safeguard workers willing to refuse the imposition of overtime exactly when Amazon needs it the most.” `[Ch.6, ch10#L491-L495]`

> “To confront Amazon’s resilient logistical system, what is needed is a counterlogistics of struggles—a networked organization that has the ability to rise up tactically to overcome the organizational and technological obstacles put in place by the corporation.” `[Ch.6, ch10#L525-L528]`

---

## 三、核心概念操作化与关键定量/经验口径记录

### 核心概念操作化表
| 概念 | Delfanti (2021) 的特定操作化界定 | 文本锚点 |
| :--- | :--- | :--- |
| **Fulfillment center (FC) / MXP5** | 以机场代码命名（MXP=Malpensa），“sortable”与“non-sortable”两类；MXP5 位于 Castel San Giovanni，2011 年开业；Piacenza 为作者家乡 | `ch05#L10-L38`, `#L603-L622` |
| **Mechanical Sensei / 算法管理** | 由算法确定拣货仓库、分派任务给工人，扫描枪是中介；作者引 Aneesh 的“algocracy” | `ch06#L61-L66`, `#L241-L268` |
| **Chaotic storage（混沌存储/organized disorder）** | 不按品类存放，随机格位；两条规则（副本分散、同类不同格/不相邻）；扫描枪记录位置；1970s 已有，Amazon“perfected” | `ch06#L344-L378`, `#L412-L436` |
| **Dispossession by machine（机器剥夺）** | 工人不再需要“be there”来积累存货知识；知识由位于仓库之外的全球系统垄断，使劳动更可替换 | `ch06#L484-L501` |
| **Amazon pace / make rate** | “fastest possible walk”（非跑步）；管理压力要求每小时拾取目标（书中举例 70 或 100）；不按件计酬 | `ch06#L562-L566`, `#L608-L612` |
| **TOT（time off task）/ TOT points / ADAPT** | 超出阈值的离岗时间累计 TOT 点，导致警告与续约风险；ADAPT 软件追踪工人是否达成每小时配额；**书中无具体分钟阈值** | `ch07#L563-L565`, `#L613-L631` |
| **Management by fun / by stress** | “simultaneously managed by fun and by stress”；fun：简报、特殊日、power hour、游戏；stress：目标、写警告、不续约；引 Reese & Struna | `ch07#L38-L39`, `#L92-L94`, `#L938-L939` |
| **Gamification** | “employer-imposed game … designed to reinforce the goals and purpose of the employer” | `ch07#L405-L410` |
| **Despotism / “augment”** | 借 Burawoy 的 factory despotism 与 Panzieri 的“technical and despotic moments”；监控技术“extends, or augments, management’s ability”；**无独立定义的“augmented despotism”术语** | `ch07#L1059-L1062`, `#L1078-L1079`, `#L1094-L1096`；`ch09#L589-L591` |
| **Planned employee obsolescence / reserve army** | 高流动与派遣工使公司能“adjust the size of the workforce”；预备军源于 2008 年危机后失业群体与外来劳动力；不是离职率指标 | `ch05#L405-L409`, `#L441-L447`, `#L1128-L1131`；`ch10#L443-L448` |
| **Counterlogistics（反物流）** | 在“bottleneck”与冗余网络中，工会需要多点同时行动；2021-03-22 全国罢工为首次尝试 | `ch10#L497-L561` |
| **Humanly extended machines** | 工人是机器感知与行动的延伸；引 Licklider 与 LeCavalier；专利中的“human operator”可由人或机器担任 | `ch09#L793-L799`, `#L1039-L1060` |

### 文中关键定量与经验口径汇总（供交叉核验）
- **MXP5 规模**：`ch05#L37-L38`——“more than 3,000 workers organized in shifts, 24/7”；`ch05#L991-L994`——旺季班次可需“up to 3,000 workers, about twice as many as the full-time associates who work at the warehouse year-round”。口径不一致：全场合计 vs. 旺季班次需求；书中无精确全职/临时人数。
- **Amazon 全球劳动力**：2008 年 20,000 → 2013 年 >100,000，年增速 >30%，2011 年最高 66%（`ch05#L445-L447`）；2011 年 30,000，2021 年初 1.2 million（`ch05#L181-L185`）；2019 到 2021 年初增长 62%（`ch05#L453-L454`）。
- **双轨雇佣与 MOG 合同**：直聘 vs. 派遣，全国合同保障项见 `ch05#L938-L943`；MOG 合同“say ten per week, for a minimum of one month”（`ch05#L957-L959`，举例性数值），24 小时通知（`ch05#L959-L960`）。
- **人口构成**：美国仓库员工近半数 35 岁以下（`ch05#L1014-L1016`，引美国人口普查局数据）；2020 年底 Amazon 员工中 Black 26%、Latinx 22%，管理层中白人占 56%、男性占全球管理者 70% 以上（`ch05#L1021-L1029`，来源为公司数据，未核对脚注）。
- **拾取速率与伤害**：Kiva 仓库 rate 可“up to four times”，100→400 件/小时，FCO1 要求 500 件/小时，Kiva 仓库伤害率比无机器人仓库高 50%（`ch06#L937-L944`）；美国 Amazon 内部报告，2016–2019 伤害上升，最后一年 14,000 起严重伤害，每 100 名雇员 7.7 起，近乎行业平均两倍（`ch06#L653-L658`）。
- **监控与反工会情报**：2020 年 amazon.jobs 招聘“labour organizing threats”分析师（`ch07#L747-L750`）；Whole Foods 的“unionization risk score”依据员工族裔与流动率等（`ch07#L685-L689`）。
- **专利语料**：2015–2019 年 Amazon Technologies “almost 9,000”项专利，“more than 1,000”与仓库库存管理有关（`ch09#L217-L220`）；2019 年单年提交 “over 2,000”（`ch09#L212`）；Kiva 2012 年被收购，价格“over $700 million”，现部署“over 200,000”机器人（`ch09#L150-L157`）。
- **皮亚琴察工会事件**：2017-11-24 罢工（`ch05#L101-L103`）；2020 年 3 月病假潮“up to 30% … not clocking in”（`ch10#L361-L363`）；2021-03-22 全国罢工，伦巴第“250,000 orders were not delivered”（`ch10#L545-L546`）；2021 年 5 月 MXP5 选举，首个意大利 Amazon 仓库正式代表，“50% quorum”（`ch10#L204-L207`）。

---

## 四、可供概念系谱与图谱官吸收的跨时期联系

1. **“技术→工人→控制”的 270 年连续谱的一端**：Delfanti 把 Taylor（1880s 起，ch06#L97-L110）、Ford 的 Service Department 与 1930s 企业家长制（ch07#L1122-L1139）、1960s FIAT/工人主义（ch06#L979-L983；ch10#L277-L288）、Burawoy 1970s making out（ch07#L478-L496）与当代算法管理并置，主张数字仓库是“digital version of the tumultuous heyday of early industrial capitalism”（ch05#L1110-L1111）。本书提供**当代仓储劳动**的节点，而非 1811–1816 卢德史料。
2. **与卢德主义的有限接口**：卢德仅在 ch09#L352-L355 作为技术性失业焦虑谱系出现；仓库工人的行动是错放商品、放慢 Amazon pace、拒绝加班、罢工与工会化，而非毁机。建议图谱官不要给本书挂 `CON-machine-breaking` 直接支持边；对 `CON-luddism` 仅设“参照/类比”弱边，并要求在 2.2 时效边表中注明“作者自身未自称卢德式”。
3. **与既有争鸣卡的挂接**：
   - `DEB-automation-productivity-bandwagon`（核心卡含 `CON-algorithmic-management`、`CON-deskilling-labor-process`；视角含 `ethnographic-micro`）：Delfanti 提供微观车间层的**反证线索**——自动化加深下，劳动被重组、速率与伤害率提高，而非被消灭；但本书不含宏观就业/工资数据。
   - `DEB-luddism-to-neo-luddism-continuity`（仅据文件名与既有 Mueller 札记所述；本次未读该卡正文，挂接须由 `graph-curator` 复核）：Delfanti 的“refusal of work 若不被政治化只是自保策略”可作为“当代劳动抵抗是否属卢德式连续”的对照资料。
4. **与既有论断卡的衔接**（均已确认文件存在）：`CLM-braverman-1974-machinery-as-capital-control-tool`、`CLM-braverman-1974-separation-of-conception-and-execution`、`CLM-taylor-1911-time-study-and-shop-floor-knowledge-monopoly`（混沌存储与扫描枪的任务拆解）；`CLM-burawoy-1979-making-out-game-obscuring-and-securing-surplus`、`CLM-scott-1985-everyday-resistance-and-covert-sabotage`（游戏化与日常抵抗）；平行研究另有 `CLM-wood-2019-algorithmic-management-autonomy-paradox`、`CLM-cant-2019-black-box-algorithmic-management-and-riders`、`CLM-woodcock-2021-platform-strikes-and-algorithmic-resistance`，可作平台劳动对照。
5. **本次产出的论断卡**：
   - `CLM-delfanti-2021-augmented-despotism-and-chaotic-storage`
   - `CLM-delfanti-2021-churn-regime-and-warehouse-worker-struggles`

---

## 五、供 `dialectic-auditor` 的方法论张力

1. **立场与取样偏斜**：作者自陈“sides with workers”、与劳工运动关系密切、Piacenza 是家乡（ch03#L11-L17）；受访者含大量工会积极分子，且人物经改名、合并或拆分（ch03#L23-L27）。需追问：被引用的“Maria / Zak / Peppino / Elisa”等是否能作独立证据，以及“cynicism = disidentification”这样的解释（ch07#L194-L198）是否为作者推断。书中同时承认存在“positive experience”工人与高评分（ch03#L17-L19；ch10#L461-L468），需并置。
2. **“增强专制”不是书中术语**：核心语汇是 despotism（借 Burawoy/Panzieri）+ “augment”的动词用法；将其固化为作者的命名概念会过度归因。ch05–ch10 所读文本中**未发现 “augmented despotism” 作为被定义术语**。
3. **专利证据的推断跳跃**：作者自己提示专利可能不会被实现，或只是诉讼“jamming devices”（ch09#L229-L244），同时又把“human operator”读作人机共存与工人被“extension”化的证据（ch09#L1039-L1060）。需检验：从专利措辞推断“资方意图”是否强于技术可行性与成本约束；专利语料是否有选择性（9,000 项中的 1,000 余项）。
4. **“高流动”缺定量口径**：本札记所读章节未给出 MXP5 年更替率、临时工转正率或流动成本。未细读的第 4 章 ch08#L467-L478 转引 NELP 的加州部分设施年更替率估计，可高达 200%；ch05#L37-L38 与 #L991-L994 的“3,000”口径差异也未被解释。图谱官在写 `CON-algorithmic-management` 边时不得把“高流动”写成统计事实。
5. **数字的二手来源与口径**：伤害率（7.7/100、14,000）、Kiva 仓库高 50%、30% 缺勤、250,000 单未送达，均为转述外部报告或工会估计（ch06#L653-L658, #L944；ch10#L362-L363, #L545-L546），脚注（ch11）本次未读；分母与统计窗口须回查。
6. **内部不一致**：BHM1 投票失败月份（ch07#L1043 记 March 2021；ch10#L203 记 April 2021）；“more than 3,000 workers”与“up to 3,000 workers”口径。
7. **自动化论证的两面性**：一方面“Amazon isn’t actually planning the elimination of workers”（ch09#L175-L181），另一方面“it is planning to introduce automation that reduces its dependence on human labor—although it may never be able to do away with it”（ch10#L449-L451），并承认“their number could be reduced”（ch09#L1108-L1109）。书中未区分短期、长期与不同类型仓库，宏观就业影响不可由此推出。
8. **工会成果的覆盖偏斜与归因**：成果（夜班加薪、排班控制）归因于“union presence and the 2017 strike”（ch05#L493-L497），但并无对照组或计量识别；惠及对象主要是全职核心工，临时工覆盖极低（ch10#L272-L277）。
9. **对“卢德式”解读的限界**：仓库工人的微抵抗是否应归入“卢德主义/新卢德主义”，作者本人并未这样命名；引用本书支持“卢德连续谱系”时需作者自述之外的论证（可对照 Mueller 2021 对“阶级卢德主义”的处理）。
10. **未读第 4 章与注释**：Customer obsession 一章（配送、顾客与社会再生产）及所有脚注未纳入本次精读；涉及“顾客视角”“末端配送工人”的论断仅依第 1、6 章零星表述，需另派 `close-reader` 补读。
