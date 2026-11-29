---
title: "Anthropic Economic Index & Agentic Work Series (Jan–Nov 2026): Primitives, Agent Autonomy, Claude Code Expertise, Cadences, and Enterprise Reorganization"
author: "Anthropic Economics & Societal Impacts Teams (incl. Nathan Wilmers, Maxim Massenkoff, Peter McCrory et al.)"
publication: "Anthropic Research Reports (anthropic.com/research)"
published_date: "2026-11-23"
source_url: "https://www.anthropic.com/research/economic-index-june-2026-report"
retrieved_at: "2026-11-28"
edition_note: "直接通过 HTTP 200 读取 Anthropic 研究门户 2026 年 1 月至 11 月公开发布的五份核心报告原文：Economic Primitives (2026-01-15)、Measuring Agent Autonomy (2026-02-18)、Claude Code Expertise (2026-06-16)、Cadences (2026-06-26) 与 Working with AI (2026-11-23，含 MIT Sloan 劳动社会学家 Nathan Wilmers 合著)。因属模型厂商自有平台遥测与客户访谈报告（非外部同行评议期刊），严格按本库铁律定为 B 级，并在文末单列厂商利益位置与样本选择偏误。"
source_tier: "B级"
epistemic_tier: "B级"
archive_mode: "structured_research_dossier"
language: "zh"
---

# Anthropic Economic Index 与智能体软件劳动实测系列报告（2026 年 1 月–11 月）

> **归档说明**：结构化研究档案（`B级` 行业一手平台遥测与企业田野访谈报告）。完整核验 2026 年 1 月至 **2026 年 11 月 23 日** Anthropic 经济团队与社会影响团队发布的五份关键报告，重点提取软件工程任务占比、指令性自动化 vs 协作增强比例演进、**Claude Code 自主运行跨度与人类干预频率**，以及企业裁减离岸外包与代码审查瓶颈的一手定性证据。

## 一、2026 年五份已核报告清单与精确统计分母

| 发布日期 | 报告标题与核验 URL | 精确样本分母与时间窗 |
| :--- | :--- | :--- |
| **2026-01-15** | *Anthropic Economic Index: Economic Primitives*<br>`https://www.anthropic.com/research/anthropic-economic-index-january-2026-report` | **2025 年 11 月**（Opus 4.5 发布前夕）匿名化 `Claude.ai` 与第一方 API（`1P API`）对话抽样；覆盖逾 **3,000 项**工作任务与五大“经济原语”维度 |
| **2026-02-18** | *Measuring Agent Autonomy*（Societal Impacts Team）<br>`https://www.anthropic.com/research/measuring-agent-autonomy` | 数百万次人类—智能体交互（涵盖 **Claude Code** 与公共 API 工具调用流量），追踪 3 个月跨模型版本的自主运行时长与中断率 |
| **2026-06-16** | *Claude Code Expertise*（Economics Team）<br>`https://www.anthropic.com/research/claude-code-expertise` | **2025 年 10 月至 2026 年 4 月**共 7 个月内，来自约 **235,000 名用户**的约 **400,000 次**交互式 Claude Code 会话（CLI、Claude.ai 及桌面端） |
| **2026-06-26** | *Anthropic Economic Index report: Cadences*<br>`https://www.anthropic.com/research/economic-index-june-2026-report` | 每日连续高频遥测切片（拆分 Claude 对话/Cowork 与 `1P API` 月度聚合），并首次链入 **2026 年 4 月启动的 Anthropic Economic Index Survey** 用户感知调查 |
| **2026-11-23** | *Working with AI*（Nathan Wilmers, Maxim Massenkoff, Peter McCrory）<br>`https://www.anthropic.com/research/working-with-ai` | 对 **58 家 Anthropic 企业客户**开展的 **66 场深度访谈**（由 MIT Sloan 劳动社会学家 Nathan Wilmers 领衔合著） |

*(注：同团队另于 2026-03-05 发布 Massenkoff & McCrory 的实测暴露度报告 `/research/labor-market-impacts`，2026-03 发布 Learning Curves `/research/economic-index-march-2026-report`，2026-09-09 发布 2030 宏观情景模型，2026-10-16 发布 `/research/ai-expectations-gap` 与内部就业报告。)*

---

## 二、编程任务迁移与“自动化 vs 增强”双轨分化（2026-01 *Primitives* & 2026-06 *Cadences*）

1. **编程任务绝对主导与向 Agent/API 管道迁移**：
   - 在 2026 年 1 月报告中，`Claude.ai` 上虽识别出逾 3,000 种工作任务，但**排名前 10 的高频任务独占全部抽样对话的 24%，且绝大多数为编程相关任务**；美国各州人均使用率差异主要由当地“计算机与数学专业人员”占劳动力比重解释。
   - 至 **2026 年 6 月 *Cadences* 报告**，研究团队明确指出：**“聊天记录已不再能完整捕捉人们如何使用 AI”**（*“With the rapid growth of Claude Code and Cowork, Claude sessions now increasingly consist of long-running agentic tasks. Chat transcripts no longer fully capture how people are using AI”*）。复杂的后端架构设计、API 调试与数据存储任务大规模迁往 **Claude Code** 与 **`1P API`** 多步循环调用。
2. **协作增强（Augmentation）vs 指令性自动化（Automation）的渠道裂变**：
   - 在消费者/网页端 **`Claude.ai`** 对话中，**增强模式（用户学习、迭代修改或获取反馈）微升至略超 50%（just over half）**；
   - 相反，在第一方程序化接口 **`1P API`** 与智能体工作流中，**自动化/全权委托（automated use）占据压倒性主导**。
3. **高薪职业的非工作时间延伸（*Cadences* 工作周节律实测）**：
   - 聊天与 Cowork 中的个人生活用途占比从工作日的约 **35%** 跃升至周末的**略低于 50%**；在 Claude Code 中，周末降幅最大的请求簇为**后端架构（backend architecture）、API 调试（API debugging）与数据存储**，升幅最大的则是 AI 智能体设计、量化交易与游戏开发。
   - **高薪阶层的隐形加班信号**：按美国劳工统计局（BLS）职业工资四分位数拆分，夜间与周末仍在执行的工作类查询**系统性地向最高工资四分位职业（如计算机程序员、营销经理）倾斜**，而底部两个工资四分位职业（如电话营销、文书）的夜间/周末占比显著萎缩。

---

## 三、智能体自主运行跨度（Autonomy Horizon）与人类监督介入实测（2026-02 & 2026-06）

### 1. *Measuring Agent Autonomy*（2026-02-18）核心遥测指标
- **软件工程占公共 API 智能体活动的近 50%**：在配备外部工具调用能力（运行代码、调用外部 API、跨智能体通信）的公共 API 流量中，**软件工程独占近一半（nearly 50%）**，医疗、金融与网络安全处于早期渗透阶段。
- **自主无中断运行跨度 3 个月内近乎翻倍**：在最长运行分位的 Claude Code 会话中，智能体在停止前连续自主工作的时长在三个月内从**不足 25 分钟跃升至超过 45 分钟**。关键发现在于：这一增长**跨模型版本呈平滑上升**，说明既有模型具备高于实际被授予程度的自主潜力，跨度拉长主要源于**用户在实践中逐步放宽授权边界（behavioral adaptation）**。
- **“全自动批准（Auto-approve）翻倍 + 高频主动打断”的熟练工监督悖论**：
  - 新手用户仅有约 **20%** 的会话启用“全自动批准（full auto-approve，不再逐条审批每次工具操作）”；随着用户使用经验积累，启用全自动批准的会话比例**升至 40% 以上**。
  - 然而，**经验丰富的用户在放开事前逐条审批的同时，事中主动打断（interrupt）智能体的频率反而更高**——即监督模式从“逐行事前签字”转向“放任流式执行 + 发现偏航即时急停”。
- **智能体自发停机求证频率逾人类打断两倍**：在最复杂的任务上，Claude Code **主动暂停向人类请求澄清（agent-initiated stops for clarification）的频率是人类主动打断它的两倍以上**。

### 2. *Claude Code Expertise*（2026-06-16，约 40 万会话 / 23.5 万用户）劳动分工实测
- **高强度嵌入日常工时**：自 2025 年末以来，包含编码智能体活动的 GitHub 项目占比翻了一倍以上；Claude Code 活跃用户**平均每周使用该工具长达 20 小时**。
- **构想与执行的重新切分**：原文概括典型会话中的人机分工为：**“人类做出绝大多数规划决策（做什么，what to do），而 Claude 做出绝大多数执行决策（怎么做，how to do it）”**。在 2025 年 10 月至 2026 年 4 月的七个月内，用于单纯调试（debugging）的会话占比**下降近一半**，使用重心转向端到端部署运行代码、数据分析与非代码文档撰写；对标自由职业平台报价估算的典型单次任务经济价值平均上升约 **25%**。
- **领域专长（Domain Expertise）压倒纯语法熟练度**：用户带入会话的领域专长越深，每条指令驱动 Claude 完成的工作量越大、错误恢复越快；但在编码任务达成率（以通过测试或提交代码等可验证证据衡量）上，**非软件工程职业的领域专家已接近职业软件工程师的平均成功率**，且中级用户与顶尖专家之间的成功率差距较小。

---

## 四、企业组织重构、离岸外包削减与专家抵制（Wilmers, Massenkoff & McCrory, 2026-11-23）

在 2026 年 11 月 23 日发布的 **58 家企业、66 场深度访谈**报告 *Working with AI* 中，MIT 劳动社会学家 Nathan Wilmers 与 Anthropic 经济学家记录了与公开“AI 裁员潮”叙事截然不同的企业内部实况：

1. **本土直接裁员极少，但“少招人 + 砍离岸外包合同工”普遍发生**：
   - 原文直陈：*“Across our interviews, we saw very few examples of domestic layoffs that were driven by AI automation. Although some companies reported hiring more due to AI, most companies reported hiring less due to AI. Many also reported reducing their use of contractors, particularly offshore ones.”*（受访企业几乎未见由 AI 自动化直接触发的本土正式工裁员，但**多数企业因 AI 减少了新招聘**，且**许多企业削减了外部承包商、尤其是海外离岸外包人员**，对国际商业服务外包业构成早期冲击预警）。
2. **代码生成提速后的下游瓶颈转移**：当编码环节大幅提速后，未被 AI 加速的环节——如**代码审查（code review）、销售与战略决策**——成为卡住整体交付的新组织瓶颈。
3. **自上而下强制推行引发监控恐惧与资深专家抵制**：管理层若锁定特定工作流自上而下强推自动化方案，往往触发员工的**岗位不安全感、对职场监控（workplace surveillance）的恐惧，以及来自核心领域专家的抵制**——而企业恰恰必须依赖这些专家的隐性知识才能搭建起稳健的工作流。高价值采纳企业转而采取“拓宽岗位职责边界（broadening roles）”策略，将员工重新部署至 AI 无法胜任的瓶颈判断环节，并为非开发人员搭建内部编码基础设施。

---

## 五、信源位置性与方法论局限（`B级` 审慎定级依据）

1. **厂商自研定位与客户选择偏误**：全部遥测与企业访谈均采集自 Claude / Claude Code 活跃用户与 Anthropic 签约企业客户，天然高估前沿工具重度采纳者的生产率乐观预期（如 *Cadences* 第 3 章调查显示最深度自动化用户对未来一年薪酬与岗位安全最乐观，这包含显著的幸存者与早期采纳者自选择效应）。
2. **会话内“测试通过”不等同于长期系统可维护性**：`Claude Code Expertise` 以单次会话内“测试通过或代码提交”定义任务成功，无法观测数周后的代码回滚、架构腐化或下游审查员的认知负荷（须与本批次归档的 `METR` 随机对照试验及 `DORA / GitClear` 稳定性遥测交叉对读）。
