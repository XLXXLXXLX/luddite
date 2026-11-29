---
source_url: "https://addyo.substack.com/p/avoiding-skill-atrophy-in-the-age"
retrieved_at: "2026-11-28"
published_date: "2025-04-25"
author: "Addy Osmani（资深工程负责人，addyo.substack.com）& Justin Smestad（资深工程师，evalcode.com，2026-04-26）& Namanyay Goel（独立开发者，nmn.gl，2025-02-14）"
edition_note: "三篇聚焦初级程序员成长断梯、技能萎缩与带教重构的个人博客合卷，非全文复制。均经 HTTP 200 直接核验：（1）Addy Osmani 文发表于 2025-04-25（约 3,489 词，HN 373 pts）；（2）Justin Smestad 文 https://evalcode.com/posts/if-you-stop-hiring-juniors-your-seniors-own-you/ 发表于 2026-04-26（约 1,546 词，HN 117 pts，声明个人观点不代表雇主 Shopify）；（3）Namanyay Goel 文 https://nmn.gl/blog/ai-and-learning 发表于 2025-02-14（约 1,132 词，HN 115 pts）。"
epistemic_tier: "B级"
title: "Osmani, Smestad & Goel (2025–2026)：初级程序员成长断梯与带教重构——“人形剪贴板”技能萎缩、追问边界时的茫然凝视，以及停招新人如何把薪酬命脉拱手让给老员工"
---

# 初级程序员的两难、技能萎缩与组织议价权反噬（2025-02 至 2026-04）

- **文献一 URL**：<https://addyo.substack.com/p/avoiding-skill-atrophy-in-the-age>（Addy Osmani，2025-04-25，约 3,489 词）
- **文献二 URL**：<https://evalcode.com/posts/if-you-stop-hiring-juniors-your-seniors-own-you/>（Justin Smestad，2026-04-26，约 1,546 词）
- **文献三 URL**：<https://nmn.gl/blog/ai-and-learning>（Namanyay Goel，2025-02-14，约 1,132 词）

## 1. 核心技能再生产与劳资议价机制拆解

### A. Namanyay Goel & Addy Osmani：从“Stack Overflow 灰胡子辩论”到“人形剪贴板（Human Clipboard）”与技能萎缩
1. **快交付假象下的“眼神空洞（Blank Stares）”**：
   Goel 记录了与 2025 年入行初级开发者交流时的普遍震动：他们 24 小时挂着 Copilot、Claude 或 GPT，功能交付速度前所未有，但一旦追问**“为什么选这种写法而不是另一种？边界情况（edge cases）怎么处理？”**，现场只剩一片死寂与茫然凝视（*"Crickets... Blank stares"*）。过去新人被迫在 Stack Overflow 上阅读多位资深老手围绕同一问题的争辩，虽然慢，却在摩擦中习得了“他人是如何思考系统的”；如今一键粘贴报错换取现成补丁，彻底短路了苦熬（struggle）锻造心智模型的过程。
2. **“人形剪贴板”与多巴胺依赖成瘾**：
   Osmani 在 3,489 词长文中结合微软/CMU 批判性思维退化研究与一线开发者自白（含从业 12 年老手坦承自己退化为**“人形剪贴板 I’ve become a human clipboard”**，连报错栈都不再读完就直接丢给 AI，一旦 5 分钟内 AI 没吐出答案就焦躁抓狂；以及评论区开发者 Andrew Childs 自述主动关掉 Copilot 自动补全以防注意力被持续打断），提炼出四重萎缩征兆：**调试绝望症（跳过断点调试器）、盲目粘贴、全局架构拼图能力退化、基础语法与 API 记忆消退**。当整个团队每个人各自拄着 AI 拐杖单干时，“耳濡目染的学徒渗透（learning by osmosis）”断裂，团队的“巴士系数（bus factor）”甚至异化为“如果 AI 服务宕机，我们全组研发是不是当场瘫痪？”。
3. **自救与带教实操处方**：
   Osmani 汇总了一线工程师对抗退化的具体操练：设立每周一天彻底断网手写查原版文档的 **“无 AI 日（No-AI Days）”**（哪怕起初觉得自己“变慢、变蠢”）、强制执行“开卷考试铁律”（求助 AI 前必须先独立硬啃排障 15–30 分钟并写出伪代码假设）、以及对 AI 产出实施红队挑错与行级解释复盘。

### B. Justin Smestad（`evalcode.com`，2026-04-26）：停招初级工程师的政治经济学反噬——“你的高级工程师将彻底拿捏你”
跳出温情脉脉的“代际道德义务论”，Smestad 从企业 CFO 最恐惧的**劳资议价杠杆（Leverage）**切入，剖析“用 AI 替代初级岗、只留高级工程师”为何是自掘坟墓：
1. **初级员工是企业的“薪资保险（Salary Insurance）”与梯队板凳**：
   高级工程师掌握业务上下文与历史暗坑，如果公司在三年前停招了初级工程师、中间没有任何成长起来的腰部替补板凳（bench），当资深骨干提出“不涨薪 40% 我就走人”时，管理层将毫无还手之力；更致命的是，软件业大量资深工程师已积累早期房产与大厂股票实现财务独立（FIRE），他们说“不干了去海边写开源”绝非虚张声势——**砍断初级管道等于把全司技术命脉交给一群随时可以拂袖而去的“高薪志愿者”**（正如今日天价难求的 COBOL 维护者）。
2. **如何重新设计 AI 时代的初级学徒路径**：
   Smestad 承认旧式“靠写样板代码（boilerplate）练手”的学徒路径确实已碎，企业必须主动投入管理精力设计新阶梯：**让初级工程师从写样板代码转向审查 AI 产出、追踪为什么某段看似合理的生成代码实际上埋了雷（tracing why a generated change is wrong），并紧挨着资深工程师耳濡目染地吸收工程判断力而非单纯背语法**。这一投入在第一季度绝不省钱，却是避免 2030 年陷入无人接班绝境的唯一出路。

## 2. 精确原文短引

> "Every junior dev I talk to has Copilot or Claude or GPT running 24/7. They’re shipping code faster than ever... Sure, the code works, but ask why it works that way instead of another way? Crickets. Ask about edge cases? Blank stares." — Namanyay Goel (2025-02-14)

> "‘I’ve become a human clipboard’ he laments, blindly shuttling errors to the AI and solutions back to code. Each error used to teach him something new; now the solution appears magically and he learns nothing." — Quoted practitioner confession in Addy Osmani (2025-04-25)

> "Leverage is what keeps a CFO up at night. And if you stop hiring junior engineers, you just handed all of it to your senior workforce... Companies have to design a new path: reviewing AI output, tracing why a generated change is wrong, learning the codebase well enough to know when the agent is making a plausible mess, and sitting close enough to senior engineers to absorb judgment instead of just syntax." — Justin Smestad (2026-04-26)

## 3. 在场见证与外推边界（Epistemic Boundary）

- **在场见证与从业者自述**：Goel 对初级开发者答不出边界条件的观察、Osmani 收录的“人形剪贴板”与“每周无 AI 日”实践、Smestad 披露所在雇主（Shopify）在 2026 年逆势扩大早期职业校招，均属业内实名从业者的一手观察。
- **边界限定**：注意 Namanyay Goel 文末同时推介其自研 AI 上下文工具、Addy Osmani 文末预告其 O'Reilly 新书，阅读时须将其前半部分的一线痛点诊断与后半部分的工具/方法论倡导加以区分；Smestad 关于“2030 年停招企业必爆发接班危机”属基于师徒制经济史与 COBOL 先例的中期推演。
