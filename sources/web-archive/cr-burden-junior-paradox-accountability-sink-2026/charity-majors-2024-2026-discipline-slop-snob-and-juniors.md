---
source_url: "https://charity.wtf/p/ai-demands-more-engineering-discipline"
retrieved_at: "2026-11-28"
published_date: "2026-06-15"
author: "Charity Majors"
edition_note: "结构化研究摘录，非全文镜像。基于 Honeycomb 联合创始人兼 CTO Charity Majors 独立博客 charity.wtf（2025 年 12 月迁至 Substack 托管但保留独立域名与完整 RSS 全文输出，HTTP 200 核验）2026 年 1 月至 10 月系列长文：2026-06-02《AI enthusiasts are in a race against time, AI skeptics are in a race against entropy》、2026-06-15《AI demands more engineering discipline. Not less》、2026-09-14《Confessions of an Unrepentant Slop Snob》、2026-09-21《Where do AI norms come from?》（与心理学家 Cat Hicks 对谈）及 2026-01-19《Bring Back Ops Pride》。其 2024-06 关于初级工程师的旧文仅据检索交叉印证。"
epistemic_tier: "B级"
title: "Charity Majors (2026)：工程纪律回归、“Slop 厌恶反射”与无反馈回路的团队信任透支"
---

# Charity Majors (2026)：狂飙与熵增的撕裂、人际信任崩塌与运维背锅闭环

## 1. 文献定位与核验信息

Charity Majors（可观测性平台 Honeycomb 联合创始人兼 CTO，《Observability Engineering》合著者，资深基础设施与 SRE 领军人物）在 2026 年围绕 AI 时代的软件工程规范、团队信任危机与运维责任撰写了密集的一手反思系列（均通过 `https://charity.wtf/feed/` HTTP 200 原文核验）：
- `2026-01-19`: *"Bring Back Ops Pride"* (`<https://charity.wtf/p/bring-back-ops-pride>`)
- `2026-03-03`: *"My (hypothetical) SRECon26 keynote"* (`<https://charity.wtf/p/my-hypothetical-srecon26-keynote>`)
- `2026-06-02`: *"AI enthusiasts are in a race against time, AI skeptics are in a race against entropy"* (`<https://charity.wtf/p/ai-enthusiasts-are-in-a-race-against>`)
- `2026-06-15`: *"AI demands more engineering discipline. Not less"* (`<https://charity.wtf/p/ai-demands-more-engineering-discipline>`)
- `2026-07-02`: *"In defense of AI mandates"* (`<https://charity.wtf/p/in-defense-of-ai-mandates>`)
- `2026-09-14`: *"Confessions of an Unrepentant Slop Snob"* (`<https://charity.wtf/p/confessions-of-an-unrepentant-slop>`)
- `2026-09-21` & `2026-10-08`: 与软件团队心理学家 Dr. Cat Hicks（《The Psychology of Software Teams》作者）的公开书信对谈（`<https://charity.wtf/p/where-do-ai-norms-come-from>`、`<https://charity.wtf/p/if-your-team-is-happy-are-you-doing>`）

---

## 2. 核心论点与组织社会学洞察

### 2.1 狂热派与怀疑派的“反馈回路断裂”：谁享受速度，谁收拾残骸？（2026-06-02）
Majors 记录了一次令她警醒的行业大会现场：台上演讲者眉飞色舞地炫耀靠纯粹的 vibe coding 在几周内完成了原本需要一年的系统重写，台下管理者纷纷摩拳擦掌准备回去逼迫“抗拒不读代码直接上线”的工程师就范；然而 Majors 私下认识该演讲者公司的多名工程师，后者将那批项目形容为**“恐怖秀（a horror show）”——留下了一条漫长而暴烈的混乱尾迹，几个月后其他团队仍在苦苦清理成波的烂摊子**。

她指出，即使在高绩效工程组织内部，AI 狂热派（与市场淘汰赛跑）和怀疑派（与系统熵增赛跑）的撕裂也极其真实，因为**收益与代价落在了两拨不同的人头上，缺乏天然的闭合反馈回路**：

> "When you ship code faster than engineers can read it, in domains where nobody has full context, you are making withdrawals from a trust account that took years to build. Reliability degrades, institutional knowledge evaporates. You end up with systems nobody understands, products burbling into incoherence, and on-call rotations that grind people up and spit them out."（2026-06-02 原文）

### 2.2 代码生产经济学的倒置与“手写习得理解”传统的断裂（2026-06-15）
在《AI demands more engineering discipline. Not less》中，Majors 将 **2025 年 11 月（Claude Opus 4.5 结合年中成熟的 MCP 与智能体循环套件）** 标定为转折点：常见模式下的 AI 生成代码质量达到了中位数软件工程师水平，代码的边际生产成本从“昂贵、需精心呵护资产”瞬间变为“免费、可随时丢弃重生成的耗材”。
但她强调，这绝不意味着可以废除工程纪律，恰恰相反：
1. **概率性系统需要更硬的确定性护栏**（她在 `2026-03-03` 文中称之为 *"Play nondeterministic games, get nondeterministic prizes"*，形容进入 2026 年的编码智能体如同“带着上膛真枪去上学的学步幼童”）；
2. **认知习得机制危机**：“在计算机历史的绝大部分时间里，人们学会理解软件的首要途径就是亲手写代码（by writing the code）。”当写代码被跳过，团队若不靠更严密的工程规范、可观测性与契约来重建反馈，系统将迅速失控。

### 2.3 “去人性化（Dehumanizing）”与未审 AI 产物的信任摧毁（2026-09-14）
在《Confessions of an Unrepentant Slop Snob》中，Majors 披露了 Honeycomb 制定内部《AI 规范与价值观》前的全员情绪爆炸：
- 公司一半人因收到的全是“由 5 条清晰要点膨胀成的 20 页注水文档”或以 `“Claude says…”` 开头的敷衍回复而暴怒，感到自己的时间与注意力遭到公然虐待（*"I am so sick of reviewing docs the sender didn’t even read!"*）；
- 最令她震惊的高频词是**“去人性化（dehumanizing）”**——员工反映感觉自己与同事之间的人际联结正在消失。
- Majors 诚实剖析了自己从“只要结果好不管怎么写的”的工具中立论，演变为对未审 AI 腔调产生生理性厌恶反射的过程：**“如果作者连对自己的观点都不在乎到不肯花力气打磨，我凭什么要分给他哪怕一丁点宝贵的注意力？”** 这揭示了代码审查与设计评审中的深层社会契约：审阅请求隐含着“我已付出心智劳动”的对等尊重，未经理解倾倒 AI 产出直接构成对同事信任账户的违约。

### 2.4 资金背书的转型 vs 懦弱甩锅，以及心理安全必须绑定问责（2026-07-02 / 2026-10-08）
- 在管理指令问题上，Majors 批判了许多高管“嘴上喊 AI 关乎生死并以此裁员炫耀，却拒绝拨付学习时间、允许排期放缓或提供试错掩护”的虚伪与懦弱——要求员工用业余时间摸索，出事或慢了再怪员工，本质上是领导层的逃责（`2026-07-02`）。
- 在与 Cat Hicks 的对谈（`2026-10-08`）及运维追责反思（`2026-01-19`）中，她重申艾米·埃德蒙森（Amy Edmondson）的原初定义：**心理安全（Psychological Safety）绝不等于“永远不让人难受”，它必须与高标准的问责（Accountability）配对才能产生学习效应**；而二十年 DevOps 运动最核心却至今未竟的目标，正是建立**“让写代码的人直面生产环境后果的单一闭环反馈（a single feedback loop connecting devs with prod）”**。当 AI 让代码生产端与线上值班（on-call）承受端进一步解耦时，值班工程师便直接暴露在被碾碎的风险之下。

---

## 3. 认识论层级与边界说明

- **信源等级（B级）**：技术高管兼资深 SRE 对自身企业内部摩擦（含开放倾听会一手原话摘录）与行业会议现场的深度民族志式观察。
- **价值与边界**：Honeycomb 本身销售可观测性工具（在呼吁加强生产环境可观测性时存在合理商业顺风关系，作者在文中亦多次坦率自嘲披露），但其对“狂热派造债、他组与值班人员还债”的反馈断裂诊断极具解释力。
