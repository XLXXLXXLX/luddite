---
id: RN-hao-2025-empire-of-ai
type: reading_note
title: "精读札记：Karen Hao (2025), *Empire of AI: Dreams and Nightmares in Sam Altman's OpenAI*"
updated_at: "2026-12-01"
---

# 精读札记：Karen Hao (2025), *Empire of AI: Dreams and Nightmares in Sam Altman's OpenAI*

- **书目信息**：Karen Hao, *Empire of AI: Dreams and Nightmares in Sam Altman's OpenAI* (New York: Penguin Press, 2025).
- **本地来源目录**：`sources/monographs/hao_2025_empire_of_ai/`（`needs_ocr: false`）
- **信源等级**：`B级`（深度调查记者专著；对标库内 `merchant_2023_blood_in_the_machine`。作者在 `ch04_author_s_note.md` 说明全书基于 7 年追踪报道、逾 300 次访谈、约 260 名受访者以及书信、合同、工作说明书与内部 Slack 截图，关键技术细节与数据均由至少两方或同期文档交叉核验；但 OpenAI 与 Sam Altman 本人拒绝配合采访）
- **已整章连续顺读范围**：
  - `ch04_author_s_note.md`（Author's Note，#L1-L17）
  - `ch05_prologue.md`（Prologue: A Run for the Throne，#L1-L156）
  - `ch10_chapter_5.md`（Chapter 5: Scale of Ambition，#L1-L173）
  - `ch14_chapter_9.md`（Chapter 9: Disaster Capitalism，#L1-L275）及尾注 `ch35_chapter_9_disaster_capitalism.md`（#L1-L291）
  - `ch17_chapter_12.md`（Chapter 12: Plundered Earth，#L1-L274）及尾注 `ch38_chapter_12_plundered_earth.md`（#L1-L484）
  - `ch23_chapter_18.md`（Chapter 18: A Formula for Empire，#L1-L99）
  - `ch24_epilogue.md`（Epilogue: How the Empire Falls，#L1-L110）
- **未顺读章节边界（严禁推演覆盖）**：全书其余正文 `ch06_chapter_1.md` 至 `ch09_chapter_4.md`（早期创设、微软结盟与非营利转营利前史）、`ch11_chapter_6.md` 至 `ch13_chapter_8.md`（GPT-3 商业化、Anthropic 分裂“离婚”与商业化黎明）、`ch15_chapter_10.md` 至 `ch16_chapter_11.md`（ChatGPT 爆发与顶峰）、`ch18_chapter_13.md` 至 `ch22_chapter_17.md`（2023 年底宫斗前因后果、2024 年“全面危机”Omnicrisis 细节）及其对应尾注尚未在本轮精读，以下分析严格限定于上述已顺读章节。
- **关联论断卡**：
  - `CLM-hao-2025-imperial-scale-and-global-south-data-labor`
  - `CLM-hao-2025-hyperscale-compute-water-and-energy-extraction`

---

## 一、论证结构图（Argumentative Architecture）

### 1. 核心研究问题与总论题
本书以 OpenAI 的演变为棱镜，追问一个当代政治社会学问题：**生成式 AI 当前这种依赖超大规模算力、无差别数据抓取、全球南方低薪外包与行星级水电矿产消耗的技术形态，究竟是技术演进的必然（inevitability），还是特定硅谷精英组织与意识形态推动的“现代帝国式（empire-esque）”权力建构？**

Hao 的核心判断是：OpenAI 将“以规模通向通用人工智能（AGI）并造福全人类”这一模糊使命，转化为一套集权公式（a formula for empire），通过控制**知识生产（knowledge）、物质与人力资源（resources）以及公共话语影响力（influence）**三条权力轴线，迫使全球科技巨头与国家卷入“超规模军备竞赛”，并把呈指数级膨胀的社会、心理与生态成本系统性转嫁给全球南方弱势社区与全球北方基层劳动者。

### 2. 理论预设与核心因果机制链
1. **意识形态与资本驱动的“规模主义”并非技术必然（Prologue, Ch. 5, Ch. 18）**：
   - Ilya Sutskever 的极端联结主义/压缩即智能信念（`scale, scale, scale`）+ Dario Amodei 的“规模定律（scaling laws）”与“纯语言假设” + Sam Altman 的超级募资与“使命可任意重释”机制（类比拿破仑挪用“自由、平等、博爱”口号），共同促成 2019–2020 年 GPT-3 跨越至 10,000 块 Nvidia V100 的激进押注。
   - **反必然性对照**：作者引述中国 AI 研究者与硅谷同行对比指出，在 ChatGPT 发布前，无论中国还是 Google/DeepMind 均未向缺乏明确商业与科学定义的大模型投入百亿美元级资金；当前的“巨无霸大模型范式”源于 OpenAI 独特的亿万富翁出身、风险容忍度与竞赛话语，而非技术定律本身（`ch10#L134-L135`）。
2. **数据质量门槛坍塌 → “灾难资本主义”全球南方外包劳动链（Ch. 5, Ch. 9）**：
   - GPT-2（WebText，Reddit ≥3 赞，40GB/800万文档）是数据质量的峰值；自 GPT-3（引入 Books2 疑涉 LibGen 盗版书与 Common Crawl 过滤版）到 GPT-4（取消 Common Crawl 过滤并抓取 GitHub、Twitter、YouTube 转录、Pastebin），“数量压倒质量”制造出 Abeba Birhane 所称的**“数据沼泽（data-swamps）”与“仇恨规模定律（hate scaling laws）”**。
   - 由此触发 Appen CEO Ryan Kolln 所称的**“范式转移（paradigm shift）”**：从传统 AI 的“约束输入”转向生成式 AI 的“控制输出”。该转向使 OpenAI 与竞品大规模依赖外包中介（Sama、Scale AI/Remotasks、Appen），在委内瑞拉经济崩溃与肯尼亚高失业危机中实施“灾难资本主义”式劳工套利（压薪、算法计件、缺乏心理保障、用完即封禁拉黑国别）。
3. **超大规模算力竞赛 → 跨国水电与矿产榨取及去殖民社区抵抗（Ch. 12）**：
   - 大模型训练与推理（单次 ChatGPT 查询能耗约 Google 搜索的 10 倍，GPU 机柜功耗为常规芯片 3 倍）推动数据中心从 150 MW 迈向 1,000–2,000 MW 的“超级园区（megacampus）”乃至规划中 5,000 MW 的 Phase 5（Stargate）。
   - 该扩张在美国干旱区（爱荷华州 West Des Moines、亚利桑那州凤凰城外围）与拉美新自由主义资源出口国（智利阿塔卡马铜锂矿区、圣地亚哥 Quilicura 与 Cerrillos、乌拉圭蒙得维的亚免税科技园）形成跨国榨取链；当地原住民与草根社区（Sonia Ramos、MOSACAT、Daniel Pena、Resistencia Socioambiental Quilicura）通过司法诉讼、社区公投、科普自救与建筑学重构，提出“问题不在技术或基础设施本身，而在于帝国式规模”的去殖民反制。
4. **解构帝国的三轴再分配替代路径（Epilogue）**：
   - 援引 Stanford 研究者 Ria Kalluri（2019 NeurIPS）的追问——不问 AI 是否“向善”，而问 AI **“集权还是分权（consolidate or redistribute power）”**；以新西兰毛利社区 **Te Hiku Media**（仅用 2 块 GPU 与 310 小时知情同意语料训练出 86% 准确率毛利语识别模型、践行 *kaitiakitanga* 数据监护权）、**DAIR**（Timnit Gebru、Alex Hanna、Milagros Miceli 发起的 Data Workers' Inquiry，以德国研究者标准 25 欧元/小时付酬数据劳工）、肯尼亚 **African Content Moderators Union / Techworker Community Africa**（Mophat Okinyi）、拉美跨国水权网络（Daniel Pena 与 MOSACAT）及 2023 年好莱坞工会罢工为证，论证小规模、任务特定、知情同意与工会/强制披露监管的可行性。

### 3. 样本与方法边界（B级调查新闻专著的严谨界定）
- **优势**：拥有 90 余名 OpenAI 现任/前任高管与员工、40 余名微软/Anthropic/Meta/Google/DeepMind/Scale 内部人士及跨越五大洲（肯尼亚、哥伦比亚/委内瑞拉难民、智利、乌拉圭、美国、新西兰）田野受访者的一手交叉证据，且附有详细的合同、环境影响报告书（SEA 347 页档案）与内部工作说明书核验（参见 `ch04#L7-L17`, `ch35`, `ch38`）。
- **局限**：作为调查新闻专著，其对“帝国（empire）”框架的运用带有鲜明公共介入与规范批判立场；对未公开企业（如 OpenAI 实际商业能耗、总碳排及全部 RLHF 合同金额）部分依赖泄露文件与第三方估算；OpenAI 官方与 Sam Altman 拒绝置评，部分管理层视角依赖公开言论或前雇员转述。

---

## 二、分章精要与逐字原文直引

### 1. Author's Note & Prologue（`ch04_author_s_note.md`, `ch05_prologue.md`）
- **2023 年 11 月 17–21 日 OpenAI 董事会危机纪实**：记录 Sutskever、Toner、McCauley、D'Angelo 罢免 Altman、逾 700/770 名员工联署威胁转投微软、Altman 复职并重组董事会（引入 Bret Taylor 与 Larry Summers），以及 2024 年 1 月完成 860 亿美元估值要约收购。Hao 将此定位为 OpenAI 理想主义非营利治理实验彻底失败的终极证明（`ch05#L126`）。
- **“AI 帝国”核心定义与宏观反差**：截至 2025 年 1 月，OpenAI 估值达 1,570 亿美元，Anthropic 逼近 600 亿美元，微软市值翻三倍破 3 万亿美元，六大科技巨头在 ChatGPT 发布后合计市值暴增 8 万亿美元；与此同时，Goldman Sachs（2024 年 6 月）警示数年内 1 万亿美元 AI 投入迄今“收效甚微（little to show for it）”，Upwork Research Institute（2024 年 7 月，全球 2,500 名员工调查）显示 96% 高管预期 AI 提效，但 **77% 实际使用 AI 的员工报告其反而增加了工作负荷**（`ch05#L140-L143`）。
- **逐字直引**：
  > "The empires of AI are not engaged in the same overt violence and brutality that marked this history. But they, too, seize and extract precious resources to feed their vision of artificial intelligence: the work of artists and writers; the data of countless individuals posting about their experiences and observations online; the land, energy, and water required to house and run massive data centers and supercomputers. So too do the new empires exploit the labor of people globally to clean, tabulate, and prepare that data for spinning into lucrative AI technologies. They project tantalizing ideas of modernity and posture aggressively about the need to defeat other empires to provide cover for, and to fuel, invasions of privacy, theft, and the cataclysmic automation of large swaths of meaningful economic opportunities." `[Prologue, epub:OEBPS/c3Z.xhtml, ch05_prologue.md#L136]`

### 2. Chapter 5: Scale of Ambition（`ch10_chapter_5.md`）
- **规模哲学与架构转折**：梳理 Sutskever 押注 2017 年 Google Transformer、Alec Radford 将任务从机器翻译改为“下一词预测”并产出 GPT-1（2018，训练于 7,000+ 未出版英文图书）、Amodei 团队提出 RLHF（2017，900 次对比训练虚拟火柴人后空翻）与“规模定律”（数据、算力、参数三要素与下一词预测表现呈平滑曲线），最终在 2019 年推出 15 亿参数 GPT-2。
- **信息危害话语与“规范改造”公关**：2019 年 2 月，Jack Clark 与 Amodei 以“过于危险”为由仅释放 GPT-2 的 8% 参数版本，虽遭斯坦福等学界嘲讽，却借“分阶段发布（staged release）”与机构背书白皮书成功改写 AI 开源规范并赢得华盛顿政策信任（`ch10#L84-L103`）。内部围绕“纯语言假设 vs 具身落地假设”的讨论甚至滑向对盲人/残障群体的冒犯性智力类比（`ch10#L115-L121`）。
- **GPT-3/GPT-4 规模跃迁与数据沼泽**：2019 年秋 Nest 团队动用微软 10,000 块 Nvidia V100（当时顶尖高校实验室博士生仅有约 10 块 GPU、印度高校多人共用 1 块 GPU）训练 GPT-3，随后 GPT-4 彻底取消 Common Crawl 过滤、打包 GitHub 与 YouTube 转录，规避了 Google 内部 GDPR 合规红线（`ch10#L142, L158-L161`）。由此引出 Abeba Birhane 等（2023）的**“仇恨规模定律”**（LAION-2B-en 模型将黑人男性面孔误标为罪犯的概率是 LAION-400M 模型的 5 倍）以及斯坦福 2023 年在 Stable Diffusion 训练集 LAION-5B 中检出数千张已证实及疑似儿童性虐待图像（`ch10#L165-L166`）。
- **逐字直引**：
  > "In other words, everything OpenAI did was the opposite of inevitable; the explosive global costs of its massive deep learning models, and the perilous race it sparked across the industry to scale such models to planetary limits, could only have ever arisen from the one place it actually did." `[Ch. 5, epub:OEBPS/cPK.xhtml, ch10_chapter_5.md#L135]`

### 3. Chapter 9: Disaster Capitalism（`ch14_chapter_9.md`, `ch35_chapter_9_disaster_capitalism.md`）
- **危机套利机制的起源（委内瑞拉 → 哥伦比亚难民）**：在自动驾驶标注热潮取代 Amazon Mechanical Turk 之际，2016–2019 年委内瑞拉爆发 50 年来全球最严重和平时期经济崩溃（IMF 录得 1,000 万% 恶性通胀），数十万受过高等教育的委内瑞拉人涌入 Appen 与 Scale AI/Remotasks，在部分外包平台一度占到 **75% 劳动力**（引 Florian Alexander Schmidt 2019 与 Yale 学者 Julian Posada 2022；`ch14#L55-L61`）。哥伦比亚田野记录委内瑞拉工程硕士难民 Oskarina Veronica Fuentes Anaya 在 Appen 上承受 10 美元提现门槛、算法限速惩罚（提交过快被判作弊拒付）、秒级抢单焦虑（自制浏览器插件加延迟与夜间警报，工作日不敢离家）及慢性糖尿病叠加的生存依附（`ch14#L66-L101`）。
- **Scale AI 的“危机剧本（crisis playbook）”**：Alexandr Wang 创立的 Scale AI（2024 年估值 140 亿美元；2022 春至 2023 年底与 OpenAI 签下约 1,700 万美元合同，约占 Scale 2023 估算营收的 4%）在委内瑞拉推出 Remotasks Plus 承诺稳定时薪，抢占市场后数周内即由每周 40 美元骤降至不足 6 美元并于 2021 年 4 月关闭项目（超 85% 工人无处可去被迫留守；委内瑞拉记者 Andrea Paola Hernández 实测 2 小时完成教程及 20 项任务仅获 11 美分，Scale 高管称委内瑞拉均值略超 0.90 美元/小时；`ch14#L111-L118`）。随后 Scale 将同一“高薪引流→骤降压薪→封号镇压抗议（威胁封禁参与 ‘revolutions and protests’ 的北非工人）→整国拉黑”剧本复制到北非与肯尼亚，并在 2024 年 3 月以“防作弊（讽刺的是工人用 ChatGPT 提效被视作欺诈）”及转向高学历博士级 RLHF（美国 Outlier 平台最高 40 美元/小时）为由，直接将肯尼亚列为 Group 5 黑名单整国封禁（`ch14#L122-L129, L264-L275`）。
- **OpenAI × Sama 肯尼亚毒性文本标注与心理创伤**：2021 年底至 2022 年 3 月，OpenAI 与曾标榜“道德外包/B Corp”的 Sama 签署 4 份总额 23 万美元合同（代号 PBJ1–PBJ4，因 Sama 提前解约未全额支付），由内罗毕数十名工人在 NDA 掩盖下以平均 **1.46–3.74 美元/小时** 标注数十万条色情、暴力、仇恨、自残与儿童性虐待文本（部分为暗网抓取，部分为 OpenAI 用大模型合成生成，引 Markov et al. 2022；`ch14#L16, L30, L146-L151`）。质量分析师 Mophat Okinyi 合同定额为每月审阅 **15,000 条**性内容，在缺乏有效私密心理支持下出现严重失眠、抑郁与家庭破裂（私人心理初诊需 1,500 肯尼亚先令 ≈ 13 美元，完整疗程 30,000 先令 ≈ 250 美元，相当于整月薪资），而其辞职前来照料他的兄弟、自由撰稿人 Albert 在 ChatGPT 上线后迅速失去写作订单（`ch14#L147, L162-L173`）。
- **RLHF 作为生成式 AI 新劳动底座**：2020 下半年至 2022 年，OpenAI 雇佣逾千名全球合同工执行 RLHF（撰写示范回答、自创提示词并按 helpful/truthful/harmless 排序），产出 InstructGPT（2022 年 1 月）与 ChatGPT（2022 年 11 月）；内部文档甚至一度鼓励合同工直接复制互联网文本并引发员工关于“保留未来可选性以防被视为盗窃”的批注；John Schulman（2023 年 4 月 UC Berkeley 演讲）亦承认神经网络的概率本质决定了 RLHF 无法根除幻觉（`ch14#L183-L226`）。
- **逐字直引**：
  > "Mercy Mutemi, a lawyer who represented Okinyi and his fellow workers in a fight to pass better digital labor protections in Kenya, told me the result is that workers are squeezed twice—once each to pad the profit margins of the middleman and the AI company." `[Ch. 9, epub:OEBPS/c101.xhtml, ch14_chapter_9.md#L178]`

### 4. Chapter 12: Plundered Earth（`ch17_chapter_12.md`, `ch38_chapter_12_plundered_earth.md`）
- **历史榨取延续性**：串联西班牙殖民阿塔卡马沙漠、1956 年美国“智利计划（Chicago Boys / 弗里德曼新自由主义）”、1973 年 CIA 助推皮诺切特政变与水资源私有化，至今日智利矿产仍占出口近 60%（全球约 1/4 铜、约 1/3 锂，仅次于澳大利亚）、前 1% 群体占有近 1/4 国民收入。2024 年 5 月智利政府宣布在现有 22 座数据中心外新增 28 座（引资 26 亿美元），把国家再次锁定在 AI 全球供应链的原料与资源供应端（`ch17#L11-L30, L112, L124`）。
- **超大规模算力能耗与水耗硬指标**：
  - 单机柜 GPU 功耗为常规芯片 3 倍；IEA 估算单次 ChatGPT 查询耗电为常规 Google 搜索的约 10 倍；150 MW 传统大型数据中心年耗电约当 12.2 万美国家庭（按 2022 年 EIA 户均 10,791 kWh 核算，精准为 121,768 户），而规划中的 1,000–2,000 MW AI 超级园区（megacampus）单座年耗电相当于 **1.5–3.5 个旧金山**（按 2022 年旧金山县 5,120,586 MWh 核算为 1.7–3.4 倍；`ch17#L45-L48`, `ch38#L108-L115`）。
  - 资本开支狂飙与电网/化石能源回潮：2024 财年微软投入逾 550 亿美元（近营收 1/4），Google 计划约 500 亿美元，Meta 最高 400 亿美元；电力公司推迟煤电/气电退役，微软重启宾州三哩岛核电站；预计至 2030 年数据中心将占美国总用电 8%（2022 年为 3%），全球 AI 算力耗电或超印度全国（`ch17#L50-L53, L143-L148`）。
  - 科研测算与企业黑箱：Sasha Luccioni、Yacine Jernite 与 Emma Strubell（FAccT 2024）以开源模型代理测算，生成 1,000 段文本耗电约当近 4 次智能手机满充，生成 1,000 张图像约当 **242 次满充**（每图约 25% 电量）；Luccioni 强调真正有助气候治理的是小型监督学习/时间序列模型，而非生成式 AI；她联系 500 余名顶会作者索取训练能耗信息，几乎无人回复或被拒称“机密”（`ch17#L56-L63`）。
  - 淡水耗竭：UC Riverside 团队（Li et al., 2023 preprint）估算全球 AI 需求至 2027 年年耗淡水 **1.1 万亿–1.7 万亿加仑**（约当英国年用水量一半）；Siddik et al.（2021）显示早在生成式 AI 爆发前，美国已有 1/5 数据中心位于中度或高度缺水流域（`ch17#L68-L70`）。
- **OpenAI/微软五阶段超级计算机与美国干旱区**：
  - Phase 1（Odyssey/Owl，爱荷华州 West Des Moines，10,000 块 V100，训 GPT-3）；Phase 2（Telemachus/Raven，爱荷华州，18,000→25,000 块 A100，训 GPT-4；美联社据当地水务局数据披露，GPT-4 为期 3 个月训练期间，单月即消耗该区 **1,150 万加仑、占全区 6%** 的淡水，正值该州干旱第二年）；Phase 3（Inglewood/Whale，拆为 Beluga/Narwhal/Orca，亚利桑那州凤凰城外围，微购近 600 英亩地、2024 年再增 283 英亩，数十万块 H100，而美国西南部正经历千年最严重特大干旱，2023 年凤凰城都会区高温致死激增至少 30% 至 645 人）；Phase 4（威斯康星州，拟耗资 100 亿美元配 B100）；Phase 5（Stargate，设想耗资 1,000 亿美元、需 **5,000 MW** 电力，近纽约市 2022 年日均 5,500 MW 用电负荷，`ch17#L78-L104`, `ch38#L223-L226`）。
  - 企业渗透与反抗压制：以空壳公司秘密进驻、社区捐款（如微软在爱荷华逾十年捐 250 万美元、Google 在 Quilicura 投入 120 万美元并建远离居民区与公交线的“城市森林”公关绿地）、事后撕毁环保承诺，甚至在弗吉尼亚州出现开发商律师邮件提议向抗议居民安插卧底（“We need a mole or 2 in this group”，`ch17#L72-L74, L151-L155`）。
- **智利与乌拉圭的社区抵抗与去殖民想象**：
  - **阿塔卡马铜锂矿区**：原住民活动家 Sonia Ramos 指出祖先本就是矿工，抵制的不是采矿而是吞噬一切的**“帝国式规模”**，并用黑旗、封路、国际法诉讼与自主科研反击（`ch17#L108-L140`）。
  - **圣地亚哥 Cerrillos（MOSACAT 诉 Google）**：Cerrillos 曾因比利时水泥厂石棉污染遭重创，但拥有智利唯一的公有供水系统；2019 年 7 月，MOSACAT 十余名非技术志愿者通读 Google 347 页环评申报书，发现其拟每秒抽取 **169 升饮用淡水**（年计 53.30 亿升，相当于 Cerrillos 约 8.8 万居民 2019 年全年总用水量 509.8 万升的 **1,045 倍**，正值智利大旱第 9 年）。2019 年 10 月智利“社会大爆发（Estallido Social）”期间，MOSACAT 借地方公投（2019 年 12 月以微弱多数否决）与 2020 年环境法院诉讼，最终于 **2024 年赢得智利环境法院裁决**，禁止 Google 在圣地亚哥建设耗水数据中心（`ch17#L167-L192, L233-L235`, `ch38#L386-L388`）。
  - **乌拉圭蒙得维的亚（Daniel Pena 诉 Google）**：2021 年 Google 转赴乌拉圭免税区 Parque de las Ciencias 购地 29 公顷（为国有电信 Antel 全部 3 座空冷数据中心总面积 5,000 平方米的 **58 倍**）；2023 年大旱导致农业损失逾 10 亿美元（报道估 12 亿美元）、首都自来水掺入咸水，全国逾 80% 淡水仍流向跨国农林工业。社会学研究者 Daniel Pena 援引乌拉圭宪法“水权即人权”条款起诉环境部，2023 年 3 月胜诉迫使官方披露 Google 项目日耗 **200 万加仑饮用水**（相当于 5.5 万人日用水量），引发数千人街头抗议（标语“This is not drought. It's pillage”），迫使 Google 于 2023 年底悄悄改为空冷并将规模缩减至三分之一（但能耗仍被列为商业机密，政府亦无视其 400 人全供应链环评联署并于公示期满后静默批复，`ch17#L194-L232`, `ch24#L91`）。
  - **圣地亚哥 Quilicura（Resistencia Socioambiental Quilicura）**：Alexandra Arancibia 与法学生 Rodrigo Vallejos 质疑微软在智利未采用其官网宣传的无水冷却技术，并联合学者 Marina Otero Verzier、Serena Dambrosio、Nicolás Díaz Bejarano（FAIR 智库）举办建筑工作坊重塑“湿地共生型数据中心”，推动智利科技部在制定国家数据中心战略与 AI 法案时首次将草根活动家纳入常规咨询委员会（`ch17#L244-L274`）。
- **逐字直引**：
  > "Pena sees data centers in the same way that Ramos sees mining. It’s not the infrastructure itself that’s the problem, but the scale at which Silicon Valley is trying to build it. That scale is what drove companies like Google and Microsoft to expand in Chile and Uruguay even as the countries suffered from a severe lack of resources. That scale is what makes them require fifty-eight times more land than Antel and operate with much less accountability to the local population. “They are extractivist projects that come to the Global South to use cheap water, tax-free land, and very poorly paid jobs. And then they don’t contribute to our country; they don’t improve our internet access,” he says." `[Ch. 12, epub:OEBPS/c1C2.xhtml, ch17_chapter_12.md#L231]`

### 5. Chapter 18 & Epilogue（`ch23_chapter_18.md`, `ch24_epilogue.md`）
- **帝国三要素公式（Ch. 18）**：（1）以准宗教使命集中顶尖人才；（2）借“进步/地缘竞争”话语（如 Altman 2024 年 7 月《华盛顿邮报》美中威权对立专栏）集中资本并扫除监管与异议；（3）保持使命概念极度模糊以便随权力需求任意重释（从 2015 非营利开源 → 2019 封顶营利 → 2020 API 闭源 → 2022 迭代部署 → 2024 取消与微软的 AGI 知识产权切割条款、拟转为营利性 PBC，同时 2024 年 10 月完成 66 亿美元史上最大 VC 融资、估值 1,570 亿美元并附两年内转营利对赌条款；`ch23#L20-L43, L90, L96`）。同时记录 2024 年 5–12 月核心高管与安全/研究元老批量离职（Sutskever、Jan Leike、Daniel Kokotajlo 吹哨人运动、John Schulman、Mira Murati、Bob McGrew、Barret Zoph、Alec Radford、Lilian Weng 等）及 Orion 面临“规模红利瓶颈”（`ch23#L54-L91`）。
- **语言加速消亡与去帝国化实践（Epilogue）**：全球逾 7,000 种语言中近半濒危，Google Translate 支持不足 2%，据 OpenAI 自测仅 **15 种（0.2%）**语言在 GPT-4 上准确率超 80%（`ch24#L23`）。作为对照，新西兰 **Te Hiku Media**（Peter-Lucas Jones 与 Keoni Mahelona）基于知情同意、互惠与毛利主权原则，10 天众筹约 2,500 人录制的 310 小时毛利语音频（对比 OpenAI 抓取 68 万小时训练 Whisper），仅用 **2 块本地 GPU** 与 Mozilla DeepSpeech 即训练出 86% 准确率语音识别模型，并将数据留存社区监护而不向巨头开放（`ch24#L44-L56`）。末段系统提出沿**知识、资源、影响力**三轴重新分配权力的治理议程（独立评测与反集中科研资助、类似 FDA/CFPB/Energy Star 的强制透明度与环保评级、覆盖数据劳工与创意劳工的集体谈判与工会保护、以公众技术启蒙戳破神秘主义，引 Joseph Weizenbaum；`ch24#L94-L110`）。
- **逐字直引**：
  > "“Data is the last frontier of colonization,” Mahelona told me: The empires of old seized land from Indigenous communities and then forced them to buy it back, with new restrictive terms and services, if they wanted to regain ownership. “AI is just a land grab all over again. Big Tech likes to collect your data more or less for free—to build whatever they want to, whatever their endgame is—and then turn it around and sell it back to you as a service.”" `[Epilogue, epub:OEBPS/c211.xhtml, ch24_epilogue.md#L50]`

---

## 三、核心概念、操作化口径与统计分母核查表

| 概念/指标 | 书内操作化定义 / 统计口径与分母边界 | 章节行号 |
| :--- | :--- | :--- |
| **Empires of AI（AI 帝国）** | 并非指涉古典殖民的公开军事暴力，而是指以现代性/地缘竞争话语为掩护，跨国攫取创意作品、在线数据、土地水电矿产与全球低薪外包劳动，将收益向上集中并把成本外化给边缘群体的垄断科技权力结构 | `ch05#L134-L136`, `ch23#L20-L36` |
| **范式转移（输入约束 → 输出控制）** | 传统 AI 靠筛选高质量训练集约束输出；生成式 AI 因吞噬无过滤“数据沼泽（data-swamps）”而转为依赖后置人工审核与 RLHF 过滤输出，直接放大了有毒内容标注的心理创伤 | `ch10#L162-L165`, `ch14#L9-L12` |
| **Upwork 员工负荷调查（2024）** | 分母：全球 2,500 名受访员工（2024 年 7 月 Upwork Research Institute）；96% 高管预期 AI 提效，77% 实际使用 AI 的员工称其增加工作负荷 | `ch05#L143` |
| **委内瑞拉标注占比（2018）** | 分母：部分 AI 数据外包平台劳动力；截至 2018 年中，委内瑞拉经济危机使该国工人占部分外包公司劳动力高达 75%（引 Schmidt 2019） | `ch14#L60`, `ch35#L86-L87` |
| **OpenAI–Sama 肯尼亚合同（2021–2022）** | 4 份合同总额 $230,000（因 2022 年 3 月中止未全额支付），代号 PBJ1–PBJ4；数十名肯尼亚工人平均时薪 $1.46–$3.74；质检员定额 15,000 条/月 | `ch14#L16, L30, L147, L161` |
| **肯尼亚背景贫困与失业率** | 肯尼亚青年（雇主联合会定义 15–34 岁）失业率 67%；世界银行（2021 年数据，2022 年报告）估算逾 1/4 肯尼亚人口日生活费不足 $2.15 | `ch14#L140-L141`, `ch35#L147-L154` |
| **GPT-4 爱荷华单月水耗（2022）** | 分母：爱荷华州 West Des Moines 水务区供水量；AP 报道微软数据中心在 GPT-4 为期 3 个月训练中的单月耗水约 1,150 万加仑，占该水务区 6% | `ch17#L94-L95`, `ch38#L235-L236` |
| **AI 超级园区（Megacampus）耗电换算** | 150 MW 设施年满载 1,314,000 MWh ≈ 121,768 户美国家庭（按 2022 EIA 户均 10,791 kWh）；1,000–2,000 MW 设施年满载 8.76–17.52 TWh ≈ 1.7–3.4 个旧金山县（按 2022 年 5,120,586 MWh） | `ch17#L46-L48`, `ch38#L108-L115` |
| **Google 智利 Cerrillos 用水倍数（2019）** | 环评申报最高 169 升/秒 = 5,329,584,000 升/年；分母：Cerrillos（约 8.8 万居民）2019 年公有水务全年用水量 5,097,946 升；比值 = 1,045 倍 | `ch17#L170-L173`, `ch38#L386-L388` |
| **Google 乌拉圭用水与占地（2021–2023）** | 购地 29 公顷 = 国有 Antel 全部 3 座数据中心总占地（5,000 m²）的 58 倍；法院公开日耗饮用水 200 万加仑 = 5.5 万人日用水量 | `ch17#L195-L196, L204, L228` |
| **全球 AI 淡水需求预测（2027）** | 分母：全球年度淡水取用/消耗估算（Li et al., 2023 arXiv 预印本，未同行评议）；2027 年预计达 1.1–1.7 万亿加仑/年，约当英国年用水量一半 | `ch17#L68-L69`, `ch38#L176-L179` |
| **GPT-4 语言覆盖率** | 分母：全球现存逾 7,000 种语言；据 OpenAI 自测仅 15 种（0.2%）准确率高于 80% | `ch24#L23` |

---

## 四、经验事实与关键时间锚点（公历 ISO 排序，供编年与图谱吸收）

- `1956`：美国启动“智利计划（Chile Project）”，培养“芝加哥男孩”，为 1973 年皮诺切特政变后水资源等全面私有化奠定意识形态基础（`ch17#L16-L26`）。
- `2012` / `2015-01`：Google 进驻智利圣地亚哥 Quilicura 建拉美首座数据中心，2015 年 1 月投运（`ch17#L160`）。
- `2015` / `2016`：OpenAI 成立；同年新西兰 Te Hiku Media 启动毛利语语音识别社区主权项目，10 天征集 310 小时语料并仅用 2 块 GPU 达成 86% 准确率（`ch24#L41-L56`）。
- `2017-08`：Google 发表 Transformer 架构；OpenAI 同年探索 RLHF（900 次对比训练虚拟火柴人后空翻，`ch10#L41, L58-L60`）。
- `2018`：OpenAI 发布 GPT-1；Musk 退出 OpenAI；委内瑞拉经济崩溃中数十万劳工涌入数据标注行业（`ch05#L121`, `ch10#L51`, `ch14#L60`）。
- `2019-02`：OpenAI 以“过于危险”为由暂扣完整版 GPT-2，引发学界反弹后转为分阶段发布并成功改写闭源规范（`ch10#L84-L103`）。
- `2019-07`：微软向 OpenAI LP 注资 10 亿美元；同月 Google 向智利环保机构提交 Cerrillos 第二座数据中心 347 页环评（169 升/秒饮用水），遭 MOSACAT 揭露（`ch05#L122`, `ch17#L167-L170`）。
- `2019-10` / `2019-12`：智利爆发“社会大爆发（Estallido Social）”；12 月 Cerrillos 居民在地方公投中以微弱多数否决 Google 耗水数据中心（`ch17#L188-L191`）。
- `2021-04`：Scale AI 关闭委内瑞拉 Remotasks Plus 时薪项目，回归低薪计件（`ch14#L114`）。
- `2021-11` 至 `2022-03`：OpenAI 与 Sama 签署 PBJ1–PBJ4 合同在肯尼亚开展毒性文本标注（$1.46–$3.74/小时），2022 年 3 月因 *Time* 揭露 Meta 审核案舆论风暴及项目范围争议终止（`ch14#L29-L30, L142, L158-L161`）。
- `2021-12`：Timnit Gebru 创立 DAIR，后与 Alex Hanna、Milagros Miceli 推出 Data Workers' Inquiry（`ch24#L65-L75`）。
- `2022-01` / `2022-11`：OpenAI 基于 RLHF 发布 InstructGPT（1 月）与 ChatGPT（11 月）；微软敲定智利 Quilicura 数据中心选址（`ch14#L192, L228`, `ch17#L236`）。
- `2023-03`：乌拉圭研究者 Daniel Pena 胜诉迫使环境部披露 Google 日耗 200 万加仑饮用水计划，引发数千人抗议（`ch17#L227-L230`）。
- `2023-05`：Mophat Okinyi 参与组织肯尼亚 African Content Moderators Union，半年后联合创立 Techworker Community Africa（`ch24#L77-L81`）。
- `2023-11-17` 至 `2023-11-21`：OpenAI 董事会罢免 Altman 引发逾 700/770 名员工联署威胁转投微软，最终 Altman 复职、董事会改组（`ch05#L9-L112`）。
- `2024-03`：Scale AI 将肯尼亚、尼日利亚、巴基斯坦等国划入 Group 5 黑名单整国封禁 Remotasks，转向美国高学历 Outlier 平台（`ch14#L264-L270`）。
- `2024`（年内）：智利环境法院裁定禁止 Google 在圣地亚哥兴建耗水数据中心；同年 5 月智利政府公布新增 28 座数据中心计划，并将 MOSACAT 与 Quilicura 活动家纳入科技部咨询委员会；同年 10 月 OpenAI 以 1,570 亿美元估值完成 66 亿美元融资并附两年转营利条款（`ch17#L28-L29, L233, L266`, `ch23#L90`）。
