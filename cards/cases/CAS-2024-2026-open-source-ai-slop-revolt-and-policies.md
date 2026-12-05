---
id: CAS-2024-2026-open-source-ai-slop-revolt-and-policies
type: case
title: 2024–2026年开源软件公地反“AI垃圾”制度防线与维护负担危机
names:
  en: Open-Source AI Slop Revolt, Provenance Governance, and Bug Triage Crisis (2024–2026)
  aliases: ["开源反AI Slop政策", "Gentoo与Zig AI禁令", "Linux内核DCO编码助手规则", "curl漏洞赏金关停与停收事件", "Open-Source AI Contribution Policies"]
dates:
  start_ns: "2024-01-01"
  end_ns: "2026-11-28"
coverage_status: multi-perspective
perspectives_present: ["weberian-institutional", "sts-technopolitics", "quantitative-cliometric", "moral-economy-labor-history", "marxist-labor-process"]
perspectives_missing: ["ethnographic-micro", "bourdieusian-field", "neo-luddite-ecological"]
related_debates: ["DEB-software-engineering-labor-process-and-ai-coding", "DEB-luddism-to-neo-luddism-continuity"]
updated_at: "2026-11-28"
---

## [T1] 60秒定性微摘要
2024至2026年开源基础设施应对AI生成补丁与漏洞报告外部性冲击的治理个案：围绕DCO与维护者带宽分化出禁用（Gentoo/Zig/QEMU）、推定污染（NetBSD）及披露且人类担责（Linux内核/Ghostty）三级防线，并见于curl停收日志。

## [T2] 核心脉络、时效关系边表与学术争鸣光谱

### 2.1 核心演化脉络 / 结构特征
- **开源贡献门禁的三级制度化分化（2024.04–2026，`S级`现行规则与`B级`维护者阐释）**：随着大语言模型与编码智能体将生成数千行补丁与静态扫描报告的边际成本压向零，无偿或小编制开源核心维护者遭遇严重的验证外部性冲击（“公地审查危机”）。主流基础设施项目围绕开发者原创证明（DCO 1.1）与长期责任边界分化为三档制度防线：
  1. **第一档：明确禁止进入贡献（Gentoo / Zig / QEMU）**：`2024-04-14` **Gentoo 理事会**表决禁止向官方项目提交任何经 NLP AI 工具协助创作的内容（理由涵盖版权/copyleft 污染风险、“看似合理实无意义”内容对开发者与用户的不公审查负担及能耗/伦理，但不禁打包上游用 AI 开发的软件）；**Zig《行为准则》**（管辖 Codeberg `ziglang` 等官方空间）推行 *Strict No LLM / No AI*，禁止生成代码与散文、改写润色、翻译、转述模型头脑风暴、用模型找 Bug 乃至谈论使用聊天机器人，Zig 基金会受薪维护者 Loris Cro（`2026-04-29`）以“贡献者扑克（contributor poker）”阐明项目押注的是合并后仍持续担责的人类，而连 CI 都不过的路过 PR、万行首 PR 及追问时照搬模型错误回复使押注 LLM 用户在维护经济学上不理性；**QEMU** 现行 `code-provenance` 主干文档因生成器输出无法满足 DCO (b)(c) 原创与授权条款，一律拒绝疑似包含或源自 AI 的补丁（研究 API、静态分析或调试只要产出不进补丁除外）。
  2. **第二档：推定污染与事前书面批准（NetBSD）**：**NetBSD 提交指南**第 2 条将 Copilot、ChatGPT、Code Llama 等生成代码推定为“污染代码（tainted code）”，未经 `core` 团队事先书面批准严禁提交。
  3. **第三档：允许辅助、强制披露与人类全责担保（Linux 内核 / Ghostty）**：**Linux 内核** `coding-assistants` 与 `generated-content` 文档指明“审查者与维护者带宽系稀缺资源”，严禁 AI 智能体签署 `Signed-off-by`（仅自然人具备签署 DCO 的法律资格），要求以 `Assisted-by: LLM` 披露工具与提示性质，并强制提交者必须完整理解并能独立捍卫每一行变更，否则维护者有权不经详审直接拒绝整个补丁系列；终端模拟器 **Ghostty** 的 `AI_POLICY.md` 在项目内部重度使用 AI（创始人 Mitchell Hashimoto 曾用 16 次 Amp 会话、`$15.98` 开发已发布功能，但脚注严令未经彻底人工审查绝不发布）的同时，强制外部贡献者披露工具/程度、脱离 AI 讲清机制并删减模型啰嗦文本，对将验证负担转嫁维护者的明显 slop 设立跨项目可查的公开谴责名单（核心维护者因已证判断力获豁免）。
- **`curl` 漏洞分诊的两阶段危机实录：从终结赏金、夏季停收到 `OSS-Scanner` 45 报核验（2026.01–11）**：网络基础库 `curl` 成为开源安全维护承压的风向标。2026 年 1 月底，`curl` 因确认有效漏洞率跌破 **`5%`** 宣布终结漏洞赏金计划（同年 4 月 HackerOne 暂停部分通道，10 月 1 日 Google 暂停部分提交通道）；`2026-07-01` 至 `08-03`，主维护者 Daniel Stenberg 宣布“curl summer of bliss”，暂停接收与处理一切非付费支持合同渠道的漏洞报告（8.22.0 发布顺延至 `09-02`）。`2026-10-22` Stenberg 撰文修正外界“全是假报告”的刻板印象：自 2026 年春季起低级幻觉 slop 已基本绝迹（4 月确认率回升至约 `16%`），近数月收到的数百份报告**每一份均有 AI 参与**，真正困境变为“高数量、通常准确但篇幅冗长（数百行重复解释）且难以区分普通 Bug 与安全漏洞”，维护者出于质量与商业支持义务无法闭眼忽略。`2026-11-18` Stenberg 公布 Anthropic **`OSS-Scanner`** 于 11 月 5 日单次发来 **45 个声称安全漏洞**（另附 23 个未析普通 Bug）的逐条复核账本：最终仅确认 **5 个真实安全漏洞（`11.1%`，且对方唯一定为中危者被降为低危）**，高达 **36 个只是非安全普通 Bug（`80%`，几乎是 2026 年常规报告约 `43%`“只是普通 Bug”比例的两倍）**，**3 个并非 Bug**，**1 个方向完全颠倒（若采纳其补丁反而引入其所警告的漏洞）**。
- **101 个高星项目、120,918 份缺陷报告的双轨分化计量（Liu et al. 2026，`A级`）**：对八大编程语言 101 个头部开源项目（含 Linux 内核，2024.01–2026.09 共 `120,918` 份缺陷报告、`503,596` 条评论）的配对统计揭示：AI 介入报告占比从 2024 年 `0.7%` 跃升至 2026Q3 `8.3%`（2026 年 9 月单月达 **`11.1%`**），裂变为运行中遇错求助 AI 的 **`AI-assisted`（2,508 份，83.6%）** 与 51.52% 直接源于静态源码扫描的 **`AI-discovered`（396 份，13.2%）**。尽管 AI 报告表面要素更齐全（高完整度 `50.70%` vs `33.77%`，同项目同季度调整差 `+8.72 pp`，中位字数 `2,573` vs `1,636` 字符），但**总体确认有效率毫无改善（调整差 `-0.37 pp`）**，且 `AI-discovered` 有效率显著偏低 **`-10.92 pp`**（仅 `25.51%` 确认有效，`62.37%` 悬而未决）。在维护者劳动端，`AI-assisted` 每份报告在 30 天内引发维护者动作显著增加 **`+0.46` 次**（连追问补充信息亦反常增加 `+0.10` 次以剥离 AI 编造假说），**`23.53%` 的 AI 生成复现脚本被维护者直接驳回**（其他脚本仅 `5.14%`，$\text{OR}=8.16$），即便在确认有效的报告中仍有 **`32.65%` 技术论断与 `33.76%` 拟议修复被驳回或重写**；而缺乏人类跟进的 `AI-discovered` 报告遭遇冷处理（30 天维护者动作 `-0.93` 次，90 天关闭的 160 份中 71 份零评论直接关单）。作者团队随后按**“可复现最小输入 + 提交前人工核验契约 + 披露 AI 并由人类具名负责到底”**三原则提交 53 份 AI 模糊测试报告，将确认有效率拉升至 **`69.81%`（已决报告中达 `94.87%`）**。
- **`Slopsquatting` 幻觉投毒与反 AI 爬虫起义（`Anubis` / `Nepenthes`，2025–2026，`A/B级`）**：开源公地危机同步向依赖链与托管基础设施蔓延。Spracklen et al.（2025 *USENIX Security*，16 模型、`576,000` 份代码样本）实测 `19.7%` 推荐包（含 **`205,474` 个唯一虚构包名**，商业模型 `5.2%` vs 开源模型 `21.7%`）系幻觉，且 **`43%` 在 10 次查询中 100% 重复出现**，催生抢注同名恶意包的 **`Slopsquatting`**（Seth Larson 命名）威胁；同时商业 AI 训练爬虫无视 `robots.txt`、用住宅代理暴力穷举 SourceHut 等开源托管站的 `git blame` 动态页（吞噬 Drew DeVault `20%–100%` 运维工时），倒逼工程师 Xe Iaso 开发基于浏览器 SHA-256 工作量证明的反爬网关 **`Anubis`**（被 GNOME、FFmpeg、KDE 采纳）及马尔可夫迷宫陷阱 **`Nepenthes`**。

### 2.2 时效关系摘要边表（Typed & Temporalized Edges）
| 关联节点 ID | 关系类型 | 有效时段 / 情境 | 一句话关系实质摘要（防 N+1 盲跳） | 核心依据/争鸣 |
| :--- | :--- | :--- | :--- | :--- |
| `CON-vibe-coding-and-agentic-verification-tax` | `commons-manifestation` | 2024–2026 开源仓库与安全分诊 | 零成本机器生成代码与扫描报告将沉重验证税转嫁给稀缺的开源维护者带宽，倒逼仓库建立DCO与解释测试门禁 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-oss-policies-2024-2026-gentoo-zig-kernel-ghostty-dco-and-curl`, `CLM-liu-2026-copilot-or-culprit-ai-oss-bug-reporting-burden` |
| `CON-accountability-sink-and-moral-crumple-zone` | `liability-refusal` | 2024–2026 DCO签名与贡献门禁 | Linux内核禁Agent签DCO、Zig“贡献者扑克”与包仓库防投毒，均旨在拒绝让维护者充当无主体AI产出的责任海绵 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-davies-2024-accountability-sinks-and-ibm-1979-principle`, `CLM-spracklen-iaso-2025-2026-slopsquatting-workslop-and-anubis-defense` |
| `CON-software-routinization-and-structured-programming` | `entangled-commons-friction` | 2024–2026 纠缠经济与遗产维护 | 承接软件维护冰山传统，大模型无偿汲取开源代码却以冗长补丁和静态误报反向透支跨企业与志愿者混成的公地维护体系 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-ensmenger-2010-nato-1968-software-crisis-and-routinization-limits`, `CLM-liu-2026-copilot-or-culprit-ai-oss-bug-reporting-burden` |
| `CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing` | `external-internal-mirror` | 2025–2026 公地门禁 vs 大厂内卷 | 与企业内部强推AI冲榜酿成审查拥堵互为镜像，开源核心维护者凭借无雇主强制约束的项目自治权率先确立人类担责硬边界 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-oss-policies-2024-2026-gentoo-zig-kernel-ghostty-dco-and-curl`, `CLM-willison-ronacher-karpathy-2025-2026-agentic-loop-and-review-deviance` |
| `CON-neo-luddism` | `boundary-calibration` | 2024–2026 制度规制 vs 恐技标签 | Linux内核与Ghostty内部重度用AI而严惩未审slop，Gentoo/Zig/QEMU亦基于DCO版权与长期担责立规，并非盲目恐技排斥 | `DEB-luddism-to-neo-luddism-continuity`, `CLM-oss-policies-2024-2026-gentoo-zig-kernel-ghostty-dco-and-curl`, `CLM-doctorow-2025-reverse-centaur-and-accountability-sink` |
| `CON-deskilling-labor-process` | `craft-mentorship-defense` | 2024–2026 社区带教与心智防线 | Ghostty明确劝告想学习的初级贡献者勿用AI并承诺人工带教，Zig倡导手写交流数据结构，抵御无理解复制粘贴对技艺传承的侵蚀 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-oss-policies-2024-2026-gentoo-zig-kernel-ghostty-dco-and-curl`, `CLM-yu-moon-2026-junior-to-senior-pathway-erosion-in-se` |
| `THE-social-shaping-of-technology` | `maintainer-gatekeeping-shaping` | 2024–2026 开源共同体立规 | 维护者通过 DCO 真实署名、Anubis 工作量证明与封禁无理解 AI 补丁，主动筛选并重塑编码智能体在公共基础设施中的允许边界 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-williams-shen-rip-2004-sst-edinburgh-school-utilitarian-critique-and-coevolution`, `CLM-oss-policies-2024-2026-gentoo-zig-kernel-ghostty-dco-and-curl` |
| `EVT-2025-2026-agentic-coding-transition-and-junior-squeeze` | `apprenticeship-crisis-link` | 2025–2026 开源带教与初级挤压 | 初级开发者因求职焦虑用 AI 刷开源 PR 反而触发维护者防御封禁，凸显从“手写学徒制”向“智能体刷量”转型中的带教断裂 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-yu-moon-2026-junior-to-senior-pathway-erosion-in-se`, `CLM-xiao-2026-oss-code-churn-rdd-vs-gitclear` |
| `CON-ai-sop-and-prompt-taylorism` | `rules-file-firewall-failure` | 2025–2026 规则文件失效 | 诸多项目试图靠 `.cursorrules` 或 `AGENTS.md` 约束智能体贡献质量，但 Dhuri (2026) 实证表明 Markdown 规则并非可靠防火墙 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-fu-dhuri-pelechano-2026-ax-context-health-rules-firewall-and-handover`, `CLM-shen-2026-claude55-reviewer-effort-false-success-and-fix-recall` |
| `CON-accountability-sink-and-moral-crumple-zone` | `enforced-human-dco-liability` | 2024–2026 | Linux 内核与 Ghostty 强制要求人类开发者签署 DCO 为 AI 生成代码承担全部法律与质量责任，拒绝让维护者沦为责任黑洞 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-oss-policies-2024-2026-gentoo-zig-kernel-ghostty-dco-and-curl` |
| `ORG-tech-worker-coalition-and-unions` | `aligned-commons-gatekeeping` | 2025–2026 | 开源维护者反 AI 垃圾公地起义（Gentoo/Zig 禁令、Anubis 网关）与企业技术工会反强制 AI 摊派形成跨场域呼应 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-haas-meredith-iaso-2026-postgres19-74-6pct-backpatch-surge-illiterate-programming-and-anubis` |
| `CON-software-routinization-and-structured-programming` | `resisted-unverified-code-dumping` | 2024–2026 | 针对零成本生成破坏软件概念完整性（Brooks/Naur），开源社区以三级门禁与 Anubis 网关捍卫人工架构审查主权 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-haas-meredith-iaso-2026-postgres19-74-6pct-backpatch-surge-illiterate-programming-and-anubis` |
| `THE-babbage-principle` | `inverted-open-source-division-of-labor` | 2024–2026 开源公地反常分工 | 巴贝奇原则原本旨在用低薪学徒替代高薪匠人处理简单工序，而开源AI垃圾潮却反常地让廉价大模型批量制造伪补丁、迫使极度稀缺的顶尖核心维护者耗费高昂心智分诊排雷 | `CLM-liu-2026-120918-oss-bug-reports-curl-bounty-collapse-and-reproduction-validity-split`, `CLM-babbage-1832-babbage-principle-skill-cheapening` |
| `THE-task-displacement-and-reinstatement` | `negative-externality-task-creation` | 2024–2026 漏洞悬赏与PR分诊 | 生成式AI在替代低门槛代码编写的同时，在开源公地凭空制造出海量伪漏洞报告鉴别、幻觉包防投毒与Anubis反爬虫运维等防御性负外部性任务 | `CLM-spracklen-2025-576k-code-samples-205474-hallucinated-packages-and-slopsquatting`, `CLM-haas-meredith-iaso-2026-postgres19-74-6pct-backpatch-surge-illiterate-programming-and-anubis` |
| `CON-technological-determinism` | `refuted-by-dco-and-anubis-gatekeeping` | 2024–2026 开源社区制度反击 | Gentoo/Zig明令禁用AI生成贡献、Linux内核严禁Agent签署DCO以及Anubis工作量证明网关的普及，证伪了“开源基础设施只能被动接受一切AI生成代码”的宿命论 | `CLM-oss-policies-2024-2026-gentoo-zig-kernel-ghostty-dco-and-curl`, `CLM-haas-meredith-iaso-2026-postgres19-74-6pct-backpatch-surge-illiterate-programming-and-anubis` |
| `POL-2024-eu-platform-work-directive` | `PARALLEL_TO` | `2024–2026` | 开源社区制定的AI生成代码与漏洞报告强制披露禁令同欧盟平台劳工指令一样旨在重建算法透明度与人类责任边界 [📖 CLM-liu-2026-copilot-or-culprit-ai-oss-bug-reporting] |
| `CAS-2024-2026-ai-hr-hiring-arms-race-and-perf-surveillance` | `TRIGGERED_BY` | `2024–2026` | 求职者为应对AI招聘筛选而刷取开源贡献履历与赏金，直接诱发了针对cURL与核心开源库的AI垃圾漏洞报告洪峰 [📖 CLM-liu-2026-copilot-or-culprit-ai-oss-bug-reporting] |

| `CON-standard-of-living-debate` | `polaroid-pcv-grading-and-att-cascading-quotas` | 1945–1975 宝丽来PCV七档评分与AT&T级联配额 | 宝丽来四维度七级评分、AT&T“可互换零件”课程及20人区段->5人小组级联配额，为当代企业强推AI产出指标导致开源社区遭遇低质PR洪流提供制度原型 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-edwards-1979-ch8-bureaucratic-control-polaroid-18-families-300-titles-14-pcv-7-steps-and-ge-policy-1-1` |
| `CON-industrial-revolution-machinery-genealogy` | `mokyr-1579-besson-lathe-and-1624-statute-of-monopolies` | 1500–1750 莫基尔“仪器先于机器”与无行会莱顿 | 莫基尔证1579年Besson螺丝车床、Huygens齿轮齿形计算与无行会莱顿奠定精密工具共同体，映照开源维护者以精密验证工具抵御粗糙自动化噪音的技艺传统 | `DEB-automation-productivity-bandwagon`, `CLM-mokyr-1990-ch4-instruments-before-machines-1579-besson-lathe-1595-fluytschip-leyden-and-1624-statute-of-monopolies` |

| `CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing` | `alexnet-to-alphago-300000x-compute-and-strubell-5-cars-co2-slop-cost` | 2012–2026 30万倍训练算力膨胀、5辆车全寿命碳排与开源社区反AI垃圾起义 | McQuillan揭露AlexNet至AlphaGo算力暴增30万倍、GPT-3达1,750亿参数且神经架构搜索碳排抵5辆车全寿命，这种高耗能模型批量倾泻低质AI垃圾PR直接引爆了开源维护者的封禁反抗 | `DEB-automation-productivity-bandwagon`, `CLM-mcquillan-2022-ch1-alexnet-to-alphago-300000x-compute-gpt3-175b-strubell-5-cars-co2-kenya-venezuela-and-babbage-bezos` |
| `CON-accountability-sink-and-moral-crumple-zone` | `openai-10m-mayo-agi-dogma-vs-climate-change-ai-simple-models` | 2019–2026 OpenAI千万美元Mayo总部AGI狂想与开源维护者承担的无问责验证税 | Hao记录OpenAI斥资1,000万美元装修Mayo总部、Sutskever预言“地球表面铺满数据中心”并视人类为瓶颈，却将大模型幻觉与代码垃圾的审核成本转嫁给无偿开源维护者 | `DEB-automation-productivity-bandwagon`, `CLM-hao-2025-ch3-openai-10m-mayo-office-agi-vs-climate-change-ai-sutskever-earth-covered-in-data-centers-and-msft-10b-jump` |
| `CON-vibe-coding-and-agentic-verification-tax` | `liu-2026-ai-assisted-bug-reports-beget-human-ai-validation-1-64pp` | 2025–2026 AI辅助缺陷报告迫使维护者以AI反向核验 | Liu等(2026)证明AI介入报告触发AI维护回复达4.48%（其余1.26%），且AI辅助报告显著推高人类维护者用AI验证（+1.64pp），坐实开源核验军备竞赛 | `CLM-liu-2026-ch6-82pct-multi-action-maintainer-replies-and-ai-assisted-reports-beget-human-ai-validation-plus-1-64pp` |
| `CON-ai-sop-and-prompt-taylorism` | `goel-2026-self-audit-35-5pct-recall-vs-dra-pruning-67-3pct` | 2026 智能体自审失效与确定性剪枝门禁对比 | Goel等(2026)测得模型自审召回仅35.5%且破坏1.8%补丁，而DRA+Oagent+P2P剪枝召回67.3%、NPcode达0.975，为开源反AI垃圾提供技术依据 | `CLM-goel-2026-ch5-first-green-vs-self-audit-35-5pct-recall-vs-dra-pruning-67-3pct-recall-and-auroc-0-718` |
| `CON-creative-labor-residuals-and-digital-replicas` | `wga-ai-guide-rejects-hallucination-euphemism-47pct-error-rate` | 2025–2026 WGA将AI幻觉直斥为“生成错误”呼应开源反AI垃圾运动 | WGA指南驳斥拟人化“幻觉”修辞、援引GPT-5断网47%错误率并强制披露AI笔记，与开源维护者强制披露AI生成PR并抵制低质“AI垃圾”高度合拍 | `CLM-wga-writers-and-ai-guide-no-forced-ai-disclosure-input-training-risk-and-gpt5-10pct-vs-47pct-hallucination` |
| `CON-accountability-sink-and-moral-crumple-zone` | `wga-credits-manual-dated-submission-vs-unattributed-ai-code-commits` | 2021–2026 WGA带日期书面提交署名溯源对照开源AI代码归属危机 | WGA 2021署名手册强制留存带日期书面提交与同行仲裁以保作者权真实，反衬开源仓库面临匿名AI生成补丁稀释人类维护者归属与追责的困境 | `CLM-wga-screen-credits-manual-2021-bedrock-authorship-source-material-exclusion-rule12-notice-and-1week-contract-filing` |
| `CON-industrial-revolution-machinery-genealogy` | `1847-muntz-5000rpm-speedup-and-oss-maintainer-review-overload` | 1847–2026 环锭机5,000转提速与开源维护者AI垃圾PR过载 | 1847年蒙茨实勘棉厂转速飙至5,000转、单人照看纱锭翻倍令看机负担激增，恰如2024-2026生成式AI批量产出低质PR使开源维护者陷入评审过载危机 | `CLM-hansard-1847-feb-10-fielden-ten-hours-bill-fletcher-bury-mortality-8-vs-14yrs-and-muntz-5000rpm-bright-wages-rise` |
| `THE-social-shaping-of-technology` | `2017-srnicek-tiny-tech-headcount-vs-unpaid-oss-data-commons` | 2017–2026 科技巨头极小雇员体量与无偿开源生态寄生张力 | Srnicek量化科技巨头直接雇员仅占美劳动力2.5%却凭数据平台获取巨额估值，揭示AI公司免费抓取开源代码又向社区反倾销AI垃圾的寄生结构 | `CLM-srnicek-2017-intro-us-tech-2-5pct-jobs-6-8pct-gdp-whatsapp-55-for-19b-and-data-turn-amid-manufacturing-decline` |

### 2.3 学术争鸣光谱（Academic / Historiographical Spectrum）
- **经验共识**：2024–2026 年间开源项目收到的 AI 辅助补丁与 AI 介入漏洞报告占比快速攀升；无论采取禁令还是容许辅助的项目，均将“未经常规验证即向维护者倾倒机器输出”定性为破坏开源协作契约的行为。
- **主要解释分歧**（详参 `DEB-software-engineering-labor-process-and-ai-coding`）：
  - **[公地带宽保护、DCO 产权溯源与“责任黑洞”防御派 / Linux Kernel, Gentoo, Zig, Ghostty, Simon Willison & Cory Doctorow (`S/B级`)]**：强调 AI 既无职业声誉亦无法律主体资格签署 DCO；若不对外部贡献施加禁令（Gentoo/Zig/QEMU）或强制解释担责门禁（Kernel/Ghostty），核心维护者将沦为替低努力提交者免费排雷与背锅的“逆向半人马”（`CLM-oss-policies-2024-2026-gentoo-zig-kernel-ghostty-dco-and-curl`, `CLM-willison-ronacher-karpathy-2025-2026-agentic-loop-and-review-deviance`, `CLM-doctorow-2025-reverse-centaur-and-accountability-sink`）。
  - **[大规模语料双轨检验与有条件赋能派 / Yinuo Liu et al. (`A级`), Daniel Stenberg (`B级`)]**：拒绝“一切 AI 报告皆为假漏洞垃圾”的早期一刀切判断——Stenberg（2026-10/11）记录 2026 年春后纯幻觉已退潮，转变为高量、冗长且夸大严重度的真实缺陷分诊压力；Liu 等（2026）基于 120,918 份报告证明将 AI 用于复现与诊断（$\text{OR}=2.25, 1.42$）确有助益，症结在于缺乏人类核验与具名担责（其 53 份人工复核干预实验达 `94.87%` 已决有效率）（`CLM-liu-2026-copilot-or-culprit-ai-oss-bug-reporting-burden`）。
  - **[纠缠经济与产业公共品剥削视角 / Gabriel Alcaras (`A级`档案对勘)]**：从 Git 三年民族志出发，指出开源并非脱离资本主义的乌托邦飞地，而是大厂受薪劳动与志愿劳动交织的“产业公共品”；商业大模型厂商无偿抓取开源代码训练并在下游自动化扫描，实质是将验证外部性单向倾泻至公地基础设施。

## [T3] 深度考证、田野/档案细节与原文引证库

### 1. 2024–2026 六大主流开源项目 AI 贡献治理规则对勘表（`S级`现行规则原件）
| 项目与文件锚点 | 等级与生效/核验状态 | 制度档位 | 核心条款、豁免范围与法理/劳动理由 | 史料边界警示 |
| :--- | :--- | :--- | :--- | :--- |
| **Gentoo Linux**<br/>`Project:Council/AI_policy` | `S级`（`2024-04-14` 表决，oldid `1452679`） | **第一档：禁止贡献** | 明令禁止提交经 NLP AI 工具协助创作的任何内容；**不禁止**打包上游用 AI 开发的软件或 AI 软件包；理由：版权与 copyleft 不确定性、审查似是而非错误的额外人力负担、训练侵权与水电伦理 | Wiki 正文未载具体表决票数（不引二手报道的 6–0），会议摘要未另开 |
| **Zig**<br/>`ziglang.org/code-of-conduct/` | `S级`规则 + `B级` Loris Cro 说明（`2026-04-29`） | **第一档：全面禁止** | 管辖 Codeberg `ziglang`、Libera `#zig` 与开发 Zulip；禁 LLM 生成代码/散文、改写语法、翻译、转述头脑风暴、找 Bug 及谈论使用聊天机器人；Cro 阐释接收贡献系押注合并后持续担责的“人” | 规则页无采用日；仅约束列明官方空间，不扩及社区自建论坛 |
| **QEMU**<br/>`docs/master/devel/code-provenance.html` | `S级`（`2026-11-28` 主干现行文本） | **第一档：一律拒绝** | 凡相信包含或衍生自 ChatGPT、Claude、Copilot、Code Llama 等生成内容的贡献一律拒绝（`DECLINE`）；理由：常见生成器无法满足 **DCO 1.1 第 (b)(c) 款**；研究 API/静态分析/调试若产出不进补丁则允许 | 2026-11 开发邮件列表有关放宽的提议未打开且未合入主干，严禁写成已变更政策 |
| **NetBSD**<br/>`commit-guidelines.html` §2 | `S级`（检索日现行条文） | **第二档：推定污染** | 将大模型或同类技术（点名 Copilot、ChatGPT、Code Llama）生成代码**推定为污染代码（tainted code）**，未经 `core` 团队事先书面批准严禁提交 | 页面未标注该条款具体写入日期 |
| **Linux Kernel**<br/>`coding-assistants.html` & `generated-content.html` | `S级`（检索日现行流程文档） | **第三档：披露+人类全责** | **AI agent 严禁添加 `Signed-off-by`**；人类须审阅全部代码、以 `Assisted-by: LLM [TOOL]` 披露并能独立解释捍卫全部提交；维护者带宽稀缺，讲不清者可不经详审直接拒收整组补丁；拼写/标识符补全/`clang-format` 属范围外 | 同站 `b4` 文档中的可选审查代理键位系维护者本地工具说明，非对贡献者许可 |
| **Ghostty**<br/>`ghostty/AI_POLICY.md` | `S级`（检索日 `main` 分支原件） | **第三档：外部严审+维护者豁免** | 外部贡献须披露工具（Claude Code/Cursor/Amp）与程度、能脱离 AI 讲清交互机制、人工删减啰嗦 Issue；禁 AI 音视频图像；明显 slop 列入**公开谴责名单**；**核心维护者豁免**；鼓励新手勿用 AI 由社区亲教 | 文件内无提交日期；须与 Hashimoto 自用 Amp 并要求人工彻审的实践对照阅读 |

### 2. 开源漏洞报告冲击双源分母隔离表（`curl` 单项目日志 vs Liu et al. 101 项目计量）
| 维度 | Daniel Stenberg `curl` 维护日志（`2026-06` 至 `11`, `B级`） | Yinuo Liu et al. (2026-11-19, `arXiv:2611.25605v1`, `A级`) |
| :--- | :--- | :--- |
| **样本范围与分母** | 单一核心 C 语言网络库 `curl`（重点剖析 `2026-11-05` Anthropic `OSS-Scanner` 单批发来的 **45 个声称安全漏洞**，另附 23 个未析普通 Bug） | 八大语言 GitHub 高星项目 **`101 个`**（含 Linux 内核，星标中位数 50,500），`2024-01-01` 至 `2026-09-30` 共 **`120,918 份`** 缺陷报告（识别 AI 介入 **`3,000 份`**）、`503,596` 条评论 |
| **时间演进轨迹** | `2026-01` 有效率 `<5%` 停赏金 → `2026-04` 回升至 `~16%` → `2026-07-01` 至 `08-03` 停收非合同漏洞报告 → `2026-10` 称春季后纯 slop 基本消失，近数月数百份报告 **100% 含 AI 介入** | AI 介入占比：`2024 年 0.7%`（292 份）→ `2025 年 1.9%`（769 份）→ `2026Q3 8.3%`（**`2026-09` 单月 `11.1%`**）；`AI-discovered` 从 2025 年 23 份激增至 2026 前 9 月 372 份 |
| **有效性/严重度核验** | `OSS-Scanner` 45 报：**`5 个（11.1%）`** 确认安全漏洞、**`36 个（80%）`** 仅普通 Bug（常规报告基准约 `43%`）、`3 个` 非 Bug、`1 个` 方向反了（打补丁反引入漏洞） | 同项目同季度调整后总体有效率差 **`-0.37 pp`**（无改善）；`AI-discovered` 有效率 **`25.51%`**（调整差 **`-10.92 pp`**，`62.37%` 未决）；复现/诊断提升有效率（`OR=2.25 / 1.42`），纯代写报告无效（`OR=1.05`） |
| **维护者核验负担与干预** | 报告动辄数百行绕圈重复，但因 `41/45` 确指出了代码问题，无法直接按垃圾丢弃；常见做法是人读完长报告后自己重写修复 | `AI-assisted` 致 30 天维护者动作 **`+0.46 次/份`**；AI 复现脚本被拒率 **`23.53%` vs `5.14%`**（`OR=8.16`）；有效报告中仍有 `32.65%` 论断与 `33.76%` 拟议修复被拒/改；**53 份人工复核具名干预达 `69.81%`（已决 `94.87%`）有效** |

### 3. 核心原典逐字引证库
- **Gentoo Council (`2024-04-14`, `S级`)**、**NetBSD (`S级`)** 与 **QEMU (`S级`)** 官方条文：
  > "It is expressly forbidden to contribute to Gentoo any content that has been created with the assistance of Natural Language Processing artificial intelligence tools. This motion can be revisited, should a case be made for such a tool that does not pose copyright, ethical and quality concerns." `[Gentoo Wiki oldid 1452679, archived in sources/web-archive/programmer-blogs-twitter-hn-2026/oss-ai-policies-gentoo-zig-netbsd-qemu-kernel-ghostty.md#L21]`
  >
  > "Code generated by a large language model or similar technology, such as GitHub/Microsoft's Copilot, OpenAI's ChatGPT, or Facebook/Meta's Code Llama, is presumed to be tainted code, and must not be committed without prior written approval by core." `[NetBSD Commit Guidelines §2, archived in oss-ai-policies-gentoo-zig-netbsd-qemu-kernel-ghostty.md#L49]`
  >
  > "Current QEMU project policy is to DECLINE any contributions which are believed to include or derive from AI generated content. This includes ChatGPT, Claude, Copilot, Llama and similar tools." `[QEMU Code Provenance Docs, archived in oss-ai-policies-gentoo-zig-netbsd-qemu-kernel-ghostty.md#L61]`
- **Linux Kernel Documentation (`S级`)** 与 **Daniel Stenberg (`2026-10-22`, `B级`)**：
  > "You are expected to understand and to be able to defend everything you submit. If you are unable to do so, then do not submit the resulting changes." `[Linux Kernel Process Docs, docs.kernel.org/process/generated-content.html, archived in oss-ai-policies-gentoo-zig-netbsd-qemu-kernel-ghostty.md#L81]`
  >
  > "Since spring 2026 the slop reports are practically gone. ... the reports are typically accurate and correct, even if much too wordy." `[Daniel Stenberg, daniel.haxx.se, 2026-10-22, archived in sources/web-archive/programmer-blogs-twitter-hn-2026/curl-stenberg-2025-2026-ai-reports.md#L31-L33]`
- **Yinuo Liu et al. (2026, `A级`)** 论 AI 复现脚本高驳回率与有效报告内部伪影：
  > "In bug reporting, AI-assisted reproduction and diagnosis are associated with higher validity (OR = 2.25 and 1.42), whereas report writing is not. However, AI-generated materials still require verification: maintainers reject 23.53% of AI-generated reproducers, compared with 5.14% of others (Sections 5.3 and 6.3). ... Even within maintainer-confirmed valid reports, a substantial share of detailed artifacts—specifically 32.65% of technical claims and 33.76% of proposed fixes—are ultimately classified as rejected or corrected." `[PDF pp. 2, 16, sources/articles/liu_2026_copilot_or_culprit_ai_oss_bug_reporting/ch01_background_and_related_works.md#L47-L52, ch09_appendix_a_temporal_trend_analysis.md#L194-L198]`

### 4. 本卡核心挂载论断与札记索引
- **精读札记与简报**：`RN-2026-oct-nov-oss-bug-slop-ax-and-governance-boundaries`, `WB-programmer-blogs-twitter-hn-2026`。
- **原子论断卡**：`CLM-oss-policies-2024-2026-gentoo-zig-kernel-ghostty-dco-and-curl`, `CLM-liu-2026-copilot-or-culprit-ai-oss-bug-reporting-burden`, `CLM-willison-ronacher-karpathy-2025-2026-agentic-loop-and-review-deviance`, `CLM-doctorow-2025-reverse-centaur-and-accountability-sink`, `CLM-ensmenger-2010-nato-1968-software-crisis-and-routinization-limits`, `CLM-yu-moon-2026-junior-to-senior-pathway-erosion-in-se`。
