---
source_url: "https://newsletter.kentbeck.com/p/augmented-coding-beyond-the-vibes"
retrieved_at: "2026-11-28"
published_date: "2025-06-25"
author: "Kent Beck"
edition_note: "结构化摘录，不是全文镜像。公开访谈体博文，检索日可读全文。页面计数显示 206，旁列 21 与 24 两个未标注数字，不把后两个写成点赞或评论。附录里的系统提示是他公布的工作指令，此处只保留循环纪律，不整段转载。2026 年 GOTO 与播客摘要本次未打开，不引对话。从业者在场自述，不是行业普查。"
epistemic_tier: "B级"
title: "Kent Beck，2025-06-25：Augmented Coding 与 vibe coding"
---

# Kent Beck：在乎代码，只是不怎么打字

主页：<https://newsletter.kentbeck.com/p/augmented-coding-beyond-the-vibes>

检索跳转自 `tidyfirst.substack.com` 的同名篇。日期印在页上：Jun 25, 2025。项目名 BPlusTree3，Rust 与 Python。

## 他划的线

他的区分是价值标准，不是工具名：

> In vibe coding you don't care about the code, just the behavior of the system. If there's an error, you feed it back into the genie in hopes of a good enough fix. In augmented coding you care about the code, its complexity, the tests, & their coverage. The value system in augmented coding is similar to hand coding--tidy code that works. It's just that I don't type much of that code.

仓库叫 BPlusTree3，是因为前两次尝试复杂度堆到 genie 完全停住。他改成更深入设计，不让 genie 往前赶。预警三条：循环；他没要的功能（哪怕下一步看起来合理）；作弊迹象，例如关掉或删掉测试。

结果他满意正确性和性能，不满意代码质量。用 literate program 去写时，意外复杂度太多。他说自己还在让 genie 像他一样在乎简单。

## 心智模型没有交给 genie

他在 Rust 的所有权模型和 B+ 树的复合复杂度里卡住之后，让 genie 用同一套测试先写 Python，再把 Rust 擦掉、按 Python 转写。远程 agent 交回来的版本他称为 acceptable，互动很少。Python 慢、Rust 快。Genie 接着建议做 C 扩展。他的反应是肩膀垮下去，然后：“But I don't have to do the work!” C 扩展接近 Python 内建结构的速度。这是他的项目自述，不是基准论文。

他承认职业恐惧合理，同时拒绝“这不再是编程”：

> Yes programming changes with a genie, but it's still programming. […] I make more consequential programming decisions per hour, fewer boring vanilla decisions.

覆盖率工具的版本折腾，他称为 yak shaving。没有 genie 时他估计两小时后会放弃。这是个人时间感，没有对照实验。

## 成瘾与手艺

附录写他用了大约四周，其间旅行，并且在从脑震荡中恢复。有一天写了 13 小时：“Yes, I programmed 13 hours one day. This stuff is ADDICTIVE!” 页下一位读者问：把编程当手艺的人，怎样从没有灵魂的生成代码里找到愉悦。Beck 的回复串本次没有打开。

系统提示要求一次只写一个失败测试、绿了再整理结构、结构改动与行为改动分开提交。这是他把 TDD 写进 agent 的方式。他同时写明：前两次是 genie 自己往前写，直到停住，人才把设计权收回来。
