---
id: RN-smith-1776-division-of-labor-and-combinations
type: reading_note
scholar: SCH-smith-adam
work_title: "An Inquiry into the Nature and Causes of the Wealth of Nations (Book I Ch. I–III, Ch. VIII; Book V Ch. I)"
publication_year: 1776
source_tier: S
local_sources:
  - "sources/monographs/smith_1776_wealth_of_nations/ch04_i.md"
  - "sources/monographs/smith_1776_wealth_of_nations/ch05_ii.md"
  - "sources/monographs/smith_1776_wealth_of_nations/ch06_iii.md"
  - "sources/monographs/smith_1776_wealth_of_nations/ch11_viii.md"
  - "sources/monographs/smith_1776_wealth_of_nations/ch35_i.md"
related_claims:
  - CLM-smith-1776-division-of-labor-and-worker-torpor
  - CLM-smith-1776-tacit-combinations-of-masters-vs-workmen
perspectives:
  - historical-comparative
  - weberian-institutional
  - marxist-labor-process
  - moral-economy-labor-history
updated_at: "2026-11-24"
---

# 精读札记：Adam Smith (1776), *The Wealth of Nations* (Book I Ch. I–III, VIII & Book V Ch. I)

- **版本与文献定位**：本精读对象为亚当·斯密（Adam Smith）1776 年《国富论》（*An Inquiry into the Nature and Causes of the Wealth of Nations*）公有领域完整电子版（EPUB 拆章本，`source_tier: S`），连续顺读五章关键原典：第一篇第 1 章《论分工》（`ch04_i.md`, 63 行）、第 2 章《论分工的原由》（`ch05_ii.md`, 25 行）、第 3 章《论分工受市场范围的限制》（`ch06_iii.md`, 36 行）、第 8 章《论劳动工资》（`ch11_viii.md`, 167 行）以及第五篇第 1 章《论君主或国家的费用》（`ch35_i.md`, 659 行，重点精读第 3 部分第 2 节《论青年教育机构的费用》）。
- **核心学术位置**：与后世自由放任漫画化标签截然不同，1776 年《国富论》内部蕴含着对早期资本主义分工、机械发明与劳资权力不对称极为清醒且充满张力的双面洞察：一方面，斯密在第一篇第 1–3 章热情讴歌制针厂分工与“普遍富裕”，并认为极细化分工促使普通工人发明机器；另一方面，他在第一篇第 8 章以毫不留情的冷峻笔触揭露雇主间普遍存在的“默契、经常且统一的结社（tacit, but constant and uniform combination）”及议会立法偏袒资方的不对称压迫，更在第五篇第 1 章发出震撼后世的警世预言——听任极细化分工发展将使大多数劳工沦为“人类所能变成的最愚蠢无知之生物”，并呼吁国家兴办公共教育加以救济。

---

## 一、五章贯通论证结构图

```mermaid
flowchart TD
    A["1. Book I Ch. I-III：分工、交换倾向与市场边界（ch04-ch06）— 制针厂18道工序10人日产48,000针；熟练度+省时+工人/哲学家发明机器；哲学家与搬运工天赋差异源于习俗分工；水运扩市"]
    B["2. Book I Ch. VIII：工资契约与雇主默契结社（ch11#L8-L45）— 欧洲20雇工对1独立工匠；雇主人数少+法律不禁止反而严惩工人+资本能撑1-2年 vs 工人难撑1周；默契常设压薪结社"]
    C["3. Book I Ch. VIII后半：增长破结社、计件过劳与工资—机械互动（ch11#L46-L166）— 唯国民财富持续增长迫使雇主竞价；反对低薪重商主义；伦敦木匠计件过劳仅保8年壮力；高薪诱发资本细化分工配良机"]
    D["4. Book V Ch. I Pt. II-III：财产政府、分工致钝与公共教育补救（ch35#L97-L524）— 民事政府保护有产者防无产者；极细化分工毁伤劳工智力/社会/尚武美德；苏格兰教区学校+基础几何力学+既防精神残废又稳秩序"]

    A --> B
    B --> C
    C --> D
```

---

## 二、逐章连续顺读细目与精确锚点

### 1. 第一篇第 1–3 章：分工生产力飞跃、机器发明与“天赋平等”前提（`ch04_i.md`, `ch05_ii.md`, `ch06_iii.md`）
- **制针厂定量典范（`ch04_i.md#L15-L21`）**：未经训练者终日难制 1 枚针、绝难逾 20 枚；制针业细分为**约 18 道独立工序**（抽丝、拉直、截断、削尖、磨顶、2–3 道制针头、装头、镀白、装纸等）。斯密亲见一家仅雇 **10 名工人**且机械配备简陋的小工场（部分工人兼做 2–3 道工序），全力开工日产约 **12 磅**针，每磅逾 **4,000 枚**中等针，合计日产 **>48,000 枚**（人均 **4,800 枚/日**），较各自独立制作高出 **240 倍至 4,800 倍**（`#L21`）。
- **农业分工受限（`ch04_i.md#L22-L28`）**：因农时随季节轮转，犁地、耙地、播种、收割难以像木匠与铁匠般彻底分离，故富国在制造业对穷国（如波兰）的压倒性优势远大于农业。
- **分工增产三机制（`ch04_i.md#L31-L59`）**：
  1. **熟练度提升（`#L35-L41`）**：以制钉为例——普通铁匠日制 200–300 枚劣钉，兼制钉铁匠日制 800–1,000 枚，而 20 岁以下专职制钉男童日产逾 **2,300 枚**。
  2. **节省换工耗时（`#L42-L44`）**：兼耕小农场的乡村织工往返织机与田间不仅耗时，更易养成“闲逛晃荡与懒散粗心（sauntering and indolent careless application）”的习性。
  3. **催生省力机器发明（`#L45-L59`）**：斯密此时乐观判断，分工将工人全部注意力聚焦于单一简单对象，故高度分工制造业的大量机器原本出自**普通工人（common workmen）**之手——举早期蒸汽机（fire-engine）管阀男童贪玩、以绳索将阀柄系于机器他部实现自动开闭的著名案例（`#L53-L55`）；同时补充许多改良出自专门化的**机器制造匠**及“无所事事而观察一切”的**哲学家/思辨者（philosophers or men of speculation）**（`#L57-L59`）。
- **“普遍富裕”图景（`ch04_i.md#L61-L62`）**：普通日工身上粗糙的羊毛外套背后凝聚牧羊人、分拣、梳毛、染工、纺工、织工、漂洗、远洋水手、矿工、铁匠等成千上万人协作，令文明国节俭农夫的日用起居胜过统御万名赤身野蛮人的非洲国王。
- **交换倾向与天赋平等观（`ch05_ii.md#L8-L25`）**：分工非人类远见设计，而是人类独有“互通有无、物物交换（truck, barter, and exchange）”倾向的缓进产物；名句“我们指望得到晚餐，不是出于屠夫、酿酒师或面包师的仁慈，而是出于他们对自身利益的关切”（`#L15`）。关键人类学前提（`#L19-L23`）：**“哲学家与普通街头搬运工之间最悬殊的性格差异，似乎与其说是源于天性，不如说是源于习惯、风俗与教育”**——幼年六至八岁前几乎无别，进入不同职业后方日渐拉大（此说直接构成第五篇批判分工致人愚钝的规范支点！）。
- **市场范围限制分工与水运优势（`ch06_iii.md#L8-L35`）**：苏格兰高地偏乡一名日产 1,000 枚、年产 300,000 枚的制钉工甚至卖不掉 1,000 枚（一日产量，`#L9`）；水运大幅拓展市场——伦敦至爱丁堡 6 周往返，1 辆宽轮大车（2 人、8 马）运 4 吨，1 艘海船（6–8 人）运 **200 吨**，相当于 50 辆大车、100 人、400 匹马（`#L10-L12`）。

### 2. 第一篇第 8 章：《论劳动工资》——资方默契结社、立法偏袒与计件过劳（`ch11_viii.md`, `#L8-L166`）
- **雇佣社会的结构现实（`#L8-L34`）**：土地私有（地租为第一重扣除）与资本积累（利润为第二重扣除）终结了“劳动者享有全部劳动产物”的原始状态；在欧洲各地，**每 20 名受雇于雇主的工人中仅有 1 名独立工匠**（`#L34`）。
- **劳资利益对立与三重结构不对称（`#L35-L45`）**：
  - 工资取决于双方契约，**“而双方的利益绝不一致。工人想尽量多拿，雇主想尽量少给。前者倾向结社以提高工资，后者倾向结社以压低工资”**（`#L35`）。
  - **雇主压倒性优势三支柱（`#L36-L40`）**：① 雇主人数少，极易串通；② **法律赤裸偏袒**——“法律授权、或至少不禁止雇主的结社，却禁止工人的结社。**我们没有任何议会法案禁止为压低工价而结社，却有大量法案禁止为提高工价而结社**”（`#L36-L40`）；③ **耗得起的时间差**——地主、农场主、厂主或商人即便不雇一人，凭积蓄通常可撑**一两年**；而**许多工人失业一周便难糊口，少数能撑一个月，几乎无人能撑一年**（`#L40`）。
  - **雇主的“默契、经常且统一的结社”（`#L41`）**：斥责以为雇主极少结社者“既不懂世情也不懂本题”；**“雇主随时随地都处于一种默契的、但经常而统一的结社之中，绝不将工资提高到现行水平之上”**，打破此默契会遭邻里同行唾弃；此外雇主还常在“极其沉默与秘密（utmost silence and secrecy）”中结成特定同盟将工资压至现行水平之下，工人若默默屈服则外界一无所知。
  - **工人防卫性结社的绝望暴力与治安官镇压（`#L41-L45`）**：当工人以防卫性（或进攻性）结社反抗时，因急需速决以防饿死，往往诉诸最大喧哗乃至“最骇人的暴力与过激举动（most shocking violence and outrage）”；雇主则立即大声疾呼**民事治安官（civil magistrate）介入，严厉执行针对仆役、劳工和帮工结社的严刑峻法**，结果工人极少从中获益，往往落得“首要分子受惩或倾家荡产”（`#L43-L45`）。
- **唯增长能破资方默契与反低薪重商论（`#L46-L138`）**：
  - 家庭再生产底线（引 Cantillon：最低级男工至少须赚自身生活费两倍以养育四子成活二人，`#L47-L53`）。
  - 唯有国民财富（收入与资本基金）**持续增长**（进步态，如北美殖民地人口 20–25 年翻倍，工资远超英格兰；对比长期停滞的中国与在东印度公司压迫下年饿死三四十万人的衰落孟加拉，`#L55-L89`），造成人手稀缺，才迫使雇主竞价争人，**自愿打破不涨薪的自然结社**（`#L56-L58`）。
  - 斯密驳斥“穷人高薪有害社会”的重商主义偏见，写下道德经济名言：**“大多数成员贫穷悲惨的社会，绝不可能繁荣幸福。此外，供养、衣着并安置全体人民的人，理应从自身劳动产物中分得足够份额，使自己也得温饱安居，这本就是公正”**（`#L124`）。
- **计件过劳与荒年逼服批判（`#L139-L165`）**：
  - 高薪激励勤勉，但斯密专门警告**优厚计件工资极易诱使工人拼命过劳、数年毁掉健康**——伦敦木匠鼎盛体力通常撑不过 **8 年**（`#L141`，引意大利职业病医师 Ramazzini；甚至军官不得不与包工头约定限制士兵每日计件收入上限以防过劳，`#L143`）；世人痛斥的“一周干四天歇三天”，实为连日透支后的生理反扑（`#L143`）。
  - 痛斥雇主与地主颂扬“粮贵荒年更利勤劳”的荒谬逻辑（援引法国 Messance 登记簿及苏格兰亚麻、约克郡西区粗毛呢 1740/1756/1766 数据，`#L144-L160`）：丰年低粮价令穷工匠独立谋生，荒年耗光小本钱被迫低价投身雇主，雇主不过是喜欢饥荒中“更驯顺依附的仆工”（`#L146-L147`）。
- **章末枢纽：资本积累—高薪—分工与机器的正向对冲（`#L166`）**：资本增长在推高工资的同时，亦促使雇佣大批工人的资本所有者为自身利益细化分工并提供**“他或他们所能想到的最佳机器”**，往往使劳动数量缩减幅度超过工资涨幅，反而压低商品价格。

### 3. 第五篇第 1 章：《论君主或国家的费用》——财产国家、分工致钝与公共教育补救（`ch35_i.md`, `#L5-L659`）
- **全章框架概览**：国防费（常备军胜民兵与火器费用，`#L8-L96`）、司法费（财产不平等催生民事政府，“就保护财产而言，民事政府实际上是为保护富人防备穷人、保护有产者防备无产者而设立的”，`#L97-L143`, 尤见 `#L116`）、公共工程与商业机构（批垄断特许公司、论股份公司仅适于银行/保险/运河/供水等可化归常规之业，`#L144-L399`）、青年教育（`#L400-L524`）、宗教与全民教化（`#L525-L643`）及君主尊严与结论（`#L644-L659`）。
- **青年教育第 2 节前半（`#L400-L500`）**：抨击牛津等富足捐赠大学因固定薪俸与学位垄断令教授怠惰授课，导致教学沦为经院诡辩（对比依赖学费竞争的苏格兰及古希腊罗马私立学校）。
- **核心震撼段落：分工对劳动大众心智的毁灭性残害（`#L501-L510`）**：
  - 随着分工推进，靠劳动维生的绝大多数人民的职业被局限于**“极少数极其简单的操作，常常只有一两种”**（`#L503`）。由于人的心智必然由日常职业塑形，终生重复固定简单操作的人毫无机会运用理解力或发挥发明才智去克服难题，于是自然丧失这种习惯，**“通常变得像一个人类生物所能变成的那样愚蠢与无知（generally becomes as stupid and ignorant as it is possible for a human creature to become）”**（`#L503`）。
  - **三重美德同步枯竭（`#L503`）**：心智麻木（torpor of his mind）不仅使其无力参与理性交谈、无法生发崇高慷慨温柔之情、难以判断私生活日常义务，更使其完全无力评判国家重大利益、无力保家卫国，甚至腐蚀身体敏捷度——**“他在自身特定行业上的熟练，似乎正是以牺牲其智力、社会与尚武美德为代价换来的。然而在每一个进步文明的社会中，除非政府费心加以防止，这正是劳动贫民——即人民主体——必然坠入的境地”**（`#L503`）。
  - **与野蛮社会及有产阶层的残酷对照（`#L504-L510`）**：渔猎、游牧与粗放农耕社会中人人职业多样，保持发明与公共判断力（每人皆兼战士与政治家）；而文明社会虽然总体职业包罗万象，却只在极少数脱产思辨者那里造就精深广博之才，人民主体身上人类高贵品性则近乎熄灭（`#L506`）。有产子弟 18–19 岁才入行、从事复杂脑力工作且有闲暇，而平民儿童刚能干活即被迫投入单调严酷的谋生劳作（`#L507-L510`）。
- **公共教育三管齐下方案与双重政治意图（`#L511-L524`）**：
  - **三项极低成本的公共干预（`#L511-L518`）**：① **提供便利**：仿苏格兰教区学校在每个教区/区设立小学校，收费低廉至普通劳工可负担，教师薪水**部分（但非全部）由公共支付**以防怠惰，弃教无用的拉丁文皮毛，改授读、写、算及**初等几何与力学（elementary parts of geometry and mechanics）**（几乎每种普通手艺皆可应用，`#L512-L516`）；② **激励**：向优秀平民子弟颁发小额奖金与荣誉徽章（`#L517`）；③ **强制**：规定凡获行会自由民资格或在村镇独立开业者须先通过读写算考试（`#L518`）。
  - **人道反残缺与保守维稳并存的双重理由（`#L521-L524`）**：斯密一面将胆怯与极度愚昧比作比肉体残缺更凄惨的**“精神残废与畸形（mental mutilation, deformity）”**，声称即便国家一无所获，也须像防治麻风病（leprosy）般严防其蔓延（`#L523-L524`）；另一面却毫不避讳国家统治实利——受教育民众更不易受宗教狂热与迷信煽动，**“更加体面有序……更倾向于尊重合法上级，更有能力识破派系与煽动分子的私利怨言，因而更不易被误导而对政府措施作轻率或不必要的反对”**（`#L524`）。

---

## 三、核心原文直引摘录

> “...the important business of making a pin is, in this manner, divided into about eighteen distinct operations... Those ten persons, therefore, could make among them upwards of forty-eight thousand pins in a day. Each person, therefore, making a tenth part of forty-eight thousand pins, might be considered as making four thousand eight hundred pins in a day.” `[Book I, Ch. I, ch04_i.md#L19-L21]`

> “We have no acts of parliament against combining to lower the price of work; but many against combining to raise it. ... Masters are always and everywhere in a sort of tacit, but constant and uniform combination, not to raise the wages of labour above their actual rate. ... Such combinations, however, are frequently resisted by a contrary defensive combination of the workmen... The masters upon these occasions are just as clamorous upon the other side, and never cease to call aloud for the assistance of the civil magistrate, and the rigorous execution of those laws which have been enacted with so much severity against the combinations of servants, labourers, and journeymen.” `[Book I, Ch. VIII, ch11_viii.md#L40-L45]`

> “The man whose whole life is spent in performing a few simple operations, of which the effects too are, perhaps, always the same, or very nearly the same, has no occasion to exert his understanding, or to exercise his invention in finding out expedients for removing difficulties which never occur. He naturally loses, therefore, the habit of such exertion, and generally becomes as stupid and ignorant as it is possible for a human creature to become. ... His dexterity at his own particular trade seems, in this manner, to be acquired at the expense of his intellectual, social, and martial virtues. But in every improved and civilized society this is the state into which the labouring poor, that is, the great body of the people, must necessarily fall, unless government takes some pains to prevent it.” `[Book V, Ch. I, Pt. III, Art. II, ch35_i.md#L503]`

---

## 四、内在张力与跨文献学术对勘

1. **《国富论》内部的三重深刻张力（严防单面化）**：
   - **第一篇 vs 第五篇的“工人发明力悖论”**：第一篇第 1 章（`ch04_i.md#L49-L55`）宣称分工将工人注意力集中于单一简单操作，故大批机器系由普通工人发明（蒸汽机拉绳男童）；第五篇第 1 章（`ch35_i.md#L503`）却直指终生从事一两种简单操作令工人完全丧失“发挥发明才智（exercise his invention）”的习惯而坠入最深的愚钝——两处张力正是早期工场手工业分工向现代去技能化异化跃迁的思想史裂口；
   - **揭露压迫 vs 政治审慎**：第一篇第 8 章极其锐利地剖析雇主默契结社、财产耗时长短不对称与议会单边立法偏袒，甚至在第五篇第 1 章第 2 节直白指出保护财产的政府实为防穷人护富人；但斯密并不主张工人借暴力结社自救（指其常因绝望而“愚蠢过激”徒致首领毁灭），而是寄望于持续资本积累与市场扩张打破雇主默契；
   - **公共教育的人道关怀 vs 社会规训**：第五篇既痛斥分工造就“精神麻风病”、坚持基础几何力学教育普及，又明确期待受教育工人更“尊重合法上级”、免受“煽动派系”误导。
2. **与 Babbage (1832)、Marglin (1974)、Braverman (1974)、Orth (1991) 及 Polanyi (1944) 的学术对勘**：
   - **Charles Babbage (1832) & Harry Braverman (1974)** 指出斯密第一篇仅看到分工的三项技术效率收益（熟练、省时、发明），遗漏了资本主义分工最关键的第四项降本机制——“巴贝奇原理”（拆分工序以按每道工序最低技能精准廉价购劳）；
   - **Stephen Marglin (1974)** 进一步正面挑战斯密制针厂效率论，严格区分“工序分离”与“终身专业化”，论证前机械时代雇主强推极细化外包分工首先是为了制造中介控制与“分而治之”，而非自然技术优势；
   - **John V. Orth (1991) & John Rule (1986)** 对 1799–1800《反结社法》的法制史精勘，恰恰印证了斯密早在 1776 年（早于总括性《反结社法》23 年！）对数十项分行业禁工结社法案与雇主默契同盟合法化结构不对称的先见洞察——事实上 1800 年《反结社法》在条文表面虽也写入禁止雇主结社，实践中却从未有雇主因此被定罪，反而是斯密 1776 年的“默契结社”论断一语成谶。

---

## 五、产出论断卡与待建档学者
- **产出原子论断卡**：
  - `CLM-smith-1776-division-of-labor-and-worker-torpor`
  - `CLM-smith-1776-tacit-combinations-of-masters-vs-workmen`
- **待建档学者外键**：`SCH-smith-adam`（亚当·斯密，Adam Smith, 1723–1790）。
