---
title: "绩效评语的生成与“AI 影响分”（2025-11 至 2026-11）：Meta 内部助手 Metamate、经理提示词指南，以及不能当成证据的内容农场故事"
source_url: "https://www.bwpeople.in/article/meta-urges-workers-to-use-ai-tool-for-performance-reviews-following-job-cuts-579225"
retrieved_at: "2026-11-28"
published_date: "2025-11-11"
author: "BW People 转 Business Insider；pyn.ai 经理指南；Hot Paths 对 Gusto / Typeform 的综述"
source_tier: "B级"
epistemic_tier: "B级。Metamate 的引语经商业报道转述，不是 Meta 官方备忘录。经理指南是厂商操作手册。Medium 上的“我用 AI 给 24 名工程师排名”在付费墙后，且文体像合成故事，不采信。"
archive_mode: "structured_research_dossier"
edition_note: "Block、Microsoft 与 Shopify 把工具使用绑进绩效的部分，库内已有卷宗，此处只交叉引用，不重复抄录。本卷宗补的是评语文本本身如何被模型起草。"
---

# 当评语和自评都由模型起草，绩效档案记的是流畅度

## 1. Meta：裁完 AI 部门之后，鼓励用内部模型写年终评语

BW People **2025-11-11** 转 *Business Insider*：Meta 在从其人工智能组织裁掉大约 **600** 人之后数日，推动员工使用内部助手 **Metamate** 起草年终绩效评语。报道中的产品描述是：Metamate 类似商用聊天机器人，但吃的是内部文档、项目讨论和沟通历史，能汇总成绩、整理反馈、概括贡献。

Joseph Spisak（报道中的身份是 Meta 超级智能实验室产品总监）在 Sunnyvale 的 TechEquity AI Summit 上说，他用 Metamate 生成自己的评估草稿。BW People 引用的大意是：它几乎像一份他做过什么、收到过什么反馈的流水账，并能在几秒内给出摘要。

同一报道写明两件限制，引用时必须留下：

- 各团队使用程度不同。
- **公司没有把 AI 起草评语规定为强制。** 有的员工用它列大纲，再亲手改语气和细节。

更早的公开管理层表态（Hot Paths **2026-08-13** 一文综述，原文更早）：Meta 在前一年告诉员工，将把 **“AI driven impact”** 写进绩效评审的核心部分。这与“用模型写评语”是两件制度。一件考核你是否用 AI 做出了被承认的影响，一件用 AI 生产考核文本。二者会叠在同一次年终流程里。

本会话没有打开 *Business Insider* 原文（付费墙，不绕过）。600 人这个裁员数字以 BW People 的转述为准，不与 2025 年初 Meta“低绩效约 5%”的另一轮裁员合并。那一轮的公开备忘录不在本卷宗的核对范围内，不要写成同一个事件。

## 2. 经理侧的操作手册承认评语已经在被粘贴

pyn.ai **2026-11-19** 的指南面向“周五要交评语的经理”。它提供七条可在 ChatGPT 或 Claude 里使用的提示词，然后要求：

- 用公司的 ChatGPT Business/Enterprise 或 Claude Team/Enterprise，不要用个人账号。
- 去掉姓名，改成 “the employee”。
- 证据和判断留在人这边。指南写：The evidence is yours. The judgment is yours.

这是一家人力软件厂商的合规话术，不是对经理实际行为的调查。它的证据价值在于：到 2026 年 11 月，**“把评语交给通用模型”已经被产品化成一份带隐私警告的手册**。警告本身说明默认路径是把人事文本贴进对话。

Hot Paths 同一类综述还记下两则管理者口述，都是单点，不能外推：

- Gusto 在季度评审里把员工放进五种 AI 原型，从尚未自己使用的 “observers” 到把 AI 变成常规工作并“持续得到更好结果”的 “integrators”。
- Typeform 工程副总裁 Stefan Camilleri 对工程师的问题是：给了新工具之后你快了多少。他补充速度不够，还期待更少的人交出更有野心的产出。

## 3. 明确不收入的文本

`javascript.plainenglish.io` 上 **2026-11-17** 的会员文章 *I Let AI Rank Our 24 Engineers* 以第一人称叙述一位工程负责人用模型给 24 人打分、险些毁掉团队。全文在付费墙后。标题、节奏和“排名第二十三的人揭示了系统看不见的劳动”的结构与大量合成管理故事相同。**本知识库不把它当成发生过的事件。**

Technology.org **2025-11-28** 的 *LLM-Assisted 360 Reviews* 是一份劝经理用模型生成量规和摘要的操作文，没有样本、没有公司、没有偏差测量。只说明这类文本已经在流通。

## 4. 与代码遥测末位制度的关系

库内已归档、此处不展开的制度事实：Shopify（2025-04）把 AI 使用写入绩效；Microsoft 开发部门（2025-06）称使用 AI 不再可选并进入考核；埃森哲（2026-02）把部分高级经理的周登录与晋升绑在一起；Meta、微软与亚马逊在 2026 年出现过个人 Token 或使用排行榜，随后有关停或训诫。材料在 `2025-2026-ceo-ai-mandates-leaderboards-and-perf-surveillance.md`。

那些看板计量的是消耗和登录。本卷宗计量的是**评语的作者身份**。当自评、同事反馈摘要和经理评语都可以由同一个内部模型从聊天记录里抽出，档案里的“影响”会向善于留下可摘要文本的人倾斜，向排障、评审和带人时口头完成的劳动倾斜的程度更低。这和幽灵工程师模型的盲区是同一类盲区，只是文本从 Git diff 换成了绩效表。

Block（原 Square）在公开报道里被反复列入“用研发效能工具支持低绩效退出”的公司名单。本会话没有打开一份 Block 高管的原始备忘录，**不单列数字**。Jellyfish、LinearB、DX 作为遥测供应商的基准报告已在工程管理波次归档，它们是公司客户的遥测分母，不是员工的自评。
