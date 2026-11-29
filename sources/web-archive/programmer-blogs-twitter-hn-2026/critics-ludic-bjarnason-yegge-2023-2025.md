---
source_url: "https://ludic.mataroa.blog/blog/contra-ptaceks-terrible-article-on-ai/"
retrieved_at: "2026-11-28"
published_date: "2025-06-19"
author: "Ludic（未具名）; Baldur Bjarnason; Steve Yegge"
edition_note: "结构化摘录，不是全文镜像。Ludic 该文正文只写 Published on，没有日历日期；2025-06-19 来自检索索引，未与页面互证，使用时降一档。Bjarnason 2022-11-16 的理论建构文已读；2023 年质量长文与 2024 年劳动套利文本次没有可读正文，不引。他 2025 年评 Ptacek 的句子只出现在 Ludic 的引文里。Yegge 文为 Sourcegraph 博客 2025-03-22，雇主语境写在文内。Gergely Orosz / The Pragmatic Engineer 的 2026 公开篇本次没有打开。三者都是在场评论或雇主博客，不是行业普查。"
epistemic_tier: "B级"
title: "Ludic、Bjarnason、Yegge：怀疑、心智模型与初级程序员"
---

# 三份怀疑，三份时间位置都不同

## Ludic 对 Ptacek（检索索引 2025-06-19）

<https://ludic.mataroa.blog/blog/contra-ptaceks-terrible-article-on-ai/>

作者站名 Ludic，正文未署名。对象是 Thomas Ptacek 的 “My AI Skeptic Friends Are All Nuts”。Ptacek 原文本次未打开，下面的 Ptacek 句子都是 Ludic 页上的引文。

Ludic 停在 Ptacek 的开场：六个月前用不好 LLM，就不是“认真的 LLM 辅助编程”在做的事。他问这像不像“你 Scrum 用错了”：六个月前的经验被一次性作废，而六个月前鼓吹的人听起来一样。他承认领域可能真的变了，同时要求对方演示，而不是宣布旧经验无效。

伦理段，Ludic 引 Ptacek 让开发者把许可证异议“shove this concern up your ass”，并反驳：开发者里有人轻视知识产权，不能推出训练方抽取劳动者作品就是正当的。这是评论，不是判例。

他记下自己约一年里和大约 150 名从业者做过大约三小时的谈话。其中没有一次让他觉得对方“走得快”是因为 AI 工具。这是他的谈话印象，不是抽样调查。

他转述 Nat Bennett（simplermachines.com）的用法：提示和手写来回切；模型用几句话修掉一个他已经知道怎么解的性能问题，同时对异常做了一个 “insane decision”。Bennett 后来说，有可能所有人被一面魔镜耍了，所以“only mess with this stuff if it's fun”。Bennett 原对话本次未另开。Ludic 把这句魔镜和 Bjarnason 连起来。

同站 2026-07-18《AI Mania Is Eviscerating Global Decision-Making》本次只读到检索摘要：作者重提 Ptacek 文首 “Tech execs are mandating LLM adoption. That's bad strategy.”，并写自己认识的被解雇者是公开怀疑这套组织策略的人。摘要不足以引用该文的个案。该文不单列成篇。

## Bjarnason：软件活在人的理论里（2022-11-16）

<https://www.baldurbjarnason.com/2022/theory-building/>

这是《Out of the Software Crisis》的摘录，早于 2025–2026 的 agent 浪潮。他引 Peter Naur 1985：程序的建造就是程序员团队建造关于它的理论；掌握理论的团队解散，程序死亡；死程序仍可运行，死亡要到没人能有智力地回答修改要求时才看得见。

他自己的句子：

> What keeps the software alive are the programmers who have an accurate mental model (*theory*) of how it is built and works. […] Replace enough of the programmers, and their mental models become disconnected from the reality of the code, and the code dies.

文档在他这里大多是已经有了理论之后的备忘，不是获得理论的工具。他用这一点解释一种 bitrot：代码没变，程序员变了，旧模块不再接得上。这是理论文章，不是 2026 年现场的离职统计。

2023-06-05 他的笔记页只给出长文题目 “Modern software quality, or why I think using language models for programming is a bad idea”，正文没有打开。2024 年劳动套利文直接打开时没有正文。不用这两篇填 2026 年的初级程序员论断。

## Yegge：初级程序员的位置被他倒过来写（2025-03-22）

<https://sourcegraph.com/blog/revenge-of-the-junior-developer>

作者 Steve Yegge，发表时在 Sourcegraph。文首自称 Exaggeration Central。六波是他的图：传统（2022）、补全（2023）、聊天（2024）、编码 agent（2025 上半年）、agent 集群（2025 下半年）、agent 舰队（2026）。他写舰队“by early 2026 at the latest”，理由是并行化不难。这是 2025 年 3 月的预测，本档不把它核成 2026 年 11 月已经发生的组织事实。

他把自己以前叫 CHOP 的聊天式编程和 Karpathy 的 vibe coding 接上，并说 vibe coding 不是一种模态：只要是 AI 在干活，就是在 vibe。Agent 和聊天的差别是你不用那么频繁地碰头。每一波他给的保守倍数是相对前一波大约 5 倍，若放任成熟可能到 10 倍。这是他的心智模型，文中没有测量设计。

成本段写给 CIO。他听到的一家公司曾考虑每天每名开发者 25 美元，他称为大方。当时 agent 大约每小时 10 到 12 美元。经验法则：一个在本财年里每天被占满 8 到 10 小时的 coding agent，摊下来大约相当于多一名初级工程师。原句：“ten bucks an hour is a steal for a professional software engineer who just needs a good babysitter.” 他建议预算更接近每天每名开发者 80 到 100 美元，这样一人可以当两个 agent 的保姆并仍做别的事。数字是他的规则，不是账单审计。

初级程序员段：自他发表 “The Death of the Junior Developer” 以来，他观察到初级比资深更愿意用 AI。例外是有人告诉他，初级怕工具抢走工作。资深那边，他有朋友几乎没碰过 LLM，也听说有人交 PDF 要求放弃 AI。这些是他的见闻。文末把软件工程师在“今年年底”的新工作写成很少直接写码、大量看管 agent，并写：“If you're really not sure what to do after reading this far, go ask a junior developer for help.”

他承认自己可能夸大，并写和 Claude 争论后把估计放宽六个月仍然说得通。雇主卖的就是这类工具。引用时保留这层利益关系。

## 本批没有的批评者

Gergely Orosz 的 *The Pragmatic Engineer* 没有打开任何 2026 年公开篇。付费墙不绕。他的行业数据不进入本档。
