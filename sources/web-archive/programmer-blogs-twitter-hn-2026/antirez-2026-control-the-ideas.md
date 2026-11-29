---
source_url: "https://antirez.com/news/169"
retrieved_at: "2026-11-28"
published_date: "页上无日历日期；2026-11-28 打开时显示为 137 days ago"
author: "Salvatore Sanfilippo (antirez)"
edition_note: "两篇博文的结构化摘录。news/169 打开时为 “137 days ago”、349732 views；news/171 为 “125 days ago”、96896 views。这两个相对时间和页计数都是渲染当时的计数器，不换算成日历日，也不当独立读者数。二手索引对 169 的日历日互相冲突（有的写 7 月 13 日，有的写 7 月 22 日），本档不采用。171 文首声明改编自他的 YouTube 转录。非同行评议。"
epistemic_tier: "B级"
title: "antirez：控制想法，不逐行看代码；以及“我们现在是 Linus”"
---

# antirez：控制想法；角色改成 Linus，不是 vibe coding

- <https://antirez.com/news/169> Control the ideas, not the code
- <https://antirez.com/news/171> Being Linux Torvalds

## 169：看代码变成次优

他先声明自己不是为了留在圈子里才说这话：他重新加入 Redis，也在做本地推理的开源软件。他想对准备更少、往往更年轻的人降低冲击：“it’s not your weakness, it’s not that you are AI-pilled. It is just that our field is evolving”。

核心句：“if you control the ideas of your software, looking at the code itself is suboptimal and often pointless.” 他立刻排除一种读法：“this does not mean to vibe code something just asking for the final product.”

三条理由，都是他的工作日经验，不是抽样调查：

1. 产量。即使不计 LLM 的冗长，“How are you supposed to review 5k lines of code every day?”
2. LLM 擅长局部最优，不擅长大想法（他说在变好）。逐函数扫描不如问“这一块的设计到底是什么”，再判断模型对不对。
3. 一天 8 小时。读代码挤掉他认为今天更重要的事：这软件要做什么、下一条方向、优化点子，以及大量 QA。

他用自己的 DwarfStar（DeepSeek v4 与 GLM 5.2 的自动实现）作例子：不能说一句 “implement XYZ” 就工作；仍要懂机制、设计和性能。他对照其他本地推理实现，说自己找到过更多错误，包括注意力实现在上下文变长后的性能斜率。这是单人对照，不是该生态的普查。

Redis 一段把“我仍在看”和“我认为看已经大多无意义”分开。Matteo Collina 问他是不是说过会检查 Redis 的 AI 生成代码。他答：是，而且他需要做，但他认为这 mostly pointless；部分从 GPT 5.5 起，到 Fable 和 GPT 5.6 Sol 更是如此。他仍会改自己不喜欢的写法，但打开别人写的 Redis 文件，口味上 “far worse” 的也有。他继续看，是 out of respect for users：很多人还会手改这些文件。若双手自由，他会把审查时间换成更多 QA、下一个优化，以及用 LLM 写 `DESIGN.md`：用人类语言写下每个数据结构里的想法、实现技巧和设计。以后要改 sorted sets，先读设计，拥有想法，再让 agent 按这个心智模型动手。他补充：Fable 和 GPT 5.6 对 sorted sets 省内存改动的审查，会比他的审查找到更多错误和细微竞态。他仍会自己看。但对 “the majority of software projects”，他认为逐行看不再说得通。

对年轻人他只留一个疑问，不给结论：没有足够经验、建不起心智模型的人，是否仍必须很懂某一段代码如何工作。他相信他们应该学写程序，但不确定“检查 LLM 输出”是对的练习。更有用的可能是自己实现一个小解释器、小数据库、哈希表。给客户改网站上的 JavaScript，他的原话是不要在那上面浪费时间。

“5k lines every day” 是修辞性的个人问题，不是他测量的行业日均。

## 171：我们现在是 Linus

文首说明改编自 YouTube 转录：<https://www.youtube.com/watch?v=l6lxgYeVZqs>。视频本次未看。

他区分两种能力。写出一个能工作的 386 Unix 小内核，他认为在够努力的人里并非独一无二。Linus 真正少见的是随后几乎停止写代码，去当持有目标的那一个人。他用 Brooks 的说法：Linus 持有内核的 design concepts，并和子系统维护者对话，决定方向，包括实现质量和要不要集成 Rust。他不是从不看补丁，而是大部分时间不逐行看。

然后他把这个角色安到用 AI 编程的人身上：“We are Linus Torvalds, not always with the talent that he has”。在不逐行审查的项目里，人应处于那个角色；agent 和 LLM 处于子系统维护者的位置。他写这比管理人的补丁洪流简单，除非并行很多 agent；但快得多，像一个到三个人的团队以非人速度反馈。

他再次把 vibe coding 排除在这个角色之外：“Vibe coding is a wrong idea of what automatic programming is”。vibe coding 对没有技术能力、仍想影响自己工具的人有民主化的意义，welcome；但熟练的技术人员做的自动编程不是 “I put the prompt, and the thing writes”。它需要能和 agent 谈、检查想法、知道哪些实现该做、把设计暗示放进去的人。他用这个论证反对“有了 LLM，编程对所有人都容易”。

这是一个程序员的角色自述。它不证明行业已经完成这种重组，也不证明不读 diff 的人拥有 Linus 的判断。
