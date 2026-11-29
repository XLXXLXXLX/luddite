---
source_url: "https://harper.blog/2025/02/16/my-llm-codegen-workflow-atm/"
retrieved_at: "2026-11-28"
published_date: "2025-02-16（Harper Reed）；2025-06-03 至 2025-10-14（Peter Steinberger 系列）"
author: "Harper Reed; Peter Steinberger"
edition_note: "基于公开检索索引及 Simon Willison 等一手引用交叉核验的独立程序员博客结构化摘录，非全文镜像。Harper Reed 博文原载 harper.blog；Peter Steinberger 系列原载 steipete.me（含 2025-06-03《Claude Code is My Computer》、2025-06-05《Commanding Your Claude Code Army》、2025-08-25《My Current AI Dev Workflow》、2025-10-14《Just Talk To It》）。steipete.me 子路径由站点目录结构与检索索引核对，未绕过任何限制。两者均为资深独立工程师个人工作流自述。"
epistemic_tier: "B级"
title: "Harper Reed（harper.blog）与 Peter Steinberger（steipete.me）：从三联 Markdown 工单到多路 Claude Code 编排"
---

# Harper Reed 与 Peter Steinberger：个人博客里的 AI SOP 演化轨迹（2025–2026）

## 1. Harper Reed：《My LLM codegen workflow atm》（2025-02-16）

- **来源**：`<https://harper.blog/2025/02/16/my-llm-codegen-workflow-atm/>`（曾任奥巴马竞选团队 CTO 的资深程序员 Harper Reed 个人博客）

### 核心工作流：用三份 Markdown 文档锁死模型状态

Reed 在 2025 年 2 月初“Vibe Coding”一词刚兴起时，便提出了一套高度结构化的反即兴 SOP，以防止模型在绿地项目（greenfield）或遗留仓库中制造意大利面条式代码：

1. **单问单答式规格萃取（`spec.md`）**：不直接让模型写代码，而是用提示词约束大模型：“每次只问我一个问题，基于我的回答逐步构建完整的分步规格书。”反复问答直至需求边界清晰，落盘为仓库内的 `spec.md`。
2. **推理模型拆解工单（`prompt_plan.md` + `todo.md`）**：将 `spec.md` 交给推理模型（如 o3 系列），生成分阶段提示词蓝图 `prompt_plan.md` 与细粒度核对表 `todo.md`。
3. **文件勾选充当持久化状态机**：执行编码的模型每完成一步，必须在 `todo.md` 中勾选对应条目；对存量项目则配合 `Repomix` 将仓库打包投喂。

这一模式成为 2025–2026 年各类 Spec-Driven Development（SDD）工具手工原型的早期母本。

---

## 2. Peter Steinberger（`steipete.me`）：Claude Code 多智能体队列与工作流反思（2025.06–2025.10）

- **来源系列**（PSPDFKit 创始人 Peter Steinberger 个人博客 `steipete.me`）：
  - `2025-06-03`：《Claude Code is My Computer》（`https://steipete.me/posts/2025/claude-code-is-my-computer`）
  - `2025-06-05`：《Commanding Your Claude Code Army》（`https://steipete.me/posts/2025/commanding-your-claude-code-army`）
  - `2025-08-25`：《My Current AI Dev Workflow》（`https://steipete.me/posts/2025/my-current-ai-dev-workflow`）
  - `2025-10-14`：《Just Talk To It - the no-bs Way of Agentic Engineering》（`https://steipete.me/posts/2025/just-talk-to-it`）

### 核心演变：从繁复配置回归终端直控与“面向智能体改造基础设施”

1. **弃重 IDE、转向极简终端多路并发**：Steinberger 放弃以 VS Code 为主战场的重插件模式（仅留作侧边查阅），全面转向 **Ghostty 终端 + 1 至 4 个并发 Claude Code 实例**。并发度严格按任务“爆炸半径（blast radius）”动态收缩：复杂核心重构只开单路紧盯，UI 微调、测试补全与清理则多路并行，并用状态栏严密追踪会话 ID 以防上下文串台。
2. **为智能体专门修建脚手架**：Steinberger 记录了一个关键劳动转向——人类程序员开始花费大量时间编写自定义 CLI、管理端状态页与自动化检查脚本，目的不再是方便人类点击，而是**让代码库与运行状态对 AI 智能体更易读、可自检**，从而缩短智能体闭环耗时。
3. **对过度仪式化 SOP 的反拨（《Just Talk To It》）**：到 2025 年 10 月，针对社区里泛滥的复杂提示词模板、重型多智能体框架与繁琐预置规则，Steinberger 反过来警告“配置表演化”倾向：随着底层模型代码理解力提升，过度僵化的外围仪式反而制造摩擦，核心仍是清晰的架构边界、跨模型交叉审阅（如引入独立模型审阅计划）与人对工程方向的直接把控。

## 3. 对勘意涵

Reed 与 Steinberger 的博客共同揭示了 2025 年独立高阶开发者的双重处境：一方面，为克服无状态大模型的遗忘与幻觉，开发者自发发明了 `spec.md -> prompt_plan.md -> todo.md` 等文书化管控流程；另一方面，当这套文书与外围插件膨胀为新的官僚负担时，资深实践者又开始呼吁削减形式主义配置、夺回对系统结构与验证闭环的直接控制权。
