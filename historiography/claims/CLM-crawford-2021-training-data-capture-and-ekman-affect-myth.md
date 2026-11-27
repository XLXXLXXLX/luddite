---
id: CLM-crawford-2021-training-data-capture-and-ekman-affect-myth
type: claim
scholar: SCH-crawford-kate
work_title: "Atlas of AI: Power, Politics, and the Planetary Costs of Artificial Intelligence"
publication_year: 2021
source_tier: A
perspectives: ["sts-technopolitics", "marxist-labor-process", "historical-comparative"]
local_source_path: "sources/monographs/crawford_2021_atlas_of_ai/ch13_3_data.md#L41-L47"
original_pages: "[epub:OEBPS/xhtml/ch03.html, OEBPS/xhtml/ch04.html, OEBPS/xhtml/ch05.html, OEBPS/xhtml/ch06.html]"
targets_cards: ["CON-ai-infrastructure-and-resource-extraction", "CON-algorithmic-management", "THE-social-shaping-of-technology", "CON-technological-determinism"]
debate: DEB-luddism-to-neo-luddism-continuity
supports: ["CLM-crawford-2021-materiality-extraction-and-hidden-ai-labor", "CLM-crawford-2021-ai-classification-surveillance-and-state-power", "CLM-bender-hanna-2025-training-data-theft-and-science-hype"]
rebuts: []
qualifies: ["CLM-narayanan-kapoor-2024-predictive-ai-snake-oil-vs-generative-ai"]
---

## 1. 命题陈述（Thesis）
当代人工智能的数据与情感产业建立在三重认识论与政治攫取机制之上：其一，训练数据集的构建完成了**“从图像向基础设施（image to infrastructure）”的剥夺式转化**，借助“数据即无主石油”的殖民修辞，将无权拒绝的拘押者、普通网民与公共医疗记录私有化为少数科技巨头垄断的模型元价值；其二，从 19 世纪颅相测量学（Samuel Morton）到 ImageNet、UTKFace 与 IBM DiF，分类学本身即权力运作，仅追求统计均等的“技术去偏见”只会构成自我强化的“统计衔尾蛇”；其三，逾 170 亿美元的商业情感识别 AI 产业依托冷战国防资金（ARPA）扶植起来的 Paul Ekman“六种普适基本微表情”假说，尽管心理人类学与 2019 年权威实证综述已彻底证伪“由面读心”，但该理论因其离散标签恰好适配计算机视觉大规模商业化与军警监控需求而被包装为“科学共识”。

## 2. 论证逻辑与核心证据（Reasoning & Evidence）
1. **无同意数据攫取与公共领域圈占**（`ch13_3_data.md#L9-L49, L128-L205, L254-L291`）：
   - **NIST SD 32 (MEDS)** 收集数千张已故多次被捕者带伤入狱大头照作为人脸算法竞赛基准，抹除司法暴力语境，成为行业“一切皆可无偿攫取”的原型文本；1993–96 年国防部资助的 **FERET**（14,126 张人像）是签署知情同意书的最后高水位线。
   - **ImageNet**（2009）从互联网无同意抓取逾 1,400 万张图像，动用亚马逊机械土耳其人（AMT）众包工以每分钟 50 张的速度按 WordNet 贴标；此后杜克大学偷拍逾 2,000 名学生发布 **DukeMTMC**（后被揭露用于少数民族监控而下架）、微软 **MS-Celeb** 无同意抓取 10 万人约 1,000 万张人脸（连监控批判学者 Shoshana Zuboff 本人亦遭抓取）、英国皇家自由医院 NHS 信托违规向 Google DeepMind 移交 **160 万**病人病历。即便数据本身公开，提炼出的模型元价值仍归私有资本独占（“隐蔽私有化”）。
2. **分类暴力与技术“去偏见”的认识论盲区**（`ch15_4_classification.md#L8-L116, L144-L234`）：
   - 借 Stephen Jay Gould 对 19 世纪颅相学家 Samuel Morton 的剖析，指出错误根源不在测量误差，而在将外貌与智力等级挂钩的本质主义世界观。
   - **亚马逊自动招聘系统（2014）**用过去十年以男性为主的工程师简历训练，即使删去性别词仍借“executed”“captured”等代理动词系统性淘汰女性；**IBM Diversity in Faces (DiF, 2019)** 为回应肤色误识率批评，对 100 万张 Flickr 人脸测颅面几何并强制二元性别标注（直接剔除非二元者），将政治性的“多样性”偷换为颅面“变异度”（Simone Browne 所称“数字表皮化”）。
   - **ImageNet `Person` 分类树**长达十年包含 2,832 个子类，充斥 `Bad Person`、`Jezebel`、`Kleptomaniac`、`Slut`、`Spastic` 等污名标签及非视觉概念（如 `Debtor`、`Assistant Professor`）；2019 年经 ImageNet Roulette 曝光后删除了 **1,593 类（约 56%）**与 **600,040 张**图。**UTKFace**（2 万+人脸）强设二元性别与五类种族，Os Keyes 统计近 **95%** 人脸性别检测论文均将性别固化为不可变二元生理属性。
3. **Paul Ekman 情感识别神话的冷战谱系与实证证伪**（`ch17_5_affect.md#L11-L63, L109-L142, L198-L350`）：
   - 追溯至 Duchenne（1862）在巴黎精神病院电击病患摆拍表情及 Silvan Tomkins 理论；Ekman 于 1965 年会见美国国防部 ARPA 官员 Lee Hough。据 Ekman 回忆，Hough 代拟申请，ARPA 资助约 **100 万美元**（Crawford 以写作时币值折为逾 800 万美元），支持其跨文化表情研究。Crawford 将资助动机与智利争议相联系，其对阿连德政府的时间描述需要独立佐证。
   - Ekman 借强迫选择题与摆拍照片建构六类基本情绪与 **FACS** 编码系统，并促成 Emotient（后被苹果收购）与 Cohn-Kanade（**CK / CK+**）自动化表情库，衍生出 HireVue、Affectiva（逾 1,000 万表情，开罗众包工标注）、微软 Face API、亚马逊 Rekognition 等逾 **170 亿美元**产业；TSA 在 **SPOT** 行为观察项目中采用了 Ekman 出售的测谎技巧；GAO 2013 年报告称自 2007 财年部署以来项目约支出 **9 亿美元**，当时证据不足以支持其指标效度，Crawford 并指出其种族定性风险。
   - 人类学家 Margaret Mead、科学史家 Ruth Leys（揭露其“摆拍照无文化污染↔普适识别”循环论证）、情感计算学者 Arvid Kappas 均予猛烈批评；**Lisa Feldman Barrett 团队 2019 年全面文献综述**作出定论：面部动作并非情绪指纹，没有任何可靠证据支持凭面部动作准确推断内在情绪；马里兰大学实证进一步显示，控制微笑程度后软件仍将黑人人脸判得更“愤怒”和“轻蔑”。该伪科学长盛不衰，只因“理论恰好契合工具能做的事”。

## 3. 原文直引（Verbatim Quote）
> "It’s that the NIST databases foreshadow the emergence of a logic that has now thoroughly pervaded the tech sector: the unswerving belief that everything is data and is there for the taking." `[Ch. 3, sources/monographs/crawford_2021_atlas_of_ai/ch13_3_data.md#L41]`

> "The practices of data extraction and training dataset construction are premised on a commercialized capture of what was previously part of the commons. This particular form of erosion is a privatization by stealth, an extraction of knowledge value from public goods. A dataset may still be publicly available, but the metavalue of the data—the model created by it—is privately held." `[Ch. 3, sources/monographs/crawford_2021_atlas_of_ai/ch13_3_data.md#L288]`

> "The result is a statistical ouroboros: a self-reinforcing discrimination machine that amplifies social inequalities under the guise of technical neutrality." `[Ch. 4, sources/monographs/crawford_2021_atlas_of_ai/ch15_4_classification.md#L89]`

> "In fact, a comprehensive review of the available scientific literature on inferring emotions from facial movements published in 2019 was definitive: there is no reliable evidence that you can accurately predict someone’s emotional state from their face." `[Ch. 5, sources/monographs/crawford_2021_atlas_of_ai/ch17_5_affect.md#L22-L24]`

> "Once the theory emerged that it is possible to assess internal states by measuring facial movements and the technology was developed to measure them, people willingly adopted the underlying premise. The theory fit what the tools could do. Ekman’s theories seemed ideal for the emerging field of computer vision because they could be automated at scale." `[Ch. 5, sources/monographs/crawford_2021_atlas_of_ai/ch17_5_affect.md#L322]`

## 4. 语境与方法论限定（Context & Limitations）
本论断从 STS 技术政治史视角系统驳斥了“AI 训练数据系客观中性原料”与“微表情识别系成熟心理学应用”两大商业迷思，并与 Narayanan & Kapoor（2024）对预测型“AI 蛇油”的统计学批判形成互补。需注意两点限定：（1）Crawford 所剖析的数据与分类案例集中于 2021 年前的判别式视觉基准（NIST、ImageNet、UTKFace、CK+），尚未展开 2022 年后大语言模型与扩散模型对全网文本、艺术版权的万亿级抓取问题；（2）在批判“一切自动化分类皆权力建构”的同时，Crawford 较少区分高危害伪科学（如情感/犯罪相面预测）与经严格外部临床验证的窄域感知辅助任务（如特定医疗影像筛查），在制度替代方案上偏重原则性拒用与政治动员，对具体的技术治理分层机制着墨较少。
