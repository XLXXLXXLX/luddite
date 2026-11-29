---
title: "从敏捷故事点通胀到规范驱动开发（SDD）、上下文工程与套件工程（2025-10 至 2026-09）：Martin Fowler / Thoughtworks 方法论批判序列"
source_url: "https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html"
retrieved_at: "2026-11-28"
published_date: "2026-02-05"
author: "Birgitta Böckeler, Kief Morris & Giles Edwards-Alexander (Thoughtworks / MartinFowler.com)"
source_tier: "B级"
epistemic_tier: "B级（软件工程方法论权威阵地 MartinFowler.com《Exploring Gen AI》专栏系列，由 Thoughtworks 杰出工程师 Birgitta Böckeler 与欧洲/中东/印度 CTO Giles Edwards-Alexander 实测撰写）"
archive_mode: "structured_research_dossier"
edition_note: "直接读取并核验 MartinFowler.com 2025-10 至 2026-09 五篇连续方法论一手文献：(1) Birgitta Böckeler《Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl》（2025-10-15）；(2) Böckeler《Context Engineering for Coding Agents》（2026-02-05）；(3) Böckeler《Harness Engineering - first thoughts》（2026-02-17 及 2026-10 后续更新）；(4) Kief Morris《Humans and Agents in Software Engineering Loops》（2026-03-04）；(5) Giles Edwards-Alexander《The Economic Benefit of Refactoring》（2026-07-30）与《An Accidental Blackboard》（2026-09-02）。全部页面返回 HTTP 200。"
---

# 告别“氛围编程（Vibe Coding）”与故事点失真：规范驱动开发（SDD）、上下文工程与套件工程（Harness Engineering）的方法论演进及瀑布流复辟争议

## 1. 核心文献矩阵与实验样本边界

| 发表日期 | 作者与篇名 | 实测对象 / 实验规模 | 核心方法论贡献 |
| :--- | :--- | :--- | :--- |
| `2025-10-15` | Birgitta Böckeler, *Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl* | AWS **Kiro**、GitHub **spec-kit**、**Tessl** 三大 SDD 工具实测 | 提出 SDD 三层严谨度光谱（*Spec-first* / *Spec-anchored* / *Spec-as-source*），警示旧模型驱动开发（MDD）僵化与大瀑布文档回潮风险 |
| `2026-02-05` | Birgitta Böckeler, *Context Engineering for Coding Agents* | Claude Code、Cursor、Roo Code、GitHub Copilot 上下文配置体系 | 系统界定编码智能体的“上下文工程”（Rules、Skills、MCP、Subagents、Hooks），揭穿“确定性控制幻觉（illusion of control）” |
| `2026-02-17`（`2026-10` 扩展） | Birgitta Böckeler, *Harness Engineering - first thoughts* | OpenAI Codex **100 万行零手写代码**实验与企业级智能体约束套件 | 定义继提示工程、上下文工程之后的第三阶段——**套件工程（Harness Engineering）**：用确定性架构测试、自定义 Linter 与周期性清理智能体对抗代码熵增 |
| `2026-03-04` | Kief Morris, *Humans and Agents in Software Engineering Loops* | 软件研发双回路（Why Loop vs. How Loop）治理模型 | 提出人类工程师应从逐行盯防的“回路内（in the loop）”或盲目放任的“回路外（vibe coding）”转向设计并监管工作回路的**“回路之上（on the loop）”** |
| `2026-07-30` & `2026-09-02` | Giles Edwards-Alexander, *The Economic Benefit of Refactoring* & *An Accidental Blackboard* | **150,000 行**纯智能体编写的 Rust/TS 应用（其中单文件膨胀至 **17,155 行**）；巴塞罗那 **10 名工程师 4 天**超智能体（hyper-agentic）实验 | 实证纯放任智能体会导致单文件 1.7 万行零去重灾难，且重构能直接降低后续修改的 Token 成本；多智能体并发共享规范文件时涌现出“黑板架构”协同但也冲垮构建流水线 |

---

## 2. 传统敏捷/Scrum“故事点通胀（Story Point Inflation）”危机与 SDD 的兴起

### 2.1 为什么编码智能体击穿了敏捷故事点（Story Points）？
传统 Scrum 的斐波那契故事点旨在估算**人类工程师手写实现某项用户故事的相对认知工时、疲劳度与不确定性**。2025–2026 年智能体普及后，该指标发生双重失灵：
1. **代码编写工时与架构风险彻底脱钩**：智能体可在数分钟内生成过去耗时数天的样板代码与 CRUD 接口，但底层架构耦合与安全验证复杂度丝毫未减；
2. **古德哈特定律下的“速度通胀剧场”**：当高管要求团队证明 AI 带来了“迭代速率（Velocity）翻倍”时，团队为维持燃尽图体面并留出下游人工审查与排雷缓冲期，普遍将原本评为 3 点的任务膨胀估为 5 点或 8 点（对照 LinearB 2026 基准中 **73.1% 团队系统性低报迭代承诺、仅 14.7% 规划准确**的实测数据），倒逼工程界放弃故事点扑克，转向周期时间（Cycle Time）与**规范驱动开发（Spec-Driven Development, SDD）**。

### 2.2 Böckeler 的 SDD 三层分类法（`2025-10-15` 原文核实）
针对 GitHub（*“maintaining software means evolving specifications... code is the last-mile approach”*）与 Tessl（*“specs — not code — are the primary artifact”*）掀起的“规范即真源”浪潮，Böckeler 将 SDD 严格拆解为三个成熟度层级：
- **Spec-first（规范先行）**：在当前任务动工前先撰写结构化行为规范指导 AI 生成代码，任务完成后不一定长期维护该规范文档（如 AWS **Kiro** 的 `Requirements → Design → Tasks` 三步 Markdown 工作流）；
- **Spec-anchored（规范锚定）**：任务合入后在代码库中持久保留并同步更新规范，作为后续功能演进与维护的契约基准；
- **Spec-as-source（规范即源码）**：规范文件成为全生命周期唯一主源文件，人类只编辑自然语言规范、永远不再直接触碰生成出来的代码（如 **Tessl** 的终极愿景）。

### 2.3 对 SDD 的冷水排雷：是工程进化，还是“非确定性瀑布流 + MDD 僵化”的复辟？
Böckeler 基于亲手实测对 SDD 提出了极具穿透力的方法论质疑：
1. **重蹈瀑布式前置设计与模型驱动开发（MDD）覆辙的风险**：
   > "I wonder if spec-as-source, and even spec-anchoring, might end up with the downsides of both MDD and LLMs: Inflexibility and non-determinism."
   > （中文解析：2000 年代的模型驱动开发 MDD 曾试图用形式化模型生成全部业务代码，最终因抽象层级尴尬与维护负担过重而失败；如今用自然语言写 Spec 虽省去了严格语法约束，却丧失了形式化校验工具，同时引入了 LLM 的非确定性——极可能同时继承 MDD 的僵化与大模型的不可靠。）
2. **把“审代码过载”转移成“审冗长 Markdown 文档过载”**：
   GitHub `spec-kit` 官方博文曾宣称：*“Crucially, your role isn’t just to steer. It’s to verify. At each phase, you reflect and refine.”* 对此 Böckeler 警告，复杂的 SDD 工具在尚未写出一行代码前就生成成堆冗长的 Markdown 规划文件，不仅背离敏捷小步快跑原则，更在存量复杂系统（brownfield codebases）中把“代码审查疲劳”提前异化为“规范文档审查疲劳”。

---

## 3. 2026 年 2–10 月方法论纵深：从“上下文工程”到“套件工程（Harness Engineering）”与重构经济学

### 3.1 上下文工程（Context Engineering）与“控制幻觉”警示（`2026-02-05`）
Böckeler 援引同事 Bharani Subramaniam 的定义——**“上下文工程就是策展模型所看到的一切，以获得更好的结果（Context engineering is curating what the model sees so that you get a better result）”**——梳理了 2026 年初以 Claude Code 为代表的六大配置原语：可复用提示词（指令 Instructions vs 护栏 Guidance）、工具、**MCP Servers**、按需加载的 **Skills**、隔离上下文并行的 **Subagents**（支撑 `claude-flow` 等多智能体蜂群实验）以及确定性生命周期触发的 **Hooks**。但她同时给出了关键的方法论降温：
1. **塞入过多上下文反而降低智能体效能并推高账单**（*“An agent’s effectiveness goes down when it gets too much context, and too much context is a cost factor as well”*）；
2. **上下文工程没有单元测试，绝非确定性工程**：
   > "Beware: Illusion of control. In spite of the name, ultimately this is not really engineering… Once the agent gets all these instructions and guidance, execution still depends on how well the LLM interprets them! ... However, sometimes people talk about these features with phrases like 'ensure it does X', or 'prevent hallucinations'. But as long as LLMs are involved, we can never be certain of anything, we still need to think in probabilities and choose the right level of human oversight for the job."
   > （中文解析：警惕“控制幻觉”——尽管顶着“工程”之名，只要执行端仍是概率性的大语言模型，任何写进 `CLAUDE.md` 或规则文件的指令都无法真正“保证不幻觉”；从业者仍必须以概率思维配置恰当等级的人类监督。）

### 3.2 纯智能体生成 17,155 行单文件惨案与套件工程（Harness Engineering）的诞生（`2026-02` 至 `2026-09`）
- **17,155 行单文件实证（Giles Edwards-Alexander, `2026-07-30`）**：Thoughtworks 欧洲/中东/印度 CTO 亲自用 Claude Code 与 Cursor 在完全不人工审阅代码的情况下构建了一套 **15 万行代码**的 Rust/TypeScript 应用，结果发现智能体把整个数据访问层堆进了一个长达 **17,155 行的单一 Rust 文件**——每一次查询都原封不动重复一遍 HTTP 请求组装与 JSON 编解码，毫无抽象与去重！他通过对照子智能体实验证明：**在智能体代码库中主动花 Token 执行严格重构，能够显著降低未来每一次新增特性的 Token 消耗成本**。
- **套件工程（Harness Engineering，Böckeler `2026-02-17` & `2026-10`）与“人在回路之上（On the Loop）”**：为遏制上述失控熵增，2026 年软件工程前沿进一步从纯文本提示升级为结合**计算确定性传感器/护栏（自定义静态检查 Linter、架构结构测试、自动构建门禁）**与**周期性“垃圾回收（garbage collection）”巡检智能体**的“套件工程（Harness Engineering）”。正如 Kief Morris（`2026-03-04`）所概括的，人类高级工程师的核心劳动正从逐行敲键盘或盲目放权，转向设计、校准并治理整套研发反馈回路本身（**“on the loop”**）。
