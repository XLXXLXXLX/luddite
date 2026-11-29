---
source_url: "https://lucumr.pocoo.org/2026/6/23/the-coming-loop/"
retrieved_at: "2026-11-28"
published_date: "2026-06-23"
author: "Armin Ronacher"
edition_note: "结构化摘录。正文写于 2026-06-23。文末订阅与导航未收。非同行评议。在场自述：他明确说自己还不擅长把外层循环用于自己在意的代码。不把文中的行业速度判断当成普查。"
epistemic_tier: "B级"
title: "Armin Ronacher, The Coming Loop, 2026-06-23"
---

# Armin Ronacher：外层循环、理解权，和退不出去

URL: <https://lucumr.pocoo.org/2026/6/23/the-coming-loop/>

文首引 Boris Cherny：“I don’t prompt Claude anymore. I have loops running that prompt Claude and figuring out what to do. My job is to write loops.” Cherny 原帖未核。

Ronacher 区分两层循环。内层是模型已经熟悉的工具循环：调用、读文件、改文件、跑测试、直到它说做完。外层是 harness：任务进队列，机器做一段，停，再由 harness 决定续同一会话、换上下文开新会话，或送到另一台机器。任务活过模型自己宣布 “I am done” 的那一点。他指出外层循环不新，并链接 Geoffrey Huntley 的 Ralph；早期 Claude Code 起就有变体，但 2026 年 6 月前后它开始支配 Twitter 话语。本档不把“支配 Twitter”当作计量结论。

## 他在意的代码上，放手失败了

他写自己的现状：对 deeply care 的代码，这种工作方式还没有多少成功。原因一半是口味，一半是控制。他要能在压力下或对人解释系统做什么，而不先请 clanker 解释。他保留一个开放问题：这种理解欲几年后是否还在。当下，理解仍然重要。

他对无人看管、尤其是循环写出的代码的指控是具体的，不是口号：过于防御、过于复杂、推理过于局部；避开强不变式；用 fallback 代替“让坏状态不可表示”；重复、坏抽象、用更多机器遮住不清楚的设计。他甚至写，就他的口味，今天放手的 harness（他点名 Claude Code 配 Fable 一类能连续工作三十分钟以上）比前一年秋天人在环里的产出更差。他引 Karpathy 的说法，模型 “mortally terrified of exceptions”（原帖未在本档重开）。循环会放大：每一轮加一小层防御，系统看起来更稳，更不好懂。交给没有明确指导的初级程序员，会教会坏习惯，因为他们能把那套防御讲得很有说服力。

## 循环已经能用的地方

他拒绝因此说循环没用。移植、性能搜索、安全扫描、以及不打算长期留下的实验代码，已经很好用。共同特征是：不发明要长期存活的新代码，或产出可以被二元测试或另一个模型判断的机械变换。他举自己把 MiniJinja 移植到 Go，以及报道中的 Bun 从 Zig 到 Rust 的移植（后者是转述）。“The harness just needs some signal that lets it continue. It does not have to be objective or binary.”

## 从机器到有机体

他用的隐喻是：软件从确定性机器变成有机体。他入行的环境鼓励把机器剥开；非确定性被容忍，但不是目标。大型系统即使没有 LLM 也已经像医生看病：看症状、提假设、再做检查。LLM 把这个方向推得更远更快：写代码、诊断、开补丁，有时另一台机器审查并在没有人监督时合进主干。他承认这有吸引力，同时拒绝要所有软件都这样被写出来。

## 安全上退不出，认知上会形成新依赖

安全是他写得最硬的一段。你不用循环建造，别人会用循环打你，或研究员用循环报洞。信号和噪声都会以必须用机器才能处理的量到来。他点名 Daniel Stenberg 的 [curl summer of bliss](https://daniel.haxx.se/blog/2026/06/15/curl-summer-of-bliss/)：据他所知 AI 在 curl 核心开发里角色不大，维护者仍被如今多为 AI 生成的报告淹没。这段是他的阅读，curl 一侧的原文见同目录 Stenberg 档。

竞争段是推测，不是数据：有的五人组会做出过去五十人的东西；有人会把机器对着你的产品循环，说 “make it like the other one”。他限定：不是所有领域都同样受影响；信任和责任会惩罚草率，但很多软件吃的是速度和覆盖。

依赖段把编译器一次性付费和现在的持续依赖对照。除了钱包，还有认知依赖：循环生产、循环审查、循环修补的代码库，在模型被贸易限制切断、贵到用不起，或团队失去不靠机器就不懂代码的能力时怎么办。他写自己已经常遇到通过 LLM 转述才说话的人。他不把这判成“错”，只写成 massive change。

文末（本批读到的部分）说，只增加循环或更好的变更可视化，恢复不了理解。要么把人震回环里并让循环的改动长期可读，要么找到更好的组合方式。后文在抓取中截断，未收录。
