---
id: THE-babbage-principle
type: theory
title: 巴贝奇原则
names:
  en: Babbage Principle
  aliases: ["巴贝奇原理", "Babbage Principle", "精确购劳原理", "分工降价原则", "Gioja–Babbage principle"]
dates:
  start_ns: "1832-01-01"
  end_ns: "2030-12-31"
coverage_status: multi-perspective
perspectives_present: ["marxist-labor-process", "quantitative-cliometric", "sts-technopolitics", "historical-comparative"]
perspectives_missing: ["ethnographic-micro", "bourdieusian-field", "weberian-institutional"]
related_debates: ["DEB-automation-productivity-bandwagon", "DEB-luddism-economic-vs-political"]
updated_at: "2026-11-26"
---

## [T1] 60秒定性微摘要
巴贝奇1832年提出：把工艺拆成难易不同的工序，可按各工序所需最低技能与体力购买劳动力，从而降低总工资成本。该原则经马克思与布雷弗曼成为去技能化分析核心，并延伸到众包微任务。

## [T2] 核心脉络、时效关系边表与学术争鸣光谱

### 2.1 核心演化脉络 / 结构特征
- **原典提出（1832）**：《论机器与制造业的经济》第 19 章 §226 指出斯密遗漏的关键：分工使制造商能按每道工序所需技能与体力“精确购买”劳动；巴贝奇在序言与注中承认 Melchiorre Gioja（1815）已先行提出此理。
- **制针厂核算（§228–238）**：每磅 5,546 枚别针的工序由 4 男、4 女、2 童分担，各工序工时合计 7.6892 小时，人工成本 12.8732 便士；日薪从绕丝男童 4.5 便士到镀锡男工 6 先令，跨度约 16 倍。若全由日薪 6 先令的男工完成，成本为 46.14 便士。巴贝奇原文称之为“三又四分之三倍”（three times and three quarters），而表内算术比 46.14/12.8732 ≈ 3.58 倍，两者须分开记述。
- **脑力分工外推（Ch. 20）**：普罗尼（Prony）编算对数与三角表时设三级：5–6 名数学家定公式，7–8 名中级算者转数值与核查，60–80 名计算员只做加减；巴贝奇记其中九成不懂加减以外的算术，并称差分机将取代第三级。
- **理论吸收**：马克思《资本论》讨论工场手工业的局部工人与劳动力等级时汲取巴贝奇、尤尔等英国政治经济学（Berg 1980）；Braverman 1974 将其升格为资本主义分工的一般规律，即构想与执行分离的成本基础。
- **当代延伸**：众包平台把语言、判断与标注拆成按件计价的微任务并跨国采购；生成式 AI 部署中出现提示编写、输出校验与数据标注的分层，可视为巴贝奇三级脑力分工的再现。后一点属分析性延伸，库内尚无专门实证。

### 2.2 时效关系摘要边表（Typed & Temporalized Edges）
| 关联节点 ID | 关系类型 | 有效时段 / 情境 | 一句话关系实质摘要（防 N+1 盲跳） | 核心依据/争鸣 |
| :--- | :--- | :--- | :--- | :--- |
| `CON-deskilling-labor-process` | `core-mechanism` | 1832–2030 | 为去技能化提供成本层面的核心机制：拆分工序后按最低档劳动力定价，高技能时间只留给少数环节 | `DEB-automation-productivity-bandwagon`, `CLM-babbage-1832-babbage-principle-skill-cheapening`, `CLM-braverman-1974-babbage-principle-and-labor-cheapening` |
| `CON-technological-determinism` | `counter-argument` | 1832–1984 | 分工形态由劳动力成本与控制需求塑造，而非由技术效率单独决定；Marglin 与 Noble 进一步强化这一判断 | `DEB-automation-productivity-bandwagon`, `CLM-marglin-1974-division-of-labor-and-putting-out-control`, `CLM-berg-1980-ricardo-babbage-ure-ideological-turn` |
| `PER-ricardo-david` | `contemporaneous-political-economy` | 1821–1835 | 李嘉图 1821 承认机器损害劳动需求后，巴贝奇与尤尔把讨论转向工厂内部经济与劳动纪律 | `DEB-automation-productivity-bandwagon`, `CLM-berg-1980-ricardo-babbage-ure-ideological-turn`, `CLM-babbage-1832-machinery-discipline-and-combinations` |
| `CON-algorithmic-management` | `digital-extension` | 2005–2030 | 平台把任务切成按件计价微任务并以评分与拒付规训，延续按最低成本购劳的逻辑 | `DEB-automation-productivity-bandwagon`, `CLM-jones-2021-algorithmic-piecework-and-luddite-parallels`, `CLM-crawford-2021-materiality-extraction-and-hidden-ai-labor` |
| `CAS-2022-2024-nairobi-ai-data-labor-and-moderation` | `contemporary-instance` | 2021–2024 | 内罗毕标注合同的公司间价与工人实得之差，是任务切分与跨国分档采购的当代样本 | `DEB-automation-productivity-bandwagon`, `CLM-jones-2021-fauxtomation-and-microwork-underclass`, `CLM-gray-suri-2019-automation-last-mile-and-ghost-work` |
| `THE-task-displacement-and-reinstatement` | `analytical-complement` | 1832 对照 2019–2024 | 两者都以“任务”为分析单位：巴贝奇关注任务间的工资分档，任务模型关注任务在人机之间的分配 | `DEB-automation-productivity-bandwagon`, `CLM-acemoglu-restrepo-2019-task-content-displacement-vs-reinstatement`, `CLM-babbage-1832-babbage-principle-skill-cheapening` |
| `CON-ai-sop-and-prompt-taylorism` | `cognitive-routinization-lineage` | 1832–2026 从算表工场到提示词流水线 | 巴贝奇将拉格朗日数学表拆解为三层算工的构想，经列宁/卢卡奇批判的泰罗制延伸为当代用规范驱动开发（SDD）与 AI SOP 拆解高级研发心智 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-marx-engels-lenin-lukacs-zh-machinery-taylorism-and-reification`, `CLM-panzieri-bologna-pasquinelli-2013-2024-workers-inquiry-technical-composition-and-general-intellect` |
| `CON-vibe-coding-and-agentic-verification-tax` | `supervisory-eye-inversion` | 2023–2026 智能机械化与审查反噬 | Pasquinelli 将 AI 模式识别溯源至巴贝奇计算自动化与“主人的眼睛”，但当代编码智能体虽按低成本生成补丁，却把高昂验证税反向转嫁给人类审查员 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-panzieri-bologna-pasquinelli-2013-2024-workers-inquiry-technical-composition-and-general-intellect`, `CLM-shen-2026-claude55-reviewer-effort-false-success-and-fix-recall` |
| `CON-luddism` | `craft-autonomy-antithesis` | 1811–1835 工匠全能 vs 工序切分 | 巴贝奇原理从成本核算上瓦解了卢德工匠赖以维持“技艺即财产”与习惯标准工价的完整工艺垄断 | `DEB-luddism-economic-vs-political`, `CLM-babbage-1832-babbage-principle-skill-cheapening`, `CLM-rule-1986-property-of-skill-and-craft-custom` |
| `POL-1814-statute-of-artificers-repeal` | `institutional-precondition` | 1814–1835 废除学徒制开启分档购劳 | 1814年废除法定七年学徒准入壁垒后，工厂主方能按巴贝奇法则将工序拆分并合法雇佣未服学徒的廉价妇童与半熟练工 | `DEB-luddism-economic-vs-political`, `CLM-babbage-1832-babbage-principle-skill-cheapening`, `CLM-apprentice-laws-1814-free-labour-market-ideology` |
| `CON-industrial-revolution-machinery-genealogy` | `cost-accounting-embodiment` | 1760–1836 棉纺工序拆解与走锭机替代 | 从阿克莱特雇钟表匠造齿轮罗拉将梳棉/纺纱拆解到罗伯茨走锭骡机定向消灭高薪男纺工（1836年纺工费压至0.34d/lb），完整兑现巴贝奇分档替代 | `DEB-automation-productivity-bandwagon`, `CLM-allen-2009-ch8-cotton-cost-table-8-1-watchmaker-gears-and-roberts-self-acting-mule`, `CLM-babbage-1832-babbage-principle-skill-cheapening` |
| `CON-software-routinization-and-structured-programming` | `cognitive-hierarchy-instantiation` | 1956–2026 从软件工程分档到零工验证降价 | 巴贝奇将算表拆分为数学家、公式员与加减算工的三层结构，在1960–80年代演化为系统分析师/防呆后台文员分流及2026年零工“从生产到低薪验证”降级 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-greenbaum-2004-ch3-idiot-proof-systems-tower-of-babel-and-invisible-back-office-judgment`, `CLM-rajpal-2026-producing-to-validating-mtpe-coding-deskilling-and-elish-2019-moral-crumple-zones` |
| `CON-creative-labor-residuals-and-digital-replicas` | `anti-spec-and-mandatory-rewrite-buffers-against-script-factory` | 1933–2026 编剧工会反流水线降格与分离权壁垒 | 针对好莱坞制片厂企图按巴贝奇原则将剧本拆解为廉价枪手改写与 AI 初稿加工，WGA 以禁代笔/投机写稿（罚 $2,000）、分离权首次改写权与“AI 非源材料”硬性阻断技能稀释 | `DEB-creative-labor-ai-and-collective-bargaining`, `CLM-wgaw-working-rules-rules-8-24-unfair-list-100pct-fine-2000usd-ghost-spec-ban-and-trade-paper-ad-extortion`, `CLM-wga-separated-rights-guide-13week-professional-writer-5yr-2yr-reacquisition-5pct-merchandising-and-2writer-team` |
| `EVT-2025-2026-agentic-coding-transition-and-junior-squeeze` | `codified-junior-replacement-vs-senior-architecture-concentration` | 2022–2026 初级编码替代与资深把关集中 | 智能体优先替代编码化初级任务（22–25 岁就业现 19% 缺口）而抬升资深工程师把关门槛，在白领软件工程中复现并扭曲了巴贝奇的脑力劳动分层算术 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-brynjolfsson-chandar-chen-2026-canaries-six-facts-and-codified-tacit-split`, `CLM-raymond-dillon-2026-experienced-swe-bar-raising-and-internal-sourcing` |
| `CON-tramping-artisan-and-labour-aristocracy` | `craft-apprenticeship-and-union-rule-resistance` | 1832–1986 工匠行规对抗工序拆分与外包 | 从 19 世纪行脚工匠护卫学徒制到现代 WGAW 工作规则对非签约/不公平名单雇主处以 100% 报酬罚款及限制 2 人编剧团队，熟练劳动者始终以集体行规抵御巴贝奇式零散化降级 | `DEB-luddism-economic-vs-political`, `CLM-babbage-1832-mental-labour-division-and-prony-tables`, `CLM-wgaw-working-rules-rules-8-24-unfair-list-100pct-fine-2000usd-ghost-spec-ban-and-trade-paper-ad-extortion` |
| `ORG-mechanics-institutes` | `INSTITUTIONALIZED_IN` | `1823–1850` | 巴贝奇将普罗尼17卷对数表三级脑力分工与工厂机械管理推广至技工讲习所，塑造了中层技术算师与底层操作员的技能分层 [📖 CLM-babbage-1832-ch20-prony-200000-logarithms-17-folio-volumes-3-tier-mental-labour-and-90pct-addition-computers] |
| `CAS-2024-2026-open-source-ai-slop-revolt-and-policies` | `EXEMPLIFIED_BY` | `2024–2026` | 将漏洞挖掘与补丁生成下放给低门槛生成式AI脚本而把高强度鉴别与兜底留给核心维护者，体现了巴贝奇脑力分工在开源生态的外部化成本 [📖 CLM-liu-2026-copilot-or-culprit-ai-oss-bug-reporting] |

| `CAS-2024-2026-ai-hr-hiring-arms-race-and-perf-surveillance` | `kraft-ultimate-engineers-and-brooks-os360-architecture-split` | 1965–2026 从布鲁克斯架构/实现分离与Kraft“终极工程师”到AI编码分级 | Brooks将OS/360架构师（10人）与实现者（150人）分离，Kraft指程序员作为“终极工程师”拆解他人工作后自身亦被拆解为分析师与编码员，直接预演了当代AI软件工程的巴贝奇式分层 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-kraft-1977-ch1-against-shepard-hebden-clerical-myth-engineers-as-management-extensions-and-programmers-ultimate-engineers`, `CLM-brooks-1995-ch4-reims-cathedral-conceptual-integrity-architecture-vs-implementation-and-os360-10-vs-150-men-mistake` |
| `POL-2024-eu-platform-work-directive` | `mturk-2-cent-api-microtasks-and-onlineexperts-260-home-moderators` | 2002–2024 MTurk 2美分API微任务与云端260名居家审核员的巴贝奇拆解 | Gray & Suri记录MTurk将AI训练拆解为2美分API微任务（2,500人实时在线），Roberts记录OnlineExperts以260名零办公室居家审核员承担品牌保护，将巴贝奇原理推向全球云端计件极值 | `DEB-automation-productivity-bandwagon`, `CLM-gray-suri-2019-ch1-mturk-2005-100k-workers-api-abstraction-imagenet-2-5-years-2500-active-and-2-cent-tasks`, `CLM-roberts-2019-ch4-onlineexperts-260-home-moderators-sin-eater-brand-protection-saudi-arabic-and-younews-first-amendment` |
| `THE-task-displacement-and-reinstatement` | `acemoglu-restrepo-2020-2022-ifr-robots-4x-stock-6-workers-per-robot-and-48pct-ripple-wage-inequality` | 1980–2020 阿西莫格鲁与雷斯特雷波论工业机器人4倍扩张（每台替6人）、涟漪效应解释48%工资分化与租金消散抵消90%潜在TFP | Acemoglu & Restrepo (2020, 2022) 将巴贝奇任务拆解原则形式化为一般均衡任务模型：1993–2007年机器人存量增4倍（每台减少6个本地岗位），1980–2016年任务替代解释48%–52%工资分化，且35%租金消散抵消了90%的潜在TFP增益 | `DEB-automation-productivity-bandwagon`, `CLM-acemoglu-restrepo-2020-intro-ifr-robot-definition-excluding-looms-4x-stock-38pct-auto-and-6-workers-local-vs-aggregate-spillover`, `CLM-acemoglu-restrepo-2022-ch5-propagation-matrix-ripple-effects-48pct-wage-structure-131-groups-real-wage-drop-and-3-8pct-tfp` |
| `THE-social-shaping-of-technology` | `autor-2015-environmental-control-43000-sq-mile-roads-2012-kiva-warehouse-laser-pickers-and-google-car` | 2012–2015 奥托尔论铺设4.3万平方英里道路、亚马逊2012年Kiva仓储系统与60%无学位成人下沉揭示巴贝奇式环境控制分工 | Autor (2015, 2024) 剖析铺设43,000平方英里道路与亚马逊Kiva仓储系统（将搬运货架切分给机器人、将识别装箱留给激光引导拣货员），揭示计算机化如何使60%无学士学位成年人下沉并需AI赋能逆转（十年TFP上限0.53%） | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-autor-2015-ch5-two-paths-around-polanyi-paradox-43000-sq-mile-roads-2012-kiva-warehouse-robots-and-google-car-on-maps` |
| `CON-industrial-revolution-machinery-genealogy` | `1812-fellow-weavers-child-labour-and-1831-small-factory-night-work` | 1812–1831 宽幅织机去技能化、童工低薪替代与小厂夜班竞底 | TNA 1812年传单与1831年霍布豪斯揭小厂童工夜班逼迫大厂支持立法，印证巴贝奇原理驱使资本不断拆分工序并雇佣最廉价未成年的结构动力 | `CLM-hansard-1831-feb-hobhouse-hume-sadler-factory-apprentices-age-16-to-18-11-5h-limit-and-small-factory-night-work` |
| `CON-creative-labor-residuals-and-digital-replicas` | `2026-sagaftra-synthetic-performers-ban-on-cheap-ai-replacement` | 2026 禁止以AI合成演员替代真人阻断创意领域巴贝奇式竞底 | SAG-AFTRA 2026合成演员指南明文禁止以未雇佣真人的AI角色替代或规避雇佣自然人，直接以集体契约遏制零边际成本的AI廉价替代 | `CLM-sagaftra-2026-synthetic-performers-explainer-no-displacement-notice-bargaining-and-likeness-compensation` |
| `CON-software-routinization-and-structured-programming` | `2023-pasquinelli-labour-first-algorithm-and-babbage-cost-metrics` | 1832–2023 Pasquinelli重构巴贝奇双原则：劳动即首个算法 | Pasquinelli指出巴贝奇机器劳动论与劳动计算原则使计算兼具脑力劳动自动化与成本度量衡双重功能，直连当代软件工程与AI神经网络分工谱系 | `CLM-pasquinelli-2023-intro-labour-as-first-algorithm-babbage-two-principles-and-manual-mental-visual-automation` |
| `POL-1814-statute-of-artificers-repeal` | `1842-ferrand-bradford-6-kids-200-combers-babbage-substitution` | 1837–1842 布拉德福德6童梳毛机顶200成工兑现巴贝奇降本逻辑 | 1842年费兰德揭布拉德福德6名童工操作梳毛机顶替200名成年梳毛工及厂主明言拒雇成人，成为19世纪巴贝奇“以廉价低技劳动替代高薪熟练工”的典型实证 | `CLM-hansard-1842-jul-08-ferrand-machinery-export-bradford-6-kids-replace-200-combers-and-1837-ashworth-beard-youth-wage-cut` |

### 2.3 学术争鸣光谱（Academic / Historiographical Spectrum）
- **经验共识**：巴贝奇以实测账目表明，分工后的总工资成本显著低于由全能工匠完成全部工序的成本，并明确把原则推广到脑力劳动。
- **主要解释分歧**（详参 `DEB-automation-productivity-bandwagon`）：
  - **[新古典比较优势解释]**：工序工资差反映各工序边际产出与技能稀缺度，分工是按比较优势配置劳动的效率安排，工资分档是市场定价结果；库内未收录专门的新古典辩护文本，此立场目前只能经 Babbage 原典的工程—成本表述间接呈现。
  - **[马克思主义劳动控制解释 / Braverman 1974、Marglin 1974]**：在劳动力商品化条件下，分工的首要动力是降低劳动力价格与夺取工艺知识；Marglin 进一步认为工厂分工的关键在于制造中介依赖与纪律（参见 `CLM-braverman-1974-babbage-principle-and-labor-cheapening`、`CLM-marglin-1974-division-of-labor-and-putting-out-control`）。
  - **[思想史校准 / Berg 1980]**：巴贝奇保留技能分级并曾主张利润分享，与尤尔主张以自动机消灭熟练工有区别，不宜把斯密—巴贝奇—尤尔合并为单一谱系（参见 `CLM-berg-1980-ricardo-babbage-ure-ideological-turn`）。
  - **[后布雷弗曼修正 / Paul Thompson 1989、Burawoy 1979]**：去技能化不是单线趋势，技能本身是阶级与性别建构，工人也在狭窄范围内获得选择空间（参见 `CLM-thompson-paul-1989-skill-social-construction-and-gender`、`CLM-burawoy-1979-critique-of-braverman-coercion-and-consent`）。

## [T3] 深度考证、田野/档案细节与原文引证库
1. **原典直引**（`S级`，本地源 `sources/monographs/babbage_1832_economy_machinery/ch04_chapter_19.md`）：
   > "That the master manufacturer, by dividing the work to be executed into different processes, each requiring different degrees of skill or of force, can purchase exactly that precise quantity of both which is necessary for each process; whereas, if the whole work were executed by one workman, that person must possess sufficient skill to perform the most difficult, and sufficient strength to execute the most laborious, of the operations into which the art is divided." `[Ch. 19, §226, #L245-L252]`
   > "...yet we must pay him for his time 46.14 pence, or about 3s. 10d. The pins would therefore cost, in making, three times and three quarters as much as they now do by the application of the division of labour." `[Ch. 19, §238 (EPUB 误印 338), #L532-L538]`
   > "...we avoid employing any part of the time of a man who can get eight or ten shillings a day by his skill in tempering needles, in turning a wheel, which can be done for sixpence a day; and we equally avoid the loss arising from the employment of an accomplished mathematician in performing the lowest processes of arithmetic." `[Ch. 20, §250, #L825-L834]`
2. **数字口径校准**：
   | 项目 | 数值 | 口径说明 |
   | :--- | :--- | :--- |
   | 分工后人工成本 | 12.8732 便士 | 10 人分担 7 道工序，各工序工时合计 7.6892 小时 |
   | 全能男工反事实成本 | 46.14 便士 | 按镀锡男工日薪 6 先令计 |
   | 巴贝奇原文措辞 | 三又四分之三倍（3.75） | 原文表述 |
   | 表内算术比 | ≈ 3.58 倍 | 46.14 ÷ 12.8732 |
   | 别针工序日薪跨度 | 约 16 倍 | 4.5 便士至 6 先令 |
   | 缝衣针工序日薪跨度 | 约 40 倍 | 干磨针尖男工 7–20 先令对童工 6 便士 |
   中译概述中“增加一倍以上”的说法与原文不符，不予采用。
3. **Braverman 的转述**（`A级`）：“在以买卖劳动力为基础的社会里，划分工艺会减低其各个部分的工价。”（第 3 章《分工》）其扣针例将全能男工与童工、幼女、女工工序并列，说明工资成本减半以上（详见 `CON-deskilling-labor-process` [T3]）。
4. **Marglin 对照**：Ashton（1925）所引制针厂账簿（1814–1821）显示男工各工序约 20 先令、几无薪差；巴贝奇表在引入性别与童工分层后才显示 16 倍跨度。两组材料合看，“按最低技能购劳”与“分而治之、制造中介依赖”在早期工业化中同时起作用；巴贝奇 §264 关于家庭外包须能核验质量、防范偷料的论述，也为 Marglin 的纪律论提供了一手旁证。
5. **当代延伸的证据边界**：Jones（2021）记录约 90% 的 MTurk 任务报酬低于 0.10 美元、平台抽成约 20%；Gray & Suri（2019）提出“自动化最后一英里”；Brynjolfsson 等（2024）显示生成式 AI 捕获顶尖员工默会知识并压缩岗位内技能差距（参见 `CLM-brynjolfsson-2024-tacit-knowledge-codification-and-turnover`）。这些研究支持“任务切分—分档采购”的延续性，但没有一项直接检验巴贝奇原则本身。
6. **本卡论断挂载索引**：`CLM-babbage-1832-babbage-principle-skill-cheapening`, `CLM-babbage-1832-machinery-discipline-and-combinations`, `CLM-braverman-1974-babbage-principle-and-labor-cheapening`, `CLM-braverman-1974-separation-of-conception-and-execution`, `CLM-marglin-1974-division-of-labor-and-putting-out-control`, `CLM-berg-1980-ricardo-babbage-ure-ideological-turn`, `CLM-smith-1776-division-of-labor-and-worker-torpor`, `CLM-ure-1835-vast-automaton-and-skill-substitution`, `CLM-thompson-paul-1989-skill-social-construction-and-gender`, `CLM-burawoy-1979-critique-of-braverman-coercion-and-consent`, `CLM-jones-2021-algorithmic-piecework-and-luddite-parallels`, `CLM-jones-2021-fauxtomation-and-microwork-underclass`, `CLM-gray-suri-2019-automation-last-mile-and-ghost-work`, `CLM-crawford-2021-materiality-extraction-and-hidden-ai-labor`, `CLM-brynjolfsson-2024-tacit-knowledge-codification-and-turnover`, `CLM-acemoglu-restrepo-2019-task-content-displacement-vs-reinstatement`。

- **Wave 26 意大利工人主义与 Pasquinelli《主人的眼睛》概念史补证（`CLM-panzieri-bologna-pasquinelli-2013-2024-workers-inquiry-technical-composition-and-general-intellect`、`CLM-marx-engels-lenin-lukacs-zh-machinery-taylorism-and-reification`）**：中文《马恩文集》第 8 卷《［机器体系和科学发展以及资本主义劳动过程的变化］》（即《机器论片段》）开篇即并列摘引巴贝奇 1833 年巴黎版与尤尔 1836 年布鲁塞尔版；Matteo Pasquinelli（2023）进一步揭示，算法与人工智能的谱系并非源自抽象大脑仿真，而是直接植根于巴贝奇对计算劳动的分工拆解与工厂监督（“主人的眼睛”），且马克思的“一般智力”可上溯至李嘉图派社会主义者 William Thompson（1824）对“机器窃取低级劳动内含知识并反制工人”的洞见。
