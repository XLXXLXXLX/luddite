---
title: "科技巨头自上而下的 AI 强制令、登录监控与内部 Token 排行榜风暴（2025-04 至 2026-08）：从 Shopify/Coinbase 到 Meta“Claudeonomics”与埃森哲晋升挂钩"
source_url: "https://blog.pragmaticengineer.com/the-pulse-tokenmaxxing-as-a-weird-new-trend/"
retrieved_at: "2026-11-28"
published_date: "2026-04-23"
author: "Gergely Orosz (The Pragmatic Engineer); Joanna Partridge (The Guardian); Matthew Tyson (InfoWorld); Julie Bort (TechCrunch)"
source_tier: "B级"
epistemic_tier: "B级（权威科技新闻与资深工程行业通讯交叉印证：含 CEO 公开备忘录/播客自述、The Information / Financial Times / The Pragmatic Engineer 核实的内部看板数据与在职工程师访谈）"
archive_mode: "structured_research_dossier"
edition_note: "综合核验五份完全开放访问的一手报道与备忘录摘编：(1) The Pragmatic Engineer 2026-04-23 免费特刊（Meta Claudeonomics 60.2 万亿 Token 与 Microsoft 内部榜单）；(2) InfoWorld 2026-08-12 深度评论（Uber Q1 烧光全年预算、Salesforce/DoorDash 配额紧缩）；(3) The Guardian 2026-02-19 报道（Accenture 监控周登录并与晋升挂钩）；(4) MIT Sloan CDO 2025-04-11 对 Shopify CEO Tobi Lütke 备忘录的存档及 Duolingo 备忘录对照；(5) TechCrunch 2025-08-22 对 Coinbase CEO Brian Armstrong 当场解雇拒用 AI 工程师的报道。所有 URL 均经 HTTP 200 核实。"
---

# 从“申请编制先证 AI 不能干”到“30 天狂烧 60.2 万亿 Token”：2025–2026 企业 AI 强制令与算力锦标赛全景档案

## 1. 2025–2026 企业 AI 强制令与监控升级时间轴及统计口径表

| 时间节点 | 企业与决策人 | 核心规训措施 | 核实定量指标与统计边界 |
| :--- | :--- | :--- | :--- |
| `2025-04-07` | **Shopify**（CEO Tobi Lütke 内部备忘录公开） | 宣布“反射性使用 AI（reflexive AI usage）”为全员基本义务；**申请新增人力编制（HC）前必须先证明 AI 做不了**；AI 使用正式纳入绩效与同行评议（Perf & peer reviews） | 覆盖全公司岗位；2026 年后因“AI 垃圾手雷”与刷量风险，将竞争排行榜改为团队仪表盘并加装智能体费用熔断器 |
| `2025-04-28` | **Duolingo**（CEO Luis von Ahn 全员 AI-first 备忘录） | 宣布转向“AI-first”，逐步停用可由 AI 替代的外部合同工（contractors），自动化证明成为招人前提，AI 纳入绩效与招聘 | 引发公众强烈反弹后，von Ahn 向媒体澄清未裁减全职员工，但此前已用生成式 AI 在一年内扩展 148 门语言课程并缩减外包池 |
| `2025-06` | **Microsoft**（开发者事业部总裁 Julia Liuson 指令） | 向管理层传达**“使用 AI 不再是可选项（using AI is no longer optional）”**，要求将 GitHub Copilot 等内部 AI 使用纳入正式绩效评估 | 2026 年 1 月起进一步在内部上线个人 Token 消耗排行榜看板 |
| `2025-08-22` | **Coinbase**（CEO Brian Armstrong 在 Stripe 播客 *Cheeky Pint* 自述） | 为全员采购 Copilot 与 Cursor 席位后在工程大群下达**周五前必须完成激活**的死命令；周六亲自召集未激活者开会，当场解雇无正当理由者 | 解雇人数为“少数几人（a couple people）”，系立威式杀鸡儆猴而非大规模裁员（出差休假者豁免） |
| `2026-02-19` | **Accenture（埃森哲）**（CEO Julie Sweet 战略下内部邮件，*FT* / *Guardian* 披露） | 告知高级经理（Senior Managers）与副总监（Associate Directors）：**晋升领导层的硬前提是“定期采用内部 AI 工具”**，后台每周采集 `AI Refinery` 等工具登录数据 | 全球员工约 **780,000 人**（已培训 550,000 人，年度培训支出 $10 亿）；2025 年 6 月重组为“Reinvention Services”，9 月警告无法重塑技能者将被清退（"exited"） |
| `2026-04` | **Meta**（内部网看板 `Claudeonomics` 曝光，*The Information* / *Pragmatic Engineer*） | 员工利用内网数据搭建排行榜，汇总 **85,000+ 名员工** Token 消耗，前 250 名授予“Token 传奇（Token Legend）”、“会话不朽者（Session Immortal）”头衔；另在正式绩效中引入“AI 影响分” | **单月（30 天窗口）全公司消耗高达 `60.2 万亿（60.2 trillion）` AI Tokens**！按 Anthropic 公开 API 标价折合 **$9 亿美元/月**（企业折扣后仍逾 **$1 亿美元+**）；媒体曝光次日榜单被紧急关停 |
| `2026-Q1 至 08` | **Uber / Salesforce / DoorDash**（*InfoWorld* `2026-08-12` 汇总） | 从“无节制催促全员烧 Token”急转弯为算力配额管制与预算节流 | **Uber 据报在 2026 年第一季度就烧光了全年 AI 预算**；Salesforce 与 DoorDash 被迫转向 API 配额限流，Salesforce 改推与算力脱钩的“智能体工作单元（AWUs）” |

---

## 2. 第一阶段（2025 年春夏）：编制守门员制度与“五天不装 AI 就开除”

### 2.1 Shopify 与 Duolingo 的“编制反证法（Prove AI Can't Do It First）”
2025 年 4 月 7 日，Shopify CEO Tobi Lütke 在 X 上主动公开内部备忘录（见 MIT Sloan CDO 存档页），确立了此后两年硅谷效仿的三大管理模板：（1）全员原型与编码必须默认接入 Copilot、Cursor 与 Claude Code；（2）**招聘举证责任倒置**——任何经理向公司申请增加人类员工或预算前，必须先提交证据证明该工作无法由 AI 完成；（3）将 AI 使用能力写入正式绩效考核表。月底 Duolingo CEO Luis von Ahn 跟进发布“AI-first”备忘录并直言宁可偶犯质量错误也不愿错失时机，直接冲击外包合同工群体。

### 2.2 Coinbase CEO 的周六审判庭（TechCrunch `2025-08-22` 原文核实）
当企业发现单纯发账号仍无法在短期内拉高周活跃率时，行政强制迅速升级。Coinbase CEO Brian Armstrong 在与 Stripe 联合创始人 John Collison 对谈时亲口还原了他绕过温和推进建议、直接在全员 Slack 频道下达最后通牒并开除抵触工程师的过程：
> "I said, 'AI is important. We need you to all learn it and at least onboard. You don’t have to use it every day yet until we do some training, but at least onboard by the end of the week. And if not, I’m hosting a meeting on Saturday with everybody who hasn’t done it and I’d like to meet with you to understand why.' ... I jumped on this call on Saturday and there were a couple people that had not done it. Some of them had a good reason, because they were just getting back from some trip or something, and some of them didn’t [have a good reason]. And they got fired."
> （中文解析：Armstrong 要求所有工程师必须在周末前完成 Copilot/Cursor 入网激活，否则周六直接面见 CEO 解释原因；周六上线后，除休假归来等合理原因外，没有充分理由拒不激活 AI 工具的工程师被当场解雇。Armstrong 自认手法“铁腕（heavy-handed）”且引发内部不满，但意图正是释放“AI 绝非可选项”的震慑信号。）

---

## 3. 第二阶段（2026 年 1–8 月）：登录监控、“Claudeonomics”算力狂欢与生产事故反噬

### 3.1 埃森哲的后台周登录监控与“重塑者（Reinventors）”淘汰机制
据《卫报》（`2026-02-19`）转引《金融时报》查验的内部邮件，拥有 78 万员工的咨询与 IT 服务巨头埃森哲自 2026 年 2 月起开始后台抓取资深管理人员每周登录内部 AI 平台（如 `AI Refinery`）的频次，并将其列为晋升合伙人/领导岗位的硬门槛：
> "The company told senior managers and associate directors that being promoted to leadership roles would require 'regular adoption' of artificial intelligence, according to an internal email seen by the Financial Times. The consultancy has also begun collecting data on weekly log-ins to its AI tools by some senior staff members... Sweet told investors in September that the company would 'exit' employees who were not getting the hang of using AI at work."
> （中文解析：埃森哲将高级经理与副总监的晋升资格直接绑定在内部 AI 工具的后台周登录记录上，并配合 CEO Julie Sweet 此前对华尔街作出的承诺——凡无法重塑技能适应 AI 工作流的员工将被直接“清退（exit）”。）

### 3.2 Meta 的 `Claudeonomics`：8.5 万人竞逐“会话不朽者”与单月 60.2 万亿 Token 奇观
在 Gergely Orosz（*The Pragmatic Engineer*，`2026-04-23`）对多名 Meta 在职工程师的交叉核实中，高压 AI 政绩观在 2026 年春季演变为荒诞的算力炫耀性消费（conspicuous consumption）：
- **榜单机制与天文账单**：Meta 内网汇总逾 **85,000 名员工**的数据，排出前 250 名“Token Legend”与“Session Immortal”，30 天内全司狂烧 **60.2 万亿个 AI Token**（公开 API 标价约 **9 亿美元**，大客户折后仍超 **1 亿美元**）。
- **Meta 内部工程师向 Orosz 披露的三大车间真相（一手亲历证词）**：
  1. **空转刷榜（Massive waste）**：大量开发者彻夜挂机运行类似 OpenClaw 的内部自主智能体，消耗天量 Token 却几乎不产生任何有效业务产出；
  2. **草率 AI 代码直接引发线上高优故障（SEVs / Outages）**：
     > "Outages caused by AI overuse. A dev mentioned that some SEVs were caused by what looked like careless AI code generation; almost like a dev behind the SEV was more concerned with churning out massive amounts of code with AI than with product quality."
     > （中文解析：受访 Meta 工程师指出，公司多起线上严重故障（SEVs）直接源于粗制滥造的 AI 代码生成——闯祸代码背后的开发者显然更关心用 AI 倾泻海量代码冲榜，而非保障线上产品质量。）
  3. **“轨迹日志（Trajectories）”里赤裸裸的废品活，以及训练轨迹采集猜想**：查看内部公开的提示轨迹即可一眼看穿榜首用户产出的全是即抛型垃圾工作（throwaway, wasteful work）。但也有资深 Meta 工程师推测（注：此系受访者对管理层动机的内部推论），管理层起初默许刷榜，隐秘目的之一是收集海量真实工程师—智能体交互轨迹（real-world traces）以训练 Meta 自家下一代编码大模型——直到《The Information》曝光次日引发舆论哗然，Meta 才火速取缔了该排行榜。

### 3.3 2026 年夏的预算爆仓与集体踩刹车（InfoWorld `2026-08-12`）
Matthew Tyson 在 *InfoWorld*（`2026-08-12`）总结道，把 Token 消耗当绩效指标甚至“比考核代码行数（LOC）还要荒谬百倍”——因为它不仅奖励臃肿易碎的代码，更直接奖励在提示词里塞满废话与死循环计费。到 2026 年年中，算力账单反噬全面爆发：**Uber 在 2026 年 Q1 即告耗尽全年 AI 预算**，**Salesforce 与 DoorDash** 从强推使用急转为严格配额限流（rationing API costs），宣告了第一波粗放式“Token 唯生产力论”的破产。
