---
id: RN-frey-2019-technology-trap
type: reading-note
scholar: SCH-frey-carl
work_title: "The Technology Trap: Capital, Labor, and Power in the Age of Automation"
publication_year: 2019
source_tier: A
local_sources:
  - "sources/monographs/frey_2019_technology_trap/ch02_contents.md"
  - "sources/monographs/frey_2019_technology_trap/ch03_preface.md"
  - "sources/monographs/frey_2019_technology_trap/ch04_introduction.md"
  - "sources/monographs/frey_2019_technology_trap/ch08_3.md"
  - "sources/monographs/frey_2019_technology_trap/ch10_4.md"
  - "sources/monographs/frey_2019_technology_trap/ch11_5.md"
  - "sources/monographs/frey_2019_technology_trap/ch19_11.md"
  - "sources/monographs/frey_2019_technology_trap/ch22_13.md"
related_claims:
  - CLM-frey-2019-labor-replacing-vs-enabling-and-luddite-trap
  - CLM-frey-2019-modern-middle-class-backlash-and-political-polarization
updated_at: "2026-11-22"
---

# 精读札记：卡尔·贝内迪克特·弗雷《技术陷阱：自动化时代的资本、劳动与权力》（2019）

- **文献信息**：Carl Benedikt Frey, *The Technology Trap: Capital, Labor, and Power in the Age of Automation* (Princeton & Oxford: Princeton University Press, 2019; ISBN 978-0-691-17279-8 / eISBN 9780691191959)。作者系牛津大学马丁学院“就业的未来”项目主任（2013 年与 Michael Osborne 合著广受援引的 *The Future of Employment*，估算美国 47% 岗位面临高自动化风险）。
- **信源等级**：`A级`（经济史与比较政治经济学跨 250 年长时段综合专著，显式将 Acemoglu & Restrepo 的“替代型 vs 赋能型技术”模型与 Acemoglu-Robinson / Mokyr 的“政治权力决定技术采纳”政治经济学嫁接，系统重释前工业停滞、工业革命卢德反抗、20 世纪中产崛起及当代 AI 民粹反噬）。
- **本地来源与连续顺读范围**（`needs_ocr: false`，严格按 EPUB 目录页码与内部路径双锚定）：
  - `ch02_contents.md`（目录，`OEBPS/xhtml/06_cont.xhtml`）：锁定全书五部 13 章及印刷页码区间；
  - `ch03_preface.md`（Preface，pp. ix–xvi，`OEBPS/xhtml/07_preface.xhtml`，36 行）：全书双命题宣言（短期收入损益决定技术态度 + 政治权力归属决定技术是否被阻断）；
  - `ch04_introduction.md`（Introduction，pp. 1–28，`OEBPS/xhtml/08_introduction.xhtml`，233 行）：纽约点灯工罢工、恩格斯停顿、“替代型 vs 赋能型技术”核心二元框架与五部总纲；
  - `ch08_3.md`（Part I, Ch. 3 "Why Mechanization Failed"，pp. 72–92，`OEBPS/xhtml/12_ch3.xhtml`，204 行）：前工业停滞与“技术陷阱”机制——地主/君主忌惮动乱联合行会压制省劳力技术（罗马、哈布斯堡、沙俄、清代公所、法国 1789 对比光荣革命后英国）；
  - `ch10_4.md`（Part II, Ch. 4 "The Factory Arrives"，pp. 97–111，`OEBPS/xhtml/14_ch4.xhtml`，119 行）：工厂制崛起与早期替代型机械化（丝厂、阿克莱特水力纺纱机、珍妮机、童工替代、卡特赖特动力织机与蒸汽/铁路滞后效应）；
  - `ch11_5.md`（Part II, Ch. 5 "The Industrial Revolution and Its Discontents"，pp. 112–140，`OEBPS/xhtml/15_ch5.xhtml`，273 行）：**全书核心卢德章**——恩格斯停顿、童工替代（纺织 50%/煤矿 1/3）、英国国家转向资本利益与武力镇压卢德/斯温、1840 后蒸汽/复杂机械转为赋能型技术终结反抗；
  - `ch19_11.md`（Part IV, Ch. 11 "The Politics of Polarization"，pp. 264–296，`OEBPS/xhtml/23_ch11.xhtml`，245 行）：**当代政治反噬核心章**——中产萎缩瓦解战后温和政治、工会与左翼脱钩非大学群体、铁锈带工业机器人直接推升 2016 特朗普胜选（Frey, Berger & Chen 计量反事实）、Pew 调查 85% 美民众支持限机；
  - `ch22_13.md`（Part V, Ch. 13 "The Road to Riches"，pp. 342–366，`OEBPS/xhtml/26_ch13.xhtml`，239 行）：Part V 结语——21 世纪“技术陷阱”再临风险、批判 UBI 与地方产业补贴、提出“保增长 + 助过渡”改良政策包（早教、工资保险、EITC、废除过度许可与竞业限制、迁移券、废除高技能城市分区限建与高速交通连通）。

---

## 一、全书 250 年五阶段核心论证结构图

```mermaid
flowchart TD
    F["核心理论二元引擎（Preface & Introduction, pp. ix-28）<br/>1. 经济维度（引 Acemoglu & Restrepo）：替代型技术（replacing）贬值旧技引反抗 vs 赋能型技术（enabling）增效创岗获拥护<br/>2. 政治维度（引 Acemoglu-Robinson & Mokyr）：技术采纳非自动，取决于“谁掌权”及“外部地缘威胁 vs 内部动乱威胁”权衡"]
    P1["Part I：大停滞与前工业“技术陷阱”（Ch. 3, pp. 72-92）<br/>前工业非乏发明（印刷术/望远镜/织袜机），但地主君主畏惧失业主导动乱 → 联合行会封杀省力机械<br/>案例：韦斯帕芗/伊丽莎白一世拒李氏织袜机/哈布斯堡弗朗茨一世/沙俄尼古拉一世/清代公所毁缝纫机/法国1789恐革不镇压<br/>英国例外：大西洋贸易+1688光荣革命→议会与“烟囱贵族”掌权+国竞争外部威胁压倒内部暴动恐惧"]
    P2["Part II：大分流、恩格斯停顿与镇压卢德（Ch. 4-5, pp. 97-140）<br/>早期工业革命呈强替代型：1780-1840 人均产出 +46% 而周薪仅 +12%、工时 +20%、利润率翻倍、纺织童工达50%<br/>卢德分子在短期（长达三代人！）完全理性：“在长期我们都死了”；但缺选票遭国家强力压服（1769死刑法、1809废旧法、1812驻军1.2万）<br/>转折（1840后）：复杂蒸汽机与铁路转为赋能型技术，1840-1900 产出+90%而实际工资+123%，机器反抗自息"]
    P3["Part III：大拉平与20世纪中产社会契约（Intro & Ch. 11 回溯）<br/>第二次工业革命（电气化/流水线/汽车）创造海量高薪半技能岗，将马克思的无产阶级转化为中产阶级<br/>工会（1950底特律条约）接受“机械化自由放任”换取高薪、福利与普及高中教育 → 温和中间选民民主"]
    P4["Part IV：大逆转与极化政治反噬（Ch. 11, pp. 264-296）<br/>1980s起数字自动化定向挖空20世纪创造的中产常规岗 → 工会衰落+高学历左翼与蓝领脱钩+地域技能隔离<br/>计量证据（Frey-Berger-Chen）：2012-16 工厂机器人激增决定密歇根/宾州/威斯康星倒向特朗普<br/>85% 美国民众（Pew 2017）支持限制机器人 → 非贸易服务业遭AI渗透，靶点正从全球化转向自动化"]
    P5["Part V：避免21世纪“技术陷阱”再临的改良方略（Ch. 13, pp. 342-366）<br/>当代民众拥有选票且预期高于1812年 → 若放任短期阵痛，“技术陷阱”必借民粹回归<br/>拒斥“机器人税”与 UBI（视 UBI 破坏工作意义且难获跨阶层共识）<br/>主张：幼教投入 + 工资保险 + 扩充 EITC + 削减职业许可/竞业协议 + 迁移券 + 废高技能城市分区限建"]

    F --> P1 --> P2 --> P3 --> P4 --> P5
```

---

## 二、核心章节连续顺读要点与经验材料

### 1. 前言与导言：替代型 vs 赋能型技术及“短期即一生”（`ch03_preface.md` & `ch04_introduction.md`，pp. ix–28）
- **核心命题双轴**：（1）人们对技术的态度取决于其收入损益——区分**替代型技术（replacing technologies）**（如动力织机、自动电梯，取代既有任务使旧技能贬值，必然激起抵抗）与**赋能型/增进型技术（enabling / augmenting technologies）**（如望远镜、CAD、Stata、打字机，增效或创生新岗，广受拥护），作者明确声明全书借用 **Acemoglu & Restrepo** 理论框架透视历史（`ch04#L125-L127`）；（2）替代型技术能否被阻断，取决于**谁掌权**以及替代外部工作机会的多寡（对照古腾堡印刷机未激起抄写员暴动，因抄写员多有他途或转型装帧设计；对比奥斯曼苏丹巴耶济德二世 1485 年惧识字率危及统治而禁阿拉伯语印刷）。
- **“卢德分子是对的，但后代庆幸他们输了”（`ch03#L25-L26`）**：回应 2013 年日内瓦会议某经济学大佬“不就是另一次工业革命吗”的轻慢。1750 年前世界人均收入每 6,000 年翻一番，此后每 50 年翻一番；但工业革命头七十年里**三代英国工人生活恶化**（“在长期我们都死了”，短期对个体而言即是一生）。早期的工厂机器“由天才设计、由白痴/儿童操作”（引 Gavin Wright），而当代计算机/AI 则是“由天才设计、由其他天才操作”，双双掏空成年中年男性的中等收入岗位。
- **反历史复辟警示**：引 Eric Hoffer（1965）警告“失去有用感的熟练人群是美国希特勒的温床”，并举 **1933 年纳粹上台后**但泽参议院立法禁止未经特许在工厂装机、德国劳工阵线领袖 Alfred von Hodenberg 宣告“决不再让工人被机器取代”，警示现代政治同样可能重陷前工业禁机陷阱（`ch04#L102-L109`）。

### 2. 第 3 章：《为何机械化曾屡屡失败》——前工业“技术陷阱”（`ch08_3.md`，pp. 72–92）
- **辨析诸派解释后锁定政治权力核心**：逐一评议马尔萨斯陷阱、奴隶制/廉价劳动抑制机械化（引 1927 年密西西比大洪水赶走黑人廉价劳工逼迫灾区种植园加速机械化）、Robert Allen“高工资+廉价煤”论（指新数据削弱高工资幅度，且威廉·李织袜机与起绒机早在工业革命前即遭强力封杀）、Mokyr 启蒙增长文化论与 North 光荣革命产权论——弗雷指出前工业社会并非全面压制创新，而是**专门压制替代劳工的技术**。
- **跨国比较：从“怕动乱”到“怕亡国”的政治翻转**：
  - **大陆君主与行会阻断**：神圣罗马/奥匈帝国弗朗茨一世 1802 年禁维也纳建新厂、至 1811 年禁进口新机，并拒绝蒸汽铁路称“免得革命坐着火车进来”；沙俄尼古拉一世 1848 后禁莫斯科新建纺织铁厂、审查铁路报道；清代中国强大行会（**公所 *gongsuo***）因城市间距远、城际竞争弱，直至 1875–86 年仍迫使上海地方官叫停蒸汽棉纱厂、广东佛山铜匠罢工退回伯明翰薄铜片、靴匠砸毁进口美式缝纫机（引 Macgowan 1886 与 1876 驻华英领事报告，`ch08#L160-L176`）；法国 1789 年大革命爆发（鲁昂郊区砸毁 700 余台珍妮机），恐革政府不敢派兵镇压，令法国工业家丧失投资信心（引 Jeff Horn，`ch08#L186-L194`）。
  - **英国打破陷阱的三重条件**：（1）大西洋贸易与 1642–49 内战 / **1688 光荣革命**将权力从王室移交议会及辉格联盟中的商业—工业阶层（“烟囱贵族”），同时土地贵族借商业多元化分享利益未予抵制（Van Zanden 等欧洲议会活跃度 Figure 4）；（2）城际竞争与曼彻斯特、伯明翰等无行会新镇崛起瓦解行会垄断（Christine MacLeod 统计显示 1663–1750 年 505 项专利中仅 **2%** 声称省力，1750–1800 年省力专利占比**翻两番**）；（3）欧洲民族国家争霸使**外部落败被征服的威胁压倒内部暴动威胁**——1769 年英国议会立法将毁机定为死罪，1779 年兰开夏暴动后议会决议明言毁机只会把机器赶去竞争对手国、损害英国贸易（`ch08#L178-L185`）。引 Desmet, Greif & Parente 称 1811–16 卢德暴动实为垂死行会体制失去司法庇护后的“临终挣扎（death throes）”。

### 3. 第 4–5 章：《工厂降临》与《工业革命及其不满》——恩格斯停顿与卢德抗争（`ch10_4.md` & `ch11_5.md`，pp. 97–140）
- **早期机械化的去技能化与童工替代（Ch. 4 & Ch. 5）**：
  - 梳理从家庭手工业→包买制→工厂制的演化（1718 德比伦布丝厂雇 300 人；阿克莱特水力纺纱机降纺纱人工成本 2/3、降粗棉总成本 20%；卡特赖特动力织机于 1809 年反获议会资助；Bessen 测算织一码粗布由 1800 年手织近 40 分钟缩至 1902 年操作 18 台自动织机不足 1 分钟；蒸汽机与铁路对 GDP 的宏大贡献迟至 1840–1870s 方凸显，Von Tunzelmann 估 1800 年瓦特冷凝器社会节约仅占 GDP 0.1%）。
  - **恩格斯停顿（Engels's Pause，引 Robert Allen）硬统计**：**1780–1840 年**英国人均产出增 **46%**，实际周薪仅涨 **12%**，但 1760–1830 年均工时激增 **20%**（意味着小时实际工资下降！），利润率翻倍，顶层 5% 收入份额由 1759 年 **21%** 飙至 1867 年 **37%**（Lindert）；1840 年前人均食品消费未增、1850 年男性平均身高矮于 1760 年、曼彻斯特/利物浦预期寿命仅 32/31 岁（全国均值 41 岁）。
  - **童工即工业革命的“机器人”**：1830 年代 14 岁以下童工占英国纺织业约 **50%**、煤矿约 **1/3**（骡机童工对成人比从 2:1 飙至 9:1），工资仅成人的 1/3 至 1/6，且无议价权、易于体罚规训（引 Jane Humphries 600 份回忆录与 Robert Blincoe 证言、Ure 1835 称几乎不可能把成年工匠改造成顺从厂工）；手织工遭史上最大技术性冗余（1816 斯托克波特 60% 失业、1826 达温 69%、1833 景气年 John Fielden 调查仍达 9% 技术性失业）。
- **国家镇压卢德与斯温暴动（`ch11#L176-L213`）**：
  - 梳理 1768 莱姆豪斯蒸汽锯木厂案→1769 毁机死刑法→1779 兰开夏派兵镇压→1806 议会毛纺委员会拒绝限制机器→**1809 年议会废除 1551 年禁止起绒机古法**→**1811–1816 卢德运动**（引 Jeff Horn：东米德兰兹至少 100 次袭击毁 1,000 台织袜机；三战区总损约 £100,000；政府派兵 **12,000 人**超威灵顿 1808 年半岛远征军，1812–13 年绞死逾 30 名卢德分子；1812 年议会棉纺报告与利物浦首相明确拒绝干预贸易自由或给予转业救济，怕妨碍劳动力重配置与英国竞争力）。
  - 强调卢德虽夹杂战时封锁与民生不满，但**精准针对替代劳工之机器**（兰开夏饶过 ≤24 锭珍妮机）；并引 **Caprettini & Voth** 对 1830 年“斯温队长”暴动（2,000 余起暴动、毁 492 台农机、判 252 死刑）的计量检验——采用脱粒机的教区暴动概率高出约 **50%**，坐实替代型机器系核心动因。
- **走出恩格斯停顿（1840–1900）：技术转型驱动而非工会主导（`ch11#L223-L273`）**：
  - 1840–1900 年英国人均产出增 **90%**，而实际工资反涨 **123%**（Figure 5）。弗雷明确认为此逆转**不能归功于工会或最低工资**（英国 1909 年始设最低工资，1890s 工会密度仅约 **4%**，欧文派与宪章派在 1850 前缺乏全国分配影响力），核心动因是**技术从替代型转向赋能型**：1830s 后重型蒸汽机械与铁路网络要求体格健壮且识字的成年熟练操作工（童工骤降、男性受教育年限三倍增、工程师/会计/文员/技工等新职业井喷），加之机器标准化后工人技能具备跨厂流动性（Bessen），内生抬升了劳工议价权，机器反抗随之平息。

### 4. 第 11 章与第 13 章：《极化政治》与《致富之路》——当代中产坍塌、民粹反噬与政策方略（`ch19_11.md` & `ch22_13.md`，pp. 264–296, 342–366）
- **民主的中产底座与战后均衡解体（Ch. 11 前半）**：回溯 1830 斯温暴动促成 1831 辉格胜选与 1832《大改革法案》（Aidt & Franck）、1867 改革与福利国家扩张（Lindert），说明为何 20 世纪前 3/4 电气化与大生产赋能型技术造就蓝白领融合的庞大中产与温和中间选民政治（Robert Dahl 1961、1950 UAW《底特律条约》）。1980 年代计算机化引发“大逆转”，定向挖空半技能常规中产岗，但中位选民定理却未触发再分配大扩张——因工会衰落（且剩余会员技能化）、社会民主党/民主党转向高学历精英选民形成“多重精英政党制”（Piketty）、地域与认知隔离瓦解了跨阶层同情与政治代表权（企业游说压倒 75%–95% 公众对提高最低工资的支持，Larry Bartels）。
- **文化失落与工业机器人的选举反噬（`ch19#L115-L178`）**：反对将 2016 特朗普胜选纯粹归因于文化/种族心态（商榷 Diana Mutz），指出白人蓝领“自律自我（disciplined self）”尊严（Michèle Lamont）的崩塌植根于铁锈带机会枯竭（如威斯康星 Janesville 通用关厂、俄亥俄 Wilmington DHL 撤离与全州 2000 年以来流失 35 万工厂岗、家庭中位收入从 $57,748 跌至 $49,308，俄亥俄机器人保有量全美第二仅次于密歇根）。2007 年前廉价次贷抵押与建筑繁荣掩盖了中产空心化，大衰退后真相暴露。
  - **弗雷团队核心计量实证（Frey, Berger & Chen，`ch19#L171-L173`）**：控制全球化、移民等变量后发现，2012–2016 年美国工厂机器人激增 50% 高度集中于铁锈带，反事实测算表明**若 2012 年后工厂机器人数量未增长，密歇根、宾夕法尼亚与威斯康星三州本将倒向希拉里·克林顿**！社交媒体（剑桥分析）只是放大了类似 1830 斯温暴动跨教区传染（Aidt, Leon & Satchell）的焦虑传播。
- **新卢德政治回归条件（`ch19#L179-L232`）**：援引 Dani Rodrik 解释为何迄今政治炮火多对准全球化（不公平竞争），但指出 1990–2008 美国 **98%** 新增就业在非贸易服务业（Spence & Hlatshwayo），免受贸易冲击却正暴露于 AI 与自动驾驶。**2017 年 Pew 民调（4,135 名美国成人）显示：85% 支持将自动化限制在危险岗位（民主党 85%、共和党 86% 高度跨党一致！），58% 赞成限制企业用机器替代员工的数量上限（高中及以下学历高达 70%）**；2018 年 5 月拉斯维加斯 2.5 万名酒店餐饮工会成员投票罢工要求防机器人保障；法国“反亚马逊法”、英国科尔宾倡议机器人税、韩国文在寅削减自动化税惠、杨安泽提议自动化增值税均预示 21 世纪**“技术陷阱”再临**的风险——当代工人不像 1812 年卢德分子那样无权无票，他们拥有选票与更高生活预期。
- **Part V 政策处方：拒绝 UBI 与机器人税，转向“保创新 + 助过渡”（Ch. 13，pp. 342–366）**：
  - 批 Robert Gordon 停滞论，认为 AI 有望重振生产率（引 Acemoglu & Restrepo：卓越技术优于平庸技术），但也警示若趋势延续，2050 年 25–45 岁男性无业率或达 24%（Eberstadt），且 AI 难以像福特流水线那样给五年级学历者提供高薪岗。
  - **明确反对 UBI（`ch22#L142-L160`）**：指出替代现有福利的 UBI 反会劫贫济富，且在跨阶层信任崩解的极化社会缺乏政治可行性；反驳 Graeber“狗屁工作”论，援引时间利用与幸福感研究称失业非但不能带来艺术创造反而导致看电视与社会解体（引 Ian Goldin）。
  - **温和自由主义六项核心政策**：（1）高回报**早期儿童教育**（Heckman 7%–10% 年回报，弥补创新机会缺口）；（2）审慎试点终身学习账户与模块化在线教育（坦言传统再培训如 1962 MDTA 效果存疑，Ashenfelter / Barnow & Smith）；（3）扩展**工资保险（wage insurance）**覆盖被自动化迫降薪的中年工人；（4）大幅扩充面向低薪在职者的**劳动所得税抵免（EITC）**；（5）废除过度**职业许可**（1970 年 10% → 2008 年近 30% 美国劳工需持证）与**竞业限制条款**（Frey & Berger 证实密歇根 1985 废除禁竞业法加剧底特律创新衰落）；（6）发放**迁移补贴券**、废除高技能城市**土地分区限建（zoning）**（估算可使美 GDP 增 9% 兼压房价）并建高速轨道交通连通衰落区与科技枢纽（反对低效的地方产业补贴，如每岗成本 >$10 万的赋能区或零和博弈的 TVA）。

---

## 三、核心原文直引摘录

1. **双命题总纲与“卢德分子是对的”（Preface，`ch03#L19-L31`, pp. xi–xiv）**：
   > "The idea underpinning this book is straightforward: attitudes toward technological progress are shaped by how people’s incomes are affected by it. Economists think about progress in terms of enabling and replacing technologies. ... The Luddites were right, but later generations can still be grateful that they did not have it their way. ... One reason economic growth was stagnant for millennia is that the world was caught in a technology trap, in which labor-replacing technology was consistently and vigorously resisted for fear of its destabilizing force." `[epub:OEBPS/xhtml/07_preface.xhtml]`
2. **显式嫁接 Acemoglu & Restrepo 任务框架（Introduction，`ch04#L125-L127`, pp. 14–15）**：
   > "Pathbreaking work by the economists Daron Acemoglu and Pascual Restrepo provides a helpful formal model for understanding periods of falling wages, as well as times when wages are growing for everyone, by conceptualizing technological progress as either enabling or labor replacing. This book looks at the historical record through the lens of their theoretical framework." `[epub:OEBPS/xhtml/08_introduction.xhtml]`
3. **英国打破技术陷阱的政治权力转移与镇压卢德（Ch. 3 & Ch. 5，`ch08#L201`, `ch11#L271`, pp. 91, 139）**：
   > "The external threat, in other words, became greater than the threat from below. ... It was only after the ruling elites began to side with the innovators that British industry could mechanize." `[epub:OEBPS/xhtml/12_ch3.xhtml]`
   > "Though it may seem illogical that workers willingly accepted the rise of the factory if it reduced their well-being, this incorrectly presumes the absence of coercion. ... The Luddites did their utmost to bring progress to a halt, but their case was hopeless, as they lacked political power. That was now held by those who stood to gain from progress, to the detriment of many other people." `[epub:OEBPS/xhtml/15_ch5.xhtml]`
4. **工业机器人与 2016 铁锈带民粹胜选反事实（Ch. 11，`ch19#L171-L173`, p. 285）**：
   > "My research with Thor Berger and Chinchih Chen shows that Michigan, Pennsylvania, and Wisconsin would have swung in favor of Hillary Clinton, leaving the Democratic Party with a majority, had the number of robots in America’s factories not increased since the 2012 election." `[epub:OEBPS/xhtml/23_ch11.xhtml]`
5. **Pew 民调与 21 世纪技术陷阱再临条件（Ch. 11 & Ch. 13，`ch19#L194`, `ch22#L236-L237`, pp. 288, 365）**：
   > "More broadly, a 2017 survey by the Pew Research Center of 4,135 American adults shows that 85 percent would support policies to restrict workforce automation to hazardous jobs, with 47 percent favoring the idea 'strongly.' Another 58 percent responded that 'there should be limits on the number of jobs that businesses can replace with machines, even if those machines are better and cheaper.'" `[epub:OEBPS/xhtml/23_ch11.xhtml]`
   > "People who lose out to automation will quite rationally oppose it, and if they do, the short-term effects cannot be seen in isolation from the long run. ... People have higher expectations than at the time of Engels’s pause. They have the right to vote. And they are already demanding change." `[epub:OEBPS/xhtml/26_ch13.xhtml]`

---

## 四、知识库入库与跨学派对勘笔记

- **对卢德史学（`DEB-luddism-economic-vs-political`）与生产力大篷车之争（`DEB-automation-productivity-bandwagon`）的双重桥梁作用**：
  - 弗雷高度罕见地从**主流经济史与政治经济学**视角为卢德分子的**短期经济理性**正名（承认三代工人生活恶化、童工替代、国家强行镇压），直接粉碎 Paul Donovan（2020）式自由市场“进步必惠及众人/卢德纯属偏见”的肤浅叙事；
  - 但在深层史学解释上，弗雷与 **E. P. Thompson（1963）**、**Adrian Randall（1995）**、**Acemoglu & Johnson（2023）** 及 **Noble（1995）** 存在尖锐分歧：（1）弗雷几乎把 1840–1900 工资跃升与反抗平息完全归功于蒸汽/重型机械自带的“赋能型技术转向”，显式淡化工会与宪章运动作用（`ch11#L264-L268`）——而 **Acemoglu & Johnson（2023, Ch. 6）** 与劳工史家则将 1840s 后共享繁荣的关键归于工人抗争赢得的普选扩权与 1871《工会法》等“抗衡力量”；（2）弗雷把“技术陷阱”定性为需要用自由市场竞争与过渡补偿（而非限制技术方向或赋予劳工车间否决权）加以绕开的阻碍，默认替代型技术只要熬过短期终将造福人类，这与 **Acemoglu & Johnson（2023）** 主张直接**税制与制度重定向技术方向**以及 **Noble（1995）** 主张**技术设计本身即政治权力选择、工人须在当下说“不”**构成鲜明对照。
- **与 Autor（2015）和 Benanav（2020）的三方张力**：弗雷是三者中最强调**“替代型技术确实正在冲击中产并酿成政治危机”**的学者，正面反驳 Autor（2015）对波兰尼悖论与互补性的乐观缓冲，也与 Benanav（2020）将病灶归咎于全球制造业产能过剩与宏观停滞的诊断南辕北辙（弗雷押注 AI 即将引发生产率反弹，却忧虑分配撕裂与选票反噬）。
