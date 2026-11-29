---
source_url: "https://www.seangoedecke.com/programming-with-ai-agents-as-theory-building/"
retrieved_at: "2026-11-28"
published_date: "2026-04-03"
author: "Sean Goedecke, Dave Gauer (ratfactor) & Jani Hartikainen (codeutopia)"
edition_note: "结构化对勘摘录，非全文镜像。聚焦图灵奖得主 Peter Naur (1985) 经典论文《Programming as Theory Building》在 2025–2026 年程序员独立博客圈与 HN 的大规模复兴。直接核验三篇代表性独立博客长文：Dave Gauer 2025-04-27《Go read Peter Naur's 'Programming as Theory Building' and then come back and tell me that LLMs can replace human programmers》（ratfactor.com，HN id=43818169）、Sean Goedecke 2026-04-03《Programming (with AI agents) as theory building》（seangoedecke.com）与 Jani Hartikainen 2026-05-09《You should read Programming as Theory Building》（codeutopia.net，HN id=48074829）。注意与已在库的 Bjarnason (2022) 去重互补。"
epistemic_tier: "B级"
title: "Peter Naur (1985)《编程即理论建构》的 2025–2026 复兴：无心智模型的全绿代码是否已经“死亡”？"
---

# Peter Naur (1985)《编程即理论建构》在 2025–2026 程序员博客圈的理论复兴

## 1. 文献定位与去重说明

1985 年，丹麦计算机科学家、2005 年图灵奖得主彼得·诺尔（Peter Naur）发表名篇《Programming as Theory Building》（*Microprocessing and Microprogramming*, 15(5), 253–261）。本库 `programmer-blogs-twitter-hn-2026/critics-ludic-bjarnason-yegge-2023-2025.md` 已收录 Baldur Bjarnason 早于智能体时代的 `2022-11-16` 引述；本卷专门归档 **2025–2026 年编码智能体普及后**，程序员独立博客圈围绕“LLM 能否拥有或替代 Naur 理论”展开的正面交锋（全部 HTTP 200 原文核验）：
1. **反方（严格赖尔心智哲学派）**：Dave Gauer, *"Go read Peter Naur's 'Programming as Theory Building' and then come back and tell me that LLMs can replace human programmers"*, `ratfactor.com`, 创建于 `2025-04-27`、更新于 `2025-07-10`（`<https://ratfactor.com/cards/naur-vs-llms>`；HN `id=43818169` 录得 **108 points / 129 comments**）
2. **辩证/实践派（智能体瞬时局部理论派）**：Sean Goedecke, *"Programming (with AI agents) as theory building"*, `seangoedecke.com`, `2026-04-03`（`<https://www.seangoedecke.com/programming-with-ai-agents-as-theory-building/>`）
3. **工程可维护性综合派**：Jani Hartikainen, *"You should read Programming as Theory Building"*, `codeutopia.net`, `2026-05-09`（`<https://codeutopia.net/blog/2026/05/09/you-should-read-programming-as-theory-building/>`；HN `id=48074829` 录得 **85 points**，页脚声明全站零 AI 创作）
4. **原典重登 HN 热榜基准**：Naur 1985 原文 PDF 于 `2025-01-04` 再次登上 HN 首页（`id=42592543`，**211 points / 44 comments**）。

---

## 2. 理论支点：为什么 Naur (1985) 击中了 2025–2026 年的痛处？

Naur 借用英国哲学家吉尔伯特·赖尔（Gilbert Ryle）《心的概念》（*The Concept of Mind*, 1949）第 9 章“修路与走路由此区分理论建构与理论陈述”的认识论，提出三大核心命题：
1. **源码只是副产品，心智理论才是本体**：编程的真正产出不是源代码文本或文档，而是程序员头脑中建立起的关于“现实世界问题域如何映射为程序结构、为何选此设计而非彼设计”的活态知识（Theory）。
2. **文档与源码无法无损封存理论**：脱离了拥有该理论的人类团队，单靠阅读既有源码与文档极难逆向重建完整理论。
3. **程序的“社会技术死亡”**：当掌握理论的原始开发者全部离开（或团队从未建立起理论），哪怕程序仍在服务器上正常运行、测试全绿，该程序在演进意义上也已**“死亡（dead）”**；此后由不掌握理论之人强行叠加的修改，必然导致程序文本的加速腐化（decay of a program text）。

Naur 在 1985 年批评当时的管理层误把编程当成“受规程控制、工人可随时轻易替换的工业流水线文本生产（program text production）”——四十年后，这一批判被一线程序员直接转化为对“Vibe Coding”与“初级学徒断层”的最有力武器。

---

## 3. 2025–2026 博客圈的两派深度交锋

### 3.1 Dave Gauer (`ratfactor`, 2025-04-27)：吃下劳动产物绝不等于拥有修路的心智
Gauer 回到 Ryle 1949 原典第 263 页的“农夫修路”隐喻：在已有小径上悠闲漫步（陈述既有结果），与在荒地上测量、挖沟、铺碎石、排水（建构理论）是截然不同的两类活动；欧几里得《几何原本》整洁的公理演绎链条，绝非他当年摸索几何发现时的真实思维轨迹。
据此，Gauer 指出 LLM 的根本认识论错位：

> "Theories are developed by doing the work and LLMs do not do the work. They ingest the output of work. Theory building doesn’t work backwards like that."（2025-04-27 原文）

他论证道：认为 LLM 能取代程序员，隐含着“程序员的核心工作只是生产源代码字符串”的错误前提；当人类团队把编码过程外包给不具备 Ryle 意义上心智理论的统计文本生成器，同时人类自身也因跳过“挖沟铺路”的挣扎而未能建立理论时，代码库从诞生起就处于 Naur 所警告的“失魂腐化”状态。

### 3.2 Sean Goedecke (`2026-04-03`)：“只录用 10% 智能体产出”的筛选漏斗与无状态失忆症
作为重度使用多智能体并发工作的资深工程师，Goedecke 给出了更为细腻的现场拆解，既反驳了教条式的“细节全知论”，又指出了 2026 年智能体最致命的阿喀琉斯之踵：
1. **人类理论的抽象层级上移，但绝不可消失**：他承认使用 AI 必然降低人类对局部子模块实现细节的掌握度，但用自身的真实工作漏斗证明**“人类头脑中的系统理论反而比以往更关键”**：
   - 同时拉起 2–3 个并行智能体探路或写代码；
   - 扫视输出，对照自己脑中的系统心智模型做快速裁决——**约 `80%` 的情况因违背系统全局约束被他当场杀死进程或打回重写**；
   - 对剩余 `20%` 看似合理的方案做深度人工审查与手动测试微调，**最终仅有约 `10%` 的智能体产出真正进入他的 PR**。
   - 结论：*“If it weren’t [my theory], I’d be accepting most of what the agent produced instead of rejecting almost all of it.”*（而缺乏这套先验心智理论的初级开发者或 vibe coder，则会把那 90% 的垃圾一并合入仓库！）
2. **智能体的致命缺陷：能做“局部临时假设检验”，却永远患有“跨会话失忆症（Cannot Retain Theories）”**：Goedecke 观察智能体运行日志（以 `GPT-5.4` 为例）指出，现代智能体在单次排障中确实表现出类似“提出假设—验证—修正”的局部理论建构行为；但**智能体无法持久保留（retain）理论**——每一次新会话拉起时，它都像一个刚入职就被迫接手死寂遗产系统的外人，必须从零开始逆向猜测整个代码库，而正如 Naur 所证，仅凭文档与代码从零重建理论在复杂非标系统上几乎不可能完美实现。

### 3.3 Jani Hartikainen (`codeutopia`, 2026-05-09)：测试、文档与整洁代码的统一目的论
Hartikainen 在 2026 年 5 月的读后感中进一步指出：过去业界把写单元测试、画架构图、遵循 DDD（领域驱动设计）与写文档割裂为孤立的工程教条，而 Naur 的“理论建构”揭示了它们唯一的共同本质——**向未来的维护者（包括未来的自己）传递程序的设计意图与心智控制权（Intellectual Control）**；一旦丧失心智理论，任何功能改动都只能退化为打补丁式的劣质拼凑（hacky modifications）。

---

## 4. 对“初级工程师悖论”的理论汇流

综合三篇长文与 HN 讨论（`id=43818169`），Peter Naur 之所以在 2025–2026 年成为程序员讨论 AI 的头号理论文本，是因为它精准揭示了一个**跨代际死锁**：
- 资深工程师之所以能驾驭智能体（像 Goedecke 那样果断毙掉 90% 的错误方案），吃的是他们在前 AI 时代亲手“挖沟铺路”攒下的心智理论老本；
- 初级工程师若一开始就依赖智能体直出代码，便永远无法通过手写挣扎建立起自己的第一座“Naur 理论大厦”，从而沦为无法甄别那 90% 隐蔽架构错误的“大模型薄封装壳（thin wrapper around a frontier LLM）”。
