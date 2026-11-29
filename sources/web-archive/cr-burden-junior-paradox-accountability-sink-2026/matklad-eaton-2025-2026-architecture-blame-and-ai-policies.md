---
source_url: "https://matklad.github.io/2026/05/18/always-be-blaming.html"
retrieved_at: "2026-11-28"
published_date: "2026-05-18"
author: "Alex Kladov (matklad) & Phil Eaton"
edition_note: "结构化对勘摘录，非全文镜像。整合著名系统程序员、rust-analyzer 创始人兼 TigerBeetle 核心工程师 Alex Kladov (matklad) 独立博客四篇长文——2025-08-31《Vibe Coding Terminal Editor》、2026-01-20《Vibecoding #2》、2026-05-12《Learning Software Architecture》（HN id=48106024，612 pts）与 2026-05-18《Always Be Blaming》——以及数据库系统工程师 Phil Eaton 2026-03-02 对 112 个主流源码可用项目的实证普查《Source-available projects and their AI contribution policies》（notes.eatonphil.com 跳转 theconsensus.dev）。全部经 HTTP 200 原文直读核验。"
epistemic_tier: "B级"
title: "Matklad 与 Phil Eaton (2025–2026)：四维代码理解（心智理论）、审查瓶颈价值函数与 112 个开源项目 AI 政策普查"
---

# 系统级程序员的边界划定：Matklad 的“四维 Blame 心智理论”与 Phil Eaton 的 112 项目普查

## 1. 文献定位与核验信息

1. **Alex Kladov / `matklad`**（`IntelliJ Rust` 与 `rust-analyzer` 创始人，确定性金融账本数据库 `TigerBeetle` 核心系统工程师，独立博客 `matklad.github.io`）：
   - *"Vibe Coding Terminal Editor"*, `2025-08-31`（`<https://matklad.github.io/2025/08/31/vibe-coding-terminal-editor.html>`，HTTP 200 原文直读）
   - *"Vibecoding #2"*, `2026-01-20`（`<https://matklad.github.io/2026/01/20/vibecoding-2.html>`，HTTP 200 原文直读）
   - *"Learning Software Architecture"*, `2026-05-12`（`<https://matklad.github.io/2026/05/12/software-architecture.html>`；HN `id=48106024` 录得 **612 points / 120 comments**）
   - *"Always Be Blaming"*, `2026-05-18`（`<https://matklad.github.io/2026/05/18/always-be-blaming.html>`，HTTP 200 原文直读）
2. **Phil Eaton**（前 EnterpriseDB 工程师，《The Consensus》主笔，独立博客 `notes.eatonphil.com`）：
   - *"Source-available projects and their AI contribution policies"*, `2026-03-02`（索引页 `<https://notes.eatonphil.com/2026-03-02-source-available-projects-and-their-ai-contribution-policies.html>`，正文载 `<https://theconsensus.dev/p/2026/03/02/source-available-projects-and-their-ai-contribution-policies.html>`，HTTP 200 原文直读）

---

## 2. Matklad 论智能体循环与人工审查摩擦：为什么“工作代码 ≠ 好代码”？（2025-08-31 / 2026-01-20）

在半年一度的个人工具试水记录《Vibe Coding Terminal Editor》（开发一款模仿 Emacs Eshell 的 VS Code 终端缓冲扩展）中，Kladov 从底层工程视角拆解了人机协作审查的动力学瓶颈：
1. **“人类判断力是最糟糕的循环价值函数”**：
   > *"LLMs are much better at whiteboarding than at iterating. My experience is that, starting with suboptimal solution, LLM generally can’t improve it by itself along the fuzzy aesthetic metrics I care about... A bad value function is human judgement. Sitting in the loop with LLM and pointing out mistakes is both frustrating and slow (you are the bottleneck). In contrast 'make this test green' is very efficient at getting working (≠ good) code."*（2025-08-31 原文）
   这一观察精准解释了资深工程师的审查挫败感：把人类钉在每一次迭代的内环里逐条指谬既慢又痛苦；而用测试充当自动价值函数虽然极快产出**“能跑的代码（working code）”**，却无法在模糊但决定长期生死的架构美学维度上产出**“好代码（good code）”**。
2. **从只追加的 `plan.md` 撞上复杂度墙，到可变规格 `spec.md`**：Kladov 发现，按步骤执行并在每步 `git commit` 后 `/clear` 清空上下文的 `plan.md` 模式只适用于增量堆功能；一旦最初的语法高亮方案走入死胡同需要推倒重来时，智能体此前生成的测试与旧实现紧耦合且极度脆弱，直接引发“代码一团乱麻的复杂度墙（complexity wall）”。他的解法是改用可擦写演进的 **`spec.md`**，先人工审改规格，再把 LLM 当成在 `spec ↔ code ↔ test` 三种形态间做双向同步的机器翻译器。

---

## 3. Matklad 论架构习得、康威定律与“四维代码考古学”（2026-05-12 / 2026-05-18）

2026 年 5 月发表的两篇高赞博文，从反面揭示了“初级程序员跳过实操”与“无主 AI 提交泛滥”对大型系统工程的深层破坏：

### 3.1 架构只能“在干中学”，核心脊柱与边缘沙箱必须分层设防（2026-05-12）
- **反对学院空谈**：软件架构无法靠大学课程“过家家扮演架构师”学会，唯一途径是在真实项目中亲手犯错并承担设计后果（learned by doing）。
- **激励结构重于规则文本（Conway's Law）**：他在 `rust-analyzer` 中特意设计了双层社会技术架构——边缘宽泛特性允许周末业余贡献者（weekend warriors）快速合入“仅快乐路径能跑”的代码，因为在架构上用不可变快照（immutable snapshot）与运行时 `catch_unwind` 将崩溃彻底隔离；**但在支撑全局的核心编译器脊柱（core spine）上，维护者必须保持极端严苛的质量洁癖**（同理，TigerBeetle 的 `TIGER_STYLE` 之所以生效，在于背后的组织激励上下文）。这为评估“哪些模块能放手让 AI/外围贡献者写，哪些核心不变量绝不能妥协”提供了清晰的架构边界准则。

### 3.2 四维代码阅读与“心智理论（Theory of Mind）”（2026-05-18）
在《Always Be Blaming》中，Kladov 提出了代码理解的四维模型：
- **二维阅读（静态快照）**：先在脑中构想自己的解法，再去和编辑器里的代码做“预测性 diff（predictive diff）”；
- **三维阅读（马尔可夫时间演化）**：真实代码不是无记忆的理想函数，$T$ 时刻的代码形状高度依赖 $T-1$ 时刻的历史遗产；
- **四维阅读（重构原作者的心智理论 Theory of Mind）**：

> "The step after that is to understand the why. What were we thinking back then, when we wrote this code? It’s useful to have the 'theory of mind' concept ready here... So this is the goal of reading code — understanding what the original author was thinking, and why."（2026-05-18 原文）

为此他甚至专门配置了独立 Git 工作树做原地 `git switch --detach $commit` 历史穿越考古，并痛批现代开发将最宝贵的 Code Review 讨论锁在 GitHub 私有数据库而非 `.git` 仓库内。将这一方法论置于 2026 年的 AI 提交洪流下，其隐含危机不言自明：**当仓库历史被大量由无心智模型智能体一次倾泻出的巨型 commit 填满时，未来维护者做 `git blame` 追溯“当年作者究竟基于什么隐式约束才这么写”的四维考古链条将彻底断裂。**

---

## 4. Phil Eaton 的 112 个主流源码可用项目 AI 政策普查（2026-03-02）

为弄清开源与源码可用（source-available）基础设施界究竟如何应对 AI 代码洪流，Phil Eaton 对 **112 个主流项目**（涵盖编程语言运行时、主流浏览器、数据库、操作系统内核、编译器与框架，如 Linux、CPython、LLVM、PostgreSQL、DuckDB、ClickHouse、Chromium、Firefox、Zig、NetBSD、QEMU、curl 等）进行了逐一公开核查：

- **总体分母与定量分布（`N = 112`，截至 2026-03-02）**：
  1. **完全明文禁止（Outright Ban）仅占 `4 / 112`（`3.6%`）**：分别为 **Zig、NetBSD、GIMP 与 QEMU**（注：本库 Wave 18 另行核实了未列入该 112 样本池的 Gentoo 2024-04 禁令）。
  2. **已合入显式标注 AI 辅助 commit 的项目高达 `71 / 112`（`63.4%`）**：在提交记录中明确点名使用了 Claude、Gemini、Cursor 或 Codex（涵盖 Linux、curl、liburing、MariaDB、CPython、LLVM、Go、Chromium、Firefox、WebKit、Ladybird 等底层与高层项目，Eaton 指出“底层系统排斥 AI、上层应用拥抱 AI”的刻板印象并不成立）。
  3. **“内外有别”的信任双轨制（Core vs. External Asymmetry）**：Eaton 特别捕捉到一个耐人寻味的现象——像 **DuckDB** 与 **Elasticsearch** 等硬核数据库项目，公开贡献政策看似禁止外部提交 AI 生成代码，但其主干提交记录中却存在核心团队成员提交的 AI 工具署名 commit（*"Perhaps only core contributors are trusted"*）。这与 Ghostty 明确写入 `AI_POLICY.md` 的“维护者豁免、严管不合格外部驾驶者”完全一致：**开源维护者真正防御的并非 AI 代码本身，而是缺乏系统心智理论与长期担责关系的外部陌生人将验证成本外部化（Brandolini's Law）的行为。**

---

## 5. 认识论层级与边界说明

- **信源等级（B级）**：Kladov 为顶级系统软件作者的一手方法论总结；Eaton 的 112 项目调查为基于公开仓库政策文件与 `git log` 显式标签的系统性横截面普查（作者本人坦承：`"Not found"` 代表未检索到公开记录，且未显式打标的隐性 AI 提交必然高于 71/112 的下界）。
