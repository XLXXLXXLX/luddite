---
source_url: "https://ludic.mataroa.blog/blog/ai-mania-is-eviscerating-global-decision-making/"
retrieved_at: "2026-11-28"
published_date: "2026-07-18"
author: "Ludicity / Nikhil Suresh（澳大利亚数据基础设施顾问与软件工程师，独立博客 ludic.mataroa.blog）"
edition_note: "结构化研究摘录，非全文复制。HTTP 200 直接读取，发表于 Mataroa 独立博客平台（2026-07-18，全文高达 6,207 词，HN 469 pts）。注意与库内已有的早期短文 Contra Ptacek 严格区分，本文为 2026 年 7 月全新长篇田野观察。区分作者团队亲身经手项目的微观见闻与关于全球企业全盘失败率的宏观断言。"
epistemic_tier: "B级"
title: "Ludicity (2026-07, Mataroa 6200词长文)：《AI Mania Is Eviscerating Global Decision-Making》——职场 AI 洗白、挂机刷 Token 看网飞、2000 行垃圾 PR 消耗战与高管囚徒困境"
---

# Ludicity：《AI Mania Is Eviscerating Global Decision-Making》（`ludic.mataroa.blog`，2026-07-18）

- **原始链接**：<https://ludic.mataroa.blog/blog/ai-mania-is-eviscerating-global-decision-making/>
- **作者背景**：独立数据工程咨询顾问与资深工程师（`ludic.mataroa.blog`），过去一年主导所在咨询公司全部销售与绝大部分技术交付，并累计与全球各行业一线技术人员至财富 500 强/标普 500 董事进行了约 **300 次**一对一私下深谈。
- **文本体量与发表时间**：2026-07-18，约 **6,207 词**。

## 1. 核心组织病理与车间微观抵抗机制拆解

1. **“异端格杀勿论”的信仰表忠与反向“AI 洗白（AI-Washing）”**：
   在作者观察的几乎所有 500 人以上大中型机构中，质疑 AI 适用边界已成职场自杀；甚至发生过手握重金的雇主**解雇业绩最顶尖的骨干工程师，仅仅因为他们没用大模型就做出了该业绩**。面对荒诞的行政强制，一线专家演化出两种隐蔽的车间反制（日常卢德式怠工/伪装）：
   - **手工干活、谎称 AI 生成**：资深工程师照常凭几十年专业经验手工写出高质量方案，汇报时故意撒谎说“这是 Claude 生成的”，以此安抚不懂技术的管理层；
   - **副目录空转刷榜（Token Leaderboard Sabotage）**：面对“按 AI 账单/Token 消耗量排座次、越高越好”的畸形考核，擅长系统优化的工程师另开一个并行的仓库副本，下令让 AI 循环把整个 Go 代码库重写成 Zig（或让模型互相提问自循环），产物直接丢弃，自己则在旁边安心处理真工作甚至看 Netflix——“至今没有一个人被抓包”。
2. **2,000 行烂代码 PR 的单向消耗战与管理层 AI 废话沟通**：
   - 作者向读者发出极冷峻的生存预警：如果你被迫日复一日审查同事用 AI 倾泻出来的 **2,000 行级别巨型低质 PR**，不要幻想能说服对方收手——组织一定会先把你榨干累垮再开除你，唯一理性的自救是趁还有精力立刻把工作降速、像已经被裁一样找下家。
   - 当直属经理都开始用一眼假的大模型套话敷衍回复下属时，这标志着沟通契约的彻底死亡（作者讽刺：你用 AI 生成套话怼回去甚至不会受罚，因为狂热信徒反而欣慰于你也“拥抱了工具”）。
3. **“先证明 AI 干不了才给招人”的猎巫闭环与项目贴牌**：
   针对众多大厂公开宣称的新人事规矩——“申请新增编制（HC）前必须先证明已尝试用 AI 解决”，作者揭穿了未写进通稿的后半句：**如果你用了 AI 之后坦白说还是干不完、仍需招人，你就会被贴上“不会用 AI（bad at AI）”的标签并沦为下一轮裁员名单首选**。同样，常规的 Oracle 迁 Snowflake 数据库工程为了过审拿预算，被迫硬塞一个注定因权限失败的“LLM 自动转译 SQL”前戏，事后全靠人工手改，结项汇报却包装成“AI 战略大捷”。
4. **高管与客户之间的“持枪对峙”协调博弈（Coordination Problem）**：
   作者在与某财富 500 强技术清醒派高管私下深谈时发现，并非所有吹嘘“100 倍提效”的高管都是傻子：因为大客户方的高管已经在董事会上吹出了“AI 提效百倍”的牛皮，一旦乙方高管公开讲真话指出这在工程上不可能，就等于当众打脸甲方高管是骗子或蠢货，直接导致千万级企业合同被愤怒取消、自己被董事会撤职。于是全球企业高管陷入无人敢先放枪承认皇帝没穿衣服的多边囚徒困境。

## 2. 精确原文短引

> "Checking out a parallel copy of our Go repository and telling the AI to rewrite the whole thing in Zig while I work on something else just so I can keep my job. I hate this shit so much. My job has usage tracking and quotas. I don’t use it for actual work, I just spin it up and disregard the output." — Quoted first-hand testimony of a software engineer in Ludicity (2026-07-18)

> "Several of my peers now 'AI-wash' their work... They just do the work, the same way they have for decades, and say Claude did it."

> "If you’re being asked to review huge volumes of terrible AI code, just assume that the organisation is going to burn you out and fire you. You will not convince the person drowning you in 2000 line PRs to stop."

> "Many companies have actively publicized that this is their new hiring policy – when a member of staff requests additional headcount, they must demonstrate that they have tried to use AI first. The part that’s being left out is that if you say you used AI and still need the help, you will be labelled 'bad at AI' and potentially laid off."

## 3. 在场见证与外推边界（Epistemic Boundary）

- **在场见证（高信度）**：作者本人销售演示 Snowflake Cortex（约 92% 准确率警告被客户完全无视、抢着掏信用卡，迫使作者团队撤下演示并拒接纯 AI 实施单）、Oracle-to-Snowflake 迁移人工兜底贴 AI 标签，以及同行私下提供的“开 Go 副本转译 Zig 应付配额监控”引语，均属一手咨询田野与同行证词。
- **边界限定**：文中声称“我们团队一年半内观察到的所有企业 AI 项目成功率为 0%”存在显著的**外部救火顾问样本选择偏误**（经营顺畅或小步提效的内部团队未必聘请外部数据顾问，且作者本人对 AI 泡沫持鲜明批判立场），严禁将“0% 成功率”当作全行业随机抽样统计定论。
