---
source_url: "https://mitchellh.com/writing/non-trivial-vibing"
retrieved_at: "2026-11-28"
published_date: "2025-10-11"
author: "Mitchell Hashimoto; Thorsten Ball"
edition_note: "两名从业者的结构化摘录。Hashimoto《Vibing a Non-Trivial Ghostty Feature》为 2025-10-11，早于本批主窗口，但是他公开的非琐碎 agent 实践；费用与“必须人工审查”的脚注由页内检索读到。2026-10-06 的 OSC 7501 与 2026-11-06 的 libghostty 1.0 只采用检索工具返回的页内句子，未整页精读。Ball 的《Joy & Curiosity》#105 于 2026-11-08 整页读过。他 2026-11-26 的推文只采用帖文文字；配图上的十四条未转录，不转述。非同行评议。"
epistemic_tier: "B级"
title: "Hashimoto 与 Ball：可审查的 agent 实践，和已经分叉的时间线"
---

# Hashimoto 与 Ball：自己用 agent，同时要求别人看得懂

## Mitchell Hashimoto，2025-10-11

URL: <https://mitchellh.com/writing/non-trivial-vibing>

他公开一次非琐碎、已发布的 Ghostty 功能（macOS 不打断工作的自动更新提示）如何 largely 用 AI 做成，并说会放出通往发布的每一次 agent 会话，未剪辑。本档没有重读那些会话记录。

费用段原文：工作共 **16 separate sessions**，Amp 上 token 花费 **$15.98**。他不把这判断成普遍贵或便宜；对他个人，这两天在咖啡店的花费更多。

文末他写功能好看、工作良好，经过 final manual review 后合并，tip 用户当时可用，带版本号的用户要等到 Ghostty 1.3。脚注把这句话加重：

> "Final manual review" is *super super super important*. [...] Please don't ever ship AI-written code without a thorough manual review.

这是作者对读者的规范，不是 Ghostty 贡献政策。政策原文见同目录开源政策档。$15.98 是他这一次功能的账单，不是终端用户或全项目的成本。

## 2026：终端要能看见 agent 的状态

2026-10-06，<https://mitchellh.com/writing/program-status-osc7501>。检索摘录中的问题陈述：终端里的长时间工作包括构建、部署、包升级、数据处理，以及 increasingly，coding agents。由此出现他称为 agentic inbox 的一类工具：一个视图里看每个在跑的 agent 谁在工作、谁做完、谁在等你。他举 Herdr、cmux、Agent Deck，并写 “a few examples of hundreds”。本档未核这三家产品，也不把 “hundreds” 当目录普查。协议本身是通用的 OSC 7501，文中写它从 Superlogical 与 Ghostty 的工作中长出，但不含产品专用功能。

2026-11-06，<https://mitchellh.com/writing/libghostty-1-0>。检索摘录写 libghostty-vt 1.0 的 C ABI 稳定；JetBrains IDE 的终端改用它，并转述 JetBrains 报告超过 1,250 万活跃用户。这个用户数是他转述的厂商数字，本档未打开 JetBrains 报告。同页还写 Neovim 有已批准的 PR 用 libghostty-vt 替换 libvterm，以及一批新终端和 “agentic” coding tools（他举 herdr 与 cmux）建在这个库上，而不是再写一个模拟器。Ghostty 桌面本身不内置 agent；agent 是在终端里跑的程序。这是产品边界，不是反 AI 声明。

## Thorsten Ball，2026-11-08

URL: <https://registerspill.thorstenball.com/p/joy-and-curiosity-105>

他写现在最奇怪的是每个人活在不同时间线上。有人用最新前沿模型不到十万 token，就结论 agent 不会写代码；有人上一周就花了数十亿 token，说 agent 已经比人更会写软件。几个月后前一组会追上。他引 “The future is already here – it’s just not evenly distributed.” 然后说，大家仍好像软件开发对所有人是同一件事。

他列出 Amp 今年改变他看法的三件事，都是该公司实践自述：

1. 押注远程开发，把东西放进 orbs。他说这会让人质疑操作系统的角色，甚至软件是什么。
2. 向 agent 要 “irrefutable proof”。他因此重新问测试的价值、看代码的价值、review 到底在做什么、spec 是什么。他称这是 10x 的改变，如果有的话。
3. 让 agent 控制完整 SDLC。在 Amp，agent 可以发布到生产、看 rollout、读日志、开 feature flag、发邮件、给额度、查数据库问题、看图。“Everything that I can do, except writing to the database.” 他的原话是模型已经好到不该再被关成聪明打字机。

对照面也是传闻式的同事转述，不是调查：别的公司里，一个纸割要等 PR 批准和理由，于是开着十个 PR 不断 rebase；有的团队怀疑 AI，不愿意为 agent 改代码库；有的人把过去两周的活一天做完，然后空等 PM，于是去做精巧的 agent 工具而不是把事情做完；有的公司每周只准花 50 美元的 GLM 5.3 额度，于是觉得 agent 没改变什么。这些是他听到的故事。页下评论有人指出：feature flag 可以让生产写入走到没见过真实流量的路径，所以 “except writing to the database” 并不封住所有生产写入。该评论是读者纠正，不是 Ball 的修订。

## 2026-11-26 的推文，只记文字

<https://x.com/thorstenball/status/2126006279176921404>

帖文日期 2026-11-26。全文是：

> It's November 2026.
> How you used agents 3 months ago might now be theater.

配图上的清单本次没有逐条读到，所以不复述任何“十四条”。检索快照里的互动数大约在两千赞、一百五十转、两千八百收藏这一量级，各次抓取末位不同，不作为固定计数。他随后一条回复只说 Amp 在不断改、在删东西，也在改自己怎么提示、怎么做。这是产品作者的时间感，不是对三个月前所有实践的失效证明。
