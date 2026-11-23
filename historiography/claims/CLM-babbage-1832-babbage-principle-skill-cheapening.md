---
id: CLM-babbage-1832-babbage-principle-skill-cheapening
type: claim
scholar: SCH-babbage-charles
work_title: "On the Economy of Machinery and Manufactures"
publication_year: 1832
source_tier: S
local_source_path: "sources/monographs/babbage_1832_economy_machinery/ch04_chapter_19.md#L227-L593"
original_pages: "Preface (1832), Ch. 19 §§217–238, Ch. 20 §§241–252, Ch. 22 §§263–265 (EPUB: 4238-0/4.txt.html, ch00#L309-L316, ch04#L67-L870, L1111-L1223)"
targets_cards:
  - CON-deskilling-labor-process
  - CON-technological-determinism
  - CON-algorithmic-management
debate: DEB-automation-productivity-bandwagon
perspectives:
  - marxist-labor-process
  - sts-technopolitics
  - quantitative-cliometric
supports:
  - CLM-braverman-1974-babbage-principle-and-labor-cheapening
  - CLM-berg-1980-ricardo-babbage-ure-ideological-turn
rebuts: []
qualifies:
  - CLM-braverman-1974-babbage-principle-and-labor-cheapening
  - CLM-marglin-1974-division-of-labor-and-putting-out-control
---

## 核心论断命题（Thesis）
查尔斯·巴贝奇在 1832 年《论机器与制造业的经济》第 19–20 章提出后世所称的**“巴贝奇原则”（Babbage Principle）**一手原典：亚当·斯密以提升单人熟练度、节省换工时间与启发工具发明解释分工致廉并不完整，工厂制拆解工序最核心、最具影响力的经济驱动力在于**按每道子工序所需的最低技能与体力精准分段购买廉价劳动力**，从而避免高薪全能工匠将大部分工时消耗在低技能动作上；巴贝奇进而证明该原则**同等适用于脑力劳动**（如法国 Prony 三级对数表计算工场），且最终可通过计算引擎等机械整体替代最底层的常规脑力作业。

## 论证链条与经验依据（Reasoning & Evidence）
1. **超越亚当·斯密三因论与自承 Gioja 先行权**：在综述学习缩短（且因易学吸引父母送子女入行、扩大供给进而**压低工资**，`§218, ch04#L112-L117`）、学习耗料减少、换工与换具省时、重复增熟（明指 3–4 年后即非恒久优势，`§223`）及工具改良六因后，巴贝奇在 `§226` 指出斯密遗漏了最关键的“精确购劳”原理，同时在初版序言与第 19 章注 1 坦承意大利学者 **Melchiorre Gioja**（1815, *Nuovo Prospetto delle Scienze Economiche*, tom. i, capo iv）已先行提出此理（`ch00#L309-L316`, `ch04#L588-L593`）。
2. **英国“十一号”制针厂 10 人 7 工序精确工时与日薪核算表（`§228–238, ch04#L265-L553`）**：
   - 每磅 5,546 枚别针由 **4 名成年男工、4 名女工与 2 名童工**（共 10 人）顺次耗时 **7.6892 小时**完成，人工总成本仅 **12.8732 便士（约 1s. 1d.）**；
   - 内部日薪阶梯跨度高达 **16 倍**：最低为绕丝男童 **4.5d.** 与拉直幼女 **6d.**，中层为女工拉直 1s.、铆针头 1s. 3d.（独占 **4.0000 小时**，逾总工时一半）、插纸 1s. 6d.、镀锡女工 3s.，顶层为男工拉丝 3s. 3d.、磨尖 5s. 3d.、剪针头 5s. 4.5d.、镀锡 **6s. 0d.**（`§236, ch04#L460-L482`）；
   - **3.75 倍成本反事实测算（`§238 [EPUB 误印 338], ch04#L513-L538`）**：高薪三工序（磨尖、剪头、镀锡）合计仅占全流程工时不足 **1/17**。即便由日薪 6s. 的全能男工在完全相同的 7.6892 小时内独力完成，总人工费仍将暴涨至 **46.14 便士（约 3s. 10d.）**——原文明确核算为分工成本的 **“三又四分之三倍（three times and three quarters as much）”**（精确算术比 3.58×）。缝衣针（needles）跨度更达 **40 倍**（干磨针尖熟练男工 7s.–20s./日 vs 童工 6d./日，`ch04#L543-L553`）。
3. **向脑力劳动的直接外推与差分机替代前景（Ch. 20，`§241–250, ch04#L597-L834`）**：
   - 详述法国数学家 **M. de Prony** 编纂 17 卷对开本对数/三角表时将脑力计算拆为三级工厂：第一级 5–6 名顶尖数学家择定分析公式；第二级 7–8 名中级数学者转化数值并实施无需重算的抽验核查；第三级 **60–80 名廉价计算员**仅做加减运算——巴贝奇特别记述其中 **9/10 不懂加减之外的算术，却比知识广博者算得更准**（`§244, ch04#L699-L707`）；
   - 将 Prony 三级构架直接类比棉丝大厂（设计师→工程师/监工→低技能看机工，`§246`），并明言其正在研制的**差分机（calculating engine）将整体取代第三级脑力劳动者**（`§245, ch04#L719-L724`）。
4. **延伸至大工厂整数倍规模与家庭外包校验边界（Ch. 22，`§263–265, ch04#L1111-L1223`）**：为使各技能档位工时满载，工厂雇员数须为最小分工团队的整数倍（如 Mordan 钢笔厂 6 台冲压机 1:2:3 配比）；且家庭外包制唯有在能快捷核验质量与防范原料偷窃（embezzlement）时方可行（`§264, ch04#L1178-L1184`）。

## 原文直引（Verbatim Quote）
> "That the master manufacturer, by dividing the work to be executed into different processes, each requiring different degrees of skill or of force, can purchase exactly that precise quantity of both which is necessary for each process; whereas, if the whole work were executed by one workman, that person must possess sufficient skill to perform the most difficult, and sufficient strength to execute the most laborious, of the operations into which the art is divided." `[Ch. 19, §226, ch04_chapter_19.md#L245-L252]`

> "If, therefore, we were to employ, for all the processes, the man who whitens the pins, and who earns 6s. per day, even supposing that he could make the pound of pins in an equally short time, yet we must pay him for his time 46.14 pence, or about 3s. 10d. The pins would therefore cost, in making, three times and three quarters as much as they now do by the application of the division of labour." `[Ch. 19, §238 (printed 338), ch04_chapter_19.md#L532-L538]`

> "We have seen, then, that the effect of the division of labour, both in mechanical and in mental operations, is, that it enables us to purchase and apply to each process precisely that quantity of skill and knowledge which is required for it: we avoid employing any part of the time of a man who can get eight or ten shillings a day by his skill in tempering needles, in turning a wheel, which can be done for sixpence a day; and we equally avoid the loss arising from the employment of an accomplished mathematician in performing the lowest processes of arithmetic." `[Ch. 20, §250, ch04_chapter_19.md#L825-L834]`

## 语境说明与局限提示
- **一手历史思想原典定位（`S级`）**：巴贝奇本意在于从工程—成本理性角度为工业资本主义阐明最经济的分工核算规律，客观上却替马克思《资本论》与 Braverman（1974）提供了“资本主义分工的社会降价本质”最坦白的一手资方账本；Ch. 20 脑力分级与机器代算更直接预演了 20 世纪白领去技能化与 21 世纪 AI 数据标注微任务拆解。
- **对既有二手引证的精细校准**：（1）校准 `CLM-braverman-1974-babbage-principle-and-labor-cheapening`：原典措辞是 **“三又四分之三倍”（three times and three quarters）**，表内算术比 46.14/12.8732 ≈ **3.58 倍**（3.75 是巴贝奇的说法，不是表内比值；非中译概述之“增加一倍以上”），且巴贝奇已明确申明 Gioja（1815）优先权并将原则系统延展至脑力计算；（2）对话 `CLM-marglin-1974-division-of-labor-and-putting-out-control`：Marglin 引 Ashton（1925）账簿证成年男工工序薪差极微，而巴贝奇 1832 年实测表证明在引入**性别与童工分层**后工序工资跨度高达 16 倍（男工内部亦近 2 倍），表明“按最低技能廉价购劳”与“分而治之制造中介依赖”在早期工业化中并行发力；同时巴贝奇 `§264` 关于防偷料校验条件的论述反过来为 Marglin 工厂规训论提供了直接的一手佐证。
