---
id: RN-pasquinelli-2023-eye-of-the-master
type: reading_note
title: "精读札记：Matteo Pasquinelli, *The Eye of the Master: A Social History of Artificial Intelligence* (2023)"
updated_at: "2026-12-01"
---

# 精读札记：Matteo Pasquinelli, *The Eye of the Master: A Social History of Artificial Intelligence* (2023)

- **文献编号 / 书目信息**：Matteo Pasquinelli, *The Eye of the Master: A Social History of Artificial Intelligence* (London & New York: Verso, 2023)
- **信源等级**：`A级`（学术专著；科学史/STS/马克思主义劳动过程与批判 AI 研究；作者为威尼斯 Ca’ Foscari 大学媒体哲学学者）
- **本地来源目录**：`sources/monographs/pasquinelli_2023_eye_of_the_master/`（`needs_ocr: false`，EPUB 转换文本，无印刷页码，所有引文锚定章节文件、EPUB 内部路径及行号 `#Lx-Ly`）
- **章节文件与目录对应（据 `toc.md` 与目录页 `ch03`）**：ch05=Introduction；ch06=Ch.1；ch08=Ch.2 Babbage；ch09=Ch.3 Machinery Question；ch10=Ch.4 Marx’s General Intellect；ch11=Ch.5 Abstraction of Labour；ch13=Ch.6；ch14=Ch.7；ch15=Ch.8 Hayek；ch16=Ch.9 Perceptron；ch17=Conclusion。
- **连续顺读范围（整章连续顺读，已读全部行）**：
  - 目录页（`ch03_...md#L1-L25`）与 `toc.md#L1-L27`
  - Introduction：AI as Division of Labour（`ch05_the_eye_of_the_master_a_social_history_o.md#L1-L279`）
  - Ch.1 The Material Tools of Algorithmic Thinking（`ch06_...md#L1-L292`）
  - Ch.2 Babbage and the Mechanisation of Mental Labour（`ch08_...md#L1-L282`）
  - Ch.3 The Machinery Question（`ch09_...md#L1-L254`）
  - Ch.4 The Origins of Marx’s General Intellect（`ch10_...md#L1-L439`）
  - Ch.5 The Abstraction of Labour（`ch11_...md#L1-L125`）
  - Ch.9 The Invention of the Perceptron（`ch16_...md#L1-L338`）
  - Conclusion: The Automation of General Intelligence（`ch17_...md#L1-L202`）
  - **未整章顺读**：Ch.6–Ch.8（`ch13`、`ch14`、`ch15`，控制论自组织、格式塔争论、Hayek）；其内容仅据 Introduction（`ch05#L252-L260`）与 Conclusion（`ch17#L76-L86`）的作者自述转述，不作直引。注释区 `ch18` 未读。

---

## 一、论证结构图

```mermaid
flowchart TD
    G["核心命题（Introduction）<br/>AI 的内在代码不是对生物智能的模仿，而是对劳动与社会关系之‘智能’的编码<br/>方法：劳动自动化论（labour theory of automation）与历史认识论"]
    T1["Ch.1 算法的物质工具<br/>算法源于仪式、计数工具与经济需求的‘物质抽象’<br/>‘labour is the first algorithm’"]
    T2["Ch.2 Babbage 与脑力劳动机械化<br/>de Prony 三层社会算法（1791 起）→ 差分机/分析机<br/>机器的劳动理论 + 劳动计算原理 = 机器价值论"]
    T3["Ch.3 机器问题<br/>Ricardo 1821、Mechanics’ Institutes、March of Intellect<br/>知识劳动论（Thompson/Hodgskin）与脑力劳动的‘去妖魔化’"]
    T4["Ch.4 Marx 的 General Intellect 起源<br/>Thompson 1824 → Grundrisse → 《资本论》的 Gesamtarbeiter<br/>Babbage 原理成为相对剩余价值的度量"]
    T5["Ch.5 劳动的抽象<br/>能量与信息分叉；Alquati 对 Olivetti 的工人调查（1960 年代初）"]
    T9["Ch.9 感知机（1957–1961）<br/>统计多维分析 + 心理测量学 → 感知/监督劳动的自动化"]
    C["Conclusion<br/>‘automation of automation’；平台中‘算法替代管理’<br/>‘deconnectionism’与社会自主实践"]
    G --> T1 --> T2 --> T3 --> T4 --> T5 --> T9 --> C
```

### 理论预设与方法论边界
- **理论底座**：Smith–Babbage–Marx 的“机器源于分工”发明论；Braverman 劳动过程分析；意大利工人主义（Alquati 的 *conricerca*、Tronti 的“社会工厂”）；Damerow/Lefèvre/Daston/Schaffer 的历史认识论（`ch05#L145-L160`）。
- **核心靶子**：（1）把 AI 写成线性数学成就、军费驱动的技术决定论史（`ch05#L106-L108`, `#L134-L136`）；（2）“superintelligence/singularity”叙事（`ch05#L91-L95`；`ch17#L162`）；（3）把被监控者视作被动对象的批判 AI 研究（`ch05#L144`）。
- **经验边界**：以 1790s 法国、19 世纪英国、1950–60 年代美国控制论与心理学为主；方法为重构式思想史与技术史综合，大量转引 Daston、Schaffer、Berg、Penn、Gigerenzer 等；对 AI 劳动影响的当代论断缺少量化数据。

---

## 二、核心论断与一字不差原文直引

### 1. AI 的内在代码是劳动与社会关系的智能；一切劳动是逻辑
- **定位**：`ch05_the_eye_of_the_master_a_social_history_o.md#L26`、`#L31`（Introduction）
> "Today, it should be evident that AI is a project to capture the knowledge expressed through individual and collective behaviours and encode it into algorithmic models to automate the most diverse tasks: from image recognition and object manipulation to language translation and decision-making." `[Introduction, ch05#L26]`

### 2. 机器源于对集体分工图式的模仿（劳动自动化论）
- **定位**：`ch05#L66`（Introduction）；`ch08#L111`（Ch.2）
> "When industrial machines such as looms and lathes were invented, in fact, it was not thanks to the solitary genius of an engineer but through the imitation of the collective diagram of labour: by capturing the patterns of hand movements and tools, the subdued creativity of workers’ know-how, and turning them into mechanical artefacts." `[Introduction, ch05#L66]`

### 3. Babbage 原理：分工使劳动可被精确计价；计算即脑力劳动分工的自动化与成本计算
- **定位**：`ch08_the_eye_of_the_master_a_social_history_o.md#L120-L138`（Ch.2）
> "The Babbage principle states that the organisation of a production process into small tasks (the division of labour) allows for the calculation and precise purchase of the quantity of labour that is necessary for each task (the division of value)." `[Ch. 2, ch08#L122]`

> "In a highly formalised way, it can be said that the labour theory of the machine and the machine theory of value together form a technoeconomic principle according to which the machine is built by the division of labour in order to achieve a more accurate calculation and extraction of surplus value." `[Ch. 2, ch08#L138]`

### 4. de Prony 的三层社会算法：脑力劳动被组织为社会金字塔，随后第三层被机器替换
- **定位**：`ch08#L60-L77`（Ch.2）
> "De Prony conceived a workflow that was organised as a social pyramid: at the top, he placed a class of mathematicians who would formulate the problem and pass it on to a second class of ‘algebraists’; they would then prepare simple operations and data for a third class of human computers who would perform all of the actual calculations on paper sheets, then send them back to their superiors" `[Ch. 2, ch08#L68]`

> "Babbage had the idea of replacing the third class of workers of the calculating pyramid with a machine, as they were repeating tedious tasks of additions and subtractions of a simple difference." `[Ch. 2, ch08#L77]`

### 5. 机器问题：工人的反应与“知识劳动”被遗忘的政治策略
- **定位**：`ch09_the_eye_of_the_master_a_social_history_o.md#L47`、`#L62`、`#L102`、`#L247-L249`（Ch.3）
> "Workers, however, resisted such division. They rebelled against machines and confronted their ‘alien power’, they discussed the role of machines, stormed factory floors to destroy them, and demanded, eventually, public education about them." `[Ch. 3, ch09#L47]`

> "In his view, it was the emerging intelligence of the division of labour, the spontaneous and distributed cognition of masters and workers, which invents machines, not science per se." `[Ch. 3, ch09#L102]`

> "AI is today the continuation of the same process: it is a systematic mechanisation and capitalisation of collective knowledge into new apparatuses, into the datasets, algorithms, and statistical models of machine learning, among other techniques." `[Ch. 3, ch09#L249]`

### 6. 马克思：集体工人替代个人发明家与“主人”，Babbage 的“主人之眼”被翻转
- **定位**：`ch10_the_eye_of_the_master_a_social_history_o.md#L246`、`#L326`、`#L378`、`#L409`、`#L419`、`#L438`（Ch.4）
> "The special skill of each individual machine-operator, who has now been deprived of all significance, vanishes as an infinitesimal quantity in the face of the science, the gigantic natural forces, and the mass of social labour embodied in the system of machinery, which, together with those three forces, constitutes the power of the ‘master’." `[Ch. 4, quoting Marx, ch10#L326]`

> "The collective worker is a personification of the general intellect and, precisely, of its mechanisation." `[Ch. 4, ch10#L378]`

> "Being itself an embodiment of the division of labour, the machine then becomes the apparatus to discipline labour and regulate the extraction of relative surplus value." `[Ch. 4, ch10#L409]`

### 7. 能量/信息分叉与 Alquati：信息是工人的“微决策”，控制论是官僚下降到工人身体
- **定位**：`ch11_the_eye_of_the_master_a_social_history_o.md#L18`、`#L83`、`#L114`（Ch.5）
> "Although it is often repeated that automation replaces labour, Simondon illustrated how automation actually displaces labour and bifurcates it into opposing lineages and hierarchies of manual and mental skill." `[Ch. 5, ch11#L18]`

> "Capital is always accumulated social labour, the machine is always incorporated social labour. Obviously. Every ‘new machine’, every innovation expresses the general level and quality of the power relations between classes at that moment." `[Ch. 5, quoting Alquati, ch11#L114]`

### 8. 感知机：从心理测量学工具到自动化——“metrics anticipates automation”
- **定位**：`ch16_the_eye_of_the_master_a_social_history_o.md#L83`、`#L96`、`#L209`、`#L217`（Ch.9）
> "The input layer (also called the ‘retina’) was a 20-by-20-pixel camera, featuring 400 photoreceptors in total. These sensory units were randomly or topologically connected, with fixed weights, to a layer of 512 associative units." `[Ch. 9, ch16#L83]`

> "This is another example of the spurious and experimental genealogies of AI, which points, however, to a specific and intriguing modality of technological innovation in which metrics anticipates automation: Rosenblatt, in fact, repurposed the tools that were used to quantify a cognitive task for the automation of the cognitive task itself." `[Ch. 9, ch16#L217]`

### 9. 感知劳动即监督劳动；分类器记录社会惯例；机器学习是集体知识的社会演算
- **定位**：`ch16#L299`、`#L324`、`#L338`（Ch.9）
> "As the media scholar Jonathan Beller has summarised, ‘to look is to labour’ and has been so for a long time; but ‘to look is to organise labour’ as well, and the eye of the master has been doing so all along." `[Ch. 9, ch16#L299]`

> "The act of image recognition or pattern classification is a specific kind of mental labour: it is a profoundly social act that mobilises, at the same time, tacit and explicit know-how, scientific and traditional taxonomies, and vernacular and technical grammars – in short, knowledgemaking as a historical and often conflicting process." `[Ch. 9, ch16#L324]`

### 10. 结论：自动化的是管理者；AI 作为“automation of automation”
- **定位**：`ch17_the_eye_of_the_master_a_social_history_o.md#L127`、`#L137`、`#L154`、`#L176-L177`（Conclusion）
> "In conclusion, machine learning can be seen as the project to automate the very process of machine design and model making – which is to say, the automation of the labour theory of automation itself." `[Conclusion, ch17#L154]`

> "The debate on the fear that AI fully replaces jobs is misguided: in the so-called platform economy, in reality, algorithms replace management and multiply precarious jobs." `[Conclusion, ch17#L176]`

> "In conclusion, the power of the new ‘master’ is not about the automation of individual tasks but the management of the social division of labour. Against Alan Turing’s prediction, it was the master, not the worker, that the robot came to replace first." `[Conclusion, ch17#L177]`

---

## 三、核心概念操作化与关键定量/历史口径记录

### 核心概念操作化表
| 概念 | Pasquinelli (2023) 的特定操作化界定 | 文本锚点 |
| :--- | :--- | :--- |
| **Labour theory of the machine / of automation（机器/自动化的劳动理论）** | 新机器模仿并取代既有分工图式（Smith 1776 → Babbage 1832 → Marx）；延伸为“labour theory of machine intelligence”，用于解释 AI | `ch05#L66`; `ch08#L96-L111`; `ch10#L434-L436` |
| **Babbage principle / principle of labour calculation（Babbage 原理/劳动计算原理）** | 分工使雇主按每道工序所需技能与力量精确购买劳动；作者将其读作“machine theory of value”，即机器同时是劳动的度量工具 | `ch08#L119-L138`; `ch10#L379-L411` |
| **Social algorithm（社会算法）** | 体现在仪式、实践或分工组织中、未必以符号语言形式化的程序：Agnicayana 祭坛（Ch.1）与 de Prony 三层对数表组织（Ch.2） | `ch06#L21-L69`; `ch08#L63-L77` |
| **Knowledge theory of labour → labour theory of knowledge（知识劳动论 → 劳动知识论）** | Thompson/Hodgskin 视劳动首要成分为心智与知识；Marx 在《资本论》中改为：自发、无意识、集体的劳动形式本身生产知识 | `ch09#L141-L161`; `ch10#L415-L419` |
| **General intellect → Gesamtarbeiter（一般智力 → 集体/总体工人）** | Marx 《大纲》的 general intellect 源自 Thompson 1824；《资本论》中被“集体工人”取代，后者是“general intellect 的人格化及其机械化” | `ch10#L53-L55`, `#L368-L378` |
| **Abstract energy / abstract form（抽象能量/抽象形式）** | 工业机器把劳动分叉为能量（标准化运动）与信息（可计算的知识）；以 Simondon、Malm 为基础 | `ch11#L12-L47` |
| **Valorising information（增殖信息）** | Alquati：工人生产的“微决策”信息向上游流入工厂回路；与自上而下的 control information 相对 | `ch11#L83-L103` |
| **Labour of perception / supervision（感知/监督劳动）** | 监视机器、工位与装配线的劳动；感知机首次尝试自动化“识别=解释图像”这一功能 | `ch16#L293-L305` |
| **Psychometrics of labour（劳动的心理测量学）** | 劳动度量（钟表、分工）经 Binet/Spearman/Thurstone 的认知度量转为对技能等级的统计测量；机器学习是该度量的自动化 | `ch17#L118-L128`, `#L134-L137` |
| **Automation of automation（自动化的自动化）** | 机器学习自动化机器设计与建模过程本身；基础模型使“个体任务自动化、文化遗产编码与社会行为分析”无技术区分 | `ch17#L153-L156` |
| **Deconnectionism（解联结主义）** | 逐文件、数据集、元数据拆解 AI 垄断的社会—经济织体；与 Turkopticon 等行动研究并置 | `ch17#L184-L190` |

### 文中关键定量与经验口径汇总（供交叉核验）
- **de Prony 对数表项目（1791 年起，法国）**：革命政府 1791 年启动度量衡改革，de Prony 受命设计 100 度直角划分的对数表；三层分工为数学家—“algebraists”—人类计算员；第三层含“Students, often women”与“a large number of unemployed hairdressers”；**全书未给出各层人数**（`ch08#L60-L70`）。
- **Babbage 差分机/《On the Economy of Machinery and Manufactures》（1832）**：1823 年获天文学会金奖（`ch08#L22`）；首个可运转样机约 1833 年（`ch08#L83`）；原型从未完成（`ch08#L38`）；“On the Division of Mental Labour”一章（`ch08#L80`）；1839 年 Jacquard 肖像用 24,000 张穿孔卡编织（`ch08#L41-L43`）。
- **Rosenblatt 感知机（1957–1961）**：1957 年 IBM 704 仿真，据书中转引，似乎在五十次试验后能区分卡片左右标记（`ch16#L60`）；Mark I 1960 年完成（`ch16#L64`）；20×20=400 光感受器、512 联想单元、8 响应单元；书中把可训练电位器计作 512×8=4096，又称每个简单感知机有 400 参数，二者口径待据原始手册核验（`ch16#L83-L96`）；ONR 为主要赞助方，项目名 Project PARA（`ch16#L27`, `#L38`）；1958 年《纽约时报》/《纽约客》报道（`ch16#L23-L31`）；1969 年 Minsky–Papert《Perceptrons》（`ch16#L266-L270`）。
- **心理测量学口径**：1953 年 Rosenblatt 以 200 名康奈尔学生的童年问卷做因子分析（`ch16#L209`）；EPAC 将 15 分钟桌面计算缩至两秒（`ch16#L223`）；Gigerenzer：1955 年前后美国心理学实验论文 80% 以上用推断统计（`ch16#L228`）；Terman 1919 年：智商 75 以下对应非熟练劳动等级（`ch05#L271`）。
- **当代口径**：GPT-4 约 1 万亿参数（`ch16#L96`）；2012 年 AlexNet 赢得 ImageNet（`ch05#L179`）；Thompson 等 2021 年 9 月论文：深度学习误差修正已逼近算力与能耗极限（`ch17#L159-L160`）。

---

## 四、可供概念系谱与图谱官吸收的跨时期联系

1. **贯通 1790s 至 2020s 的“分工—度量—自动化”链**：
   - 1791 de Prony 社会金字塔 → 1823–1832 Babbage 差分机与分工原理 → 1847–1867 Marx 对 Babbage 的反转与集体工人 → 1911 前后 Taylor 的“Babbage 原理”（引 Braverman，`ch05#L54`）→ 1960 年代初 Alquati 对 Olivetti 的调查（`ch11#L77-L103`）→ 1957–1961 感知机 → 2010s 深度学习与基础模型 → 平台算法管理（`ch17#L172-L177`）。
2. **与核心争鸣卡的直接挂接**：
   - `DEB-automation-productivity-bandwagon`：作者否定“自动化=能量替代”的叙述，主张 AI 自动化的是知识与管理，并以 Ch.3 对 Ricardo 机器问题的重述连接 1821 与今日（`ch09#L65-L67`, `#L251-L253`）；其“AI 替代管理而非工人”的论断与 Acemoglu 式“任务替代 vs 复归”需要并置。
   - `DEB-luddism-to-neo-luddism-continuity`：Ch.3 把工人对机器的反抗（“stormed factory floors to destroy them”）放入机器问题的知识政治，但作者主张的现代“对策”是 deconnectionism 与社会自主，而非毁机（`ch09#L47`; `ch17#L184-L195`）；与 Mueller（2021）的“政治减速主义”对照使用。
   - 概念卡挂接：`CON-deskilling-labor-process`（Babbage 原理、技能与力量分离）；`CON-algorithmic-management`（平台“master”的自动化）；`CON-technological-determinism`（Marx 的“生产关系驱动生产资料”，`ch17#L51-L57`；`ch10#L229-L241`）。
3. **已建 CLM 挂接**：`CLM-babbage-1832-babbage-principle-skill-cheapening`、`CLM-braverman-1974-babbage-principle-and-labor-cheapening`、`CLM-marx-1847-division-of-labour-and-machinery-workshop`、`CLM-ure-1835-vast-automaton-and-skill-substitution`（Introduction 引 Ure，`ch05#L83-L84`）、`CLM-crawford-2021-materiality-extraction-and-hidden-ai-labor`；本书两条新论断见 `CLM-pasquinelli-2023-babbage-mental-labor-and-algorithm` 与 `CLM-pasquinelli-2023-perceptron-and-automation-of-collective-labor`。
4. **供 `dialectic-auditor` 关注的方法论张力**：
   - **解释强度**：“分工是自动计算的发明者”“AI 源于心理测量学的自动化”均为强外在论命题；作者自己承认感知机思想汇集神经学、心理学、控制论、数学与统计多源（`ch16#L189-L193`），且 Rosenblatt 明确自称“discoverer”并把感知机定位为脑模型（`ch16#L145-L153`），与“社会演算”叙述存在张力。
   - **口径不一致**：Mark I 参数描述（512×8=4096 与 400 个权重）与“同一台 IBM 704/曼哈顿计划计算机”叙述不自洽（`ch16#L60`, `#L67`, `#L96`, `#L199`），需核对 Rosenblatt 1960 年手册。Ch.4 引文“together with those three forces”与 Introduction 题词“together with these three forces”措辞有出入（`ch10#L326` vs `ch05#L7`），直引时以各章原文为准。
   - **证据类型**：对 AI 当代劳动效应（幽灵劳动、算法管理）的论断多为概念与案例，缺少量化；“AI 替代管理而非工人”与 Acemoglu & Restrepo 的任务层面数据并非同一尺度，不宜直接并列为互相反驳。
   - **政治结论**：Conclusion 的“deconnectionism/社会自主”属规范性主张（`ch17#L184-L202`），需与 Mueller 的“减速主义”、Crawford 的“地图化与提取”区别对待，并检验其可操作性。
