---
id: RN-crawford-2021-atlas-of-ai-deep-breakdown
type: reading-note
work_title: "Atlas of AI: Power, Politics, and the Planetary Costs of Artificial Intelligence"
author: "Kate Crawford"
publication_year: 2021
source_tier: A
scholar: SCH-crawford-kate
local_source_dir: "sources/monographs/crawford_2021_atlas_of_ai/"
chapters_covered: ["Ch. 3 Data (ch13_3_data.md)", "Ch. 4 Classification (ch15_4_classification.md)", "Ch. 5 Affect (ch17_5_affect.md)", "Ch. 6 State (ch19_6_state.md)"]
---

# 深度精拆札记：Kate Crawford (2021) *Atlas of AI*（Chs. 3–6：Data, Classification, Affect, State）

## 一、后四章在全书结构中的理论定位

在 Ch. 1（*Earth*，矿产/水电物质攫取）与 Ch. 2（*Labor*，泰勒主义车间监控与幽灵众包劳工）奠定“AI 作为物质与劳动提取产业”的基底之后，Chs. 3–6 将分析推进至**认识论攫取（epistemic extraction）与政治主权重构**：
- **Ch. 3 *Data***：揭示“从图像/文本到基础设施（image to infrastructure）”的去语境化机制，如何把公共领域与弱势群体（被捕者、病人、普通网民）的痕迹转化为无主原料；
- **Ch. 4 *Classification***：追溯从 19 世纪颅相测量学（Samuel Morton）到当代计算机视觉训练集（ImageNet、UTKFace、IBM DiF）的分类暴力，指出技术“去偏见（debiasing）”无法修补分类体制本身的政治霸权；
- **Ch. 5 *Affect***：以 Paul Ekman“六种普适基本表情”为例，剖析冷战国防经费（ARPA）与商业风投如何将心理学与人类学界早有重大争议乃至证伪的相面学假说，包装成价值逾 170 亿美元的自动化情感识别产业；
- **Ch. 6 *State***：通过斯诺登档案、五角大楼“第三次抵消战略（Third Offset）”与 Project Maven、Palantir、Vigilant Solutions、Amazon Ring 及密歇根州自动化福利惩罚系统（MiDAS），呈现军事情报的“目标定位（targeting）”与“特征打击（signature strike）”逻辑如何向国内警务、边境驱逐与社会福利下沉。

---

## 二、逐章精读拆解

### 1. Ch. 3 *Data*（`ch13_3_data.md#L1-L291`，`OEBPS/xhtml/ch03.html`）
- **NIST 嫌犯大头照（SD 32 / MEDS）作为当代 AI 数据伦理的“原型文本（urtext）”**（`#L8-L55`）：
  - 美国国家标准与技术研究院（NIST）发布的 Special Database 32（Multiple Encounter Dataset, MEDS）包含数千张已故多次被捕者的入狱大头照，许多受摄者满脸淤青、伤痕、绷带或哭泣，且入狱拍照时无法拒绝，亦不知本人是否最终定罪（`#L9-L23`）。
  - 引 Allan Sekula 区分警务摄影两脉：Bertillon 的传记识别档案 vs 优生学创始人 Francis Galton 通过合成肖像寻找“天生犯罪类型”的相面学范式；当 NIST 与 IARPA 用大头照举办算法竞速基准测试时，即重演了“高尔顿式形式主义（Galtonian formalism）”——人物个体尊严、司法暴力语境被抹除，完成**“从图像向基础设施的转换（shift from image to infrastructure）”**（`#L24-L47`）。
- **统计暴力革命与“越多越好”数据饥渴的谱系**（`#L83-L155`）：
  - 1945 年 Vannevar Bush 预言需要“一整屋按键打孔女孩”喂养数据巨兽（`#L84-L89`）。1980 年代中期，IBM 语音识别团队（Fred Jelinek、Lalit Bahl、Robert Mercer）抛弃规则语言学转向概率统计暴力匹配（Xiaochang Li 评：“语音本身不再重要，语言被彻底化约为数据”），Mercer 留下名言“没有数据能比得上更多数据（There’s no data like more data）”（`#L90-L100`）。
  - IBM 借 1969 年反垄断诉讼长达 13 年的证词数字化意外获得 1 亿词料库；随后出现宾大树库（Penn Treebank，450 万词，含 1980 年代南美“恐怖活动”新闻）与安然邮件库（Enron corpus，FERC 没收并公开 158 名高管员工的 50 余万封邮件，“无人真正读过的经典语料”），确立了“所有文本皆可互换、剥离语境”的行业惯例（`#L108-L126`）。
  - **知情同意的“高水位线”与终结**：1993–96 年美国国防部反毒办公室资助、陆军研究实验室在乔治梅森大学拍摄的 **FERET**（1,000 余人、14,126 张人像）仍遵守大学伦理审查并逐一签署知情同意书；但 9/11 后边境与反恐资金涌入、互联网社交图片爆发（2019 年仅 Facebook 日传 3.5 亿张照片、Twitter 日发 5 亿条推文），行业彻底告别同意制（`#L127-L162`）。
- **ImageNet 与无同意抓取产业链**（`#L156-L205`）：
  - 2006–09 年李飞飞团队以“测绘整个物体世界”为志，从搜索引擎与 Flickr 抓取逾 **1,400 万张**图像、按 WordNet 归入 **2 万余类**；原计划以 10 美元/小时雇普林斯顿本科生需耗 90 余年，转而借助亚马逊机械土耳其人（AMT）成为学界最大雇主，令低薪众包工以**平均每分钟 50 张**的速率贴标，期间混入大量私密照及侮辱性/种族主义标签（`#L162-L180`）。
  - 后续无同意抓取愈演愈烈：科罗拉多大学斯普林斯分校秘密偷拍 1,700 余名师生；杜克大学受美陆军研究办公室与 NSF 资助偷拍逾 2,000 名学生并发布 **DukeMTMC**（后经 Adam Harvey & Jules LaPlace 揭露被用于少数民族监控而遭校方 IRB 撤架）；斯坦福团队劫持旧金山咖啡馆摄像头抓取近 1.2 万张图像；微软 **MS-Celeb**（2016）未经同意抓取 10 万名“名人”约 **1,000 万张**照片，连监控批判学者 Shoshana Zuboff、Laura Poitras 与 Evgeny Morozov 本人也被囊括（`#L181-L195`）。
  - 匿名化失效与“预测性隐私伤害”：2013 年纽约市出租车管理局发布 1.73 亿条脱敏行程数据，迅速遭逆向去匿名化，可推断司机收入、家庭住址甚至通过礼拜时段停驶识别虔诚穆斯林司机（`#L196-L204`）。
- **数据意识形态、IRB 盲区与公共领域圈占**（`#L206-L291`）：
  - “数据即新石油 / 数据挖掘”的殖民修辞（引 Luke Stark & Anna Lauren Hoffman）与“数据即资本”的无限积累指令（引 Fourcade & Healy、Jathan Sadowski），将“人类受试者（human subjects）”降格为无主体权力的“数据客体（data subjects）”（`#L224-L241`）。
  - 计算机科学因源自应用数学而长期豁免于大学 IRB 伦理审查（`#L242-L253`）：如哈佛团队仅凭洛杉矶警方存在严重错误的帮派犯罪数据（加州审计署查实 **CalGang** 数据库 **23%** 记录缺乏依据，甚至包含 **42 名婴儿**，其中 28 名被登记为“自认帮派成员”）训练“帮派犯罪预测神经网络”，答辩时推诿称“只是研究者”（`#L254-L266`）。引 Joseph Weizenbaum（1976）批判技术专家以心理距离逃避后果。
  - **公共品私有化（Capture of the Commons）**：英国皇家自由医院 NHS 信托违规向 Google DeepMind 移交 **160 万**病人医疗记录（信息专员裁定违法）；即便底层数据集公开，其提炼出的高价值模型（metavalue）却归少数私有巨头垄断（`#L280-L291`）。

### 2. Ch. 4 *Classification*（`ch15_4_classification.md#L1-L262`，`OEBPS/xhtml/ch04.html`）
- **颅相测量学（Samuel Morton）的认识论警示**（`#L8-L59`）：
  - 19 世纪费城医生 Samuel Morton 收集逾千具人类头骨，以铅弹测颅腔容积将人类按五“种族”排序，充当奴隶制与白人至上的“硬科学”背书。引 Stephen Jay Gould《人的错误测量》：Morton 并非蓄意造假，而是无意识偏见渗透进了选样与加总全过程（现代重测其原数据并无显著种族差异）。Crawford 强调：真正致命的错误不是测量不够“公平/准确”，而是**将生物特征与智力等级挂钩的分类世界观本身**（`#L46-L51`）。引 Bowker & Star：分类一旦嵌入基础设施即隐形却不失其支配力。
- **循环偏见与技术“去偏见”的死胡同**（`#L60-L142`）：
  - **亚马逊自动招聘工具（2014）**：用过去十年男性占绝对多数的工程师简历训练 5 万词汇评分模型，结果系统惩罚含“women”字样及女子学院经历的简历，即便删去显性性别词仍借“executed”“captured”等男性化动词代理词歧视女性——它成了“统计衔尾蛇（statistical ouroboros）”，把历史不平等包装成客观分数（`#L75-L89`）。
  - **IBM Diversity in Faces (DiF, 2019)**：为回应 Joy Buolamwini & Timnit Gebru 揭露深肤色女性人脸识别高错率，IBM 从 Flickr 1 亿张照片中抽 100 万张，测量眼距、鼻宽、眉高等颅面几何指标并让众包工强行按二元性别标注（跨性别与非二元者被直接剔除）。Crawford 批判此举将政治性的“多样性（diversity）”偷换为生物形态“变异度（variation）”，重演 Simone Browne 所称**“数字表皮化（digital epidermalization）”**——工具能测什么，就宣布什么构成身份真相（`#L90-L116`）。
  - 辨析“偏见（bias）”在统计学（偏差—方差权衡）、法学与认知心理学中的语义错位，指出把结构不平等化约为统计学误差的局限（`#L117-L142`）。
- **ImageNet 分类树剖析与“ImageNet Roulette”事件**（`#L143-L210`）：
  - ImageNet 继承自 1985 年普林斯顿认知实验室（美海军研究办公室资助）开发的 **WordNet**，后者又溯源至 1961 年 **Brown Corpus**。ImageNet 只取名词构建 9 大顶层类与 **21,841** 个子类，将具体实体与抽象道德评判拍平在同一平面（`#L144-L186`）。
  - 其 `Person` 顶层类下长达十年包含 **2,832 个子类**，最高频的是 `gal`（1,664 张）、`grandfather`（1,662）、`dad`（1,643）、`CEO`（1,614，绝大多数为男性），混杂种族/国籍标签（含 `Black Woman` 却无 `White Woman`）、不可视关系词（`Debtor`、`Brother`、`Color-Blind Person`），以及大量歧视与侮辱词（`Bad Person`、`Call Girl`、`Closet Queen`、`Failure`、`Jezebel`、`Kleptomaniac`、`Loser`、`Slut`、`Spastic`、`Unskilled Person` 等），并将 `Hermaphrodite` 置于 `Person → Sensualist → Bisexual` 下（`#L160-L193`）。
  - 2019 年 Trevor Paglen 与 Crawford 发起 **ImageNet Roulette** 艺术审计项目引发全球关注后，ImageNet 团队让 12 名研究生审查并删除了 **1,593/2,832（约 56%）** 个 `Person` 子类及 **600,040 张**关联图片（`#L193-L200`）。但 Crawford 指出，哪怕删去显性脏词，用照片自动推断人的职业（如区分“助理教授”与“副教授”）或身份本身就是荒谬的本质主义。
- **种族与性别的算法建构**（`#L211-L262`）：
  - 剖析田纳西大学 **UTKFace**（2 万余张人脸，强制二元性别 0/1 与五类种族：White, Black, Asian, Indian, Others），对比南非种族隔离制度下由 IBM 维护的户籍分类数据库（引 Bowker & Star、Donna Haraway“纯粹类型之神话”）及 Os Keyes 对人脸性别检测论文的统计——近 **95%** 论文将性别视为不可变二元生理特征（`#L170, L216-L234`）。
  - 结论：AI 公平绝不能靠代码与统计均等（statistical parity）解决；历史上南非种族隔离与 DSM 同性恋病理化（1973 年移除）均靠长期政治组织与抗争废除，而非仅靠技术纠错（`#L246-L262`）。

### 3. Ch. 5 *Affect*（`ch17_5_affect.md#L1-L350`，`OEBPS/xhtml/ch05.html`）
- **逾 170 亿美元的情感识别 AI 商业生态**（`#L9-L63`）：
  - HireVue（客户含高盛、英特尔、联合利华，2014 年推出分析求职视频微表情与声调的筛选 AI）、伦敦初创 Human、苹果 2016 年收购的 Emotient（源于 UCSD）、MIT 媒体实验室衍生的 Affectiva（宣称拥有 87 国逾 1,000 万张人脸表情库，主要由开罗众包工手工标注），以及微软 Face API（宣称可跨文化普遍识别 8 种表情）与亚马逊 Rekognition（“全部 7 种情绪”），均建立在同一套“常见观点（the common view）”上：人类存在少数普适基本情绪，且会不受控制地泄露在脸上（`#L11, L37-L63`）。
- **Paul Ekman 理论谱系、ARPA 冷战资金与方法论循环**（`#L64-L269`）：
  - **思想渊源**：源自 Silvan Tomkins（1962 *Affect Imagery Consciousness*，提出情绪由皮层下“程序”触发、与面部一对一映射，但 Tomkins 本人尚承认不同文化存在面部“方言”）、达尔文（1872）与 19 世纪法国神经学家 Duchenne（1862，在巴黎 Salpêtrière 精神病院对无权拒绝的病患施加电击强行制造模拟表情并拍照定格，`#L65-L108, L159-L183`）。
  - **国防部 ARPA 百万美元注资**：1965 年 ARPA 行为科学部主任 Lee Hough 因在智利借社科调研掩护反阿连德行动遭参议员 Frank Church 调查，急于将经费转投“不惹麻烦”的海外研究，竟在 Ekman 毫无跨文化研究训练且想放弃的情况下亲自代写申请书，拨款约 **100 万美元**（相当于当代逾 800 万美元）资助 Ekman 赴巴布亚新几内亚等国研究“表情普适性”（`#L109-L126`）。
  - **FACS 与计算机视觉合流**：Ekman 1967 年赴巴新奥卡帕研究 Fore 族时最初用闪卡实验受挫，转用强迫选择题（forced-choice）匹配六类摆拍表情（快乐、恐惧、厌恶/轻蔑、愤怒、惊讶、悲伤）；1978 年与 Friesen 发布 **FACS（面部动作编码系统）**，将面部拆为约 40 个肌肉动作单元（Action Units），但人工培训需 75–100 小时、标注 1 分钟视频耗 1 小时（`#L14-L19, L139-L142, L198-L204`）。1980 年代 Ekman 借国防情报人脉撮合两组团队将 FACS 自动化——一组为 Sejnowski & Marian Bartlett（日后成为 Emotient 首席科学家），另一组为 Jeffrey Cohn & Takeo Kanade（建立 **CK / CK+** 基准表情库，由受试者按指令摆拍 23 种夸张表情，`#L206-L246`）。即便 Affectiva 号称采集自然视频，其标注规则仍源自摆拍写真构成的 FACS，陷入自我循环（`#L247-L254`）。
  - **TSA SPOT 计划的昂贵失败**：9/11 后 Ekman 将测谎术卖给美国运输安全管理局（TSA），建成含 94 项微表情/紧张指标的 **SPOT** 机场安检计划，耗资 **9 亿美元**，不仅造成严重种族定性，且GAO 2013 年报告称当时证据不足以支持行为指标的效度；Crawford 记述未见明确反恐成效（`#L267-L269`）。
- **学界系统性证伪与产业为何置若罔闻**（`#L270-L350`）：
  - 从 1960 年代末人类学家 Margaret Mead 批评 Ekman 非此即彼的生物决定论，到科学史家 Ruth Leys（*The Ascent of Affect*）揭露其致命循环论证（因假定摆拍照“无文化污染”才断言普适识别，又因普适识别反证其“无文化污染”），再到心理学家 James Russell、José-Miguel Fernández-Dols 与情感计算学者 Arvid Kappas（明言“这不是靠更好算法就能解决的工程问题”），学界早已质疑表情与内在情绪的固定对应（`#L270-L316`）。
  - **2019 年 Lisa Feldman Barrett 团队权威综述**：全面审查既有实证文献后作出决定性结论——面部动作并非情绪“指纹”，**没有任何可靠证据**支持仅凭面部动作准确推断一个人的内在情绪（“能检测出皱眉/怒容，但那不等于检测到愤怒”，`#L22-L24, L286, L317-L320, L344-L345`）。
  - **政治与种族危害**：马里兰大学研究证实，哪怕控制微笑程度，情感识别软件仍系统性将黑人人脸判定为比白人更“愤怒”和“轻蔑”（`#L340`）；保守派博客甚至拼凑 Amazon Rekognition、XRVision 与 IBM Watson 制作所谓“虚拟测谎仪”攻击众议员 Ilhan Omar（`#L333-L337`）。之所以伪科学经久不衰，是因为 **“理论恰好契合工具能做的事（The theory fit what the tools could do）”**——Ekman 离散标签完美适配大规模视觉分类器的商业变现与军警监控需求（`#L321-L328`）。

### 4. Ch. 6 *State*（`ch19_6_state.md#L1-L308`，`OEBPS/xhtml/ch06.html`）
- **斯诺登档案与并行秘密 AI 帝国**（`#L8-L63`）：
  - 剖析 2013 年斯诺登档案中的 NSA/GCHQ 项目：**TREASUREMAP**（声称“随时随地测绘全网每一台设备”，形成地理—网络—赛博人格—人际关系四层图谱，堪称剑桥分析与 Facebook 全景视图先声）与 **FOXACID**（诱骗点击并永久植入监听，类比 Amazon Ring）；一份内部文件直言要“积极推动更契合信息时代的法律授权与政策框架”——即**修改法律以迁就监控工具**（`#L20-L41`）。
  - 引 Paul Edwards《封闭世界》追溯 DARPA 与美海军研究办公室自 1956 年达特茅斯会议起对 AI 的塑造：战场上的“目标（target）”“资产（asset）”“异常检测（anomaly detection）”与“高/中/低风险”分类学已深度植入整个 AI 学科基因（`#L44-L55`）。元数据监控催生新社会理论：“凭其元数据而知其人”，成就 Achille Mbembe 所称“基础设施战争（infrastructural warfare）”（`#L56-L63`）。
- **“AI 军备竞赛”修辞、第三次抵消战略与 Project Maven**（`#L64-L149`）：
  - 指出真实 AI 基础设施高度跨国混合（如贝尔格莱德 2,000 台华为摄像头监控网），“主权 AI”纯属神话，但“美中 AI 战争”修辞被用来压制内部异议、将跨国科技巨头重新收编入民族国家安全议程（`#L65-L78`）。
  - 2014–17 年美防长 Ash Carter 与副防长 Robert Work 推出**“第三次抵消战略（Third Offset）”**（继 1950s 核武器、1970–80s 精确常规武器后，以 AI 与自主武器构筑优势），2017 年 4 月设立**Project Maven（算法战跨职能小组）**，目标是用商业云与视觉 AI 自动检索战地无人机视频（即使系统仅完成 80% 也要快速投入战场），隶属百亿美元 **JEDI** 军云重构计划（`#L79-L109`）。
  - Google 首签 Maven 合同并动用 TensorFlow；时任 Google 云 AI 首席科学家李飞飞在泄露邮件中警告“不惜一切代价避免提及 AI……武器化 AI 是媒体攻击谷歌的鲜肉”。2018 年逾 **3,100 名** Google 员工联署抗议迫使公司退出 Maven 及百亿美元 JEDI 竞标（微软随后中标 JEDI），并发布 AI 伦理准则；但前 CEO Eric Schmidt 随即把辩论从“应否将 AI 用于战争”偷换为“避免错误杀人（kill people incorrectly）”的技术精度问题（引 Lucy Suchman 批判），且风波平息后 Google 首席法务官 Kent Walker 迅速重启军方安全认证（`#L111-L149`）。
- **外包国家：战地情报工具向内政警务、移民与社区下沉**（`#L150-L245`）：
  - **Palantir**：由 Peter Thiel（CIA 旗下风投 In-Q-Tel 支持）2004 年创立，特朗普任期内美联邦机构合同总额超 **10 亿美元**；把在阿富汗和伊拉克反恐战中打磨的情报平台转用于国内医保、FBI、DHS 与 ICE 移民执法，开发 **FALCON** 手机应用整合多源数据库，2018 年协助 ICE 突袭全美近百家 7-Eleven 便利店，其专利 `US10339416B2` 炫耀可在短暂街头盘查中对无嫌疑人拍照比对全库（`#L154-L186`）。引社会学家 Sarah Brayne 对洛杉矶警局（LAPD）逾两年田野研究：Palantir 积分制使警务从“事后取证执法（law enforcement）”异化为“事前预测情报（intelligence）”，制造自证预言的种族化过警反馈循环（`#L190-L203`）。Crawford 与法学者 Jason Schultz 主张应将主导政府决策的 AI 商业承包商认定为负有宪法责任的“国家行为体（state actors）”（`#L204-L208`）。
  - **Vigilant Solutions**：通过私营自动车牌识别（ALPR）网络绕开宪法司法令状限制，向地方警局换取逮捕令与欠费名单并抽取 **25%** 罚金附加费；与 ICE 签约开放 **50 亿条**私企车牌记录及 80 家地方警局贡献的 **15 亿条**数据，规避 ICE 自身不得在学校/教堂/抗议现场采数据的隐私禁令，实现“公共监控的事实私有化”（`#L209-L219`）。
  - **Amazon Ring / Neighbors**：与全美逾 **600 个**警局签署视频共享协议（如佛州备忘录用免费摄像头积分激励警察推广 Neighbors 应用），将社区邻里变成免令状监控与快递员劳动监控网（引 Tung-Hui Hu：“用户成了国家安全机器的自由职业者”，`#L220-L245`）。
- **从“特征打击”到“恐怖分子信用分”与自动化紧缩福利**（`#L246-L308`）：
  - **元数据杀人**：CIA 与 NSA 无人机“特征打击（signature strike）”仅凭元数据行为模式而非确认身份实施斩首（前 NSA/CIA 局长 Michael Hayden 名言：“We kill people based on metadata”）。人权组织 Reprieve（2014）统计显示，美军企图击杀 **41 名**目标人物的无人机空袭实际导致约 **1,147 人**死亡（`#L247-L262`）。
  - **IBM“恐怖分子信用分”**：2015 年叙利亚难民危机期间，IBM 擅自抓取推特与地中海溺亡名单并构造模拟数据，为难民生成所谓“恐怖分子信用分”（`#L263-L276`）。
  - **密歇根州自动化福利惩罚（引 Virginia Eubanks）**：前州长 Rick Snyder 推行两套惩罚性算法——“逃犯重罪（fugitive felon）”匹配算法在 2012–15 年错误剥夺逾 **19,000 名**居民食品券资格；失业保险自动裁决系统 **MiDAS** 错误指控逾 **40,000 名**居民欺诈并处以四倍民事罚款与扣薪，致数千人破产且最终让州政府赔钱（`#L278-L287`）。

---

## 三、核心数据集、算法项目与政府合同清单表

| 名称 | 主导机构 / 年份 | 数据规模与来源 / 运作机制 | 关键伦理与认识论缺陷 | 精确出处 |
| :--- | :--- | :--- | :--- | :--- |
| **NIST SD 32 (MEDS)** | 美国国家标准与技术研究院 (NIST) | 数千张已故多次被捕者入狱大头照，用于 IARPA/FRVT 人脸识别竞赛基准 | 无知情同意、抹除拘押暴力语境，将受难者“从图像转为基础设施” | `ch13_3_data.md#L9-L49` |
| **FERET** | 美防部反毒办 / 陆军研究实验室 (1993–96) | 1,000+ 人、14,126 张人像，用于通缉比对与边境安检 | 签署伦理同意书的“最后高水位线”，但仍存年龄/种族/性别失衡 | `ch13_3_data.md#L128-L155` |
| **ImageNet** | 普林斯顿/斯坦福 Fei-Fei Li 团队 (2006–09) | 抓取逾 1,400 万张网络图、21,841 个 WordNet 名词子类，AMT 众包 50 张/分贴标 | 无同意抓私密照；`Person` 含 2,832 子类充斥辱骂/本质主义标签（2019 年删去 1,593 类 / 600,040 图） | `ch13_3_data.md#L162-L180`; `ch15_4_classification.md#L144-L209` |
| **DukeMTMC** | 杜克大学（美陆军研究办 & NSF 资助） | 秘密偷拍 2,000+ 校园学生步行视频并公开发布 | 无同意偷拍；经调查被用于少数民族监控后遭校方 IRB 下架 | `ch13_3_data.md#L183-L186` |
| **MS-Celeb** | 微软 (2016) | 抓取 10 万名“名人/记者/学者”约 1,000 万张照片 | 曾为最大公开人脸库，未获同意且含多名反监控学者本人 | `ch13_3_data.md#L190-L195` |
| **CalGang** | 加州警方（被哈佛团队用于犯罪预测论文） | 警方登记帮派犯罪记录 | 加州审计查实 23% 无依据，含 42 名婴儿（28 名“自认成员”） | `ch13_3_data.md#L254-L266` |
| **Royal Free NHS–DeepMind** | 英国皇家自由医院信托 & Google DeepMind | 移交 160 万名英国 NHS 患者医疗记录 | 违反数据保护法未充分告知，典型“公共品私有化” | `ch13_3_data.md#L284-L289` |
| **IBM Diversity in Faces (DiF)** | IBM Research (2019) | 从 Flickr 1 亿图中抽 100 万张测颅面几何距离、众包强贴二元性别 | 偷换多样性为颅面形态变异，剔除非二元性别，属“数字表皮化” | `ch15_4_classification.md#L91-L116` |
| **UTKFace** | 田纳西大学诺克斯维尔分校 | 20,000+ 人脸照，标注 0–116 岁、二元性别、5 种族 | 强制固定种族与二元性别分类，呼应南非种族隔离分类逻辑 | `ch15_4_classification.md#L216-L227` |
| **CK / CK+ & Affectiva** | 匹兹堡大学/CMU；MIT 衍生公司 Affectiva | CK 为指令摆拍 23 种夸张表情；Affectiva 采 87 国 1,000 万+ 视频由开罗众包工按 FACS 标注 | 全部依托 Ekman 无科学共识的摆拍分类体系，陷入自我循环 | `ch17_5_affect.md#L47-L54, L220-L254` |
| **TSA SPOT** | 美国运输安全管理局 & Paul Ekman | 94 项面部/行为紧张指标筛选机场恐怖分子，耗资 9 亿美元 | GAO 与民权组织证实缺乏科学依据、助长种族定性且无明确战果 | `ch17_5_affect.md#L267-L269` |
| **Project Maven / JEDI** | 美国防部 / Google（后转微软）(2017–18) | 第三次抵消战略核心，用 TensorFlow 自动追踪战地无人机影像目标 | 引发 3,100+ 谷歌员工抗议退出，但军商合流借“精准杀人”修辞延续 | `ch19_6_state.md#L98-L149` |
| **Palantir (FALCON / LAPD)** | Palantir（In-Q-Tel 支持，合同超 10 亿美元） | 为 ICE 突袭百余家 7-Eleven 提供移动识别；为 LAPD 提供积分预测警务 | 推动国内警务“NSA 化”，制造种族化过警自证预言反馈循环 | `ch19_6_state.md#L154-L208` |
| **Vigilant Solutions ALPR** | Vigilant Solutions & ICE / 地方警局 | 50 亿私企车牌库 + 80 警局 15 亿数据点，抽 25% 罚金附加费 | 借商业外包绕开司法令状与敏感场所监控禁令 | `ch19_6_state.md#L209-L219` |
| **Amazon Ring / Neighbors** | 亚马逊与全美 600+ 警察局 | 警局推广换取免费摄像头积分，免令状调取社区录像 | 邻里种族化举报、快递员劳动监控、市民成为国家安保外包员 | `ch19_6_state.md#L220-L245` |
| **Michigan MiDAS & Fugitive Felon** | 密歇根州政府（Rick Snyder 任内） | 自动化裁决失业保险欺诈与食品券资格剥夺 | 误伤逾 40,000（MiDAS）及 19,000（食品券）名贫困居民，致大量破产 | `ch19_6_state.md#L282-L287` |

---

## 四、方法论贡献与局限提示

1. **核心突破**：Crawford 将 STS 分类学研究（Bowker & Star、Ian Hacking）与政治经济学批判（公共品圈占、军工复合体）打通，有力证明 AI 并非独立于社会权力的中立技术工具，而是“提取—分类—监控”三重基础设施的叠合。
2. **局限与后续演进**：本书出版于 2021 年，聚焦判别式视觉分类、生物特征识别与预测警务；书中尚未涵盖 2022 年后以万亿词元全网抓取与扩散模型为代表的大规模生成式 AI 版权纠纷（这部分由 Bender & Hanna 2025 与 Narayanan & Kapoor 2024 接续推进）。此外，其对“一切分类皆政治暴力”的批判立场较强，较少正面讨论在医疗影像或公共基础设施中是否存在可受民主问责的审慎数据治理方案。
