---
id: CLM-pasquinelli-2023-perceptron-and-automation-of-collective-labor
type: claim
scholar: SCH-pasquinelli-matteo
work_title: "The Eye of the Master: A Social History of Artificial Intelligence, Ch. 9 'The Invention of the Perceptron' & Conclusion 'The Automation of General Intelligence'"
publication_year: 2023
source_tier: A
perspectives:
  - sts-technopolitics
  - marxist-labor-process
  - historical-comparative
local_source_path: "sources/monographs/pasquinelli_2023_eye_of_the_master/ch16_the_eye_of_the_master_a_social_history_o.md#L23-L338"
original_pages: "EPUB（无印刷页码）：Ch. 9 epub:OEBPS/17_Chapter09.xhtml（ch16#L23-L338）；Conclusion epub:OEBPS/18_Conclusion.xhtml（ch17#L117-L177）；Introduction epub:OEBPS/06_Intro.xhtml（ch05#L261-L273）；Ch. 5 epub:OEBPS/12_Chapter05.xhtml（ch11#L83-L114）"
targets_cards:
  - CON-algorithmic-management
  - CON-deskilling-labor-process
  - CON-technological-determinism
debate: DEB-automation-productivity-bandwagon
supports:
  - CLM-crawford-2021-materiality-extraction-and-hidden-ai-labor
rebuts: []
qualifies: []
---

## 核心论断命题（Thesis）
Pasquinelli 认为：Frank Rosenblatt 的感知机（Perceptron）并非对逻辑推理的自动化，而是**对一种测量认知能力的统计方法（心理测量学的多维分析）的自动化**，同时也是对“**感知/监督劳动**（labour of perception or supervision）”——即“主人之眼”的观看与分类——的首次机器化。因此，深度学习所编码的并非生物大脑，而是经由心理测量学筛选的**集体知识与社会分类惯例**；机器学习是“**算法化的集体知识建模/社会演算**”，并通过评定“什么可被自动化、哪类工人可被替代”而再生产技能与智能的社会等级。在作者的结论中，平台资本主义的自动化主要替代的是**管理（master）**而非工人，算法管理使劳动被“增殖并重新治理”，故“AI 全面取代工作”的忧虑被判为错置。

## 论证链条与经验依据（Reasoning & Evidence）
1. **赞助、项目名与军事用途（1957–1961，美国）（`ch16#L23-L50`）**：1958 年《纽约时报》宣传“thinking machine”；发明人 Rosenblatt（时年 30 岁）与海军研究署（Office of Naval Research）的 Marshall Yovits 寻求“good press to justify the expenditure of taxpayer money”（`ch16#L27`）；在康奈尔航空实验室（Buffalo, NY）立项为“Project PARA: Perceiving and Recognising Automaton”，海军最关心目标分类，如经雷达、声呐或视觉数据识别敌舰（`ch16#L38`）；Rosenblatt 设想的还有 phonoperceptrons 与 radioperceptrons（`ch16#L44-L50`）。
2. **硬件与参数规模（`ch16#L60-L96`）**：1957 年在 IBM 704 上以 SHARE 语言做首个仿真，“after fifty trials”机器学会区分穿孔卡左右标记（`ch16#L60`）；Mark I Perceptron 于 1960 年完工、现藏史密森尼国家美国历史博物馆（`ch16#L62-L64`）；输入层“retina”为 20×20 像素、400 个光感受器，经固定权重连接 512 个联想单元（A-units），再连接 8 个响应单元（R-units），其权重为可自动或手动调节的模拟电位器（`ch16#L83-L85`）；可训练参数总数“512 x 8 = 4096”，实为并行 8 个简单感知机，每个“featured 400 parameters”（`ch16#L96`）；作者对比 GPT-4“around 1 trillion parameters”（`ch16#L96`）。
3. **训练算法与能力极限（`ch16#L100-L132`）**：误差修正式训练（随机权重→逐例修正直至无误）为现代梯度下降的前身（`ch16#L103-L117`）；Mark I 仅能区分左右黑方块与居中对齐的简单字母（`ch16#L118`）；Rosenblatt 自己承认“Statistical separability alone does not provide a sufficient basis for higher order abstraction”（`ch16#L127-L128`，跨行引文，故正文不作直引）。
4. **从符号逻辑到向量空间（`ch16#L169-L206`）**：1958 年 11 月 Teddington 会议“Mechanisation of Thought Processes”上 Rosenblatt 强调感知机的数学更接近“the mathematics of particle physics”（统计）而非数字计算机（`ch16#L169-L173`）；20×20 像素图像即 400 维空间中的一个点（`ch16#L198`），权重定义分离超平面（`ch16#L199`）；作者据此称机器学习是“statistical intelligence”（`ch16#L202-L206`）。
5. **心理测量学的谱系（1953–1956）（`ch16#L208-L264`）**：Rosenblatt 博士研究中 1953 年让康奈尔大学“two hundred students”回答童年问卷并作因子分析（`ch16#L209-L213`）；作者称其以心理测量学工具自动化认知任务本身：“metrics anticipates automation”（`ch16#L217`）；其前身 EPAC 将 15 分钟的桌面计算缩至两秒（`ch16#L218-L225`）；引 Gigerenzer：1955 年前后美国心理学主流期刊 80% 以上实验论文使用推断统计（`ch16#L228`）；Spearman 的 g 因子与 Thurstone 的多因子（`ch16#L235-L249`）；Galton 的优生学背景（`ch16#L251-L254`）。
6. **Minsky–Papert 与资金之争（1969）（`ch16#L266-L285`）**：《Perceptrons》证明单层感知机无法解 XOR 与连通性（`ch16#L268-L270`）；作者指其“manifestly sought to divert military funding back to MIT”（`ch16#L273`），并称 1971 年已证 Mark I 加扩展记录器可解 XOR（`ch16#L275-L277`）。
7. **监督/感知劳动与社会演算（`ch16#L290-L338`）**：感知机自动化的是“labour of perception, or supervision”（`ch16#L293-L297`），与“主人之眼”的规训功能相接（`ch16#L299`）；分类器记录“external rules”即社会惯例（`ch16#L315-L319`）；机器学习成长为“algorithmic modelling of collective knowledge”与“social calculus”（`ch16#L334-L336`），形成知识榨取垄断（`ch16#L338`）。
8. **结论中的劳动含义（`ch17#L117-L177`, `ch05#L261-L273`）**：AI 源于“psychometrics of labour”的自动化（`ch17#L124-L127`）；其作用在于“displaces and restructures”工人（`ch17#L137`）；平台经济中“algorithms replace management and multiply precarious jobs”（`ch17#L176`）；Terman 1919 年主张智商 75 以下属非熟练劳动阶层（`ch05#L271`），被作者用来说明智商测量对劳动分层的直接用途。

## 原文直引（Verbatim Quote）
> "Its inventor, the psychologist Frank Rosenblatt (at the time only thirty years old), and its sponsor, Marshall Yovits of the US Office of Naval Research, were looking for good press to justify the expenditure of taxpayer money." `[Ch. 9, ch16#L27]`

> "The input layer (also called the ‘retina’) was a 20-by-20-pixel camera, featuring 400 photoreceptors in total. These sensory units were randomly or topologically connected, with fixed weights, to a layer of 512 associative units." `[Ch. 9, ch16#L83]`

> "In total, 512 x 8 = 4096 parameters. To be precise, the Mark I Perceptron was running eight simple perceptrons in parallel, each one for a dedicated pattern to be recognised. Given a retina of 20-by-20 pixels, each simple perceptron featured 400 parameters." `[Ch. 9, ch16#L96]`

> "This is another example of the spurious and experimental genealogies of AI, which points, however, to a specific and intriguing modality of technological innovation in which metrics anticipates automation: Rosenblatt, in fact, repurposed the tools that were used to quantify a cognitive task for the automation of the cognitive task itself." `[Ch. 9, ch16#L217]`

> "As the media scholar Jonathan Beller has summarised, ‘to look is to labour’ and has been so for a long time; but ‘to look is to organise labour’ as well, and the eye of the master has been doing so all along." `[Ch. 9, ch16#L299]`

> "The act of image recognition or pattern classification is a specific kind of mental labour: it is a profoundly social act that mobilises, at the same time, tacit and explicit know-how, scientific and traditional taxonomies, and vernacular and technical grammars – in short, knowledgemaking as a historical and often conflicting process." `[Ch. 9, ch16#L324]`

> "This has helped establish a monopolistic regime of knowledge extractivism on a global scale and new techniques for the automation of labour and management." `[Ch. 9, ch16#L338]`

> "From this perspective, this book attempted to clarify how the project of AI has actually emerged from the automation of the psychometrics of labour and social behaviours rather than the quest to solve the ‘enigma’ of intelligence." `[Conclusion, ch17#L127]`

> "The debate on the fear that AI fully replaces jobs is misguided: in the so-called platform economy, in reality, algorithms replace management and multiply precarious jobs." `[Conclusion, ch17#L176]`

> "In conclusion, the power of the new ‘master’ is not about the automation of individual tasks but the management of the social division of labour. Against Alan Turing’s prediction, it was the master, not the worker, that the robot came to replace first." `[Conclusion, ch17#L177]`

## 语境说明与局限提示
1. **论断性质**：以上是作者的**外在论（externalist）劳动自动化叙事**，并明言与“内在论”逻辑史相对（`ch16#L285`）；其对心理测量学→感知机的因果链主要依赖 Penn 对 Rosenblatt 博士研究的发现、Gigerenzer 的“tool-to-theory”及作者对矩阵同构的推断（`ch16#L214`，措辞为“It was probably towards the end of his PhD that Rosenblatt noticed”），属**有证据支撑的推测**而非 Rosenblatt 本人明示的动机。
2. **经验口径内部张力**：同一书中 Mark I 的可训练参数写作 512×8=4096（`ch16#L96`），又写“simple perceptron (with 400 weights between association and output units)”（`ch16#L199`），而 A-units 为 512 个（`ch16#L83`）；400 对应 retina 像素维度，此处存在口径不一致，不得作为精确参数引用，需回到 Rosenblatt 1960/1961 原始手册核验。作者称 Mark I 与曼哈顿计划所用为“the same digital computer”（`ch16#L67`）与 1957 年在 IBM 704 上仿真（`ch16#L60`）的叙述亦需外部核验，故未采入论证。
3. **劳动证据薄弱处**：本章关于“感知劳动/监督”与工人命运的论断，主要是概念类比（Beller、Marx 的 Maschinenarbeit），缺少对具体岗位的田野或统计证据；“算法替代管理”论断（`ch17#L172-L177`）依托宏观观察与平台案例，没有给出替代比例，亦不处理“管理被替代”与“工人被更细粒度监控”可并存的事实。
3b. **与技术决定论的关系**：作者明确反对把 AI 史写成军事经费与线性数学成就的决定论（`ch05#L135-L144`；`ch16#L285`），但他对“AI 偏见是自动化本身的固有歧视特征”（`ch05#L273`）的强论断，与计算机科学内部关于偏见可修正性的主张存在分歧，需在争鸣卡中与 Acemoglu & Johnson 等“路径可选择”论并置。
4. **与既有卡片的关系**：作者对“幽灵工人”的引用（Gray & Suri，`ch05#L86`）与 Crawford（2021）的隐性 AI 劳动论相互印证，但本书不提供额外的幽灵劳动量化数据。
