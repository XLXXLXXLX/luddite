---
title: "Generative AI at Work"
author: "Erik Brynjolfsson; Danielle Li; Lindsey R. Raymond"
publication: "NBER Working Paper 31161; NBER Reporter; Quarterly Journal of Economics 140(2)"
published_date: "2023-04"
source_url: "https://www.nber.org/papers/w31161"
retrieved_at: "2026-11-23"
source_tier: "A级"
epistemic_tier: "A级"
archive_mode: "structured_research_dossier"
language: "zh"
notes: "开放来源是 NBER 摘要、SSRN 摘要，以及 NBER Reporter 2024 年第 1 期 Brynjolfsson 与 Li 的综述。Reporter 页脚写明期刊内容可在适当署名下自由复制，本档案仍只收录与该研究直接相关的段落，不转载整期。QJE 2025 年卷 140 期 2 页 889–942 的全文未取，不声称发表版改写了百分点。工作论文版权不视为 CC-BY。"
---

# Generative AI at Work（Brynjolfsson, Li, Raymond，2023 / 2025）

> 归档说明：结构化研究档案。这是客服场景的交错引入研究，被用来作为去技能化争论的反例时，必须保留它自己的分母，以及 Reporter 里“停机之后仍然更快”的句子。它不是全经济的生产率数字。

## 书目

- NBER WP 31161，2023 年 4 月，Reporter 脚注写 November 2023 修订。https://www.nber.org/papers/w31161
- SSRN 摘要与 NBER 摘要一致：5,179 名客服代理；每小时解决问题数平均提高 **14%**；新手和低技能工人 **34%**；有经验和高级技能工人影响极小。
- 开放综述：Erik Brynjolfsson and Danielle Li, “The Economics of Generative AI,” *NBER Reporter*, 2024 number 1, 2024-04-24。https://www.nber.org/reporter/2024number1/economics-generative-ai 页脚：© 2023 National Bureau of Economic Research. Periodical content may be reproduced freely with appropriate attribution.
- 期刊：Erik Brynjolfsson, Danielle Li, and Lindsey Raymond, “Generative AI at Work,” *Quarterly Journal of Economics* 140, no. 2 (2025): 889–942。全文未取。

## 设计

一家公司的技术客服。基于 LLM 的对话助手分阶段推出，作者据此做准实验。系统用数百万次成功与不成功的对话训练，实时建议代理人可以采用、改写或拒绝。Reporter：5,179 名代理人中约 **1,300** 人获得使用权限。

生产率指标是每小时解决的客户问题数，不是工资，不是就业人数。

## 两套开放数字，不要合成一个

| 来源 | 平均 | 分布 | 其他 |
| :--- | :--- | :--- | :--- |
| WP / SSRN 摘要 | 每小时解决问题数 **+14%** | 新手与低技能 **+34%**；有经验和高技能影响极小 | 模型传播更能干工人的最佳实践；帮助新工人沿经验曲线下移；客户情绪改善，员工留任提高，并可能带来工人学习 |
| Reporter，2024-04-24 | **+14%** | 以经验或先前生产率为准的最低五分位，最高 **+35%**；最高五分位增益可忽略，有时客户满意度所衡量的对话质量还有小幅下降 | 四个月内，处理组超过工龄超过其两倍的未处理组 |

34% 与 35% 都保留。前者是摘要里“新手和低技能”的点估计，后者是综述里“最低五分位、最高至”。不是印刷错误可以任选一个。

## 他们自己对去技能化的检验

Reporter 用系统意外停机作为另一个自然实验。以前使用过系统的工人在没有系统时回答问题，仍然优于从未使用过系统的人。作者据此认为系统帮助他们学会并记住了答案，而不是把能力从工人身上抽走。

> Did the system deskill the workforce? Another natural experiment suggests not.

同一综述把这一模式对照“早先的信息技术主要有利于高技能工人”，并指向 Autor 2024：AI 有机会通过提高中低技能劳动的产出价值来重建中产阶级。

综述另外记录：客户对代理人说话更和气，更少要求找主管。作者认为这来自代理人社会技能的改善和技术知识的增加。医生回复研究（Ayers et al., *JAMA Internal Medicine* 2023）被他们当作旁证，不是本实验的结果：评估者认为聊天机器人的回答更详细、质量更高，被判为有同理心的可能性是人类的 10 倍。那是另一篇文献。

## 他们同时写下的宏观保留

Reporter 用 Hulten 定理转述：技术的一阶生产率效果约等于受影响的经济份额乘以平均生产率影响。他们引用 Eloundou、Manning、Mishkin 与 Rock：约 80% 的美国劳动力至少有 10% 的工作任务可被 LLM 自动化或增强；约 19% 的工人至少有一半任务受影响。他们的结论是最终效果可能可观，但生产率 J 曲线意味着互补的组织投资完成之前，常规度量的生产率可能停滞甚至下降。

这段是综述作者的宏观判断，不是客服实验的识别结果。Acemoglu 使用同一暴露文献，却把可盈利执行的比例压到暴露任务的 23%，从而得到十年 TFP ≤0.66%。两篇共享任务模型，不共享“最终效果可观”。

## 作为去技能化反例时的边界

实验支持的句子只有这些：在这家公司的客服对话里，助手提高了每小时解决问题数，增益集中在经验较少或先前生产率较低的工人；停机后曾经使用者仍然更快，作者将其读为学习被保留。

它不支持的句子：生成式 AI 在各职业都提高低技能工人的生产率；专长的市场溢价上升；劳动过程中的知识没有被物化进模型。系统是用成功对话训练的。Reporter 写明它撷取最熟练代理人的行为，再作为建议传给新手。从劳动过程的读法看，这正是把能手的实践抽出来。作者用停机后的保留成绩反对“工人被去技能化”。两种读法针对不同的问题：一个问新手离开工具后是否还能做，一个问最佳实践的所有权是否转到了模型。本档案两句都留。

## 盲区

- 一家公司、一种对话工作、代理人可拒绝建议。没有解雇人数，没有工资账单。
- 最高五分位的对话质量有时下降。平均 +14% 掩盖了这一侧。
- QJE 发表版是否改了 14% 或 34%，本次没有从开放页核实。
- 14% 的处理量增益被 Acemoglu 与 Noy and Zhang 的实验平均成 27% 的劳动成本节约。那是另一个模型里的输入，不是本实验的报告指标。
