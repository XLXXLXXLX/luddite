---
id: RN-mcquillan-2022-resisting-ai
type: reading-note
work_title: "Resisting AI: An Anti-fascist Approach to Artificial Intelligence"
author: "Dan McQuillan"
scholar: SCH-mcquillan-dan
publication_year: 2022
publisher: "Bristol University Press (Bristol, UK)"
source_tier: A
local_source_dir: "sources/monographs/mcquillan_2022_resisting_ai"
chapters_read:
  - "ch02_c17.md (版权信息)"
  - "ch03_contents.md (目录)"
  - "ch05_introduction.md (Introduction)"
  - "ch06_1.md (Ch. 1 Operations of AI)"
  - "ch08_3.md (Ch. 3 AI Violence)"
  - "ch10_5.md (Ch. 5 Post-machinic Learning)"
  - "ch11_6.md (Ch. 6 People's Councils)"
  - "ch12_7.md (Ch. 7 Anti-fascist AI)"
chapters_unread:
  - "ch04_acknowledgements.md (Acknowledgements)"
  - "ch07_2.md (Ch. 2 Collateral Damage)"
  - "ch09_4.md (Ch. 4 Necropolitics)"
  - "ch13_references.md (References)"
  - "ch14_index.md (Index)"
related_debates:
  - DEB-luddism-to-neo-luddism-continuity
  - DEB-automation-productivity-bandwagon
related_claims:
  - CLM-mcquillan-2022-statistical-violence-austerity-and-decomputing
  - CLM-mcquillan-2022-workers-and-peoples-councils-vs-ai-ethics
updated_at: "2026-11-27"
---

# 精读札记：Dan McQuillan (2022), *Resisting AI: An Anti-fascist Approach to Artificial Intelligence*

> **版本与精读边界说明**：本地 EPUB（Bristol University Press, 2022, ISBN `978-1-5292-1351-5` ePub / `978-1-5292-1349-2` hardcover，`needs_ocr: false`），无固定印刷页码，下文统一标注 EPUB 内部路径与章节文件行号（如 `ch08_3.md#L100-L176`）。本次连续整章顺读覆盖 **Introduction、Ch. 1、Ch. 3、Ch. 5、Ch. 6、Ch. 7**；**未读章节边界**明确限定为 **Ch. 2（*Collateral Damage*，`ch07_2.md`）与 Ch. 4（*Necropolitics*，`ch09_4.md`）**（导论对这两章的提要仅作结构背景说明，不冒充正章精读）。

---

## 一、全书总纲与“装置（Apparatus）”分析框架（`ch05_introduction.md`）

Dan McQuillan（伦敦大学金史密斯学院创意与社会计算讲师）明确拒绝将 AI 纳入“通用超智能末日论（Bostrom 2014 / Russell 2020）”或科幻奇观讨论，主张聚焦**“现实运作中的 AI（actual AI as it operates in the world）”**（`ch05_introduction.md#L9, L19-L24`）。

- **“装置（Apparatus）”的操作化定义**：AI 绝非孤立的机器学习代码，而是**“技术、制度与意识形态相互依存的分层配置（layered and interdependent arrangement of technology, institutions and ideology）”**（`ch05_introduction.md#L11`）。其政治后果并非源于机械决定论，而是源自具体计算操作（以深度学习为主要技术参照，亦涵盖自动化决策前驱算法及所有以统计优化解决社会问题的计算系统）与周边社会政治危机条件之间的**“共振（resonances）”**（`ch05_introduction.md#L13-L14`）。借 Bourdieu（经 Castelle 2018 引）表述，AI 装置构成“被结构化的结构转化为结构化他者的结构”（`ch05_introduction.md#L15-L17`）。
- **“反法西斯进路（Anti-fascist approach）”的精确界定**：作者明确声明**并非主张“AI 本身就是法西斯”或存在决定论因果**（`ch05_introduction.md#L47`）；而是援引 Roger Griffin（1993）将法西斯界定为**“再生式极端民族主义（palingenetic ultranationalism）”**、Robert Paxton（2005）关于法西斯系既有统治精英在霸权危机中主动召唤以维系特权的史学判断，以及 Geoff Eley / Andreas Malm & The Zetkin Collective（2021）关于“诱发法西斯的危机（fascism-inducing crisis）”的论述，指出 AI 通过本质化“我们与他们”的统计切割、将紧缩配给与排斥常态化，充当了一种挪移政治可接受边界的**“元政治（metapolitics）”与“法西斯化（fascization）”载体**（`ch05_introduction.md#L47-L60`）。因此，反法西斯进路既要求及早抵制排斥性装置，更要求通过互助、工人委员会与人民委员会重构产生该危机的社会条件。

---

## 二、逐章连续顺读与核心机制提炼

### 1. Ch. 1：AI 的运作机制（*Operations of AI*，`ch06_1.md`）
本章拆解深度学习的计算、数据、硬件与隐蔽劳动基底，揭示技术特征如何预演（prefigure）集中化与榨取式权力关系：
- **去魅“智能”与暴力统计优化（`ch06_1.md#L12-L47`）**：机器学习不是基于常识与经验的“学习”，而是围绕**损失函数（loss function）**与**优化器（optimizer）**展开的迭代数学拟合（类似散点线性拟合的复杂化）。优化本身是一种源自冷战物流与集装箱供应链的**“抽象功利主义（abstract utilitarianism）”**与计算化排序理性；深度学习兴起前，特征工程（feature engineering）尚迫使研究者具备一定领域知识，而深度学习免除了对具体情境复杂性的贴身处理（`ch06_1.md#L45-L47`）。
- **ImageNet 与去语境化“表征”范式（`ch06_1.md#L19-L40`）**：
  - 援引 Buolamwini & Gebru（2018）人脸识别种族误差，同时引 Samudzi（2019）指出在制度性种族主义警务背景下，“被纳入数据集”本身未必是福音，有时被排除反而更具保护性。
  - 解剖 **ImageNet**（逾 **1,400 万张**标注图像、逾 **20,000 个**类别，由 Amazon Mechanical Turk 廉价众包工标注）：其前提是“单一无歧义标签”，直接截断了立场（standpoint）、历史与具身语境（引 Katz 2020 例：以色列士兵压制巴勒斯坦男童的照片被自动标注为“People sitting on top of a bench together”）；众包标注者的具身经验被抹除，仅被视为“可互换的眼球（interchangeable sets of eyeballs）”（引 Denton et al. 2021）。2012 年深度学习（AlexNet）在 ImageNet 竞赛中胜出后，业界确立了“靠盲目扩大数据集规模即获进展”的正统观念（Dotan & Milli 2020），将全社会推向普遍数据监控，并抬高准入门槛、将 AI 权力集中于大型数据垄断主体。
- **神经网络、向量化可通约性与反向传播不可解释性（`ch06_1.md#L48-L80`）**：
  - 追溯 1958 年美国空军研究心理学家 Frank Rosenblatt 的 Mark I Perceptron（20×20 光敏单元），指出 AI 史一贯兼具**过度炒作**与**军方资助**两大连续特征（`ch06_1.md#L49`）。2012 年前后 GPU（原为 3D 游戏开发）与海量互联网数据汇合催生 **AlexNet**（共 **62,378,344 个**可调权重，`ch06_1.md#L56-L58, L75`）。
  - 神经网络将一切离散经验编码为向量与张量，借统计权重把异质领域（莎士比亚戏剧或伦敦交通流）压扁进单一**可通约等价空间（single space of equivalence，引 Desrosières 2010）**，使世界可供远程算法治理；随机梯度下降（SGD）在高维多谷底损失地形中迭代寻优，并不产出“唯一真理”，而反向传播形成的数千万至千亿权重虽非物理黑箱，却超出人类理性解释尺度——**只产预测、不产解释**，从而遮蔽权衡取舍（`ch06_1.md#L66-L80`）。
- **物质基础设施、能耗与云计算集中化（`ch06_1.md#L81-L94`）**：
  - 训练算力呈指数级飙升：据 OpenAI（2018a），从 2012 年 AlexNet 到 2016 年 AlphaGo，训练计算量增长了 **300,000 倍**（`ch06_1.md#L82-L84`）。
  - **GPT-3** 含 **1,750 亿（175 billion）**权重；援引 Strubell et al.（2019），训练 BERT 碳排相当于一次横跨美国航班，而用神经架构搜索（neural architecture search）调优超参数的碳排相当于 **5 辆汽车全生命周期排放**；但大肆攫取社会数据的 AI 产业却拒绝公开其总体能耗数据（Belkhir & Elmeligi 2018）。前沿研发彻底依赖 AWS、Google Cloud、Azure、Alibaba Cloud（连 CIA 亦依托 AWS，Konkel 2016），算力壁垒兼具环境正义与社会权力集中双重政治属性。
- **隐蔽微工与巴贝奇—贝索斯反劳工谱系（`ch06_1.md#L95-L123`）**：
  - 援引科学史家 Simon Schaffer（1994）论 19 世纪计算机器“为使机器显得智能，必须令支撑它的劳动大军隐形”，串联 Crowdflower / MTurk、肯尼亚点击农场低薪女工为自动驾驶画边界框（Lee 2018）及利用委内瑞拉经济崩溃收割贫困受教育劳动力的外包商（Chen 2019）。
  - 追溯 **Charles Babbage**（1832 *On the Economy of Machinery and Manufactures*）：其《机器与制造业经济》直接脱胎于差分机监督经验，将复杂计算拆解与工厂劳动分工统一起来，宣称机器的一大优势在于防范人类工人的“疏忽、怠惰或不诚实”并指责工会组合对工人“有害”——这一反劳工传统直通 Jeff Bezos（据 *New York Times* 2021 报道其前副总裁称 Bezos 认为工人“天生懒惰”并据此塑造亚马逊仓库与配送的 AI 监控体系，且亚马逊积极监控工会化风险并在疫情期解雇抗议安全条件的员工，`ch06_1.md#L106-L121`）。

### 2. Ch. 3：AI 暴力（*AI Violence*，`ch08_3.md`）
本章系统剖析 AI 嵌入新自由主义制度、紧缩福利国家与种族资本主义后的六层暴力机制：
- **科学主义（Scientism）作为认识论夺权（`ch08_3.md#L11-L41`）**：
  - AI 并非实在论科学（不建构可证伪的因果理论，亦不提供参数置信度），而是**工具主义的概率外推**；却盗用库恩（Kuhn 1996）意义上的“科学范式”光环与**“无处视角（view from nowhere / modest witness，Haraway 1997）”**。
  - 经由**抽象（Whitehead 1997 所批“解释掉 explaining away”具体现象）**、**还原（Heidegger 1977“座架 enframing”将社会与人类降格为可供优化的“持存物 standing reserve”）**与**建构性表征（主体与表征共同生成，如“谨慎的亚马逊司机”）**，AI 压制具身经验并把政治意识形态伪装成客观真理。
- **不稳定化引擎（Engine of Precaritization）与气候榨取（`ch08_3.md#L42-L76`）**：
  - 新自由主义自 1970 年代 IMF 对全球南方推行紧缩（早于 2008 危机）并在全球北方推动去工业化与福利空心化；AI 并非降低不确定性，而是**“不稳定化引擎”**。
  - **生态与气候不稳定化**：数据中心在已受变暖冲击地区榨取稀缺水资源并遗留电子垃圾与持久毒性（Solon 2021; Dryer 2021）；与“绿色 AI”漂绿相反，Amazon（“Predicting the Next Oil Field in Seconds with Machine Learning”）与 Microsoft（“Empowering Oil & Gas with AI”）主动向油气巨头兜售机器学习以加速化石燃料开采（Dobbe & Whittaker 2019，`ch08_3.md#L46-L54`）。
  - **平台劳动返祖与微休息消灭**：Uber、Deliveroo 与中国美团（Meituan）将劳动重新推回 19 世纪“发包计件制”，风险全由骑手/司机承担并导致过劳与致命事故（Jones 2020; Youxuan 2020）；Uber 路由引擎每秒处理 **500,000 次请求**与数十万 GPS 点（Uber Engineering 2018），Amazon 仓库“rebinner”每 **10 秒**不停做一次扭转弓步并面对显示前 **10 名最快工人**的巨型冲刺卡通排行榜，将一切“微休息（micro rests）”彻底优化殆尽（Dzieza 2020b; Evans 2019）；保险客服聊天机器人接手常规来电后，人工客服只剩高创伤疑难投诉，反而加剧情绪劳动耗竭；更讽刺的是，工人被迫产出的行为数据直接被用于训练自动驾驶与仓储机器人以威胁取代其自身（`ch08_3.md#L55-L76`）。
- **金融衍生品逻辑与卡夫卡式妄想（`ch08_3.md#L77-L99`）**：
  - 数据成为兼具使用价值与投机金融价值的新资产类别（van Doorn & Badger 2020）。正如金融衍生品借 Black-Scholes 偏微分方程将异质风险打包对赌，AI 借反向传播微分方程与随机梯度下降打通相关性交易，将社会学家 Randy Martin 所谓**“衍生品的社会逻辑（social logic of the derivative）”**（拆解整体、追逐波动而非消除风险）扩散至心理健康与移民等生活领域。非因果相关性制造**“空想性错视（apophenia，Brugger 2001）”**与类似卡夫卡《审判》中约瑟夫·K 的无端指控感。
- **紧缩福利国家的算法化（System Risk，`ch08_3.md#L100-L131`）**：
  - 跨国案例矩阵：瑞典福利算法误停数千人补助（Wills 2019）；西班牙电费补贴算法丢弃贫困户申请（Kayser-Bril 2019）；奥地利求职分类算法歧视女性与残障者（Kayser-Bril 2019）；英国高等法院竟以**“更快捷、更便宜、更直接（quicker, cheaper and ... more straight-forward）”**为由裁定歧视产假自雇女性的新冠补贴自动决策系统合法（Allen QC & Masters 2021）。
  - **荷兰 SyRI（Systeem Risico Indicatie）**：归并税务、医保、水费、垃圾清运等数据库，将受助者预设为“精明骗子”，定向部署于贫困社区，且由数据工程师而非民主程序设定本地“风险区间”——构成不受问责的**“超参数治政（policy by hyperparameter）”**与约翰·加尔通（Galtung 1969）意义上的**结构性暴力规模化**。
  - **澳大利亚 Robodebt**：以粗暴年收入均摊算法发出**数十万份**错误追债通知，**倒置举证责任**（要求受助人回溯最多 **7 年**纸质凭证自证清白）并外包给按提成收费的私营催收机构；直至草根联盟逆向工程并持续抗争才迫使政府承认违法，印证右翼政治庇护下的规模化算法残酷。
- **科层暴力、认识论非正义与阿伦特“无思”（`ch08_3.md#L132-L176`）**：
  - AI 是韦伯科层制（Weber 1978：科层天然倾向排斥公众并隐匿知识）与斯科特“像国家一样看”（Scott 1999）、鲍曼“道德距离化”（Bauman 1989）的算力升级。
  - 放大 Miranda Fricker（2007）界定的双重**认识论非正义（epistemic injustice）**：**证言非正义**（专家算法压倒边缘群体口供）与**诠释非正义**（即便 Deliveroo 骑手凭数据保护法拿到个人数据，仍无力反驳基于数千人隐秘相关性的误解雇裁决），以及斯皮瓦克（Spivak 1988）意义上的**认识论暴力**（例：英国“问题家庭”转型负责人明知预测分析把贫穷混同于拙劣育儿，仍把质疑斥为“保护主义”）。
  - 援引 Hannah Arendt（2006；经 Schiff 2013 引）对艾希曼的分析，指在紧缩与过劳条件下，“人在回路（human-in-the-loop）”不仅无法制约 AI，反而经由计算不透明性与技术权威批量制造科层**“无思（thoughtlessness）”**——当技术知能与日常公共言说决裂，人类沦为技术可能性的奴隶。
  - 援引 Dean Spade（2015）**“行政暴力（administrative violence）”**：英国将残障人士重分类为“适合工作”并剥夺福利直接推高自杀率（Barr et al. 2016），JobcentrePlus 职员称自上而下的惩罚指标充当了**“道德麻醉剂（moral anaesthetic）”**（Redman & Fletcher 2021）；自动性别识别系统更对跨性别群体造成即时治安冲突威胁。AI 抹平了原本可供个体周旋的模糊空间，成为令结构性暴力“显得理所当然”的**文化暴力**。
- **种族化、基因决定论与现代种族科学（`ch08_3.md#L177-L273`）**：
  - 承接 Achille Mbembe（2019，“民主内含殖民地与奴隶制的苦涩沉淀”）、Frantz Fanon（1961）与 Cedric Robinson（2000）“种族资本主义”脉络：机器学习通过计算抽象距离建构**同质性（homophily，Chun 2009）**，本质上是一套制造“隔离世界”的**种族化规划（racial project，Omi & Winant 2014）**与算法种族隔离。
  - 批判当代**社会基因组学（sociogenomics）与 GWAS / 多基因风险评分（polygenic risk scores）**（UK Biobank 甚至算出“轮班工作”“开车时长”“近 4 周轻度 DIY”的基因相关性），指出其与 AI 共享“放弃因果机制、堆砌弱相关性”的伪科学特征，重燃古尔德（Gould 1996）警示的紧缩期生物决定论回潮。
  - 剖析 AI 相面术论文（如 Wu & Zhang 2016 用 AlexNet 从面孔推断犯罪性），揭示其直接复刻 19 世纪 Lombroso 颅骨测量与 Galton 犯罪复合照相，并追溯 Linnaeus 分类学以来的种族科学地下网络（Saini 2019）与 YouTube“人类生物多样性”数百万点击潮流，断言：**“AI 并非真正科学，但它已做好沦为种族科学的准备”**（`ch08_3.md#L270`）。

### 3. Ch. 5：后机器式学习（*Post-machinic Learning*，`ch10_5.md`）
本章为抵制与替代 AI 奠定认识论与本体论根基，拒绝停留在“AI 伦理原则”或修补式监管：
- **女性主义立场理论（Feminist Standpoint Theory，`ch10_5.md#L12-L38`）**：援引 Nancy Hartsock、Shapin & Schaffer（2011）、Donna Haraway（1988）与 Sandra Harding（1998），指出声称居于语境之外的“无处视角”才是最弱的客观性；从被边缘化/被少数化（minoritized）群体的具身生活出发（“starting thought from marginalised lives”），并贯彻 Banu Subramaniam / Deboleena Roy（2004）提出的“定位问题起源、揭示研究目的、建立研究者与主体间的关系”，才能打破 AI 对社会关系的“认识论清洗（epistemic cleansing，Puig de la Bellacasa 2017）”。
- **后常规 AI（Post-normal AI，`ch10_5.md#L39-L61`）**：借用 Silvio Funtowicz & Jerry Ravetz（1993）的**后常规科学（post-normal science）**——当“事实不确定、价值有争议、利害重大、决策紧迫”时，随机统计（p 值与置信区间）被系统不确定性淹没，价值必须反过来引领科学，且须以纳入所有受影响者的**“扩展同行共同体（extended peer community）”**取代狭隘专家评审与数学最优解等级制。
- **女性主义新唯物主义（New Materialism，`ch10_5.md#L62-L85`）**：借 Judith Butler“规范化重复的沉积效应”与 Karen Barad（2003，援引 Niels Bohr 量子测量阐释）的**“装置切割（cut）”**理论，重申 AI 并非反映外部静态世界的镜子，而是通过排斥性边界重复“沉积出（sedimenting out）”它声称只是在预测的现实；观测者与被观测对象不可分割，因此打断这种重复本身即是夺回集体能动性的政治行动。
- **批判教育学、“以可能对抗概率”与照护议题（`ch10_5.md#L86-L126`）**：
  - 结合 Paulo Freire（2000）批判教育学（“反抗机器地学习 learning against the machine”）与新冠疫情中一度实现无家可归者安置、基本收入试点的政治想象突破，援引 Isabelle Stengers（经 Majaca & Parisi 2016）**“以可能对抗概率（the possible against the probable）”**及 Carl Boggs（1977）**预演政治（prefigurative politics）**，指出统计概率只复制压迫性过去，唯集体政治想象才能开启不可预测的新世界。
  - 以 María Puig de la Bellacasa（2017）**“照护议题（matters of care）”**与 Nancy Fraser（2016）全球照护链批判对抗高速浮点运算的冷漠抽象，强调基于风险预警的“安全化不等于照护（securitizing is not caring）”。

### 4. Ch. 6：人民委员会（*People’s Councils*，`ch11_6.md`）
本章将照护伦理转化为组织战术，直接对话历史卢德主义与当代科技劳工运动：
- **互助、团结与公地化（`ch11_6.md#L10-L30`）**：
  - **互助（mutual aid）**是照护伦理的社会战术与新唯物主义的实践显现。典型实证：印尼雅加达网约摩的/配送平台（Gojek、Grab）骑手自发组建数百个名为 ***ojol*** 的互助集体（Qadri & Raval 2021），设街头据点（basecamps）、互助意外抚恤金、疫情期分发防护装备，并借 WhatsApp 组织全市“救护车护航”；虽非正式工会，却倒逼平台派代表赴据点征求系统更新意见。
  - 援引无政府主义思想家 Gustav Landauer（国家是一种社会关系，可通过缔结新关系加以瓦解）与 Peter Linebaugh（2014）圈地史，指出 AI 排斥即精细化**新圈地**，因此**“排斥的真正解药不是纳入，而是公地化（The real antidote to exclusion isn’t inclusion, it’s commoning）”**（`ch11_6.md#L30`）。
- **工人委员会（Workers' Councils）与卢卡斯计划（`ch11_6.md#L31-L79`）**：
  - 梳理 2016 年后美国科技工人自组织浪潮：反“穆斯林登记库”公开信、Google 万人反性骚扰与种族/外包剥削罢工、迫使 Google 退出五角大楼 **Project Maven**、反警方人脸识别与 ICE 移民突袭数据挖掘，令科技从业者认清自身不掌握生产资料的**无产者处境**（Tarnoff 2020）；与此同时，亚马逊仓库与 Uber/Deliveroo“算法之下”的工人开展基层抗争，并在疫情期出现“算法之上”总部员工与“算法之下”纽约皇后区 DBK1 仓库工人的跨层协同（迫使 DBK1 成为全美首座因确诊病例被工人逼迫临时关闭的亚马逊仓库，口号源自废监运动“We keep us safe”，Vgontzas 2021）。
  - **工人委员会 vs 传统工会**：传统工会依赖科层代表制与资方/法律承认，倾向在现状内谈判；工人委员会则是反科层、直接民主、靠**委任代表（delegates，仅传达立场不代做决定）**水平邦联扩展的变革性自组织。历史典范为 **1976 年英国卢卡斯航空航天公司（Lucas Aerospace）联合车间代表委员会**，面对裁员重组，动员普通工人提出含 **150 项**热泵、太阳能电池、风力涡轮与混动装置设计的**《卢卡斯计划（The Lucas Plan）》**，以社会有用生产取代军火合同（虽遭资方敌意否决，但诸多构想日后成为可持续技术主流，`ch11_6.md#L69-L72`）。
- **人民委员会（People’s Councils）与对“公民陪审团”的尖锐批判（`ch11_6.md#L80-L94`）**：
  - 人民委员会是社区与受影响者的自我赋权直接民主集会（后常规科学“扩展同行共同体”的战斗化版本），以共识决策放缓普遍化压迫。
  - **划清与“公民陪审团（citizens' juries）”的界线**：官方赞助的公民陪审团先由发包机构锁定议题（如“如何修复公共算法偏见”），从而预先排除了**彻底拒绝算法**的选项，其随机抽选只提供被既有议程吸纳的人口多样性合法性外衣，将人建构为顺从的“积极公民”；而人民委员会从政治与认识论双重层面拒绝代表制，是孕育反抗主体的构成性反权力（`ch11_6.md#L87-L90`）。并以叙利亚东北部**罗贾瓦（Rojava）**以女性主义（女性共治、Jineolojî“女性科学”）为基石的民主邦联地方公社集会为现实范例（Knapp et al. 2016）。
- **重估 1811–1816 历史卢德主义（`ch11_6.md#L95-L125`）**：
  - 驳斥卢德派“反技术”的历史虚假信息：援引 Steven Jones（2006）、Kevin Binfield（2004）与 E. P. Thompson（1993），指出诺丁汉郡、曼彻斯特与约克郡西区工匠本身就是娴熟机械师，反抗的是拿破仑战争危机中自上而下强加的新机器对技艺自主、社区再生产与道德经济的摧毁（引 Binfield 2004, p. 142 卢德原信：反抗工人被压低为“mere *engines*”），并在请愿修法失败、法定保护被废后诉诸直接行动——向约克郡 Hill End 剪绒机主 M. Smith 发出的“内德·卢德”通牒直指核心纲领：**“废除一切有害于公共福祉的机器（put down all Machinery hurtful to Commonality）”**（Binfield 2004, p. 57）。
  - 凸显卢德运动的组织形态：由地方委员会与跨区代表构成**“构成性权力（constituent power）”**（镇压驻军多于惠灵顿赴伊比利亚半岛对法远征军；1820 年哈德斯菲尔德后卢德起义者更筹划地方自治，Brooke & Kipling 1993）；政府靠《结社法》、死刑与间谍渗透瓦解运动（对应亚马逊雇佣平克顿侦探社监视仓库工人，Gurley 2020）。
  - 借西约克郡 Marsden 铁匠 Enoch & James Taylor（既造出每台取代 **10 名工人**的剪绒机，又锻造砸毁机器的“以诺之锤”）的名言 **“Enoch made them, and Enoch shall break them”**，将历史卢德直接嫁接于当代科技工人内部反抗与社区委员会“锻造新锤”的联合拒绝实践（`ch11_6.md#L124-L125`）。

### 5. Ch. 7：反法西斯 AI 与新装置（*Anti-fascist AI*，`ch12_7.md`）
本章将反抗升维为去殖民、女性主义导向的结构性更新与算力节制构想：
- **去殖民、女性主义与“无平台化（No-platforming）”（`ch12_7.md#L14-L51`）**：
  - 以阿根廷 ***Plataforma Tecnológica de Intervención Social*** 为反面教材：由微软开发算法、宣称预测青少年怀孕与辍学准确率达 **98.2%**，当地合作方却是耶稣会神父与反堕胎/反性教育的天主教主业会（Opus Dei）NGO，数据定向采集原住民 Wichi 社区及贫困女性，借黑箱 AI 自动化延续 1970–80 年代军政府暴力与优生学规训（Aranda & Hagerty 2021，`ch12_7.md#L28-L35`）。同时揭露欧洲极右翼借“保护女性免遭移民性暴力”将边界封锁与排外包装为“护女”议程。
  - 主张将 1930 年代反法西斯街头**“无平台化（no-platforming）”**战术转化为对压迫性 AI 平台的直接拒斥（“no-platforming the platforms of AI”），借 Langdon Winner（1988）“大型社会技术系统惯性”强调积极拒绝（positive refusal）。
- **结构性更新：社会有用生产、温纳与伊利奇“愉悦工具”（`ch12_7.md#L52-L79`）**：
  - 串联 1970–80 年代英国**社会有用生产（socially useful production，Smith 2014; Cooley 1987）**（计算机控制设备须允许工人重新编程、面向非精英社会需求、强化人类技能、重视维修复用）、**Langdon Winner（2002）**的技术易懂性/非依赖性标准，以及 **Ivan Illich（1973 *Tools for Conviviality*）**的“愉悦工具”与**反衬研究（counterfoil research）**——为技术划定负向设计边界，在萌芽期识别工具内的“杀戮逻辑（incipient stages of murderous logic）”。
- **公地化与团结经济（`ch12_7.md#L80-L113`）**：
  - 以拉丁美洲在军政独裁与 1990 年代紧缩下诞生的**团结经济（solidarity economy，Carson 2021）**为例：巴西贫民窟 *mutirão* 集体基建互助、2001 年阿根廷金融崩溃后的工人占领工厂并转化为社区文化中心（“占领 AI occupy AI”）。
  - 批判 Garrett Hardin（1974）“公地悲剧”背后的白人至上“救生艇伦理”，指出当代 AI 是“去公地化引擎（engine of un-commoning）”，而反法西斯 AI 须以**公地化（commonization）**取代优化，支持公共财富（commonwealth，Hardt & Negri 2012）。
- **走向“新装置”：拒斥巨型服务器农场与左翼加速主义（`ch12_7.md#L114-L133`）**：
  - **明确反驳左翼技术征用派**：同时否定把沃尔玛跨洲物流算力改造为社会主义计划（Rozworski & Philips 2019）与 Aaron Bastani（2020）“全自动奢侈共产主义（FALC）”的幻想——现有 AI 基础设施并非可随意调转枪口的中性工具，而是带着既有社会动量的装置；新装置与现有 AI 的差异将如同卢卡斯计划产品与军用坦克飞机之别（`ch12_7.md#L123`）。
  - **生态限度与算力收缩/复用转向**：批判 COP26 金融资本主导的高科技解决主义，明言**“我们的新装置不太可能以巨型服务器农场的形式构建；算力的指数级扩张与无节制增长的经济意识形态共谋；也许我们已经拥有所需的全部算力，未来更多关乎回收、抢救与再利用（recycling, salvaging and repurposing）”**（`ch12_7.md#L124-L125`）。
  - **支持社会自主的递归网络**：新装置不追求自主计算，而服务于合作、去科层的社会自主，采用具互否权（mutual powers of veto）的嵌套递归地方网络，并汲取被压抑的历史技术遗产（如智利“社会化控制论”实验，Eden Medina 2014，`ch12_7.md#L126-L133`）。

---

## 三、方法论边界与跨文献坐标

1. **未读章节与证据边界**：本书精读严格覆盖导论及第 1、3、5、6、7 章；**第 2 章（*Collateral Damage*）关于 AI 脆弱性、可解释性失灵与现行伦理/法律监管细目批判，以及第 4 章（*Necropolitics*）关于 2008 危机后紧缩、新冠优生学回声、监狱/安保国家与例外状态的专门展开尚未顺读**，后续若需引用相关微观案例（如新冠算法分诊或法制条文细节）须补读 `ch07_2.md` 与 `ch09_4.md`。
2. **学术定位与理论对话**：
   - 与 **Kate Crawford（2021）**高度共振：二者均从巴贝奇、ImageNet 微工、算力碳水足迹与福利紧缩算法切入，但 McQuillan 更鲜明地将分析推向“紧缩—例外状态—法西斯化共振”与反代表制的“工人/人民委员会”直接民主蓝图。
   - 与 **Gavin Mueller（2021）**在重估卢德主义、反硅谷伦理改良与批判左翼加速主义（Bastani）上形成直接盟友，且进一步补足了女性主义立场理论、后常规科学、伊利奇愉悦工具、拉美团结经济与罗贾瓦自治等跨学科政治组织资源。
   - 与 **Narayanan & Kapoor（2024）**形成鲜明路线对照：后者立足自由主义制度监管、垂直/水平立法与区分“有效生成式 AI vs 伪劣预测型 AI”，而 McQuillan 认为现有制度与监管本身已深陷新自由主义紧缩与算力集中，故彻底质疑改良式“AI 治理”与公民陪审团，主张直接民主反权力与停止巨型算力扩张。

---

## 四、已提炼原子论断卡索引

- `CLM-mcquillan-2022-statistical-violence-austerity-and-decomputing`（AI 作为科学主义装置、不稳定化与衍生品投机引擎、紧缩福利科层暴力与现代种族科学，以及拒斥巨型服务器农场、转向算力回收复用的生态限度主张）
- `CLM-mcquillan-2022-workers-and-peoples-councils-vs-ai-ethics`（以女性主义立场理论、后常规科学、互助公地化及工人/人民委员会取代 AI 伦理与公民陪审团，承继 1811–1816 卢德主义、卢卡斯计划与伊利奇愉悦工具的反法西斯重构路线）
