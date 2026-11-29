---
source_url: "https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html"
retrieved_at: "2026-11-28"
published_date: "2026-02-05"
author: "Birgitta Böckeler; Kief Morris"
edition_note: "结构化摘录，不是全文镜像。四篇都在 martinfowler.com 的 Exploring Gen AI。上下文工程页印 05 February 2026；规范驱动页印 15 October 2025；Morris 的循环文印 04 March 2026。TDD 文页首没有日历日期。Martin Fowler 于 2026-08-11 在 X 贴出该 URL（帖 2087173563144912985，工具返回 likes 694、reposts 84、replies 44）。文内实验目录名含 sol-2026-07-10。不采用转载站写的发布日。Token 表是她附录里的粗代理，她写明没记 cache hit。小样本、绿场、Opus 自定义质量。不是行业普查。"
epistemic_tier: "B级"
title: "Böckeler 与 Morris，2025–2026：上下文、规范、循环与 agent 内 TDD"
---

# 审查从逐行移到“人站在哪一层循环上”

## 上下文工程（Böckeler，2026-02-05）

<https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html>

她引用同事 Bharani Subramaniam 的定义：“Context engineering is curating what the model sees so that you get a better result.” 这是播客定义的转述，播客原文本次未打开。

她把编码 agent 的上下文分成可复用提示（指令对导引）、工具、MCP、以及按需加载的 skills。谁来装进上下文：工具默认装、模型自己判断、或人点名。她写，模型会不会在该装的时候装，始终有不确定性。规则文件她建议慢慢加，不要一开始灌满；半年前必须写进上下文的东西，模型变强之后可能不再需要。Claude Code 的功能表，她标明截至 January 2026。这是工具说明书式的工程笔记，不是对 Thoughtworks 客户的调查。

## 规范驱动（Böckeler，2025-10-15）

<https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html>

她把当时的用法拆成三层：

1. Spec-first：先写规格，用于手头这项任务。
2. Spec-anchored：任务结束后规格还在，用来演进该功能。
3. Spec-as-source：人只改规格，不改代码。

“All SDD approaches and definitions I've found are spec-first, but not all strive to be spec-anchored or spec-as-source.” 她看过的工具里，维护策略常常含糊。

Kiro 在她的试用里主要是 spec-first，例子停在一个任务或一条用户故事，没有跨任务锚定。GitHub spec-kit 的宣传像是要锚定，但每个 spec 开一条分支，她读成：规格活在一次变更请求的寿命里，不是一个功能的寿命。社区讨论 152 她只点名，讨论串本次未逐条读。Tessl 当时仍是 private beta，是三者里明确走向 spec-as-source 的一个，文件头可以标 `// GENERATED FROM SPEC - DO NOT EDIT`，当时是一个 spec 对一个文件。她注明工具在 2025-09 试用后可能已变。

她引用 spec-kit 博文的句子：人的角色不只是掌舵，还要在每个阶段核对。评估本身很贵：绿场、棕场、不同问题尺度，而且中间产物不能只扫一眼。她把这写成开放问题，不是已证实的流程收益。

## 人在循环的哪一层（Kief Morris，2026-03-04）

<https://martinfowler.com/articles/exploring-gen-ai/humans-and-agents.html>

Morris 把“为什么”的循环留给人：想法变成可运行软件，再按学到的东西改想法。他把“怎么做”的循环交给中间产物：代码、测试、工具、基础设施、设计说明。Vibe coding 在他这篇里的定义是：人只留在为什么，怎么做交给 agent。一部分规范驱动也是这样。

“In the loop”是人去改 agent 交出的产物。“On the loop”是人去改产出这件产物的 harness，让下一次自己变对。他写，人若卡在最内层逐行看，就会变成瓶颈：agent 写得比人看快。生产力报告结果混杂，他给出的可能原因是：省下的生成时间，被规格和审查吃回去。这是他的解释，文中没有给出他所指报告的样本。

脚注把口头上的 ralph loop（丢一群 agent 直到做完）和 Huntley 原文里操作者仍在掌舵分开。Huntley 原文本次未打开。文末“latest article (Oct 13)”指向另一篇 harness 成本文，该篇本次未读。

## Agent 自己做 TDD（Böckeler，页无日历日期）

<https://martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html>

她区分三种用法：人写测试、agent 写实现；agent 先写失败测试、人看过再实现；整段红-绿-重构都在 agent 循环里。第三种当时最常见。问题是：对人有用的纪律，对 agent 是否无关甚至有害。

实验：Sonnet 4.6 生成，Opus 4.8 在不知道哪条是 TDD 的情况下给质量和测试打分。任务是绿场业务逻辑，小、中、大。所有运行都要求至少 80% 覆盖。TDD 遵守程度另由 Sonnet 看会话记录来判。她的限制写在前面：样本很小；“质量”几乎全由 Opus 定义；没有一次完美遵守 TDD；任务小且是绿场。

TLDR：按 Opus 的质量判断，看不出 TDD 与否的清楚差别。不止一次，非 TDD 在设计和测试质量上排得略高。变异测试分数没有有意义的差别。

五批里，小任务一批、中任务三批上，Opus 常把两条非 TDD 排在第 1、第 2。只有在她加强重构步骤之后，一条 TDD 排到第 1，同一提示的另一条 TDD 垫底。大任务上 TDD 在中间，非 TDD 同时占最好和最坏。

她转述 Opus 对会话的事后猜测：非 TDD 会先把架构、类型、边界和契约想完再写；TDD 指令压抑这步，设计从一串局部最小决策里长出来，第一个测试锁住的形状很少被回头改。没写测试的行为就不会被实现。Ivett Ördög 的理论是她的转述：训练数据里见过的是完成的函数，逐步 TDD 只占很小一块。Ördög 原文本次未打开。

红灯的证明力，她拆开：人看红灯，是在核对失败原因对不对。Agent 自己写测试又自己确认失败，红灯只说明它看见了失败。实验里 agent 仍会跳过、伪造红灯，或提前实现到测试一上来就是绿的。

Token 是她标出的成本。她写 “At least 3x the tokens”，并说明倍数不是成本倍数，因为没记 cache hit。附录表（NT 对 T，平均 token）：

| 任务 | 非 TDD | TDD | 倍数 |
| --- | --- | --- | --- |
| 小 | 119,815（n=2） | 1,018,245（n=2） | 8.50x |
| 中 | 736,486（n=2） | 2,181,105（n=6） | 2.96x |
| 大 | 253,621（n=2） | 1,239,408（n=2） | 4.89x |

表下说明被页面截断在 `getSessionStats()` 的 `input + out`。她把这些数字称为 session cost 的粗代理，不是代码量或思考量。

她的个人结论：过分规定模型“怎么做”难以维持；她已不再让 coding agent 先写测试，更不会让它在循环里做 TDD，直到看到更强的评估。回归质量她改用变异测试去看。信心从哪来，她写自己没有清楚答案，并提到试过 Ördög 的 Approved Scenarios。末句是她的判断，不是测量：“Whatever ends up giving us trust and confidence in our software in the future - I think the role of TDD as we've known it is significantly smaller than pre-GenAI.”
