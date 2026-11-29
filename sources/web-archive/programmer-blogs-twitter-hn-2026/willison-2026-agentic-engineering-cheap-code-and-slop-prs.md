---
source_url: "https://simonwillison.net/2026/May/6/vibe-coding-and-agentic-engineering/"
retrieved_at: "2026-11-28"
published_date: "2026-05-06"
author: "Simon Willison"
edition_note: "结构化摘录，不是全文镜像。主文为 2026-05-06 播客追记；同批读过 2026-11-09 PR 描述、2026-11-24 拐点文，以及无日期的指南章《Writing code is cheap now》。2025-03-19 的 vibe coding 界定文只据检索摘录定位，未整页重读。Slopsquatting 仅见于其网站对 Andrew Nesbitt 的引语索引，Nesbitt 与 Seth Larson 的原帖本次未打开。非同行评议。从业者在场自述，不是行业普查。"
epistemic_tier: "B级"
title: "Simon Willison，2026：agentic engineering、廉价代码与 slop PR"
---

# Simon Willison，2026：审查责任还在，打字成本掉了

主页：<https://simonwillison.net/2026/May/6/vibe-coding-and-agentic-engineering/>

同批页面：

- <https://simonwillison.net/2026/Nov/9/details-summary/>
- <https://simonwillison.net/2026/Nov/24/llm-inflection-points/>
- <https://simonwillison.net/guides/agentic-engineering-patterns/code-is-cheap/>
- 对照：<https://simonwillison.net/2025/Mar/19/vibe-coding/>
- Zig 政策转述（另档）：<https://simonwillison.net/2026/Apr/30/zig-anti-ai/>

## 他怎么划线

2026-05-06，他追记 Heavybit 播客。他重申自己在 2025-03-19 文里的用法：vibe coding 是不看代码；他后来把负责任的用法叫 agentic engineering。当被问到二者的区别时，他发现界限在自己的工作里已经糊了：

> If you’re building software for other people, vibe coding is grossly irresponsible because it’s other people’s information. Other people get hurt by your stupid bugs.

> The problem is that as the coding agents get more reliable, I’m not reviewing every line of code that they write anymore, even for my production level stuff.

他用前经理的经验给自己找台阶：别的团队交来的镜像缩放服务，他也不会逐行读。接着他立刻把类比拆掉：人有职业声誉，可以问责；“Claude Code does not have a professional reputation! It can’t take accountability for what it’s done.” 他把这种逐渐放手写成 normalization of deviance：模型一次次写对，会提高下一次在不该信任时信任它的风险。

同一篇里，评价标准也变了。一百个 commit、漂亮 README 和全覆盖测试，以前像是有人投入过注意力的信号；现在他可以在半小时内做出看起来一样的仓库。“Even for my own projects, I can’t tell.” 他改去看有没有人真正用过：用了两周的 vibe-coded 工具，比刚吐出来的仓库更有信息量。

瓶颈上移的原话是：若日产从大约 200 行变成 2,000 行，整个生命周期是按“一天几百行”设计的。他转述 Anthropic 设计负责人 Jenny Wen：设计流程之所以重，是因为交给工程师做错要花三个月；若建造不再那么贵，设计也可以更冒险。这是他的转述，不是 Wen 的原文。

职业恐惧一段他拒绝外推到“程序员结束了”：工具放大已有经验；做出软件仍然 ferociously difficult。他同意 Matthew Yglesias 一条后来删除的帖的意思：自己不想 vibe code，想让有职业管理的软件公司用 AI 辅助做出更好、更便宜的产品卖给他。Yglesias 原帖本次未打开，只保留 Willison 的转述。

## 代码变便宜，好代码没有

指南章《Writing code is cheap now》页上没有日期。论点是：打字成本塌了，宏观的估算和微观的“这一小时值不值得重构 / 写文档 / 补测试”一起失效；并行 agent 让同一个人同时在改、测、写文档。他紧接着把 “good code” 写成一份仍贵的清单：能工作、我们知道它能工作、解决对的问题、错误可诊断、简单、有测试、文档与行为同步、为以后的修改留余地，以及与该软件相称的无功能质量。Agent 能帮忙，负担仍在开车的人身上。他给自己的临时习惯是：直觉说“不值得做”时，仍丢给异步 agent，十分钟后若无用就丢掉。这是个人习惯，不是测量过的组织政策。

## 2026-11：他不再打算手打大部分代码

2026-11-24《Three LLM inflection points in twelve months》把过去十二个月收成三点，都是他的使用经验：

1. 2025-11，Claude Opus 4.5 与 GPT-5.1 Codex 一线，他开始把 coding agent 当日常驱动。文中写 Claude Code 在 2025-02-24 与 Claude 3.7 Sonnet 一起推出，到 Opus 4.5 时约九个月。
2. 2026-06/07 他所谓 Fable class：给目标、给工具，模型会自己加探测。他举自己用 Opus 5.5 和 Fable 5.2 在一屋子箱子里把怪声三角定位到约 40 厘米。
3. 2026-09/10，三维与游戏。他曾在 2026-09 的演讲里用“好玩仍是人的事”安慰听众；随后对 Opus 5.5 说 “Make it a LOT more fun”，Battle Drones 在模型玩测约 12 小时后变得能玩。Opus 5.5 日期他写为 2026-09-22。他同时记下独立游戏圈对 AI 辅助编程的文化战争，这是他的观察，不是本档核实的行业调查。

文末：“I don’t think I’ll ever go back to typing most of my code by hand.”

## Slop 在他这里首先是阅读负担

2026-11-09《Hide your slop PR descriptions behind `<details><summary>`》。他写自己项目里大部分改动已是 Claude Code 或 Codex 开的 PR。Agent 写的描述准确且完整，问题是太完整：“It’s not necessarily slop, but it reads like slop!” 他的即时反应是 “I’m not reading all of that”，即使作者是他自己。办法是人写最短的开场段，把模型长文折进 GitHub 支持的 `<details><summary>`，摘要用模型名和 effort，例如 “Claude Opus 5.5 Medium”。承诺是：短开场代表他的人类判断，值得读。这是个人 PR 卫生，不是对全行业审查时间的计量。

## Slopsquatting：本批只核到引语索引

其 supply-chain 引语索引上有一条归给 Andrew Nesbitt 的定义：LLM 幻觉出不存在的包名，坏人抢注，是 typosquatting 的 AI 兄弟；名字归功于 `@sethmlarson`。索引把它放在 2025 年 4 月。本批没有打开 Nesbitt 或 Larson 的原帖，也不把这条升成 2026 年的新案。2026 年他本人写的审查问题，是 PR 散文和“不再逐行看”的内疚，不是包名投毒的新统计。
