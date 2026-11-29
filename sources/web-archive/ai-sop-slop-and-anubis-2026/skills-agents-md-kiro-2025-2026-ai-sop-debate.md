---
source_url: "https://simonwillison.net/2025/Oct/16/claude-skills/"
retrieved_at: "2026-11-28"
published_date: "2025-07 至 2026-03（AWS Kiro 2025年中发布；Willison 2025-10-16；Wayne 2026-03）"
author: "Simon Willison; Hillel Wayne; AWS Kiro 文档与技术社区批评者"
edition_note: "结构化专题汇编卷宗，整合三组公开一手技术文本：1) Simon Willison 独立博客 2025-10-16 对 Anthropic SKILL.md 机制的评析；2) AWS Kiro 官方规格驱动（requirements.md -> design.md -> tasks.md）架构及开发者社区关于新瀑布流/泰罗制的公开批评；3) 形式化方法研究者 Hillel Wayne（hillelwayne.com）关于 LLM 生成规格说明空洞化（tautology）的技术警示。非全文镜像。"
epistemic_tier: "B级"
title: "AI SOP 制度化争鸣：`SKILL.md`、`AGENTS.md`、AWS Kiro 三联单与“白领泰罗制指令卡”之争"
---

# 把默会技艺写成指令卡：`SKILL.md`、`AGENTS.md` 与 AWS Kiro 引发的工程官僚化争论

## 1. 现象全景：2025–2026 年席卷代码仓库的 Markdown SOP 浪潮

2025 年下半年至 2026 年，主流编码智能体生态完成了一次显著的文书标准化转向——程序员在写业务代码之前，被要求先维护一整套供模型阅读的“车间作业指导书（Runbooks-for-Agents）”：

- **仓库级宪法与目录级规则**：`CLAUDE.md`、跨平台标准 `AGENTS.md`、`.cursor/rules/*.mdc`；
- **按需渐进加载的技能包（`SKILL.md`）**：Simon Willison 在 `2025-10-16` 博文《Claude Skills are awesome, maybe a bigger deal than MCP》（`<https://simonwillison.net/2025/Oct/16/claude-skills/>`）中指出，相比笨重且吞噬上下文的 MCP 协议，`SKILL.md` 仅靠 YAML 元数据头让模型低成本检索可用技能，命中后再按需读取文件夹内的完整步骤说明与确定性脚本，本质上是**将人类资深工程师的操作手册（SOP）与脚手架脚本打包成可复用文件系统模块**。
- **强制三阶段规格流水线（AWS Kiro）**：亚马逊推出的智能体 IDE **Kiro**（`<https://kiro.dev>`）将“规格驱动开发（Spec-Driven Development, SDD）”固化为 `.kiro/specs/` 目录下的三联文档门禁：
  1. `requirements.md`（常采用 `WHEN ... THE SYSTEM SHALL ...` 的 EARS 结构化句式锁定需求）；
  2. `design.md`（架构图、接口契约与数据流设计）；
  3. `tasks.md`（拆解为离散复选框的原子施工单，供智能体逐项勾选执行），辅以 `.kiro/steering/` 长期引导文件。

---

## 2. 技术社区三大核心争鸣

### 2.1 正方辩护：以确定性文件对抗“氛围编程”泥石流

支持者（如 Willison 对轻量 `SKILL.md` 的肯定，以及企业架构师对 SDD 的推崇）认为，无约束的 Vibe Coding 必然导致安全漏洞与架构腐败；由于大模型天生缺乏跨会话共享心智，唯有将隐性团队规范显性化为版本受控的 Markdown 文件，才能把随机文本生成器关进工程护栏。

### 2.2 反方批判一：新瀑布流复辟（Neo-Waterfall）与泰罗制“书面指令卡”倒置

独立开发者博客与工程方法论评论针对 Kiro 式三联单与重度 SOP 提出尖锐批评：

1. **为迁就机器失忆而复活瀑布流**：软件工程耗时二十年才摆脱重文档、前置冻结的瀑布模型（Requirements $\to$ Design $\to$ Implementation），因为真实软件需求是在编码试错中涌现的。如今只因大模型存在上下文漂移与幻觉，工具链便强迫人类退回前置审批三份长篇规格书的“软瀑布流（soft waterfall）”。
2. **泰罗制指令卡（Instruction Cards）的数字变体**：在弗雷德里克·泰罗的科学管理制中，计划室工程师通过动作研究编写详尽的“书面指令卡”交给工人机械执行；而在 AI SOP 车间里，程序员被迫扮演“给失忆学徒写保姆级指令卡的文书员”，自身对代码的直觉揉捏与探索乐趣被剥离为审批与同步 Markdown 文件的行政劳动。
3. **双重文档债（Documentation Debt）**：一旦紧急修补（hotfix）直接改了代码而未同步更新 `design.md` 或 `CLAUDE.md`，过期的 SOP 文件反而成为下一轮智能体会话的“致幻毒源”。

### 2.3 反方批判二：Hillel Wayne 论“规格同义反复（Tautological Specs）”陷阱

形式化验证与软件史研究者 Hillel Wayne 在其博客（`<https://www.hillelwayne.com>`，含 2025–2026 年关于形式逻辑、规格说明与《How to Find Bugs in Systems That Don't Exist》`<https://www.hillelwayne.com/post/how-to-find-bugs-in-systems-that-dont-exist/>` 等讨论）及相关评述中点出更深层的认识论死结：

- 当开发者嫌手写严格规格太累、转而让大模型“根据需求生成规格/断言，再根据规格生成代码与测试”时，模型极易产出**逻辑同义反复（tautologies）或空洞断言**——测试与规格永远亮绿灯通过，却完全没有约束真实世界的业务边界。
- 没有经过人类痛苦推演而构建的领域心智模型，堆砌再多格式工整的 `requirements.md` 也只是“合规剧场（compliance theater）”。
