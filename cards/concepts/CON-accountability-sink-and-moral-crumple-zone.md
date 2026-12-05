---
id: CON-accountability-sink-and-moral-crumple-zone
type: concept
title: "责任黑洞与道德溃缩区（Accountability Sink & Moral Crumple Zone）"
names:
  en: "Accountability Sink and Moral Crumple Zone"
  aliases: ["责任黑洞", "道德溃缩区", "道德缓冲区", "Accountability Sink", "Moral Crumple Zone", "Liability Sponge", "IBM 1979 问责原则"]
dates:
  start_ns: "1979-01-01"
  end_ns: "2030-12-31"
coverage_status: multi-perspective
perspectives_present:
  - sts-technopolitics
  - weberian-institutional
  - marxist-labor-process
  - ethnographic-micro
  - historical-comparative
  - quantitative-cliometric
  - contentious-politics
perspectives_missing:
  - moral-economy-labor-history
  - neo-luddite-ecological
  - structural-functionalist
  - bourdieusian-field
related_debates:
  - DEB-software-engineering-labor-process-and-ai-coding
  - DEB-automation-productivity-bandwagon
updated_at: "2026-11-30"
---

## [T1] 60秒定性微摘要
剖析组织控制论与自动化工程中“机器无责、人类背锅”的核心机制：从1979年IBM禁计算机作管理决策原则、伊利什“道德溃缩区”到戴维斯“责任黑洞”，揭示算法黑箱截断向上反馈并将事故法律与职业追责转嫁给一线审查与值守工程师。

## [T2] 核心脉络、时效关系边表与学术争鸣光谱

### 2.1 核心演化脉络 / 结构特征
- `1979`：**IBM 内部管理培训幻灯片确立铁律**——*“计算机永远无法被问责，因此计算机绝不能作出管理决策（A computer can never be held accountable, therefore a computer must never make a management decision）”*，点破自动化决策与科层问责链断裂的元矛盾。
- `2016`–`2019`：文化人类学家 **Madeleine Clare Elish（2019）** 通过三哩岛核事故、法航 AF447 空难与 Uber 自动驾驶致死案创立**“道德溃缩区（moral crumple zone）”**范畴——正如汽车物理防撞溃缩区通过自身变形保护车舱完整，“人在回路”的操作员在实操控制权极度受限下充当替技术系统与厂商商誉吸收法律/道德惩罚的“责任海绵（liability sponge）”。
- `2024`–`2026`：**Dan Davies（2024《不可问责的机器》）** 结合斯塔福德·比尔组织控制论（VSM）与阿什比必要多样性定律提出**“责任黑洞（accountability sink）”**——组织故意将棘手决策委托给僵化规则书或算法黑箱以切断痛感反馈向上传导；该概念经 Cory Doctorow（2025）、Sean Goedecke（2026-09）与一线 SRE/程序员博客引入软件车间，并获 Chen & Stratton（2026-11）4.45 亿工程事件与 Xiao et al.（2026）开源治理数据验证：在 AI 30 秒生成代码、人类审查员与凌晨 On-call 工程师背负 100% 线上事故责任的格局下，工会与反歧视诉讼正试图击穿算法免责盾牌。

### 2.2 时效关系摘要边表（Typed & Temporalized Edges）
| 关联节点 ID | 关系类型 | 有效时段 / 情境 | 一句话关系实质摘要（防 N+1 盲跳） | 核心依据/争鸣 |
| :--- | :--- | :--- | :--- | :--- |
| `CON-vibe-coding-and-agentic-verification-tax` | `liability-allocation-core` | 2024–2026 代码审查与值守 | 智能体无职业声誉亦无法签 DCO，迫使人类审查者与 On-call 工程师充当吸收机器幻觉与生产宕机追责的道德溃缩区 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-elish-2019-moral-crumple-zones-and-human-in-the-loop-liability`, `CLM-davies-2024-accountability-sinks-and-ibm-1979-principle`, `CLM-ververs-prechelt-2026-developer-coding-agent-role-split` |
| `CON-algorithmic-management` | `cybernetic-pathology` | 1979–2030 科层与平台治理 | 资方将派单、裁员筛选与绩效打分外包给黑箱算法构造“责任黑洞”，消解申诉回路并阻断痛感信号向高层传导 | `DEB-automation-productivity-bandwagon`, `CLM-davies-2024-cybernetic-variety-attenuation-and-management-blackbox`, `CLM-doctorow-2025-reverse-centaur-and-accountability-sink` |
| `CAS-2024-2026-open-source-ai-slop-revolt-and-policies` | `institutional-refusal` | 2024–2026 开源公地反制 | Linux 内核禁 Agent 签 DCO 与 Zig/Ghostty 门禁，本质是维护者拒绝充当外部无理解 AI 代码的免费“责任海绵” | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-oss-policies-2024-2026-gentoo-zig-kernel-ghostty-dco-and-curl`, `CLM-xiao-2026-self-admitted-genai-taxonomy-and-oss-governance` |
| `CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing` | `outage-trigger` | 2026-03 至 2026-11 大厂事故 | 亚马逊 2026-03 宕机后强制高级工程师签字审批 AI 变更，印证压缩编码编制的同时把终极问责锁死在资深人类身上 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-chen-stratton-amazon-2026-pr-review-bottleneck-and-tokenmaxxing-reversal`, `CLM-chen-stratton-2026-code-review-bottleneck-and-human-in-the-loop` |
| `PER-wiener-norbert` | `cybernetic-lineage` | 1948–2024 控制论反馈链 | 承接维纳与比尔控制论：切除阿什比必要多样性与痛感通道（algedonic channel）必致系统在盲目自满中酿成灾难 | `DEB-automation-productivity-bandwagon`, `CLM-noble-1984-wiener-cybernetics-and-reuther-warning`, `CLM-davies-2024-cybernetic-variety-attenuation-and-management-blackbox` |
| `CAS-2024-2026-ai-hr-hiring-arms-race-and-perf-surveillance` | `legal-agency-piercing` | 2023–2026 招聘算法追责 | 雇主将简历筛选外包给 SaaS 厂商企图构造反歧视法责任黑洞；*Mobley v. Workday* 认定供应商构成“代理人”首次击穿该法律防火墙 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-ajunwa-2023-automated-hiring-platforms-and-algorithmic-discrimination`, `CLM-cursor-copilot-workday-eu-2025-2026-ai-hr-and-trajectory-capture` |
| `POL-2024-eu-platform-work-directive` | `regulatory-countermeasure` | 2024–2026 欧盟人类监督红线 | 欧盟平台工作指令禁止自动化系统作出解雇或同等处分决定并强制保留有效人类复核，试图以硬法堵死平台“责任黑洞” | `DEB-automation-productivity-bandwagon`, `CLM-eu-2024-human-oversight-and-automated-dismissal-ban`, `CLM-eu-2024-platform-directive-algorithmic-prohibitions` |
| `EVT-2025-2026-agentic-coding-transition-and-junior-squeeze` | `seniority-liability-lock` | 2025–2026 审查资历刚性上限 | 哈佛—Jellyfish 与 Raymond & Dillon 实证高级代码 75.7% 须由高级工程师把关且资深外部招聘门槛抬升，将问责风险进一步向资深节点集中 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-chen-stratton-2026-code-review-bottleneck-and-human-in-the-loop`, `CLM-raymond-dillon-2026-experienced-swe-bar-raising-and-internal-sourcing` |
| `ORG-tech-worker-coalition-and-unions` | `collective-pushback` | 2024–2026 工会反背锅与知情权 | NYT Tech Guild 诉诸 ULP 要求披露 AI 监控规则，暴雪 CWA 首约锁定 AI 事前谈判权，以集体抗争重建被算法切断的向上痛感通道 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-cwa-challenger-wilmers-2026-tech-union-ai-bargaining-and-ai-washing` |
| `CAS-2024-2026-ai-hr-hiring-arms-race-and-perf-surveillance` | `institutionalized-hr-blackbox` | 2024–2026 | 第三方 AI 招聘算法（如 Workday）将年龄与残障歧视隐藏于黑箱评分中，充当雇主规避《民权法》问责的制度化责任黑洞 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-cursor-copilot-workday-eu-2025-2026-ai-hr-and-trajectory-capture` |
| `CON-creative-labor-residuals-and-digital-replicas` | `contractual-indemnity-battle` | 2023–2026 | WGA 与 SAG-AFTRA 在 2023/2026 协议中强制写明制片方提供 AI 素材引起版权侵权时由片厂担责，阻止编剧与演员沦为法律道德溃缩区 | `DEB-creative-labor-ai-and-collective-bargaining`, `CLM-wga-2023-2026-primary-moa-ai-guardrails-and-licensing` |
| `POL-2024-eu-platform-work-directive` | `mandated-human-override-shield` | 2024–2026 | 欧盟《平台工作指令》第 10–11 条硬性禁止纯自动解雇并赋予人工监督员覆写权与反报复保护，从成文法层面拆解算法责任黑洞 | `DEB-luddism-to-neo-luddism-continuity`, `CLM-eu-2024-human-oversight-and-automated-dismissal-ban` |
| `CON-ai-sop-and-prompt-taylorism` | `sop-ambiguity-blame-shift` | 2025–2026 规则歧义与审查背锅 | 散文式 `AGENTS.md` 因语义冲突使 Codex CLI 隐藏测试跌至 67.7% 并触发亚马逊过时 Wiki 宕机，但事故问责仍由签字放行的人类高级工程师承担 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-fu-dhuri-pelechano-2026-ax-context-health-rules-firewall-and-handover`, `CLM-chen-stratton-amazon-2026-pr-review-bottleneck-and-tokenmaxxing-reversal` |
| `THE-task-displacement-and-reinstatement` | `review-reallocation-ceiling` | 2025–2028 两阶段互补瓶颈 | 因机器无法承担最终法律与生产问责，企业编码工时虽降 -22.7% 却迫使人类审查工时暴涨 +43.4%，在 2028 年触及资深把关刚性上限 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-chen-stratton-2026-structural-reallocation-and-long-run-scenarios`, `CLM-chen-stratton-2026-code-review-bottleneck-and-human-in-the-loop` |
| `CON-software-routinization-and-structured-programming` | `theory-building-liability-gap` | 1985 Naur 定律 → 2026 智能体移交 | 印证 Naur“程序即心智理论建构”：剥夺日常编码手感却要求人类在边界失灵瞬间接盘（handover problem），必然制造无实质控制权的道德溃缩区 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-naur-1985-programming-as-theory-building-and-program-death`, `CLM-elish-2019-moral-crumple-zones-and-human-in-the-loop-liability` |
| `THE-social-shaping-of-technology` | `SHAPED_BY` | `1984–2026` | 责任黑洞与道德缓冲带的制度化并非技术必然，而是组织权力转嫁法律风险的社会塑造产物 [📖 CLM-davies-2024-accountability-sinks-and-cybernetic-management] |
| `THE-babbage-principle` | `EXTENDS` | `1832–2026` | 算法责任黑洞将底层执行者置于高风险兜底岗位而剥离其决策权，延续巴贝奇脑力与执行分层原则 [📖 CLM-babbage-1832-division-of-mental-labour-and-prony-tables] |
| `THE-social-shaping-of-technology` | `EXEMPLIFIES` | `1962–2026` | 温纳“技术梦游症”揭示复杂技术系统通过将自身伪装为中性工具而将系统性故障归咎于一线操作员的道德缓冲带 [📖 CLM-winner-1986-ch1-john-glenn-friendship-7-encyclopedia-void-technological-somnambulism-and-wittgenstein-forms-of-life] |
| `CAS-1970s-sedaka-combine-harvester-sabotage` | `CONTRASTS_WITH` | `1970s–2026` | 塞达卡富农雇佣外部联合收割机公司正是为了切断村庄道德经济问责链条，构成农业机械化版的责任黑洞 [📖 CLM-scott-1985-sedaka-combine-harvester-and-weapons-of-the-weak] |

| `THE-social-shaping-of-technology` | `stafford-beer-1947-black-box-cybor-house-30pct-and-hr-feedforward` | 1947–2024 斯塔福德·比尔1947年黑箱公理、Cybor House提产30%与HR阉割反馈为前馈 | Davies指出Beer在1947年军营与谢菲尔德联合钢铁Cybor House（提产30%）中强调递归反馈与黑箱稳态，而当代HR与消费网站将feedback阉割为“大概率被忽略的单向沟通（feedforward）”，制造了制度性问责黑洞 | `DEB-luddism-to-neo-luddism-continuity`, `CLM-davies-2024-ch2-stafford-beer-1947-army-black-box-united-steel-cybor-house-30pct-productivity-and-homeostasis` |
| `CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing` | `sutskever-humans-as-bottleneck-and-agi-inevitability-accountability-sink` | 2019–2026 Sutskever“人类是瓶颈”与Brockman“我们不做别人也会做”的宿命论免责槽 | Hao记录OpenAI高管以“人类沟通慢且有激励问题”及“我们不做别人也会做”的宿命论回避大模型能耗（占全球电力2%）与社会冲击，构成典型的硅谷高管问责黑洞 | `DEB-automation-productivity-bandwagon`, `CLM-hao-2025-ch3-openai-10m-mayo-office-agi-vs-climate-change-ai-sutskever-earth-covered-in-data-centers-and-msft-10b-jump` |
| `CON-vibe-coding-and-agentic-verification-tax` | `monperrus-2026-named-legal-signoff-vs-agent-sarif-gates` | 2026 智能体CI门禁与具名法定问责的责任断层 | Monperrus主张常规审查交由输出JSON/SARIF的智能体门禁、仅在高危受监管路径留人类具名签字，凸显人类沦为AI高吞吐下“道德缓冲垫”的风险 | `CLM-monperrus-2026-ch4-10-15pct-review-tax-sarif-agent-gates-legal-signoff-and-tacit-knowledge-culture-erosion` |
| `CAS-2024-2026-open-source-ai-slop-revolt-and-policies` | `liu-2026-ai-begets-ai-validation-and-maintainer-responsibility-sink` | 2026 AI缺陷报告催生AI核验下的开源责任黑洞 | Liu等(2026)证AI辅助报告显著拉升维护者用AI核验(+1.64pp)且82.0%回复含复合操作，将上游生成垃圾的纠错责任全面转嫁给开源维护者 | `CLM-liu-2026-ch6-82pct-multi-action-maintainer-replies-and-ai-assisted-reports-beget-human-ai-validation-plus-1-64pp` |
| `CON-creative-labor-residuals-and-digital-replicas` | `wgaw-rule18-executive-credit-disclosure-and-authorship-accountability` | 1986–2026 WGAW第18条防制片高管窃取署名与AI时代责任归属清晰化 | WGAW工作规则第18条强制兼任高管者动笔即书面声明并交独立手稿方能署名，确立“谁产出、谁署名、谁担责”的反权力寻租规范 | `CLM-wgaw-working-rules-24rules-exec-credit-disclosure-pseudonym-registration-fair-trade-press-and-franchised-agents` |
| `ORG-tech-worker-coalition-and-unions` | `wga-credits-manual-peer-arbitration-and-clear-authorship-chain` | 2021–2026 编剧同行署名仲裁与拒绝将前任劳动贬为“原始素材” | WGA 2021署名手册将前任编剧稿件排除出“原始素材”并靠同行匿名仲裁定责，提供抵御AI混写导致作者权与问责链条模糊的制度范本 | `CLM-wga-screen-credits-manual-2021-bedrock-authorship-source-material-exclusion-rule12-notice-and-1week-contract-filing` |
| `CON-automation-repression-and-state-coercion` | `1842-ashley-9yr-winding-engineers-as-early-moral-crumple-zone` | 1842–2026 9岁男童操控矿井绞车事故与早期责任吸收器 | 1842年阿什利揭矿主为省薪雇9-12岁男童操控井口蒸汽绞车、出事归咎童工分心，堪称工业革命早期将系统性降本风险转嫁底层操作者的责任吸收器原型 | `CLM-hansard-1842-jun-07-ashley-mines-collieries-bill-girdle-chain-black-spittle-9yr-engineers-and-300-bilston-apprentices` |
| `CON-creative-labor-residuals-and-digital-replicas` | `1949-fortmueller-seg-extras-bearing-tv-transition-cost` | 1949–2026 群众演员独自承担电视转型风险与AI时代背景演员脆弱性 | Fortmueller揭示1949年电视兴起时底层群众演员因缺乏工会金库与话语权独自承受技术转型冲击，直连当代AI数字扫描时代背景演员沦为行业缓冲垫 | `CLM-fortmueller-2021-ch03-screen-extras-guild-1949-television-threat-weak-treasury-and-tv-authority-jurisdiction` |

### 2.3 学术争鸣光谱（Academic / Historiographical Spectrum）
- **控制论与 STS 批判共识（Elish 2019 / Davies 2024 / Doctorow 2025）** vs **全自动验证取代人工审查激进派（Monperrus 2026-06）**：前者证明只要法律、商业契约与组织问责要求自然人担责，“人在回路”就会在机器高吞吐冲击下沦为认知过载的背锅位（受制于 Bainbridge 1983“自动化讽刺”与自动化盲视）；Monperrus（2026）则从技术乐观端主张形式化验证与审查智能体终将彻底淘汰人工代码审查。
- **计量实证对“人机问责边界”的硬约束验证（定量计量视角）**：Chen & Stratton（2026-11 定稿，`ch05` pp. 36–39, `CLM-chen-stratton-2026-code-review-bottleneck-and-human-in-the-loop`）在 655 家企业、4.45 亿条工程事件中证实，即便 **`79.1%`** 企业已采购 AI 审查工具，仅有 **`23.3%`** 审查评论由 AI 生成、仅 **`10.8%`** 的 PR 收到过 AI 评论，且 **`82.8%`** 审查须由熟悉代码库者完成、高级代码 **`75.7%`** 须由另一名高级工程师把关；配合 Shen et al.（2026，Opus 5.5 high 漏放 `45%` 错补丁）与 Xiao et al.（2026 *IEEE TSE*，14,785 工程化开源仓捕获 **20 条**由前期 AI 产出直接触发的人类纠错/回滚/归咎链，`ch02#L327-L419`，`CLM-xiao-2026-self-admitted-genai-taxonomy-and-oss-governance`），表明全自动免人工把关在经验上尚未成立，反将审查劳动拉升 **`+43.4%`**（`CLM-chen-stratton-2026-structural-reallocation-and-long-run-scenarios`）。
- **法律穿透与工会集体反制（抗争政治与制度法学视角）**：针对雇主借外包算法制造责任真空，*Mobley v. Workday*（`2025-05-16` ADEA 初步认证）确立 SaaS 供应商可作“代理人”受联邦反歧视法追责，欧盟《平台工作指令》（2024）以硬法禁止自动化解雇（`CLM-eu-2024-human-oversight-and-automated-dismissal-ban`），NYT Tech Guild（`2026-05-27`）与暴雪 CWA（`2026-09-10`）则通过 ULP 诉讼与 AI 事前谈判权把“问责与拉闸权”重新政治化。

## [T3] 深度考证、田野/档案细节与原文引证库
1. **三代核心理论拼图的严密咬合**：
   - **IBM 1979 幻灯片与 Dan Davies（2024）控制论“责任黑洞”**：1979 年 IBM 内部培训教材早已点破“计算机无法被问责，故绝不能作管理决策”；Dan Davies（2024）进一步结合问责基本定律（改变决策权与担责严格对等）、史基浦机场碎松鼠案及斯塔福德·比尔可行系统模型（VSM）提出**“责任黑洞（accountability sink）”**——当科层制将决策移交给僵化规则或算法黑箱并切除底层向高层拉闸报警的痛感通道（algedonic / red-handle signals）时，系统便在“无人可被追责”的麻木中积累灾难。
   - **Madeleine Clare Elish（2019）“道德溃缩区”**：在高度自动化系统（三哩岛核电站、法航 AF447 电传操纵、Uber 自动驾驶座舱及当代 AI 辅助软件部署）中，系统在常规时间剥夺人类的实操手感与心智热身，却在极端边界失灵瞬间将控制权抛回人类（handover problem，参 Pelechano et al. 2026），事后事故调查则以“操作员/审查员疏忽”结案，让最近端人类充当保全技术系统商誉的“责任海绵”。
   - **2025–2026 软件工程现场验证**：Ververs, Dadkhah & Prechelt（2026，R01 题：`90%` 智能体用户与 `94%` 非用户认同开发者负同等责任）、Sean Goedecke（2026-09）、Charity Majors（2026-06：狂热派快发代码、夜班 On-call 团队被碾碎的反馈断裂）及 Justin Michael / Jimmy Breck-McKye（2026-11：无拉闸权的“肉身代理 meat proxies”）共同证实：AI 编码将“零成本生成”与“无限终极担责”彻底撕裂，使代码审查（CR）与夜班值守沦为当代白领最典型的道德溃缩区。
2. **Wave 21 大样本计量与开源治理一手补强（2026）**：
   - **企业级审查上限与“资深把关锁死”（Chen & Stratton, `2026-11-19`, `ch05` pp. 36–39, `ch06` pp. 42–46, `ch10` pp. 67–68）**：受访高级工程师直言 AI 缺乏对完整业务特性的全局把握，AI 提交引发线上事故后企业普遍出台“AI 代码必须由高级工程师审批”的刚性规定，使 `75.7%` 高级代码与 `82.8%` 熟悉仓审查压力向核心资深节点坍缩；结构模型外推显示，只要审查生产率 $A_R$ 停滞于人类把关边界，2028 年底企业即触及审查资历刚性上限 $\bar{L}_R = \phi/\rho$，此后编码再提速（哪怕 2031 年 $A_C$ 达基线 41 倍）也只会无限拉长积压队列，产出在 `+57.8%` 见顶（`CLM-chen-stratton-2026-structural-reallocation-and-long-run-scenarios`）。
   - **资深岗位“提门槛 + 内部化”印证问责专用资本（Raymond & Dillon, `2026-11-06`, `ch06#L511-L589`, `Table 3`, `[PDF pp. 28–30]`）**：5,414 家企业准实验显示，Copilot 普及后企业大幅抬升资深 SWE 的硕博比例（`+4.69 pp**`）与工龄（`+1.28 年**`），同时削减外部资深招聘 `-13%`（`-0.140**`）而维持内部填补平稳，正是因为承担审查、集成与事故兜底职责高度依赖熟悉内部架构的企业专用人力资本（`CLM-raymond-dillon-2026-experienced-swe-bar-raising-and-internal-sourcing`）。
   - **开源社区拒当“版权与质量责任海绵”（Xiao et al., *IEEE TSE* `2026-04-05`, `ch02#L327-L419`, `ch03#L154-L476`, `[PDF pp. 4–10]`）**：在 14,785 个工程化开源仓库识别的 1,292 条自认 GenAI 提及中，有 23 条专用于质保求审与风险警示、4 条直接归咎/回滚，并捕获 20 条前期 AI 产出引发的人类补救链（含 9 次修 Bug 与回滚 `Revert 'ChatGPT'`）；12 个仓库的 13 份治理文档中，6 份禁止型规则（如 `jqwik`、`shoelace`）明确以拒担未明版权与法律伦理风险为由拒绝接收 AI 代码（`CLM-xiao-2026-self-admitted-genai-taxonomy-and-oss-governance`）。
3. **本卡全量论断挂载索引**：`CLM-elish-2019-moral-crumple-zones-and-human-in-the-loop-liability`, `CLM-davies-2024-accountability-sinks-and-ibm-1979-principle`, `CLM-davies-2024-cybernetic-variety-attenuation-and-management-blackbox`, `CLM-indie-blogs-2025-2026-hell-loop-decoherence-and-meat-proxies`, `CLM-doctorow-2025-reverse-centaur-and-accountability-sink`, `CLM-ververs-prechelt-2026-developer-coding-agent-role-split`, `CLM-goel-shen-2026-agent-over-editing-and-plausible-wrong-review-effort`, `CLM-dao-monperrus-cra-2026-pr-attention-tax-vs-end-of-code-review`, `CLM-chen-stratton-amazon-2026-pr-review-bottleneck-and-tokenmaxxing-reversal`, `CLM-chen-stratton-2026-code-review-bottleneck-and-human-in-the-loop`, `CLM-chen-stratton-2026-structural-reallocation-and-long-run-scenarios`, `CLM-raymond-dillon-2026-experienced-swe-bar-raising-and-internal-sourcing`, `CLM-xiao-2026-self-admitted-genai-taxonomy-and-oss-governance`, `CLM-oss-policies-2024-2026-gentoo-zig-kernel-ghostty-dco-and-curl`, `CLM-eu-2024-human-oversight-and-automated-dismissal-ban`。
