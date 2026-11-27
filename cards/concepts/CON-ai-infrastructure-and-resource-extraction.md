---
id: CON-ai-infrastructure-and-resource-extraction
type: concept
title: AI算力基础设施与资源外部性转嫁
names:
  en: AI Compute Infrastructure and Resource Externality Shifting
  aliases: ["AI基础设施榨取", "超算资源外部性", "AI算力政治经济学", "AI Megacampus", "Planetary Extraction of AI", "Compute Externality Shifting"]
dates:
  start_ns: "2012-01-01"
  end_ns: "2030-12-31"
coverage_status: multi-perspective
perspectives_present: ["sts-technopolitics", "neo-luddite-ecological", "marxist-labor-process", "weberian-institutional", "quantitative-cliometric", "contentious-politics"]
perspectives_missing: ["bourdieusian-field", "ethnographic-micro", "historical-comparative"]
related_debates: ["DEB-automation-productivity-bandwagon", "DEB-luddism-to-neo-luddism-continuity"]
updated_at: "2026-11-27"
---

## [T1] 60秒定性微摘要
揭示“云端”AI背后物理算力、电网容量、淡水、矿产与全球南方数据劳工的政治经济学概念：超大规模GPU园区将电力、水资源、碳排与心理创伤外部化给地方社区及电费用户，同时引发反榨取、去算力扩张与丰裕扩建等治理路线分歧。

## [T2] 核心脉络、时效关系边表与学术争鸣光谱

### 2.1 核心演化脉络 / 结构特征
- **祛魅“云端”与超算园区规模跃迁**：从 2012 年 AlexNet 至 2016 年 AlphaGo 训练算力暴增 `300,000` 倍（McQuillan 2022），进入生成式 AI 时代后，GPU 机柜功耗达常规芯片机柜 3 倍，单次 ChatGPT 查询能耗约普通 Google 搜索 10 倍（IEA，Google AI Overviews 约 30 倍）。单体设施规模由传统大型数据中心的 **150 MW**（年满载约当 12.2 万美国家庭）跃升至 **1,000–2,000 MW** 的 AI 超级园区（megacampus，单座年耗电约当 1.7–3.4 个旧金山县），乃至规划中耗资千亿美元、负荷 **5,000 MW** 的 Phase 5 / Stargate（Hao 2025）。
- **电力容量成本前置转嫁与化石能源回潮**：因区域电网电站与输电建设周期远慢于数据中心投产，超算负荷预期在容量市场中被前置社会化为普通用户电费涨幅。以覆盖 13 州及华盛顿特区的 **PJM** 电网为例，`2025/26` 交付年全系统对负荷总费用由 **`$2.2B` 跃至 `$14.7B`（`+568%`）**，RTO 出清单价由 **`$28.92` 飙至 `$269.92/MW-日`（`+833%`）**，`2026/27` 进一步升至 `$329.17/MW-日`；独立市场监测机构 Monitoring Analytics 的情景分析显示，对 2025/26 拍卖，计入既有及预测数据中心负荷使容量市场收入较无该负荷的反事实情景增加约 93.32 亿美元（相当于实际收入的 63.5%）；2026/27 同类反事实差额为 72.71 亿美元（较反事实收入增加 82.1%）；2025/26–2027/28 三场情景差额约 231 亿美元（两套分母不可互换或捏造为“60%–80%”区间）。部分电力供应方推迟煤电或气电退役，也有企业签约支持重启核电。现场化石供电引起诉讼，例如 NAACP 指控 xAI 在密西西比 Southaven 无证运行燃气轮机。
- **干旱区淡水挤压、碳排违约与“泡沫残渣”锁定**：在“更大模型、更多模型、更大用户群”三层扩张与反弹效应下，微软与 Google 于 2024 年环保报告中分别承认间接/总排放较基线大涨近 **+30%**（较 2020）与 **+48%**（较 2019）；爱荷华州 West Des Moines 微软中心在 GPT-4 训练期单月消耗 **1,150 万加仑（占当地水务供水 6%）**，智利 Cerrillos（申报方案估计 169 升/秒）、乌拉圭蒙得维的亚（日耗 200 万加仑）与美国亚利桑那州图森（*Project Blue*）相继爆发水权抵制行动。Bender & Hanna（2025）据此修正 Cory Doctorow（2023）关于泡沫破灭后“低残留”的相对乐观判断，警告即便资本退潮，延迟的减排窗口、被挤占的电网与历史墓地、搁浅资产以及创意行业零工化将留下沉重的“油腻残渣（grimy residue）”。
- **后台全球南方数据劳工双重盘剥**：规模竞赛令训练语料退化为无过滤“数据沼泽（data-swamps）”，迫使行业从“约束输入”转向依赖后置审核与 RLHF 的“控制输出”（Hao 2025），借委内瑞拉恶性通胀危机（一度占部分外包平台 75% 劳动力）与肯尼亚高失业危机（OpenAI–Sama PBJ1–PBJ4 合同，$1.46–$3.74/时，月审 15,000 条毒性文本）实施“灾难资本主义”式双重盘剥与心理创伤外化，与前端超算资源榨取共构同一供应链的两面。

### 2.2 时效关系摘要边表（Typed & Temporalized Edges）
| 关联节点 ID | 关系类型 | 有效时段 / 情境 | 一句话关系实质摘要（防 N+1 盲跳） | 核心依据/争鸣 |
| :--- | :--- | :--- | :--- | :--- |
| `EVT-2024-2026-us-data-center-backlash-and-moratoriums` | `material-trigger` | 2024-07 至 2026-10 | PJM 容量账单飙升与干旱区水电抢夺将算力物理外部性直接转化为跨党派选举议题与 49 州 833 个地方抗议团体 | `DEB-automation-productivity-bandwagon`, `CLM-pjm-dcw-2024-2026-capacity-cost-shift-and-project-blockages`, `CLM-dsa-ej-2025-2026-public-power-xai-turbinelawsuit-and-labor-split` |
| `CAS-2025-2026-southaven-xai-turbines-and-tucson-project-blue` | `spatial-manifestation` | 2025–2026 | 在密西西比燃气轮机、图森沙漠再生水与路易维尔化工污染区具体展现超算资源外化与社区制度反制 | `DEB-luddism-to-neo-luddism-continuity`, `CLM-dsa-ej-2025-2026-public-power-xai-turbinelawsuit-and-labor-split`, `CLM-hao-2025-hyperscale-compute-water-and-energy-extraction` |
| `POL-2025-2026-us-ai-moratorium-and-ratepayer-acts` | `governance-contestation` | 2025–2026 | 围绕全国新建暂停、州级功率许可门槛、搁浅资产保险池与“受益者付费”电价隔离展开联邦—州制度博弈 | `DEB-luddism-to-neo-luddism-continuity`, `CLM-us-2025-2026-dual-ai-moratoriums-and-state-preemption`, `CLM-klein-thompson-2025-clean-energy-buildout-and-ai-data-center-imperative` |
| `CAS-2022-2024-nairobi-ai-data-labor-and-moderation` | `labor-extraction-twin` | 2021–2024 | 前端百亿美元 GPU 园区水电碳排榨取与后台全球南方低薪毒性标注/RLHF 共同支撑生成式 AI 的“帝国规模”范式 | `DEB-automation-productivity-bandwagon`, `CLM-hao-2025-imperial-scale-and-global-south-data-labor`, `CLM-crawford-2021-materiality-extraction-and-hidden-ai-labor` |
| `CON-algorithmic-management` | `infrastructural-substrate` | 2012–2030 | 私有云计算与超大规模算力园区既为平台算法监控与派单提供物质底座，又以资本算力壁垒固化垄断权力 | `DEB-automation-productivity-bandwagon`, `CLM-mcquillan-2022-statistical-violence-austerity-and-decomputing`, `CLM-crawford-2021-materiality-extraction-and-hidden-ai-labor` |
| `CON-technological-determinism` | `ideological-cover` | 2019–2030 | “规模定律必然性”及末日派与助推派共享的 TESCREAL 炒作话语系统性遮蔽了超算扩张的政治选择与气候生态透支 | `DEB-automation-productivity-bandwagon`, `CLM-bender-hanna-2025-ai-hype-doomerism-and-resource-drain`, `CLM-narayanan-kapoor-2024-existential-risk-distraction-vs-institutional-regulation` |
| `CON-neo-luddism` | `ecological-frontier` | 2021–2030 | 将当代新卢德抗争从车间算法与职场护栏拓展至水电生态红线、公有电力与“去算力扩张”的物质基础设施战线 | `DEB-luddism-to-neo-luddism-continuity`, `CLM-mcquillan-2022-workers-and-peoples-councils-vs-ai-ethics`, `CLM-mueller-2021-high-tech-luddism-and-decelerationist-politics` |

### 2.3 学术争鸣光谱（Academic / Historiographical Spectrum）
- **经验共识**：生成式 AI 高度依赖物理算力、电网容量、冷却淡水、矿产开采与后台数据劳动；在电网扩容滞后与强制披露缺失条件下，超算扩张已造成区域电价转嫁、企业碳排违约与干旱区水权冲突。
- **五大理论与政策流派分歧**（详参 `DEB-automation-productivity-bandwagon`、`DEB-luddism-to-neo-luddism-continuity`）：
  1. **行星榨取与反“帝国规模”批判派（Crawford 2021, Hao 2025, Bender & Hanna 2025）**：主张“超大规模”并非技术刚性规律而是垄断资本的权力公式；揭示资源、数据与全球南方劳工的三重榨取，拆穿末日派/助推派共享的 TESCREAL 炒作遮蔽真实气候灾难，警示泡沫破灭后的基建“油腻残渣”锁定；提倡小规模社区主权模型（如新西兰毛利 Te Hiku Media 2 块 GPU 实践）、零信任监管红线与战略拒斥（参见 `CLM-crawford-2021-materiality-extraction-and-hidden-ai-labor`、`CLM-hao-2025-hyperscale-compute-water-and-energy-extraction`、`CLM-bender-hanna-2025-ai-hype-doomerism-and-resource-drain`）。
  2. **反法西斯“去算力扩张（回收抢救再利用）”与工人/人民委员会派（McQuillan 2022）**：将 AI 视作与新自由主义紧缩、科层“无思”及现代种族科学共振的装置，既批判数据中心水耗与向油气业推销寻油算法，又反驳左翼征用巨型算力的“全自动奢侈共产主义”设想；主张放弃巨型服务器农场扩张、转向既有算力的**“回收、抢救与再利用（recycling, salvaging and repurposing）”**，以直接民主的工人/人民委员会、公地化与伊利奇“愉悦工具”替代改良式伦理与公民陪审团（参见 `CLM-mcquillan-2022-statistical-violence-austerity-and-decomputing`、`CLM-mcquillan-2022-workers-and-peoples-councils-vs-ai-ethics`）。
  3. **美国进步派全国暂停与 DSA 公有电力派（Sanders–AOC S.4214, Food & Water Watch, DSA）**：将新建数据中心锁定为钳制科技寡头的制度节点，主张在安全审批、防失业、零涨电费、工会岗与社区否决权成法前实施全国暂停，并在地方将反超算动员升维为接管私营电企的公有电力运动（参见 `CLM-us-2025-2026-dual-ai-moratoriums-and-state-preemption`、`CLM-dsa-ej-2025-2026-public-power-xai-turbinelawsuit-and-labor-split`）。
  4. **“丰裕议程（Abundance）”亲建设与去否决点派（Klein & Thompson 2025）**：批驳去增长路线在选举政治中会助长右翼能源民粹，并诊断 1970 年代“对抗式法制主义”与“什锦百吉饼自由主义”制造出阻滞 **95%** 风光储并网队列的百万否决点；虽承认缺乏供给增长时数据中心会推高居民电价，但反对禁建或放任算力外流中东，主张打通审批瓶颈、在本土大规模扩建廉价绿电与算力（其盲区在于直采 Aschenbrenner 超级智能安全化前提，且未解决电站慢建与超算快投的短期成本转嫁缺口；参见 `CLM-klein-thompson-2025-abundance-agenda-and-veto-points-critique`、`CLM-klein-thompson-2025-clean-energy-buildout-and-ai-data-center-imperative`）。
  5. **行业集体谈判分化与渐进制度规制派（NABTU vs NNU/AAUP/WGA, Narayanan & Kapoor 2024）**：劳工阵营出现部门利益分化——建筑工会 NABTU 凭与 OpenAI/BlackRock/Meta 的项目劳工协议（PLA）支持高标准基建就业，而护理/高教/创意工会聚焦暂停令与职场护栏；Narayanan & Kapoor（2024）则反对对大模型训练设全局算力监控或国家发牌照（警惕头部企业借监管俘获封杀开源与竞品），主张精准区分预测型“蛇油”与有效工具，强化既有垂直监管机构（FTC、CFPB、NLRB、州公用事业委员会）的独立经费执法与劳工安全网（参见 `CLM-narayanan-kapoor-2024-existential-risk-distraction-vs-institutional-regulation`、`CLM-narayanan-kapoor-2024-predictive-ai-snake-oil-vs-generative-ai`、`CLM-dsa-ej-2025-2026-public-power-xai-turbinelawsuit-and-labor-split`）。

## [T3] 深度考证、田野/档案细节与原文引证库
1. **核心算力、容量成本、水耗与碳排分母核查表（严禁跨口径混拼）**：
   | 维度 / 指标 | 核心数值 | 统计分母与来源等级 | 严禁混用与局限边界 |
   | :--- | :--- | :--- | :--- |
   | **PJM 容量拍卖总费用**（2025/26） | `$2.2B` → **`$14.7B`**（6.68 倍，**`+568%`**） | PJM 2025/26 BRA 官方报告（`S级`），全系统对负荷总费用 | 不可贴上“+800%”标签；PJM 官员同时列举电厂退役、负荷上升与新市场规则 |
   | **PJM RTO 资源出清单价** | `$28.92` → **`$269.92/MW-日`**（9.33 倍，**`+833%`**）；2026/27 达 **`$329.17`** | PJM 官方报告 & IEEFA（`S级`），受约束 BGE 区 $466.35、Dominion 区 $444.26 | 容量市场为“可调用容量”付费，非按实际千瓦时电价 |
   | **Monitoring Analytics 反事实估算** | 对 2025/26 拍卖，计入既有及预测数据中心负荷使容量市场收入较无该负荷的反事实情景增加约 93.32 亿美元（相当于实际收入的 63.5%）；2026/27 同类反事实差额为 72.71 亿美元（较反事实收入增加 82.1%）；2025/26–2027/28 三场情景差额约 231 亿美元 | 监测机构容量拍卖情景 88 与情景 4 | 两个百分数的分母分别为实际拍卖收入和反事实拍卖收入 |
   | **Data Center Watch 受阻/延期项目** | 2025 全年约 **`$1,560 亿`**；2026 Q1 至少 75 项、约 **`$1,300 亿`**，地方反对组织由 396 增至 **49 州 833 个** | 私人追踪项目 Q1 2026 报告（`B级`） | 含“延期（delayed）”项目宣布资本额，跨季严禁累加（Q2 680 亿未核原文） |
   | **超算园区与模型能耗** | 传统 150 MW ≈ 12.2 万户；超级园区 **1,000–2,000 MW** ≈ 1.7–3.4 个旧金山；Phase 5 规划 **5,000 MW**；BLOOM 176B 训排碳 **50 吨**；微软碳排 **`+30%`**、Google **`+48%`** | Hao（2025, `B级`）、Bender & Hanna（2025, `A级`）及 2024 企业环保报告 | 科技巨头拒公开商业大模型精确总能耗，多项 2030/2034 全球总量属情景预测 |
   | **干旱区淡水与全球预测** | 爱荷华 GPT-4 单月 **1,150 万加仑（6%）**；智利 Cerrillos 环评申报拟用 **169 升/秒**；乌拉圭日耗 **200 万加仑**；2027 全球 AI 年耗水预测 **1.1–1.7 万亿加仑** | Hao（2025, `B级`）引 AP、SEA 环评与 Li et al.（2023 arXiv 预印本） | Li et al. 2023 属未同行评议预印本；Hao 的 Cerrillos 逾千倍比较缺居民年用水分母；FWW 3,000 万户与 2,800 万户系两套情景推算 |
   | **全球南方数据劳工** | 委内瑞拉一度占部分标注平台 **75%**；OpenAI–Sama PBJ1–PBJ4 四合同 **$23 万**、平均时薪 **$1.46–$3.74**、质检定额 **15,000 条/月** | Hao（2025, `B级`）引 Schmidt 2019、Posada 2022 与合同/访谈 | 涉事外包商与 OpenAI 否认系统失职；个案叙事非全球 RLHF 行业普查 |
2. **关键原典直引库**：
   - Karen Hao（2025, `Ch. 12`, `ch17_chapter_12.md#L35`）：
     > "“Digital” technologies do not just exist digitally. The “cloud” does not in fact take the ethereal form its name invokes. To train and serve up AI models requires tangible, physical data centers. And to train and run the kinds of generative AI models that OpenAI pioneered requires more and larger data centers than ever before."
   - Emily M. Bender & Alex Hanna（2025, `Ch. 6`, `ch08_chapter_6_i_m_sorry_dave_i_m_afraid_i_ca.md#L687-L691`）：
     > "These companies have already admitted that they are dramatically missing their climate pledges because of generative AI. Microsoft sheepishly said their indirect emissions grew by nearly 30 percent compared to their 2020 baseline, while Google’s grew by a whopping 48 percent compared to 2019."
   - Dan McQuillan（2022, `Ch. 7`, `ch12_7.md#L125`；注：正文以反巨型服务器农场与回收复用表述，未使用“decomputing”单词）：
     > "One thing we can say with some certainty is that our new apparatus is unlikely to be architectured in the form of giant server farms. The exponential scaling of computing power is complicit with the economic ideology of unconstrained growth. Perhaps we already have all the computing that we need, and the future is more about recycling, salvaging and repurposing."
   - Ezra Klein & Derek Thompson（2025, `Ch. 5`, `ch07_5_deploy.md#L299, #L301-L302`）：
     > "As new data centers demand more energy, electricity prices would rise for consumers, in the absence of supply growth. ... An abundance of cheap and clean electricity would provide broad benefits, even if AI didn’t pan out. Abundant energy would reduce electricity bills for households."
   - Arvind Narayanan & Sayash Kapoor（2024, `Ch. 8`, `ch11_chapter_8_where_do_we_go_from_here.md#L155`）：
     > "The goal should not be to abandon regulation but to make it more responsive, flexible, and informed. One way to do that is to increase funding for regulatory agencies in step with the speed of AI innovation, so that regulators have the resources to adequately counter tech companies."
3. **本卡全量论断挂载索引**：`CLM-pjm-dcw-2024-2026-capacity-cost-shift-and-project-blockages`, `CLM-us-2025-2026-dual-ai-moratoriums-and-state-preemption`, `CLM-dsa-ej-2025-2026-public-power-xai-turbinelawsuit-and-labor-split`, `CLM-hao-2025-hyperscale-compute-water-and-energy-extraction`, `CLM-hao-2025-imperial-scale-and-global-south-data-labor`, `CLM-bender-hanna-2025-ai-hype-doomerism-and-resource-drain`, `CLM-bender-hanna-2025-workplace-deskilling-and-refusal-playbook`, `CLM-mcquillan-2022-statistical-violence-austerity-and-decomputing`, `CLM-mcquillan-2022-workers-and-peoples-councils-vs-ai-ethics`, `CLM-narayanan-kapoor-2024-existential-risk-distraction-vs-institutional-regulation`, `CLM-narayanan-kapoor-2024-predictive-ai-snake-oil-vs-generative-ai`, `CLM-klein-thompson-2025-abundance-agenda-and-veto-points-critique`, `CLM-klein-thompson-2025-clean-energy-buildout-and-ai-data-center-imperative`, `CLM-crawford-2021-materiality-extraction-and-hidden-ai-labor`, `CLM-mueller-2021-high-tech-luddism-and-decelerationist-politics`, `CLM-doctorow-2025-ai-bubble-vs-labor-discipline-myth`, `CLM-acemoglu-2024-hulten-theorem-modest-ai-tfp-gains`。
