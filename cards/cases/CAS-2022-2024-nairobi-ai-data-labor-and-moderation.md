---
id: CAS-2022-2024-nairobi-ai-data-labor-and-moderation
type: case
title: 2022–2024年内罗毕AI数据标注与内容审核劳工抗争案
names:
  en: Nairobi AI Data Labelling and Content Moderation Labour Disputes (2022–2024)
  aliases: ["内罗毕数据劳工", "OpenAI–Sama 标注案", "Meta–Sama 审核员诉讼", "Kenyan content moderators case", "非洲内容审核员工会"]
dates:
  start_ns: "2021-11-01"
  end_ns: "2024-09-20"
coverage_status: multi-perspective
perspectives_present: ["marxist-labor-process", "sts-technopolitics", "contentious-politics", "weberian-institutional", "ethnographic-micro", "historical-comparative"]
perspectives_missing: ["quantitative-cliometric"]
related_debates: ["DEB-automation-productivity-bandwagon", "DEB-luddism-to-neo-luddism-continuity"]
updated_at: "2026-12-01"
---

## [T1] 60秒定性微摘要
内罗毕两组相互独立的外包劳工事件：一是OpenAI经Sama外包的毒性文本标注，工人时薪约1.32–2美元；二是Meta经Sama审核员的解雇诉讼与组建工会。两案人数与工资不可合并计算。

## [T2] 核心脉络、时效关系边表与学术争鸣光谱

### 2.1 核心演化脉络 / 结构特征
- **事件①：OpenAI–Sama 毒性文本标注（2021-11 至 2022-03）**：据 TIME（2023-01-18，Perrigo），约三十余名工人分三队为 ChatGPT 毒性检测器标注文本；TIME 按工资单及三名雇员对工资的陈述估算，税后实得约每小时 1.32–2 美元，Sama 发言人给出 1.46–3.74 美元口径；OpenAI 付给 Sama 的公司间项目价为每小时 12.50 美元（Sama 称其中含基础设施与多层工资）。TIME 记三份合同合计约 200,000 美元；Karen Hao（2025）据合同副本核对为 4 份合同（代号 PBJ1–PBJ4）总额 230,000 美元，Sama 于 2022 年 3 月提前终止且未获全额支付（`hao_2025_empire_of_ai/ch14_chapter_9.md#L158-L161`、`ch35#L26-L27, L52-L55`）。
- **事件②：Meta–Sama/Majorel 内容审核诉讼与组织（2023–2024）**：据 Foxglove 诉讼日志，2023-05-15 的日志报道，约两周前逾 150 名来自多平台的审核员开会，并决议组建非洲首个内容审核员工会（同页诉讼人数为 185）；Foxglove 于 2023-06-06 转述法官 Byram Ongaya 此前周五的中间裁定，称该裁定认定 Facebook 为“真正雇主”（原告写作 184）；2024-09-20 上诉法院确认 185 人非法解雇案及 Daniel Motaung 个人案可在肯尼亚审理。已读页面仅涉管辖权，无赔偿金额与工会注册号。
- **事件③（关联延伸）：Scale AI / Remotasks 远程 RLHF 劳动与 2024-03 整国封禁**：据 Karen Hao（2025）2023 年 5 月内罗毕田野，ChatGPT 发布后 Scale AI 借 Remotasks 在内罗毕贫民窟以纯远程计件招募英语工人撰写提示词与范例（代号 Flamingo/Crab/Ostrich），至 2024 年 3 月却以“防作弊”（含工人用 ChatGPT 提效）及转向美国博士级 Outlier 平台（最高 40 美元/小时）为由将肯尼亚划为 Group 5 黑名单整国封禁（`ch14#L234-L275`）。该群体与事件①②的人数与薪酬口径同样严格隔离。
- **结构共性（仅在机制层面）**：各组案例都处在多层外包链末端，工作内容是为自动化系统清理训练数据或替系统兜底，属于 Gray & Suri 所称“自动化最后一英里”的人工缺口；但事件性质（标注合同 vs 雇佣与管辖权诉讼 vs 远程众包封禁）、人群与数字口径完全不同。

### 2.2 时效关系摘要边表（Typed & Temporalized Edges）
| 关联节点 ID | 关系类型 | 有效时段 / 情境 | 一句话关系实质摘要（防 N+1 盲跳） | 核心依据/争鸣 |
| :--- | :--- | :--- | :--- | :--- |
| `CON-algorithmic-management` | `outsourced-extension` | 2021-11 至 2024-09 | 平台经 BPO 层层转包管理标注与审核，定额、质检与保密协议替代直接雇佣关系中的问责 | `DEB-automation-productivity-bandwagon`, `CLM-roberts-2019-commercial-content-moderation-hidden-labor`, `CLM-gray-suri-2019-automation-last-mile-and-ghost-work` |
| `CON-deskilling-labor-process` | `microtask-fragmentation` | 2021–2024 | 毒性文本标注按段分配并设班次定额，基层月基本工资另加奖金和达标佣金。所引材料未给出按段支付的单价或 Meta 审核员的计酬结构 | `DEB-automation-productivity-bandwagon`, `CLM-jones-2021-fauxtomation-and-microwork-underclass`, `CLM-crawford-2021-materiality-extraction-and-hidden-ai-labor` |
| `CON-ai-infrastructure-and-resource-extraction` | `global-south-labor-pillar` | 2021–2024 | 内罗毕毒性标注与 RLHF 外包构成“AI 帝国”全球南方榨取链的人力底座，与拉美水电矿产榨取及委内瑞拉/北非危机套利同构 | `DEB-automation-productivity-bandwagon`, `CLM-hao-2025-imperial-scale-and-global-south-data-labor`, `CLM-crawford-2021-materiality-extraction-and-hidden-ai-labor` |
| `THE-babbage-principle` | `contemporary-application` | 2021–2022 标注合同 | 标注员与质检员的报酬区间显示项目内岗位分层；12.50 美元公司间价包含多项成本，与 1.32–2 美元实得使用不同口径 | `DEB-automation-productivity-bandwagon`, `CLM-babbage-1832-babbage-principle-skill-cheapening`, `CLM-braverman-1974-babbage-principle-and-labor-cheapening` |
| `THE-task-displacement-and-reinstatement` | `low-quality-reinstatement` | 2021–2024 | AI 部署生成了标注与审核等新任务，但新任务低薪、隐蔽且伴随心理伤害，复归效应的就业质量须另行评估 | `DEB-automation-productivity-bandwagon`, `CLM-gray-suri-2019-automation-last-mile-and-ghost-work`, `CLM-acemoglu-restrepo-2019-task-content-displacement-vs-reinstatement` |
| `POL-2024-eu-platform-work-directive` | `jurisdictional-boundary` | 2024-10 起 | 欧盟指令针对在欧盟境内履行的平台工作，肯尼亚外包审核与标注主要依赖本国劳动法院与诉讼，二者不可互相替代 | `DEB-luddism-to-neo-luddism-continuity`, `CLM-eu-2024-human-oversight-and-automated-dismissal-ban` |
| `EVT-1811-1816-luddite-risings` | `historical-piecework-comparison` | 1811–1816 对照 2021–2024 | 琼斯与郝将内罗毕外包标注定额与前工厂外包计件制（putting-out）及殖民劳工套利对勘，但在组织形式上内罗毕工人采取劳动法院诉讼与参与式工人调查而非毁机 | `DEB-luddism-to-neo-luddism-continuity`, `CLM-jones-2021-algorithmic-piecework-and-luddite-parallels`, `CLM-hao-2025-imperial-scale-and-global-south-data-labor` |
| `CON-neo-luddism` | `label-boundary` | 2023–2024 | 工人采取诉讼、工会与数据请求，并未毁坏设备；将其称为卢德分子属话语挪用，须在命名上保持克制 | `DEB-luddism-to-neo-luddism-continuity`, `CLM-roberts-2019-global-outsourcing-and-psychological-toll`, `CLM-woodcock-2021-platform-strikes-and-algorithmic-resistance` |
| `ORG-tech-worker-coalition-and-unions` | `african-content-moderators-union` | 2023-05 至 2025 | 150余名内罗毕Sama与Majorel前审核员组建非洲内容审核员工会并在肯尼亚就业与劳动关系法院起诉Meta与外包商非法解雇 | `CLM-ca-ab701-cait-nairobi-india-2022-2025-warehouse-quotas-tech-actions-and-global-south-supply-chain` |
| `CON-accountability-sink-and-moral-crumple-zone` | `bpo-liability-shield` | 2022–2024 | 硅谷大模型与社交平台通过内罗毕BPO转包合同与严苛保密协议，将心理创伤与劳工诉讼责任转嫁给第三方外包缓冲层 | `CLM-ca-ab701-cait-nairobi-india-2022-2025-warehouse-quotas-tech-actions-and-global-south-supply-chain` |
| `CON-creative-labor-residuals-and-digital-replicas` | `supply-chain-polar-opposite` | 2022–2026 | 北美演职员通过工会罢工赢得数字复刻同意权与残值分红，而同处生成式AI供应链底端的内罗毕数据标注员却被排除在版权与集体合同保护之外 | `CLM-ca-ab701-cait-nairobi-india-2022-2025-warehouse-quotas-tech-actions-and-global-south-supply-chain`, `DEB-creative-labor-ai-and-collective-bargaining` |
| `CAS-2024-2026-ai-hr-hiring-arms-race-and-perf-surveillance` | `shared-algorithmic-kpi-surveillance` | 2022–2026 | 内罗毕BPO标注车间的逐秒屏幕监控与错误率淘汰定额，与欧美科技企业内部推行的AI绩效评分及桌面轨迹采集构成南北同构的算法泰勒制 | `CLM-ajunwa-2023-workplace-bossware-and-worker-data-expropriation`, `CLM-roberts-2019-commercial-content-moderation-hidden-labor` |
| `CON-vibe-coding-and-agentic-verification-tax` | `upstream-rlhf-verification-subsidy` | 2022–2026 | 前沿编码与对话大模型之所以能呈现“流畅自动化”表象，底层依赖内罗毕等全球南方数据工人在高创伤与低时薪（$1.32–$2/hr）下承担的RLHF人工清洗与安全校验 | `CLM-hao-2025-imperial-scale-and-global-south-data-labor`, `CLM-gray-suri-2019-automation-last-mile-and-ghost-work` |
| `CON-ai-sop-and-prompt-taylorism` | `annotation-rubric-standardization` | 2021–2024 | 标注员必须严格遵照数百页不断变更的分类SOP与提示词清洗规则按段计件，将人类认知判断彻底拆解为标准化微任务流水线 | `CLM-jones-2021-fauxtomation-and-microwork-underclass`, `CLM-huws-2014-cybertariat-and-digital-taylorism` |
| `THE-social-shaping-of-technology` | `biometric-and-training-consent-asymmetry` | 2022–2026 好莱坞指纹虹膜锁与全球南方无保护RLHF反差 | 2026年SAG-AFTRA协议严格锁死指纹掌纹虹膜数据并要求商业GAI训练授权通知，反衬出内罗毕外包标注员在塑造大模型安全对齐时所处的制度保护真空 | `DEB-luddism-to-neo-luddism-continuity`, `CLM-sagaftra-2026-ai-explainer-biometric-lock-minor-nude-aging-ban-significant-additional-value-and-training-notice`, `CLM-hao-2025-imperial-scale-and-global-south-data-labor` |

### 2.3 学术争鸣光谱（Academic / Historiographical Spectrum）
- **经验共识**：生成式 AI 与社交平台依赖全球南方外包工人从事标注与审核；内罗毕是 Sama 等 BPO 的重要节点；两组事件均经调查报道或诉讼进入公共视野。
- **主要解释分歧**（详参 `DEB-automation-productivity-bandwagon`、`DEB-luddism-to-neo-luddism-continuity`）：
  - **[隐形劳动与榨取论 / Crawford 2021、Roberts 2019、Gray & Suri 2019]**：AI 是依托隐藏人工与资源榨取的产业；商业内容审核被“设计为隐形”，外包链与保密协议转嫁心理创伤成本；“最后一英里”不断生成新的人工缺口（参见 `CLM-crawford-2021-materiality-extraction-and-hidden-ai-labor`、`CLM-roberts-2019-global-outsourcing-and-psychological-toll`、`CLM-gray-suri-2019-automation-last-mile-and-ghost-work`）。
  - **[微任务计件与劳动过程论 / Jones 2021、Woodcock]**：平台复辟计件制与评分规训，构成剩余人口参与 AI 生产的结构；阶级构成分析提示组织形态从个体抗议向跨平台工会演化（参见 `CLM-jones-2021-algorithmic-piecework-and-luddite-parallels`、`CLM-woodcock-2021-digital-workerism-and-class-composition`）。
  - **[民族志微观田野与参与式工人调查 / Hao 2025、DAIR Data Workers' Inquiry 2024–2025]**：超越抽象供应链统计，深入内罗毕 Pipeline 与 Utawala 社区追踪标注质检员（Mophat Okinyi）的家庭解体、心理医疗成本鸿沟，以及 Remotasks 贫民窟女工（Winnie）日均 20–22 小时抢单与被整国清退的日常微观经验（参见 `CLM-hao-2025-imperial-scale-and-global-south-data-labor`）；DAIR（Milagros Miceli、Adio Adet-Dinika）则接续马克思 1880 年工人调查传统，以“工人作为社区研究者（WIRM）”重夺对隐形劳动的认识权威（`sources/web-archive/radical-tech-and-labor-archives/dair_data_workers_inquiry.md`）。
  - **[历史比较与殖民/帝国视角 / Hao 2025、Jones 2021、Rest of World 2025]**：将内罗毕数据外包置于两个长时段坐标系中——（1）横向跨国“灾难资本主义”剧本：从 2016–2019 委内瑞拉恶性通胀危机（一度占部分外包平台 75% 劳动力）复制到北非与肯尼亚英语劳工池，构成跨洲际低薪套利（`hao_2025/ch14#L55-L135, L234-L270`）；（2）纵向历史连续性：与 18–19 世纪外包计件制（putting-out）、殖民地原料/人力榨取及“土耳其行棋傀儡（Mechanical Turk）”伪自动化谱系形成结构呼应，同时凸显当代“合同不可见圈（circle of invisibility）”对雇主责任的法律隔离（`CLM-jones-2021-algorithmic-piecework-and-luddite-parallels`、`restofworld_2025_african-ai-labor-supply-chain.md#L23, L41`）。
  - **[制度规制视角]**：Foxglove 一系的进展落在管辖权与雇主认定上；欧盟 2024 指令示范了人工监督与雇佣推定，但地域适用范围有限（参见 `CLM-eu-2024-platform-directive-algorithmic-prohibitions`）。
  - **[信源与计量边界]**：TIME、Foxglove 与 Karen Hao（2025）均为 `B级`；Foxglove 是诉讼支持方日志，判决书 PDF 未打开，相关句子的主语只能是“Foxglove 转述”；库内虽有 ILO 2023 全球 189 国暴露估算（`CLM-ilo-2023-clerical-gender-and-income-country-asymmetry`）与 `DATA-01` 表 11 微工基准，但缺乏针对内罗毕 BPO/标注行业的独立工资与工伤计量面板，故 `quantitative-cliometric` 仍保留于待补视角。

## [T3] 深度考证、田野/档案细节与原文引证库
1. **分母隔离表（严禁跨行焊接）**：
   | 事件 | 来源 | 人数口径 | 工资/价格口径 | 定额口径 | 不可外推之处 |
   | :--- | :--- | :--- | :--- | :--- | :--- |
   | ① OpenAI–Sama 标注 | TIME 2023-01-18 / Hao 2025 Ch. 9 | 约三十余名工人、三队 | TIME：税后实得 1.32–2 美元/时、公司间价 12.50 美元/时、基层月薪 21,000 先令+奖金；Sama/Hao：均薪 1.46–3.74 美元/时；Hao 核合同 PBJ1–PBJ4 合计 23 万美元（未全付） | TIME：工人称每 9 小时 150–250 段，Sama 称 70 段；Hao：质检员 Mophat Okinyi 合同定额每月 15,000 条性内容 | 不得把 1.32 美元套用于 Meta 审核员；PTSD 比率报道未给出 |
   | ② Meta–Sama 审核诉讼 | Foxglove 2023-05-15 / 2023-06-06 / 2024-09-23 | 峰会逾 150 人；原告 184 或 185（保持原页数字） | 已读页面无工资面板 | 无 | 不得与①人数相加；管辖权裁定不等于实体胜诉或赔偿 |
   | ③ Scale AI / Remotasks 远程 RLHF | Hao 2025 Ch. 9（2023-05 内罗毕田野） | 访谈 3 名 Remotasks 工人住宅及 2 名工人地址；2024-03 整国封禁 | 单任务 `<1` 至 `4–5` 美元（每单 1–1.5 小时）；对比美国 Outlier 博士级最高 40 美元/时 | 远程计件无固定班次，女工 Winnie 曾日工 20–22 小时 | 个案深描非肯尼亚 Remotasks 总人数或均薪普查 |
   | 供应链地图 | Rest of World 2025-04-21 | 39 个非洲国家（国家数，非人数）；4 家设在非洲的外包公司 | 无 | 无 | 不提供原告人数或各国工资分布 |
2. **民族志微观田野细节与原文直引（Hao 2025 `ch14_chapter_9.md` & DAIR `dair_data_workers_inquiry.md`）**：
   - **内罗毕劳动池背景与心理治疗门槛**：肯尼亚青年（雇主联合会口径 15–34 岁）失业率达 **67%**，世界银行（2021 年数据，2022 报告）估算逾四分之一人口日生活费不足 **2.15 美元**（`ch14#L140-L141`, `ch35#L147-L154`）。Sama 性内容组质检员 Mophat Okinyi 合同定额每月审阅 **15,000 条**文本（含暗网抓取与 OpenAI 大模型合成生成的儿童性虐待与自残场景），因公司团体辅导难以启齿且工人害怕暴露脆弱遭替代，转寻私人心理诊疗时初诊即需 1,500 先令（约 13 美元）、全疗程需 **30,000 先令（约 250 美元，相当于整月薪资）**而无力承担，最终出现失眠抑郁与婚姻破裂；其兄 Albert 辞教职照料他并转作自由撰稿人，却在 2022 年 11 月 ChatGPT 上线后迅速失去写作订单（`ch14#L146-L173`）。
   - **律师 Mercy Mutemi 对双重盘剥的定性**（`hao_2025_empire_of_ai/ch14_chapter_9.md#L178`）：
     > "Mercy Mutemi, a lawyer who represented Okinyi and his fellow workers in a fight to pass better digital labor protections in Kenya, told me the result is that workers are squeezed twice—once each to pad the profit margins of the middleman and the AI company."
   - **空间组织演化与远程原子化**：Hao 记录 Scale AI 疫情后关闭肯尼亚实体办公与培训点、转为纯远程招聘与受管 Discord 频道，相比拥有实体办公室的 Sama 工人，住在铁皮屋贫民窟、靠手机按分钟充流量的 Remotasks 工人（如 Oliver、Winnie）更难横向联结；2024 年 3 月 Scale 将肯尼亚、尼日利亚与巴基斯坦降级为 Group 5 黑名单清退时，邮件仅冷漠写明 *"We are discontinuing operations in your current location. You have been off-boarded from your current project."*（`ch14#L236-L275`）。
   - **参与式工人调查与反制实践**：DAIR *Data Workers' Inquiry*（跨五大洲九国，点名肯尼亚 Sama、CloudFactory、Remotasks 场景）采用“工人调查作为研究方法（WIRM）”，由 Mophat Okinyi、Richard Mathenge、Kauna Malgwi 等工人自主开展调查并赴欧洲议会作证（2024-02-22）；研究主持 Milagros Miceli 强调 *"research was a form of collective thinking and organizing, not extraction"*（`sources/web-archive/radical-tech-and-labor-archives/dair_data_workers_inquiry.md#L18-L30`）。同期，CloudFactory 创始人 Mark Sears 证实坚持 Fairwork 活命工资标准的合规范式在低价外包竞底中不断流失客户给 Scale AI（`hao_2025/ch14#L131-L133`）。
3. **历史比较与宏观南北不对称坐标**：
   - **跨国“不可见圈”与责任隔离**：Rest of World（2025-04-21）引述社会学家 Antonio Casilli 所称 *a circle of invisibility* 及 DAIR 研究员 Adio Dinika 的机制判断：多层外包合同与保密协议使工资盗窃、不安全条件与心理伤害曝光时被追责的是中介而非最终获益的科技巨头；尼日利亚前 Sama 审核员 Kauna Malgwi 与肯尼亚 Techworkers Community Africa 共同发起人 Richard Mathenge 尝试援引欧洲及肯尼亚数据保护法调取个人数据，仅获残缺材料（`restofworld_2025_african-ai-labor-supply-chain.md#L23, L35-L41`）。
   - **全球南北任务暴露宏观参照（不替代内罗毕工资回归）**：ILO Working Paper 96（Gmyrek, Berg & Bescond 2023，189 国模型估算）显示，高收入国家高自动化潜力就业占比达 **5.5%**，而低收入国家仅 **0.4%**（相差近 14 倍），同时 2022 年全球仍有约 27 亿人未联网、发展中国家 49% 注册企业遭遇停电，使低收入国家难以兑现增强红利，反而经由呼叫中心与 RLHF 微任务承接全球 AI 产业链底端的高压、低保障岗位（`CLM-ilo-2023-clerical-gender-and-income-country-asymmetry`、`RN-ilo-2023-wp96-generative-ai-and-jobs.md#L68-L81`）。
4. **事件①②原有档案细节补充**：
   - 事件①（`sources/web-archive/neo-luddism-and-sts-archives/time_2023_openai-sama-kenya-labelers.md`）：内罗毕接待员当时最低工资每小时 1.52 美元，是该报道的对照基准而非全国工资分布；九小时班达全部指标为 1.44 美元，质检全部达标可到 2 美元。OpenAI 确认 Sama 参与毒性检测器与数据清洗。
   - 事件②（`sources/web-archive/neo-luddism-and-sts-archives/foxglove_2023-2024_nairobi-moderators.md`）：2023-06-06 中间裁定被转述的内容包括维持职位与工资、说明裁员理由、不得把 Sama 审核员列入 Majorel 黑名单，以及以心理与医疗照护替代 wellness counselling；律师 Mercy Mutemi。Foxglove 2023-03 至 2023-04 原告人数变化页面未逐页打开，不记录增长过程；检索摘要中的 187 名及 2026 年后续命令未打开，不作实体判决处理。
   - 理论背景：Roberts（2019）把商业内容审核划分为驻场合同工、精品代理、呼叫中心 BPO 与微劳动平台四元体制，并以马尼拉 BPO 为枢纽讨论心理创伤外化；Jones（2021）记录 MTurk 抽成约 20%、平均时薪低于 2 美元、约 90% 任务报酬低于 0.10 美元（`DATA-01` 表 11）；Crawford（2021）以“波将金 AI”与伪自动化描述隐藏人工。三者均早于或未直接研究上述内罗毕事件，只提供机制框架。
5. **本卡论断挂载索引**：`CLM-roberts-2019-commercial-content-moderation-hidden-labor`, `CLM-roberts-2019-global-outsourcing-and-psychological-toll`, `CLM-gray-suri-2019-automation-last-mile-and-ghost-work`, `CLM-gray-suri-2019-algorithmic-cruelty-and-worker-networks`, `CLM-crawford-2021-materiality-extraction-and-hidden-ai-labor`, `CLM-hao-2025-imperial-scale-and-global-south-data-labor`, `CLM-jones-2021-fauxtomation-and-microwork-underclass`, `CLM-jones-2021-algorithmic-piecework-and-luddite-parallels`, `CLM-woodcock-2021-digital-workerism-and-class-composition`, `CLM-woodcock-2021-platform-strikes-and-algorithmic-resistance`, `CLM-babbage-1832-babbage-principle-skill-cheapening`, `CLM-braverman-1974-babbage-principle-and-labor-cheapening`, `CLM-acemoglu-restrepo-2019-task-content-displacement-vs-reinstatement`, `CLM-ilo-2023-clerical-gender-and-income-country-asymmetry`, `CLM-eu-2024-platform-directive-algorithmic-prohibitions`, `CLM-eu-2024-human-oversight-and-automated-dismissal-ban`；定量参考：`DATA-01-luddism-wages-and-automation-series` 表 11；读书札记：`reading-notes/RN-hao-2025-empire-of-ai.md`, `reading-notes/RN-ilo-2023-wp96-generative-ai-and-jobs.md`；外部简报：`reading-notes/web-briefs/WB-neo-luddism-sts-and-global-labor-blogs.md`。
- **Wave 26 全球南方 AI 供应链、加州 AB 701 与中国骑手“逆算法”对照（`CLM-ca-ab701-cait-nairobi-india-2022-2025-warehouse-quotas-tech-actions-and-global-south-supply-chain`、`CLM-chen-sun-xu-2020-2026-chinese-digital-control-and-machine-hegemony`）**：（1）TIME（2023-01-18）核查 OpenAI 与 Sama 的 3 份总价约 `$200,000` 毒性标注合同显示，OpenAI 按 `$12.50`/小时结算给 Sama，而内罗毕基层标注员税后实得仅 **`$1.32–$1.44`/小时**（质检员最高 `$2.00`/小时，对比内罗毕接待员最低时薪 `$1.52`；Sama 官方则声称税后 `$1.46–$3.74`/小时，两套口径严禁折中）；（2）Foxglove 档案记录 2023-06-06 肯尼亚就业法院法官 Byram Ongaya 在 184/185 名审核员案中临时裁定 Meta 为“真正雇主（true employer）”并禁绝 Majorel 黑名单，2024-09-20 内罗毕上诉法院正式驳回 Meta 管辖权上诉；2025-04 ACMU 与 Personaldata.io 地图揭示 **39 个非洲国家**数字劳工受雇于跨国分包链的“不可见之环（circle of invisibility）”；（3）与加州《AB 701 仓库定额法》（2022-01-01 生效，单仓 100 人/全州 1,000 人门槛，严禁定额侵占含往返通行在内的如厕与休整安全时间）、CAIT 数据库 506 起科技集体行动（2020 年峰值 119 起）、印度 TGPWU 工会 5,000 人 Telegram 群“土法逆向工程（jugaad）”及中国陈龙（2020）“平台系统+消费者”控制权转嫁、孙萍“逆算法”和许怡产线“机器霸权”形成跨国互证。
