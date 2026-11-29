---
title: "三份允许或禁止把 AI 带进面试的一手文本（2025-06 至 2025-10）：Canva 工程博客、Anthropic 候选人指南、CoderPad 对 Meta 试点的引述"
source_url: "https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/"
retrieved_at: "2026-11-28"
published_date: "2025-06-11"
author: "Simon Newton（Canva）；Karl Hörnlund（Canva）；Anthropic 候选人指南；Frank Hauben（CoderPad）"
source_tier: "S级"
epistemic_tier: "Canva 与 Anthropic 为公司自己的页面（S）。Meta 的措辞目前主要经 CoderPad 2025-10-30 厂商博客引用（B），候选人攻略站降为在场体感，不升为官方政策。"
archive_mode: "structured_research_dossier"
edition_note: "Canva 博文经搜索索引全文级摘录与 The Register、Cybernews、India Today 2025-06-11/12 的同步报道核对。Anthropic 指南 URL https://www.anthropic.com/candidate-ai-guidance ，页面标注更新于 2025-07-10。直连 anthropic.com 在本环境被 SSRF 拦截。"
---

# 同一年里，三家公司把“会用 AI”定义成相反的考试科目

## 1. Canva：不是允许，是坚持（2025-06-11）

Canva 平台负责人 Simon Newton 在工程博客发表 *Yes, You Can Use AI in Our Interviews. In fact, we insist*（**2025-06-11**）。可核对的原意：

- 后端、机器学习与前端候选人被**期望**在技术面试中使用 Copilot、Cursor 和 Claude。
- 公司前后端工程师里，近一半已是某款 AI 辅助编程工具的日活用户。工程师用它做原型、读大型代码库、生成代码。
- 旧的 Computer Science Fundamentals 轮要求候选人自己写算法与数据结构。Newton 写：这等于让人在不用入职后实际会用的工具的情况下解题，因而测不到真实表现。
- 他们用 AI 试做了旧题，工具在数秒内给出正确且文档齐全的解答，常常不需要追问。
- 新能力项名为 **AI-Assisted Coding**，**取代**后端与前端的 CS 基础筛选。题目是更含混的产品题，不能靠一条提示词做完。公开例子是为一座繁忙机场做起降控制系统。候选人用自己的编辑器和自己的助手，从空项目开始。
- Newton 称试点里这种面试对候选人和面试官都更投入，并给出更强的绩效预测信号。这是公司自评，没有公开预测效度表。

Karl Hörnlund **2025-10-20** 的面试官长文 *AI Interview Success* 把评分从“会不会调用工具”改写成三件一起看的事：工程问题求解、对模型输出的批判性修订、以及在写代码之前把范围和架构问清楚。强候选人的模式是先规划、再把小任务交给模型、再审每一段生成结果。弱模式是把整题交出去然后念答案。

*The Register*（Simon Sharwood，**2025-06-11**）把这篇博文报道成：Canva 不会雇不擅长这些工具的开发者。报道没有超出 Newton 的文本。

## 2. Anthropic：准备阶段用 Claude，直播面试是你自己（2025-07-10）

`anthropic.com/candidate-ai-guidance`，*Guidance on Candidates' AI Usage*，检索所见更新日 **2025-07-10**。阶段划分：

| 阶段 | 指南原文级表述 | AI |
| :--- | :--- | :--- |
| 申请材料 | 先自己写初稿，再用 Claude 修改表达。禁止用它编造没做过的经历 | 有条件 |
| 带回家的测评 | 除非另行写明，否则不要用 Claude。若某题允许，会明确写 “You may use Claude for this coding challenge” | 默认否 |
| 面试准备 | 鼓励用 Claude 研究公司、练答案、准备问题 | 是 |
| 直播面试 | “This is all you–no AI assistance unless we indicate otherwise.” | 默认否 |

指南同时披露 Anthropic **自己**用 Claude 写职位说明、出面试题、起草候选人通信、分析招聘指标、转录面试、寻找人选。二手导读（Prepti，**2026-10-19** 重读该页）写：指南还称不会用申请人数据训练 Claude，也不会让 Claude 做雇用决定。后半句本会话没有从被拦截的原页逐字核完，引用时应停在“公司说它在招聘流程里使用 Claude，并要求候选人对等透明”。

职业页面写技术面试在 Google Meet 上进行，工具是 Colab 与 CodeSignal，可以查文档，但默认的直播轮不是 AI 协作轮。这与外面“Anthropic 强制带 AI 面试”的概括相反。Anthropic 卖的是模型，考的仍是不靠模型的当场推理，除非某一轮白纸黑字开了例外。

## 3. Meta：试点被供应商写成“这不是作弊”（2025-07 内部消息，2025-10-30 公开博文）

可以稳妥引用的链条：

1. **404 Media，2025-07**：内部消息称 Meta 将允许部分编程候选人使用 AI，格式被描述为更接近未来员工的开发环境，并招募员工做模拟。本会话未打开 404 原文，只保留这个日期作为 CoderPad 文中的前史。
2. **CoderPad 博客，Frank Hauben，2025-10-30**，*AI in the interview isn’t cheating—it’s the job. Just ask Meta.* 厂商写道，Meta 的招聘团队正在用 CoderPad 试点 **AI-enabled coding interviews**，让候选人使用与在职相近的助手。文中引用招聘团队的两句：
   > It’s not ‘cheating,’ it’s how the job is evolving.
   > AI has fundamentally changed the way software is developed… Our modernized AI-enabled interview is a better representation of our work and of our mission.

CoderPad 文档（**2026-07-02** 更新）写：AI Assist 在所有 pad 上可用，但是否打开由面试官决定；可选 GPT、Claude、Gemini、Llama；**所有提示词和输出都会保存，供回放**。面试官还可以有一个候选人看不见的私人助手，用来分析代码和建议追问。这意味着“允许用 AI”同时是一次对候选人提示轨迹的录制。

候选人攻略站（2026 年 10–11 月）描述的格式是约 60 分钟、三栏 CoderPad、现成的小项目加测试、模型会错因而要抓住错。这些是在场体感，互相之间有细节冲突，**不能写成 Meta 的官方大纲**。同样不能确认的是“E7 以上只剩一轮 AI 编程”一类攻略站断言。

## 4. 分裂不是态度，是考的劳动不同

Canva 和 Meta 试点把“指挥、缩小任务、发现错误”设为被测量的劳动。Anthropic、以及 Computerworld 所记的 Google 虚拟面试，把同一件事设为失格。Shopify 工程负责人 Farhan Thawar “远程面试不禁 AI”的话只出现在辅导站转述里，本会话没有他的原始演讲或帖子，**不收入事实表**。
