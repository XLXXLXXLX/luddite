---
id: RN-thomis-1970-the-luddites
type: reading-note
source_tier: A
author: Malcolm I. Thomis
work_title: "The Luddites: Machine-Breaking in Regency England"
publication_year: 1970
publisher: "David & Charles (Newton Abbot) / Archon Books (Hamden, CT)"
local_source_dir: "sources/monographs/thomis_1970_the_luddites"
coverage: "全书完整顺读（ch00–ch07，共 8,220 行，PDF pp. 1–195 / 原书 pp. 11–196）"
reading_date: "2026-11-21"
related_debates:
  - DEB-luddism-economic-vs-political
  - DEB-rural-vs-industrial-luddism
related_claims:
  - CLM-thomis-1970-no-revolutionary-conspiracy
  - CLM-thomis-1970-regional-fragmentation-war-crisis
  - CLM-thomis-1970-decentralized-local-organization
  - CLM-thomis-1970-trade-union-substitute-and-henson
  - CLM-thomis-1970-law-order-and-suppression-limits
  - CLM-thomis-1970-historical-efficacy-and-class-realignment
---

# 精读札记：Malcolm I. Thomis, *The Luddites: Machine-Breaking in Regency England* (1970)

> **文献定位与史学坐标**：本书是 20 世纪后期英国卢德史学中**实证修正派（Empirical Revisionist）**的纲领性代表作，题献给诺丁汉经济史家 J. D. Chambers，全书以 E. P. Thompson《英国工人阶级的形成》（1963/1968）为直接对话与系统反驳对象（参见原书 p. 38 `[PDF p. 33]`：“early nineteenth century English history can never be the same again since the publication of this work”）。Thomis 立足内政部档案（HO 40/HO 42）、财政部律师档案（TS）、菲茨威廉（Fitzwilliam）、纽卡斯尔（Newcastle）、拉德克利夫（Radcliffe）手稿及地方报刊，试图剥离同时代恐慌者、密探与后世左翼/浪漫主义史学附加在卢德运动上的“革命神话”，将其还原为 1811–1816 年间受战争与商业危机触发的区域性、工具性工业机器破坏现象。
>
> **页码排雷提示**：本地 OCR 文本对应的原书 PDF 存在两处扫描页序错乱/重复，引用时须同时核对原书页码与 PDF 页码：
> 1. `ch01_malcolm_i_thomis.md` 中 `[PDF p. 39–40]` 为原书 pp. 46–47，`[PDF p. 41–42]` 反倒为原书 pp. 44–45，`[PDF p. 43]` 恢复为原书 p. 48；
> 2. `ch03_whereas_part_2.md` 中 `[PDF p. 75–76]` 重复扫描了原书 pp. 78–79；`ch04_whereas_part_3.md` 中 `[PDF p. 115–116]` 重复扫描了原书 pp. 116–117。

---

## 一、全书论证结构图（Argument Architecture）

```mermaid
flowchart TD
    Q["核心问题：1811–1816 卢德运动究竟是什么？<br/>（对汤普森“准起义/反自由放任危机点”范式的系统实证修正）"]
    Q --> C1["Ch.1 概念剥离与史料批判 (pp. 11–40)<br/>界定“狭义卢德”= 1811–16 刻意毁机者<br/>剔除普通犯罪/粮食暴动/议会改革/工会混淆<br/>质疑 Frank Peel 口述传统的可靠性"]
    Q --> C2["Ch.2 成因分析：战争危机与三区异质性 (pp. 41–73)<br/>拿破仑战争+枢密院令+美禁运+歉收=首要导火索<br/>东米德兰：反减薪/劣质品，非反新技术，实为“工业衰退”<br/>约克郡：3–5千剪绒工对抗剪切机/起绒机（唯一典型技术冲突）<br/>兰开夏：动力织机尚不足2,400台，抗议目标模糊"]
    Q --> C3["Ch.3 目标辨析：反驳全国革命阴谋论 (pp. 74–102)<br/>工业目标优先但具动态演化（夺枪系罗福尔兹流血后自卫需要）<br/>系统拆解密探 Bent/Lloyd/Fletcher 与口述史的夸大<br/>以 Fitzwilliam 与 Maitland 的冷静研判证伪全国起义计划<br/>区分“政治革命”与“侵犯财产权引发的社会秩序恐慌”"]
    Q --> C4["Ch.4 组织形态、宣誓、密探与工会关系 (pp. 103–140)<br/>高度去中心化与地方非正式网络（如 Shears' Inn）<br/>否认跨郡协调、巨额密金与普遍宣誓（社区制裁替代密誓）<br/>兰开夏存在 Bolton 密探 Stones 挑唆的特殊性<br/>毁机是工会谈判失败/薄弱时的替代手段（对比利兹 vs 哈德斯菲尔德；探讨 Henson 角色）"]
    Q --> C5["Ch.5 治安危机、驻军神话与镇压局限 (pp. 141–158)<br/>纠偏史学对毁机频次的高估（Darvall 等高估约一倍）<br/>12,000 驻军反映“新现象的恐慌”而非政权濒危<br/>政府高层反应务实克制；镇压无力主因是地方治安官失职、散村难控与民众同情"]
    Q --> C6["Ch.6 终结机制、历史成效与政治重构 (pp. 159–176)<br/>终结主因：1812底贸易好转与好收成 + 精准捕杀核心首领<br/>经济成效：既未长期惠及工人，也未严重阻碍工业化（反驳 Heathcoat 出走神话）<br/>政治后果：驱使辉格制造商与托利地主/中央合流，确立“秩序+经济自由”联盟"]
```

### 各章核心命题精要
1. **Ch.1 Machine-Breakers and Luddites**（`ch01_malcolm_i_thomis.md#L100-L1390`，原书 pp. 11–40 / `[PDF pp. 6–35]`）：确立严格的狭义定义——卢德分子不是彭特里奇（Pentrich）叛乱者、议会改革派、粮食暴动者或常规工会成员，而是“在 1811–1816 年这一特定历史时期把毁机作为刻意、算计政策的人”。展示大量同时代人如何把抢劫盗窃、1812 年 4 月与 8–9 月的粮食暴动、曼彻斯特“38 人案”及哈利法克斯制帽匠 John Baines 案混入卢德叙事；并批评 Frank Peel（1880）的口述传统充斥事实错误，不应视作可靠一手史料。
2. **Ch.2 The Causes of Luddism**（`ch01#L1391-L1812` & `ch02_whereas_part_1.md#L34-L906`，原书 pp. 41–73 / `[PDF pp. 36–68]`）：首先批驳“法国黄金/拿破仑资助”与格雷夫纳·亨森向 Francis Place 戏称的“政府自导自演说”，转而捍卫“经济与战争危机解释”。系统比较三大区域：（1）**东米德兰**：袜机已存在两百余年，不存在新机器替代，危机源于海外市场断绝（约半数针织品与四分之三蕾丝依赖美欧市场）、劳动力过剩与外包/机租体制阻碍动力工厂化，因而针织工实为“工业衰退（industrial decay）”而非“工业革命”的受害者；裁片袜（cut-ups）反而是萧条行业中唯一的增长点与较高工资来源。（2）**约克郡西莱丁**：唯一符合经典“技术替代冲突”的区域，3,000–5,000 名高技能剪绒工（croppers）对抗起绒机（gig-mills）与剪切机（shearing-frames）；但暴力爆发地反而是工会（The Institution）最薄弱的哈德斯菲尔德与斯彭谷地，而非工会强大到足以和平挡住机器的利兹。（3）**南兰开夏与柴郡**：手织工近 20 万人，1813 年全英动力织机仅约 2,400 台，动力织机在 1812 年对低工资的影响微乎其微，毁机远不如常规劳资与生活危机显著。
3. **Ch.3 The Aims of the Luddites**（`ch02#L909-L1022` & `ch03_whereas_part_2.md#L5-L1064` & `ch04_whereas_part_3.md#L5-L112`，原书 pp. 74–102 / `[PDF pp. 69–99]`）：逐一解构“政治革命/全国起义论”的全部核心证据——包括哈德斯菲尔德恐吓信（吹嘘“2,782 名宣誓英雄”）、《致所有剪绒工、织工及公众书》（“40,000 英雄”）、Peel 所记 Weightman 赴哈利法克斯串联（混淆西莱丁/诺丁汉细节与 Pentrich 判决史实）、Barnsley 告密者 Thomas Broughton（纯属道听途说）、Thomas Whittaker 供词（求减刑之夸张）、Horbury 路边拾获的 Despard 风格“革命蓝图”（文风像上层票友且强调尊重私产，与卢德格格不入）以及博尔顿治安官 Ralph Fletcher 的密探“B”（Bent，屡次预言起义落空却不断顺延日期）。同时证明约克郡 5–6 月夺枪潮始于 4 月底罗福尔兹流血之后，且官方从未找到超过 6–8 支枪的“秘密军火库”，夺枪旨在对抗武装护厂与自卫，后期迅速滑向普通劫掠。
4. **Ch.4 The Organisation of Luddism**（`ch04#L115-L1011` & `ch05_whereas_part_4.md#L5-L748`，原书 pp. 103–140 / `[PDF pp. 100–139]`）：追踪三地组织演变——诺丁汉从 1811 年 3 月数百人集众骚动，演变为 6–60 人纪律分队，再至 1814–1816 年演变为按单计酬的职业化雇佣打手（如 1816 年拉夫堡袭击 Heathcoat 工厂的 James Towle 团伙，John Blackburn 称获价 40 英镑）。否定“长老会式（Presbyterian）”全国委员会层级网络、跨郡代表联络（诺丁汉无任何动机去兰开夏煽动）及 4 万英镑秘密经费神话，强调地方酒馆非正式聚合（如 Hightown 的 Shears' Inn）与社区制裁。剖析兰开夏密探 John Stones 挑唆策划 Westhoughton 纵火案的荒诞败局。最终界定工会与毁机的关系：毁机是正统谈判失效时的补充与替代品；在诺丁汉，亨森 1812 年请愿期间与毁机保持战术距离，但 1814、1816 年的毁机极可能受准工会委员会委托。
5. **Ch.5 Luddism and Law and Order**（`ch05#L751-L1029` & `ch06_whereas_part_5.md#L5-L468`，原书 pp. 141–158 / `[PDF pp. 140–157]`）：系统清点事件密度，指正 F. O. Darvall 将 1811 年底至 1812 年初诺丁汉毁机夸大为“夜夜数起”（保守推算近 200 次，实则仅约一半），并援引伦敦警官 Conant 与 Baker 报告证明诺丁汉市区夜晚极其平静。分析 12,000 驻军的真实含义：并非政权面临革命颠覆，而是三大支柱产业危机与粮食暴动在战争期间同步爆发这一史无前例的治安难题。指出议会反应淡漠、未暂停《人身保护令》，财政部律师 Hobhouse 奉行的是典型“杀鸡儆猴”务实主义；《破坏织机死刑法》反而因刑罚过重导致知情者噤声。详细剖析地方治安官之失职（除约克郡 Joseph Radcliffe 外，多数懦弱、分裂或如 Nadin/Lloyd/Fletcher 般热衷阴谋构陷）、军队对游击式突袭的无效、巡夜制（Watch and Ward）流产、民兵信任危机、雇主内讧，以及广泛跨阶层民众同情与乡村地理散居特征。
6. **Ch.6 Luddism and the Making of the English Working Class**（`ch06#L472-L1044` & `ch07_whereas_part_6.md#L5-L145`，原书 pp. 159–176 / `[PDF pp. 158–175]`）：点题正面回应汤普森全书书名。论证卢德终结依赖“经济复苏 + 快速流动军警巡逻破除沉默壁垒 + 精准绞杀首领（Mellor、Towle）”。评估经济后果：诺丁汉每打加价 2 先令与停产 cut-ups 昙花一现，此后四十年工资持续滑坡；兰开夏动力织机推迟主因是早期技术不完善与廉价劳动力过剩，而非畏惧毁机；约克郡剪绒工短期逼退小作坊主与 Ottiwells 厂，但 1806–1817 年起绒机仍由 5 台飙升至 72 台，行业最终消亡；同时反驳“卢德驱离资本”论（Heathcoat 迁往德文郡蒂弗顿实为战前已定，且并未阻断拉夫堡蕾丝业增长）。批判霍布斯鲍姆与汤普森过度拔高“残余手工业行会（residual crafts）”对工人阶级形成的文化贡献，但高度肯定卢德的短期政治后果：促成反战辉格制造商（如诺丁汉市政当局、Rawfolds 的 Cartwright）与托利乡绅/中央政府（如 Rev. Hammond Roberson）的反向合流，奠定“秩序价值 + 经济自由价值”夹击工人的新政治格局。

---

## 二、核心原文直引摘录（含精确页码与行号）

1. **狭义卢德定义与反对泛化标签**（原书 pp. 27–28，`ch01_malcolm_i_thomis.md#L793-L802` `[PDF pp. 22–23]`）：
   > "For immediate purposes the Luddites were not the Pentrich or Grange Moor rebels, the would-be revolutionaries or the parliamentary reformers, the food rioters or the trade unionists. Nor were they even the Swing rioters or other agricultural or industrial workers who destroyed machinery and practised industrial sabotage as a means of imposing conditions upon employers or making some sort of protest gesture. They were rather the people who broke machinery as a deliberate, calculated policy in a particular historical period, the years 1811-16."

2. **批评口述传统（Frank Peel）与“历史想象力”的边界**（原书 pp. 37–38，`ch01_malcolm_i_thomis.md#L1246-L1281` `[PDF pp. 32–33]`）：
   > "Traditions are often notoriously corrupted versions of the original, and traditions relating to Luddism have doubtless been determined by what men have chosen to remember and hand down rather than by what actually occurred at the time."
   > "The hypothesis of the imaginative historian must fall some way short of the fiction of the novel-writer if it is to be a useful working basis for future research."

3. **诺丁汉针织工：非“反新机器”而是“工业衰退受害者”**（原书 p. 66，`ch02_whereas_part_1.md#L593-L606` `[PDF p. 61]`）：
   > "The depressed stocking-knitters were not the victims of the Industrial Revolution; their problem was that it was passing them by, that their industry was becoming obsolete in technology through the failure to apply steam power to the stocking-frame, and obsolete in organisation through the failure to move away from the domestic system to a factory unit of production; these failures were not rectified until the second half of the nineteenth century. The Nottinghamshire Luddites were the victims of industrial decay; their need was more not less machinery, and they were hardly torch-bearers for the new industrial proletariat which was being created by the Industrial Revolution."

4. **三区成因总结：战争经济危机 + 特定行业宿疾 + 最后手段**（原书 p. 70，`ch02_whereas_part_1.md#L778-L787` `[PDF p. 65]`）：
   > "In summary it can be said that all the workmen involved in Luddism had specific grievances in their own industrial context which other forms of action had failed to remove, that these particular grievances were most consciously felt in the intensely depressed situation of 1811-12 when a commercial crisis and bad harvests combined to produce famine prices and wages at starvation level, and that machine-breaking, more or less closely identified with the real purpose of the Luddites, suggested itself as the last viable way of making their protest felt."

5. **区分“政治革命”与“针对社会/财产秩序的暴动”**（原书 pp. 95–96，`ch03_whereas_part_2.md#L874-L886`, `#L931-L934` `[PDF pp. 92–93]`）：
   > "It is suggested, however, that this fear was not so much a fear of political revolution as a fear of social anarchy or even a physical fear of attack on property and persons; political revolution was too sophisticated a concept for the Luddites and not the aim of most parliamentary reformers. ... The Luddites on the other hand had only vague notions of social amelioration, and no concept of this as a consequence of political action and the use of political power."
   > "It was insurrection against society that Wood was describing rather than insurrection against the government, and of this the Luddites and their fellow protesters were clearly guilty."

6. **证伪跨郡全国协调网络（东米德兰自成一体）**（原书 p. 125，`ch05_whereas_part_4.md#L111-L122` `[PDF p. 124]`）：
   > "Nottinghamshire, the first and main centre of Luddism, in terms of number of attacks, area covered, and duration of the crisis cannot be shown to have had contacts with Luddites and Luddism elsewhere; nor can any reason be shown why there should have been such contacts. It might have happened that 'the Luddites of different districts reached out to each other', but this they did spiritually; it is not possible to show that they did so physically, and it is even possible for someone 'who knows the geography of the Midlands and the North' to believe that the Nottinghamshire, or at least, the Midlands Luddites were essentially a self-contained body of people who neither had, nor needed, contact with those in the North."

7. **工会与毁机的反向/替代机制**（原书 pp. 133, 138，`ch05_whereas_part_4.md#L458-L468`, `#L625-L630` `[PDF pp. 132, 137]`）：
   > "where trade unionism was strong enough it could effectively achieve its aims without resort to violence. In consequence, in the town of Leeds, where the croppers were particularly well-organised and their employers particularly overawed at the strength of the opposition, offensive machinery was kept out and Leeds hardly featured in the Luddite story of 1812."
   > "In general it can be said of Midlands Luddism, and of that in Yorkshire too, that whatever the precise involvement of trade-union personnel and machinery, Luddism did arise as a supplement to other trade-union techniques. Had these been sufficient to achieve the aims of the workmen, there would have been no Luddism."

8. **12,000 驻军与政府务实主义**（原书 pp. 145, 147，`ch05_whereas_part_4.md#L923-L927`, `#L994-L1000` `[PDF pp. 144, 146]`）：
   > "The actual numbers tell us that the new phenomenon was frightening but not that it was dangerous to the point of constituting a threat to public order throughout the country, to society, or to government."
   > "The government attitude might be described as pragmatic rather than ideologically based; with all its class-prejudice and lack of humanity, the government was concerned to restore things to normal and to keep the engine ticking over rather than to prevent a revolution occurring in the future. The difficulty it had in doing this was determined by the machinery at its disposal rather than the size of the problem."

9. **否定“工人阶级文化英雄化”与残余手工业定位**（原书 pp. 171–172，`ch06_whereas_part_5.md#L1008-L1023` `[PDF p. 171]`）：
   > "Luddism did at least indicate that there was a working-class voice which demanded to be heard, or an 'alternative political economy' to be considered. It was unfortunate for Luddite prospects of success that this was only the voice of the residual crafts and not that of groups more central and vital to the carrying-forward of the Industrial Revolution."

10. **短期政治重构：自由派制造商与托利政府合流**（原书 pp. 173–174，`ch07_whereas_part_6.md#L50-L62` `[PDF p. 173]`）：
    > "For the government supporters it was good to witness the 'ultimate loyalty of manufacturers when faced with working-class Jacobinism'. The manufacturers for their part made sizeable gains; at the local level the paternalistic squire who might have sympathised with the hungry worker was alienated by his riotous behaviour and became more sympathetic to the position of the industrialist; at the national level the ministry 'found it convenient to accept arguments of "free competition" out of sheer counter-revolutionary opportunism'. With this new alliance forming around them, the Luddites found themselves 'opposed on one side by the values of order, on the other by the values of economic freedom'."

---

## 三、核心概念操作化定义与定量口径记录

### 3.1 概念操作化界定
- **“狭义卢德”（Luddism Proper）**：仅指 1811–1816 年英格兰东米德兰、西莱丁与兰开夏/柴郡将机器破坏作为刻意、算计政策的行为体；明确排除同步发生但动因独立的粮食暴动、纯议会改革活动、常规刑事劫掠与 1830 年“斯温船长”农业骚动（pp. 17–28）。
- **“裁片袜”（Cut-ups）**：在宽幅袜机上织出宽幅针织布后剪裁缝合而成的廉价无锁边袜品，被传统针织工视为毁坏行业声誉的劣质品，但 Thomis 指出其是 1809–1812 年萧条期针织业唯一增长点（pp. 49, 60, 76, 161）。
- **“残余手工业”（Residual Crafts）**：指处于工业化边缘或即将被淘汰的传统行会/家庭手工业群体（剪绒工、手织工、家庭袜机工），区别于推动工业革命核心部门的新兴工厂无产阶级（pp. 66, 172）。
- **“针对社会的起义 vs 针对政府的起义”（Insurrection against society vs against government）**：用于消解 1812 年官方档案中高频出现的 "revolution / insurrection" 语义膨胀——同时代人常把大规模破坏私产与法制失灵称作“革命”，却无任何夺取政权或全国协调之政治方案（pp. 95–98）。

### 3.2 关键定量数据与统计口径警示
| 指标类别 | 具体数据 | 地理/时间口径 | 出处（原书页 / PDF 页 / 行号） | 口径警示与作者辨析 |
| :--- | :--- | :--- | :--- | :--- |
| **食品与生活成本** | 小麦达 155s (£7.75)/夸特；一年征收 4 次济贫税，每次 3s/镑 | 约克郡 Heckmondwike，1812 | p. 44–45 / `[PDF pp. 41–42]` (`ch01#L1630-L1639`) | 引自 Frank Peel；同期利兹 8 月谷物达 180s (£9)/夸特（p. 22）；曼彻斯特土豆零售价翻三倍（Maitland 报告，p. 44）；诺丁汉 1812 年 5 月紧急救济委员会发放 10,000 张 6 便士食品券（p. 45） |
| **出口依存与库存积压** | 利兹呢绒交易所商人积压约 **£1,000,000** 毛呢（多销往美国，自 1810.10 积压）；诺丁汉约 **50% 针织品**与 **75% 蕾丝**依赖美欧出口 | 西莱丁与诺丁汉，1810–1812 | pp. 46, 48 / `[PDF pp. 39, 43]` (`ch01#L1520-L1528, #L1681-L1686`) | 支撑“战争封锁/枢密院令是首要触发器”之论断 |
| **就业与工资水平** | 约克郡毛呢业仅雇平时一半人手，其中半数半失业仅挣 **6s/周**（全职 10s–10s6d，往常 17s）；剪绒工鼎盛期高达 **30s/周**；诺丁汉针织工 1809–11 工资跌约 1/3，平均约 **7s3d/周**（高薪丝袜工 1812 年 12s/周） | 约克郡与诺丁汉，1809–1812 | pp. 46, 48, 64 / `[PDF pp. 39, 43, 59]` (`ch01#L1524-L1527, #L1686-L1690`; `ch02#L525`) | 须区分行业内部分层（高技能剪绒工 vs 粗袜针织工） |
| **职业群体规模与机器存量** | 约克郡剪绒工仅 **3,000–5,000 人**；全英动力织机 1813 年不超过 **2,400 台**，手织工近 **200,000 人**且持续增长十年；约克郡起绒机 1806–1817 从 **5 台增至 72 台**，机械剪刀从 **100 把增至 1,462 把**（1817 年 3,378 名幸存剪绒工中 1,170 全职、1,445 兼职） | 全英 / 约克郡，1806–1817 | pp. 56–57, 164 / `[PDF pp. 51–52, 163]` (`ch02#L194-L200, #L228-L231`; `ch06#L688-L692`) | 证明 1812 年动力织机并非兰开夏手织工贫困主因，亦证明约克郡卢德未能逆转机械化 |
| **毁机与袭击频次纠偏** | 1811.11–1812.1 诺丁汉郡实际袭击数约为 Darvall “夜夜数起”推算值（近 200 次）的**一半**；1812.2 哈德斯菲尔德仅 2 次夜间袭击、斯彭谷地 0 次；兰开夏真实毁机“屈指可数”；Rawfolds 袭击人数约 **150 人**（夸大至 300）；Horbury 袭击约 **300 人**（Foster 估 600，损失 £700）；Heathcoat 拉夫堡厂损失 **£6,000–£8,000**（17 名袭击者，7 人处决） | 三区域，1811–1816 | pp. 107–108, 142, 182, 184 / `[PDF pp. 104–105, 141, 181, 183]` | 强烈警示二手史料与报刊（如 *Statesman* 1811.12 谎称“900 台蕾丝机被毁、2 万袜工失业”）的夸大偏差 |
| **驻军与治安警力** | 全国镇压驻军达 **12,000 人**（超威灵顿 1808 年赴葡远征军，但远逊滑铁卢 70,000 人）；1811 年 11 月底诺丁汉驻军 **1,800 人**；索尔福德（Salford）特别警察 **1,500 人**；哈德斯菲尔德 33 家酒馆驻扎 **1,000 名士兵** | 英格兰中部与北部，1811–1812 | pp. 144–145 / `[PDF pp. 143–144]` (`ch05#L896-L923`) | Thomis 认为该数字反映“无先例组合危机引发的恐慌”与前现代警力匮乏，而非革命危险度 |
| **司法宣誓自首与处决统计** | 约克郡 1813.1 特别法庭处决 **17 人**（3 人因杀 Horsfall、5 人因 Rawfolds、9 人因抢枪劫财；Norton 上校认为仅 8 人为真卢德、9 人为普通劫匪）；西莱丁响应摄政王大赦自首宣誓者不足 50 人（Fitzwilliam 辖区 39 人中：35 名纺织工、3 名矿工、1 名鞋匠）；1812.5–6 兰开夏 Westhoughton 处决 4 人、Middleton 6 人无罪；1816 年拉夫堡案 7 人被绞 | 三区域，1812–1816 | pp. 19, 111, 114, 180–186 / `[PDF pp. 14, 108, 111, 179–185]` | 证明积极核心人数极少（Hobhouse 称约克受审者即大半袭击案主犯） |

---

## 四、可供编年史官与图谱官吸收的经验事实与事件日期清单

### 4.1 关键事件时间线（精选自全书正文及 Appendix pp. 177–186）
- `1811-03-11`：数百名乡村针织工集结诺丁汉市场广场抗议 Thomas Brocksopp 等五家袜商减薪，晚间赴阿诺德（Arnold）砸毁约 60 台袜机（卢德运动正式爆发）。
- `1811-03-16` 至 `1811-03-23`：诺丁汉郡西北部（Sutton-in-Ashfield、Kirby、Woodborough、Lambley、Bulwell 及德比郡 Ilkeston）逾 100 台袜机被毁。
- `1811-11-10`：阿诺德卢德分子 John Westley（注：Roberts 2017 考证教区葬礼记录作 Westby）在突袭 Bulwell 的 Hollingworth 住宅时遭击毙。
- `1811-11-13`：Sutton-in-Ashfield 一夜毁机 54–70 台。
- `1812-01-15` & `1812-01-19`：利兹黑面呢绒工人集会遭驱散；19 日周日 Oatlands Mill（Oates, Wood & Smithson 厂，装有起绒机）遭纵火——约克郡卢德拉开序幕。
- `1812-02-11`：Gravener Henson 正式启动向议会请愿规范针织与蕾丝业的全国运动。
- `1812-02-14`：英国政府向议会提出《破坏织机死刑法案》（Frame-Breaking Bill）。
- `1812-02-22`：哈德斯菲尔德 Marsh 与 Crosland Moor 剪绒作坊遇袭，首次呈现“突击队+警戒哨+报数撤退”严密分工。
- `1812-03-17`：诺丁汉春季巡回法庭（Judge Bailey 主审），判处 5 名年轻毁机者（16–21 岁）流放 7–14 年。
- `1812-03-20`：斯托克波特（Stockport）William Radcliffe（浆纱机发明者）工厂遇袭。
- `1812-04-08`：曼彻斯特交易所骚乱（Exchange Riots），后期波及 Newton Street 工厂。
- `1812-04-09`：约 300–600 名卢德分子突袭韦克菲尔德附近 Horbury 的 Joseph Foster 工厂，精准绕过粗纺机专毁起绒与剪切机，损失约 £700。
- `1812-04-11`：约 150 名约克郡卢德分子夜袭 William Cartwright 的 Rawfolds Mill（Liversedge），遭武装守军击退，2 名卢德分子丧生（含学徒鞍匠 John Booth），成为约克郡大规模攻厂转折点。
- `1812-04-14` 至 `1812-04-21`：南兰开夏、柴郡与南约克郡爆发密集粮食暴动与攻厂潮——14 日 Stockport（Goodair 厂）、Sheffield 暴民捣毁民兵军械库步枪而非带走；20–21 日 Middleton 爆发针对 Daniel Burton 动力织机厂的流血冲突（两日约 11 名袭击者丧生，厂主住宅被焚）。
- `1812-04-24`：兰开夏 Westhoughton 动力织机厂被焚（此前 Bolton 治安官 Fletcher 的密探 John Stones 曾于 4 月 9 日、19 日 Dean Moor 两次策动未果）。
- `1812-04-27` / `1812-04-28`：诺丁汉袜商 William Trentham 遇刺未遂（27 日）；约克郡 Marsden 厂主 William Horsfall 遭 George Mellor 等人枪杀（Thomis 附录作 27 日，Navickas 2011 依国家审判记录作 28 日，需编年史官双核）。
- `1812-05` 至 `1812-06`：西莱丁与兰开夏进入夺枪潮与普通劫掠高发期；5 月 1 日传说中的“全国总起义”并未发生。
- `1812-07-25`：Henson 推动的行业规范法案经下院阉割后遭上院否决。
- `1812-08-18` & `1812-08-27`：利兹爆发“Lady Ludd”领导的谷物市场骚乱；27 日曼彻斯特“38 人案”在兰开斯特巡回法庭全体无罪获释。
- `1813-01`：约克特别巡回法庭审结，17 人被处绞刑（含 George Mellor 等）。
- `1814-04` 至 `1814-10`：诺丁汉郡毁机复燃（与 Union Society 劳资谈判紧密同步），7 月《结社法》起诉致工会瓦解；10 月 14 日 New Basford 发生枪击案（William Kilby 与袭击者 Samuel Bamford 亡）。
- `1816-06-28`：James Towle 率约 17 名雇佣团伙夜袭拉夫堡 John Heathcoat & Boden 蕾丝厂，毁机损失 £6,000–£8,000；Towle 于 1816 年 11 月被处决，米德兰有组织卢德遂告终结。

### 4.2 图谱官建议新增/强化实体与争鸣接口
- **关键人物**：`PER-maitland-thomas`（General Thomas Maitland，1812 年北部镇压总司令，Thomis 最倚重的冷静实证证人）、`PER-fitzwilliam-earl`（Earl Fitzwilliam，西莱丁郡长官）、`PER-radcliffe-joseph`（Joseph Radcliffe，哈德斯菲尔德铁腕治安官）、`PER-fletcher-ralph`（Ralph Fletcher，博尔顿治安官，密探阴谋论典型）、`PER-coldham-george`（George Coldham，诺丁汉市书记官）、`PER-henson-gravener`（Gravener Henson）、`PER-mellor-george`（George Mellor）、`PER-towle-james`（James Towle）、`PER-cartwright-william`（William Cartwright）、`PER-horsfall-william`（William Horsfall）、`PER-heathcoat-john`（John Heathcoat）。
- **核心概念与争鸣**：`CON-luddism-proper`、`CON-cut-ups`、`CON-collective-bargaining-by-riot`、`CON-industrial-decay`、`DEB-luddism-economic-vs-political`。
