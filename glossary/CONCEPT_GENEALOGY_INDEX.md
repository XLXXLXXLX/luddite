# 概念系谱与跨期/跨场域语义漂移排雷总表（Concept Genealogy Index）

> **暂缓向量化铁律**：本索引与 `cards/concepts/CON-*`、`graph/aliases.yaml` 共同承担**概念历时漂移**、**跨学派操作化差异**与**论战反讽引述**的消歧责任。检索或写作前请先查阅本表，再用 `python scripts/kb.py pack <CON-ID>` 编译平衡上下文包。
>
> **状态说明**：Wave 3A 已完成首批 9 张核心概念实体卡（`CON-*`）与 5 张核心学术争鸣母题卡（`DEB-*`）的实证锚定；Wave 5A 进一步吸收 Wave 4A–4C 六位新精读学者（Hobsbawm, Sale, Orth, Tilly, Braverman, Noble）的 25 张论断卡并增补三组核心概念排雷词条。

---

## 一、核心概念对照总表

| # | 原语 / 外文术语 | 中文标准译名 | 对应 `CON-*` / 关联卡 | 核心争鸣接口 (`DEB-*`) |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Luddism / Luddite / Luddism Proper | 卢德运动 / 卢德主义 / 卢德分子 / 狭义卢德 | `CON-luddism`（关联 `EVT-1811-1816-luddite-risings`, `PER-ludd-ned`） | `DEB-luddism-economic-vs-political`, `DEB-luddite-ideology-and-rhetoric`, `DEB-rural-vs-industrial-luddism` |
| 2 | Neo-Luddism / High-Tech Luddism | 新卢德主义 / 高科技卢德主义 | `CON-neo-luddism`（关联 `CON-luddism`, `CON-algorithmic-management`） | `DEB-luddism-to-neo-luddism-continuity` |
| 3 | Moral Economy / Moral-Economic Polity / Customary Legality | 道德经济 / 道德-经济政体 / 习惯合法性 | `CON-moral-economy`（关联 `POL-1809-woollen-repeal-act`, `LOC-nottinghamshire`） | `DEB-luddism-economic-vs-political`, `DEB-luddite-ideology-and-rhetoric` |
| 4 | Collective Bargaining by Riot / Trade-Union Substitute | 以暴动行集体谈判 / 工会替代手段 | `CON-collective-bargaining-by-riot`（关联 `ORG-croppers-institution`, `PER-henson-gravener`） | `DEB-luddism-economic-vs-political` |
| 5 | Deskilling / Labor Process / Real Subsumption | 去技能化 / 劳动过程 / 实质吸纳 | `CON-deskilling-labor-process`（关联 `CON-algorithmic-management`, `LOC-lancashire`） | `DEB-automation-productivity-bandwagon`, `DEB-luddism-economic-vs-political` |
| 6 | Technological Determinism / Liquid Technology | 技术决定论 / 液态技术 | `CON-technological-determinism`（关联 `CON-neo-luddism`, `PER-ricardo-david`） | `DEB-automation-productivity-bandwagon`, `DEB-luddism-to-neo-luddism-continuity` |
| 7 | Frame-breaking / Machine-breaking / Sabotage | 毁机行动 / 破坏织机 / 怠工与破坏 | `CON-machine-breaking`（关联 `EVT-1812-rawfolds-mill`, `POL-1812-frame-breaking-act`） | `DEB-luddism-economic-vs-political`, `DEB-rural-vs-industrial-luddism` |
| 8 | Algorithmic Management；关联术语 Informating、Potemkin AI、Ghost Work | 算法管理 / 信息化 / 波将金 AI / 幽灵劳工 | `CON-algorithmic-management`（关联 `CON-deskilling-labor-process`, `CON-neo-luddism`） | `DEB-automation-productivity-bandwagon`, `DEB-luddism-to-neo-luddism-continuity` |
| 9 | Task-scapes / Dual-Economy Weavers | 半乡村劳作景观 / 双重经济织工 | `CON-task-scape`（关联 `LOC-west-riding`, `POL-enclosure-acts`） | `DEB-rural-vs-industrial-luddism` |
| 10 | Makeshift Economy / Poverty Life-cycle / Rough Culture / Friction of Terrain | 权宜生计经济 / 贫困生命周期 / 粗糙文化 / 地形阻力 | `CON-task-scape`（关联 `LOC-nottinghamshire`, `POL-enclosure-acts`） | `DEB-rural-vs-industrial-luddism` |
| 11 | Nottingham Trope / Eponym vs. Metonym / Oblique Threats | 诺丁汉修辞 / 同名化词 vs 转喻 / 间接威胁 | `CON-luddism`, `CON-moral-economy`（关联 `PER-ludd-ned`, `LOC-west-riding`, `LOC-lancashire`） | `DEB-luddite-ideology-and-rhetoric` |
| 12 | Productivity Bandwagon / New Tasks | 生产力大篷车 / 新任务创造 | `CON-technological-determinism`, `CON-deskilling-labor-process`（关联 `PER-ricardo-david`） | `DEB-automation-productivity-bandwagon` |
| 13 | Class Composition / Decelerationist Politics | 阶级构成 / 政治减速主义 | `CON-luddism`, `CON-neo-luddism`（关联 `CON-deskilling-labor-process`, `CON-machine-breaking`） | `DEB-luddism-to-neo-luddism-continuity`, `DEB-luddism-economic-vs-political`, `DEB-automation-productivity-bandwagon` |
| 14 | Babbage Principle / Separation of Conception and Execution | 巴贝奇原理 / 构想与执行分离 | `CON-deskilling-labor-process`（关联 `CON-technological-determinism`, `CON-algorithmic-management`） | `DEB-automation-productivity-bandwagon` |
| 15 | Repertoire of Contention (Parochial vs. Modular) | 抗争剧目（狭隘—分叉—特殊 vs 全国化—模块化—自主） | `CON-machine-breaking`, `CON-collective-bargaining-by-riot`（关联 `CON-task-scape`, `EVT-1811-1816-luddite-risings`） | `DEB-luddism-economic-vs-political`, `DEB-rural-vs-industrial-luddism` |
| 16 | Present-Tense Luddism / Laissez-Innover | 当下时态卢德主义 / 自由创新意识形态 | `CON-neo-luddism`, `CON-technological-determinism`（关联 `CON-luddism`, `CON-machine-breaking`） | `DEB-luddism-to-neo-luddism-continuity`, `DEB-luddite-ideology-and-rhetoric`, `DEB-automation-productivity-bandwagon` |

---

## 二、分期 / 分流派语义裂变矩阵与排雷警示

| 概念 | 时期 / 流派 A | 时期 / 流派 B | 时期 / 流派 C | 高频误读与排雷警示 |
| :--- | :--- | :--- | :--- | :--- |
| **Luddism / Luddite** (`CON-luddism`) | 1811–1816 年英格兰造袜、毛呢整理与棉织等行业工人（`technologists`）针对降薪、劣质 `cut-ups` 与去技能化机器的有组织直接行动 | 19 世纪中叶维多利亚小说化（*Shirley*）至 1959 年 C. P. Snow“两种文化”固化的贬义词（“愚昧反技术者”） | 1990 年代硅谷武器化骂名，以及当代劳动过程学派对技术权力分配的自觉批判谱系 | **严禁**将 19 世纪晚期形成的“反一切技术”污名化词义倒推至 1811–1817 工匠行动；亦须区分 Thomis“狭义毁机”与 Navickas/Roberts“乡村辅助抗议连续谱”的口径差异 |
| **Machine-breaking** (`CON-machine-breaking`) | 霍布斯鲍姆/托米斯：服务于工资与行会博弈的工具理性手段或正统工会失效后的最后替代品 | 汤普森/兰德尔：嵌于准起义地下政治文化或工业道德经济分级克制策略中的集体抗争 | 纳维卡斯/蒂利/穆勒：与乡村脱粒机纵火、谣言恐慌自拆机连续（Tilly 证实 1831–34 公开毁机骤降至 0.11%），并在当代延伸为 IWW 怠工、开源反制与科技员工拒建 | 必须严格区分**破坏特定新机器**（约克郡起绒/剪切机）与**破坏老旧机器惩罚降薪/劣质品**（诺丁汉宽幅袜机已用数十年），并记住 Randall 铁律：**抗议针对“应用”而非“发明”** |
| **Moral Economy** (`CON-moral-economy`) | 汤普森（1971）：18 世纪粮食暴动中根植于家长制法权与公平价格共识的正当性框架 | 兰德尔（1995）/ 宾菲尔德（2004）：工业劳资习惯法、“技艺即财产”及依托 1663 特许状的“道德-经济政体” | 托米斯（1970）/ 罗伯茨（2017）：质疑其掩盖战争衰退主因或乡村非书面“粗糙文化”的高烈度暴力 | 引用“道德经济”时须指明其依托的具体成文法与习惯依据（1551–52 爱德华六世法、1563 伊丽莎白法令、1663 查理二世特许状），**切忌抽象道德化**或将有限经济目标误等同于温和手段 |
| **Neo-Luddism** (`CON-neo-luddism`) | 1990s 塞尔/格伦登宁：对工业技术社会生态后果的批判。Glendinning倡议集体行动及由使用者参与形成新技术。Jones从接受史上以“逆向构词”解释部分新卢德话语 | 1980s–2020s 诺布尔/穆勒：拒斥抽象反技术与原初主义，重返工作场所与劳动自主权的“当下时态”劳工卢德、“高科技卢德主义”与“政治减速主义” | 极端边缘个案（Ted Kaczynski / Unabomber）与自由主义屏幕节制派（Time Well Spent） | **严禁**将主流生态/劳工新卢德学术批判与个人恐怖暴力混为一谈；亦不可将 1990s 生态退隐方案与 Noble/Mueller 生产现场抗争混为一谈 |
| **Task-scapes & Makeshift Economy** (`CON-task-scape`) | 纳维卡斯（2011，引 Tim Ingold）：奔宁山区双重经济织工赖以谋生的半乡村农工空间网络（强调使用价值） | 罗伯茨（2017，引 King & Tomkins / James C. Scott）：诺丁汉乡村针织工在 84,475 英亩圈地与吝啬济贫下的“权宜生计收缩”与“地形阻力” | 传统城乡二分史学：将卢德框定为城市工业抗议、将 1830 斯温暴动框定为农业乡村抗议 | **排雷**：不可将 `Task-scapes` 误译或误读为浪漫化的田园风景；不可将“粗糙文化（Rough Culture）”按中产道德贬损为无根职业罪犯（Roberts 证伪 Thomis 后期罪犯接管论）；同时谨记 Navickas 引 Steve Poole 警示——纵火具多因性，切忌将私人报复一概强归为阶级抗议 |
| **Nottingham Trope & Eponym/Metonym** (`CON-luddism`) | 中部诺丁汉：依托 1663 皇家特许状自发生成的有机行业同名化词（eponym） | 西北兰开夏：新兴棉织工借用的外来转喻（metonym），配合投向保险代理与大厂主的“间接威胁” | 约克郡西区：1809 废法丧失成文法保护后，借壳诺丁汉法律权威的“诺丁汉修辞”（如 Y7 卢德衡平法庭） | **排雷**：切勿把威胁信中的“诺丁汉卢德法庭”字面误读为存在跨郡中央指挥部（Thomis 与 Binfield 均证伪全国委员会）；亦勿把信中“20,000 / 40,000 英雄”当作实测人数（实为修辞性数量威慑） |
| **Productivity Bandwagon** (`CON-technological-determinism`) | Acemoglu 与 Johnson 批评的命题：平均生产率提高会自行推升工资并带来共享繁荣 | 李嘉图（1821《论机器》）→ 阿西莫格鲁 & 约翰逊（2024）：工资由劳动边际产品价值决定，替代型自动化扩大平均与边际缺口（1806–1820 棉纺实际工资腰斩） | 新经济史乐观派（Clark 等）：1770–1833 年 Kelly 等以农业工资构造的估计按 Allen 或 Clark 价格平减分别增长 8% 或 13%，Feinstein 与 Clark 的全经济工资序列估计分别增长 21% 与 40% | **排雷**：使用早期工业革命工资数据时，必须同步标注 **名义工资序列、覆盖人群、价格平减指数与起止年**以及手织工延长工时导致的**小时工资跌幅大于周薪跌幅**；不可用 1850 年代后的长期反弹掩盖 1806–1820 跨代贫困 |
| **Class Composition & Decelerationism** (`CON-neo-luddism`) | 意大利工人主义与穆勒（2021）：区分资本分工决定的“技术构成”与工人斗争锻造的“政治构成”，将毁机视为克服分散的团结肌理 | 本雅明“紧急刹车”→ 穆勒“政治减速主义”：主动放缓资本“数字漩涡”对劳工的分解，保卫自主权并争取重组时间 | 中产“慢生活运动（slow lifestyle）”与左翼加速主义（FALC）/ 制度经济学定向创新派（Acemoglu & Johnson） | **排雷**：**严禁**将“政治减速主义”误读为中产阶级数字排毒、慢生活消费美学或反文明复古主义；在当代政策争论中须清晰并置 Mueller 的反资本主义减速路径与 Acemoglu/Johnson 的民主定向创新改良路径 |
| **Babbage Principle & Separation of Conception and Execution** (`CON-deskilling-labor-process`) | 查尔斯·巴贝奇（1832）→ 哈里·布雷弗曼（1974）：工场个别分工的核心不是亚当·斯密式效率，而是拆分工艺以按每道工序最低技能精准降价购劳；泰罗制三原则将构想（脑力规划）与执行（体力/文书操作）剥离 | 主流社会学与官方人口普查（涂尔干、爱德华兹 1930）：混淆社会分工与个别分工，凭“是否接触机器”把旧普通工重编为“半技能”，结合文凭通胀制造“平均技能持续升级”幻觉 | 后布雷弗曼劳动过程与技术史（布劳沃伊、诺布尔、阿西莫格鲁）：分别补入车间主观抵抗与同意制造、独立于降本的政治控制执念（GE 林恩厂/空军数控），或以“新任务创造”质疑单向去技能化 | **排雷**：**严禁**将“工场个别分工”等同于全社会“职业社会分工”；引用“构想与执行分离”时须记住 Braverman 明确声明——该规律同样适用于脑力与办公室白领工作自身的再拆分，且其著作仅分析“自在阶级”客观结构，不可误读为否认工人车间能动性 |
| **Repertoire of Contention (Parochial vs. Modular)** (`CON-machine-breaking`) | 查尔斯·蒂利（1995）：1758–1834 英国民众公开抗争在拿破仑战争财政棘轮与议会化驱动下，由 18 世纪“狭隘—分叉—特殊”直接行动转向 19 世纪“全国化—模块化—自主”公开会议与社团 | 早期现代化/前政治史观（早年蒂利及部分 Hobsbawm/Rudé 阐释者）：将毁机、粮暴视为终将被现代工会与政党取代的“原始/前政治”抗争阶段 | 空间微史与贫困史（纳维卡斯 2011 / 罗伯茨 2017）：揭示 Tilly 1828 年前东南报刊公开集会（≥10 人）样本遗漏 1812–1818 年且低估北方工业冲突与夜间隐蔽纵火/盗猎 | **排雷**：引用 Tilly 抗争剧目转型时，**必须注明 Tilly 本人在 1995 年《大不列颠的民众抗争》第 1 章已明确自我修正、抛弃“前政治/现代化”目的论标签**；同时严守其 8,088 起 CGs 报刊目录的时空边界，不可用其东南公开集会数据直接否定北方秘密或半乡村抗争密度 |
| **Present-Tense Luddism & Laissez-Innover** (`CON-neo-luddism`, `CON-technological-determinism`) | 大卫·诺布尔（1993/1995）：揭露 19 世纪政治经济学把 *laissez-innover*（自由创新）与 *laissez-faire* 并列并合流社会主义“技术解放论”，借过去（技术决定论）与未来（技术进步论）双杀“当下时态”；主张在生产现场实施暂停令、否决权与直接抗争 | 柯克帕特里克·塞尔（1995）：以生态新卢德主义整体拒斥工业主义与计算机“技术圈”，在反对技术中立论的同时滑向“需求由技术决定”的逆向技术决定论，倾向阿米什式社区退出 | 史蒂文·琼斯（2006）与加文·穆勒（2021）：Jones 将 1990s 新卢德视作中产消费“逆向构词”；Mueller 继承 Noble 并在数字平台时代将其推进为“高科技卢德技术”与“政治减速主义” | **排雷**：**严禁**将 Noble 的“当下时态卢德主义”混同于 Sale 式反文明原初主义或抽象反技术——Noble 明确断定“不存在抽象技术，只有具体场景的具体设备”，且警惕脱离当下车间实力的“以人为本的技术”方案沦为逃避政治对抗的学术幻想 |
