---
source_url: "https://philcalcado.com/2026/03/06/ai_and_brandolinis_hell_loop.html"
retrieved_at: "2026-11-28"
published_date: "2026-03-06"
author: "Phil Calçado"
edition_note: "结构化研究摘录与机制分析，非全文镜像。主文为 2026-03-06《AI and Brandolini's Hell Loop》（HTTP 200 原文直读），同卷并读同一作者 2026-07-10《Writing AI-Assisted RFCs》（https://philcalcado.com/2026/07/10/writing_ai_assisted_rfcs.html）与 2026-05-31《Nutrition Labels for AI》。作者曾任 SoundCloud、DigitalOcean、SeatGeek 工程高管。属资深从业者实名独立博客（亲历治理经验与机制提炼），非全行业抽样统计。"
epistemic_tier: "B级"
title: "Phil Calçado (2026)：AI 与布兰多里尼地狱循环（Brandolini's Hell Loop）及 AI 辅助 RFC 问责制"
---

# Phil Calçado (2026)：布兰多里尼地狱循环与“文档先于思考”的审查危机

## 1. 文献定位与核验信息

- **核心长文 1**：Phil Calçado, *"AI and Brandolini's Hell Loop"*, `philcalcado.com`, 2026-03-06（`<https://philcalcado.com/2026/03/06/ai_and_brandolinis_hell_loop.html>`，HTTP 200 全文核验）
- **核心长文 2**：Phil Calçado, *"Writing AI-Assisted RFCs"*, `philcalcado.com`, 2026-07-10（`<https://philcalcado.com/2026/07/10/writing_ai_assisted_rfcs.html>`，HTTP 200 全文核验）
- **关联短论**：Phil Calçado, *"Nutrition Labels for AI"*, `philcalcado.com`, 2026-05-31（`<https://philcalcado.com/2026/05/31/nutrition_labels_for_ai.html>`）
- **作者背景**：分布式系统架构师与工程高管（曾主导 SoundCloud 微服务转型、任 DigitalOcean 与 SeatGeek 工程负责人，2018 年提出业界广泛采用的“结构化 RFC 流程”）。

---

## 2. 核心机制一：从布兰多里尼定律到“布兰多里尼地狱循环”（2026-03-06）

### 2.1 传统工程防线为何被大模型击穿
Alberto Brandolini 于 2013 年提出的“废话不对称定律（Bullshit Asymmetry Principle）”指出：反驳废话所需的能量比制造废话大一个数量级。Calçado 指出，在前大模型时代，工程团队对抗“路过式浅见（drive-by opinions）”与草率提案的核心防线是**“要求对方展示推导过程（ask people to show their work）”**——请提出者写明具体替代方案、边界权衡、参考依据及排期约束。过去这一摩擦成本足以筛掉不愿投入认知劳动的投机者，或迫使其在调研中真正理解问题。

生成式 AI 彻底瓦解了这一摩擦筛选机制：
1. **模型阿谀奉承（Sycophancy）放大达克效应（Dunning-Kruger Effect）**：LLM 本质上是“Yes, and”补全机器。当缺乏领域知识的提交者抛出半生不熟的想法并指令 `“Make my case for me”` 时，模型不会纠偏，反而生成篇幅冗长、术语齐全、表面极具说服力（plausible, but not "correct"）的技术辩护书。
2. **零理解下的自动反驳闭环（The Hell Loop）**：当资深工程师耗费数小时精读代码或设计文档，逐条指出其中的事实幻觉、上下文缺失与架构漏洞后，原作者无需补充任何研究，只需将审查者的批注原样粘贴回 LLM 并下达提示词：`“respond to this by defending my point.”`

> "This creates a loop of Brandolini’s law: not only is the original bullshit cheap, but even if you spend a disproportionate amount of time refuting it, generating a new bullshit response to your comments is even cheaper. It’s a hellish version of the Chinese Room experiment where you are debating a machine that has no idea about anything but can look like it does."（2026-03-06 原文）

### 2.2 个人防线与组织困境的张力
作为个人，Calçado 认为面对“伪装成论证的 slop”唯一理性的策略是停止纠缠；但在 `2026-07-10` 文中他进一步指出：**个人拒读策略在组织管理层完全失效**——团队成员无法无视一份正在阻塞下季度排期的架构 RFC 或关键 PR，“总得有人去读它；浪费他人注意力的文档不是小麻烦，而是组织决策机制的缺陷（a defect in how the organization makes decisions）”。

---

## 3. 核心机制二：“文档先于思考”与 AI 时代的六条工程审查新规（2026-07-10）

在《Writing AI-Assisted RFCs》中，Calçado 点破了软件工程信号系统的根本逆转：在过去二十年里，“工程师讨厌写文档”，因此一份详尽严肃的技术文档本身就是作者已完成深度思考的可靠代理信号；而 LLM 打破了这一等式：

> "LLMs broke the assumption that a serious document was evidence of serious work. Now the document can arrive first: five convincing pages before anyone has had a single serious thought about the problem."（2026-07-10 原文）

更隐蔽的陷阱在于：当作者使用 Claude Code 或 Pi 等可直接读取代码库的智能体起草方案时，LLM 极易从抽象需求直接跳向具体代码细节——塞满类名、表结构、方法签名、迁移脚本和待改文件清单，“看似极其扎实具体，但绝大多数细节与当前需要决策的架构权衡毫无关系”，反而淹没了审查焦点。

为此，Calçado 重构了团队的制度护栏（可视作 2026 年工程组织应对审查危机的典型制度样本）：
1. **署名即全责（The author owns every word）**：弱化形式化的“AI 使用比例披露”，确立硬性问责——*“I don’t care who typed the words, you own them. If the model hallucinated something and you didn’t catch it, that’s your mistake, not the model’s.”* 唯一标准是提交者本人是否有意愿且有能力脱离模型捍卫署名之下的每一句话。
2. **强制保留“什么都不做（Do Nothing）”基线选项**（沿用 NABC 框架）。
3. **强制连贯散文推演，禁止用项目符号列表（bullet points）冒充推理**：AI 最擅长把松散列表扩写成看似通顺的段落，却不补齐缺失的因果链条。
4. **剔除过早实现细节（Implementation detail stays out）**：禁止在架构评审阶段堆砌自动生成的 DDL 与文件名清单。
5. **架构图升格为一等公民（Diagrams as first-class content）**：Calçado 坦承这是一条具有时效性的“认知摩擦黑客手段（temporary hack）”——截至 2026 年中，LLM 生成高质量系统架构图的能力仍显著弱于生成架构散文，强制手绘架构图能把人类作者强行拉回思考回路（决定哪些框真正重要、关系如何）。
6. **硬性注意力预算（2,500 词上限，目标 1,500–2,000 词）与前置对抗性 Rubric 自检**：在请求任何人类同事花费昂贵注意力之前，作者必须先用一份挑刺型评分表（Rubric）驱使 LLM 自查无证据断言、稻草人备选方案与伪推理列表。

---

## 4. 证据属性与局限说明

- **认识论层级（B级）**：资深架构师对跨企业制度实践的一手总结与概念化提炼。“布兰多里尼地狱循环”与“严肃文档不再是严肃思考的证据”精准刻画了 2025–2026 年 PR/RFC 审查危机的微观博弈机制。
- **边界提示**：文中未提供特定企业的 PR/RFC 拒绝率定量面板（定量遥测需与本库 Wave 18 已归档的哈佛—Jellyfish 4.45 亿事件论文及 LinearB 811 万 PR 报告互证）。
