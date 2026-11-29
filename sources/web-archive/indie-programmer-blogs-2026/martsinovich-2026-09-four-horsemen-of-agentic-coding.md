---
source_url: "https://distantprovince.substack.com/p/the-four-horsemen-of-agentic-coding"
retrieved_at: "2026-11-28"
published_date: "2026-09-29"
author: "Alex Martsinovich（软件工程师，独立专栏 Distant Province `distantprovince.substack.com`）"
edition_note: "结构化研究摘录，非全文复制。HTTP 200 直接读取，页标 Sep 29, 2026（约 1,612 词），2026-10-02 登上 Lobste.rs 高票讨论（73 pts）。聚焦一线工程团队内部的异化感、去技能化与 Slack 协作社交关系解体。"
epistemic_tier: "B级"
title: "Alex Martsinovich (2026-09, Lobste.rs 高票)：《The Four Horsemen of Agentic Coding》——代码沼泽、动觉工匠异化、去技能化与工程团队社交纤维的崩解"
---

# Alex Martsinovich：《The Four Horsemen of Agentic Coding: Slop, Alienation, Deskilling, and Team Fallout》（2026-09-29）

- **原始链接**：<https://distantprovince.substack.com/p/the-four-horsemen-of-agentic-coding>
- **社区传播**：Lobste.rs `practices` 标签高票热议（73 pts，2026-10-02）。
- **作者背景**：一线软件工程师，独立技术写作人（`distantprovince.substack.com`）。
- **文本体量与发表时间**：2026-09-29，约 1,612 词。

## 1. 四重劳动过程与车间社会学机制拆解

作者承认智能体编码在局部产出上“不可否认地有用”，但将一线工程师骨子里感受到的职业侵蚀系统拆解为“无解的四骑士”：

1. **Slop（令人类生理性排斥的共享代码废土）**：
   即便演进到 2026 年秋的最新一代前沿模型，那种被宣传为“早期成长阵痛”的泥石流气味（sloppiness）不仅没有消失，反而固化为模型的标志性癖好——“聪明，但属于没法雇用的那种聪明（unemployable smart）”：Claude 沉迷于词藻沙拉（word salad），而新一代模型则写出人类难以卒读的怪异“代码高尔夫（code-golfy）”炫技嵌套。一旦团队放行智能体，原本属于人类共同经营的共享代码空间迅速退化为“没人愿意多待一秒的 AI 废土（AI wasteland）”。
2. **Alienation（动觉纽带断裂与工匠劳动异化）**：
   软件工程曾是一门高度具身化、带“动觉（kinesthetic）”温度的手艺——程序员迷恋编辑器、配色、等宽字体与分体机械键盘的敲击反馈，手工雕琢代码的过程直接孕育出对劳动果实的所有权感（类比宜家效应）。智能体编码在人与劳动产物之间劈开了一道任何工具都无法弥合的鸿沟：工程师不再直接触碰代码，甚至连打字都成了可选项（开车时对着手机语音嘟囔几句指令，事后扫一眼总结报告）。距离感直接转化为情感疏离与冷漠——对考虑不周的需求不再据理力争，对线上故障只贴创可贴而不挖根因，下班时只剩彻底的空虚。
3. **Deskilling（去技能化与“下载几个 Markdown 文件算哪门子技能升级”）**：
   针对行业鼓吹的“用好大模型本身就是高深新技能”，作者冷嘲热讽地戳破：印刷机或电锯好歹还需要操作技艺，而面对黑盒对话框，所谓“技能升级”不过是下载并提交几个 `.md` 规则文件，根本不存在有意义的技能进阶阶梯。当前行业之所以还能维持高产出，纯粹是因为仍在吃前 AI 时代苦练出来的老工程师存量红利（historical anomaly）；一旦“一键逃课按钮（easy button）”彻底改写新人的学习激励，这批存量耗尽后将后继无人。
4. **Team Fallout（Slack 荒漠化、AI 垃圾长文甩脸与团队战友关系的瓦解）**：
   这是本文最具原创性的车间微观观察：**AI 智能体正在摧毁工程团队的社会连带（social fabric）**。
   - 过去遇到小卡点（橡皮鸭解决不了的蠢问题），大家会在热闹的团队 Slack 频道里互相求助、插科打诨，正是在“帮同事处理蠢问题”的日常互助中建立起信任与战友情谊；
   - 如今每个人身边都跟着一只 24 小时待命、绝不会向 HR 打小报告的“魔法使魔”，团队频道沦为荒漠——**现在的日常团队群聊只剩下智能体自动转发线程，外加同事冷不丁甩出一篇大模型生成的长篇大论设计手稿（LLM-generated manuscript），底下配一句谦卑的“大家觉得怎么样？（what do you guys think?）”**。
   - 昔日团队像各怀绝技的冒险小队（Git 巫师、Rust 女巫、机械键盘吟游诗人），彼此欣赏对方的 Vim 手法与解题巧思；如今全员同质化为“Claude 操作员、Codex 耳语者，外加一个患有 AI 精神病、执着于往仓库提交 `.md` 文件的家伙”。没人想看同事是怎么写提示词的——“看别人的提示词就像偷看别人的 TikTok 信息流一样令人尴尬生理不适”。

## 2. 精确原文短引

> "Agentic coding has dramatically increased the distance between engineers and the product of their work... So naturally, we become more detached. We care less. We lose touch with our craft. And it shows. It shows in poorly thought-out features that receive no pushback. It shows in band-aid bugfixes that don’t address the root cause."

> "I’m convinced that AI has dramatically reduced interpersonal communication. The average team chat right now consists of agent threads and an occasional LLM-generated manuscript followed by a humble 'what do you guys think?'"

> "Now, an average team consists of a Claude operator, a Codex whisperer, and a guy with AI psychosis who insists on committing `.md` files. 'This is John—you’ll want to see how he *prompts*,' said nobody ever."

## 3. 在场见证与外推边界（Epistemic Boundary）

- **在场见证（高信度主观体验与团队民族志）**：对团队 Slack 频道从“日常技术互助”退化为“甩出 LLM 生成长文求审阅”、工程师对代码情感抽离（只打补丁不追根因）及同伴间技艺欣赏消失的描摹，是一线团队内部协作变迁的典型第一人称证词。
- **边界限定**：文中未绑定特定雇主名称或量化缺陷统计，其关于“提示词编排毫无学习曲线”属修辞性极化批评（与基础设施级套件工程存在视角张力）。
