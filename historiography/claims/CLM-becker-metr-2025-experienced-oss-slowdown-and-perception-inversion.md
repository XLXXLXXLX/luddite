---
id: CLM-becker-metr-2025-experienced-oss-slowdown-and-perception-inversion
type: claim
scholar: SCH-becker-joel
work_title: "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity"
publication_year: 2025
source_tier: A
perspectives: ["quantitative-cliometric", "ethnographic-micro", "sts-technopolitics"]
local_source_path: "sources/articles/becker_metr_2025_early_2025_ai_oss_productivity/ch00_introduction.md#L11-L106"
original_pages: "pp. 1–12, 17–34, 45–51 [PDF pp. 1–12, 17–34, 45–51] (arXiv:2507.09089v2, 2025-07-25)"
targets_cards: ["CON-vibe-coding-and-agentic-verification-tax", "EVT-2025-2026-agentic-coding-transition-and-junior-squeeze"]
debate: DEB-software-engineering-labor-process-and-ai-coding
supports: ["CLM-doctorow-2025-reverse-centaur-and-accountability-sink", "CLM-acemoglu-2024-hulten-theorem-modest-ai-tfp-gains"]
rebuts: []
qualifies: ["CLM-peng-2023-copilot-rct-sandbox-speedup-and-heterogeneity", "CLM-brynjolfsson-2024-genai-skill-compression-novice-gains"]
---

## 核心论断命题（Thesis）
在将实验场域从合成绿地沙盒移入**大型成熟开源代码库（平均逾 110 万行代码、2.3 万星、约 10 年历史）**并由**高度熟悉目标仓库的资深维护者（$N = 16$，仓库内平均 5 年经验与 1,500 次提交）**完成事前界定的 **$N = 246$ 个真实 Issue/PR** 的随机对照实验中，允许使用 2025 年初前沿 AI 工具（主要为 **Cursor Pro + Claude 3.5/3.7 Sonnet**）不仅未实现提速，反而使任务实际完成时间**净增加 `19%`**（75% 受试者变慢）；更具认识论冲击力的是**主观感知与客观效率的全面倒置**——经济学专家（$N=34$）与机器学习专家（$N=54$）事前分别预测缩短耗时 **`39%`** 与 **`38%`**，受试开发者事前预测缩短 **`24%`**，甚至**在亲历减速完赛后仍主观错觉 AI 让自己快了 `20%`**。微观屏幕录像揭示，低采纳率（`<44%`）、高验证清理税（占总工时 `9%`，100% 需人工改写）与百万行仓库的隐性默会语境共同吞噬了键入节省。

## 论证链条与经验依据（Reasoning & Evidence）
1. **固定任务边界与真实大型仓库 RCT 设计（Sec. 2.1–2.3, Tables 4–5 & 7–8, `ch01#L28-L139`, `ch09#L41-L81`, `ch11#L568-L690`, `[PDF pp. 4–7, 31, 46]`）**：
   - **维护者与仓库样本**：16 名资深软件工程师（支付固定时薪 **`$150`/小时**以防拆单或降质偏误），在 `stdlib-js/stdlib`（800 万行）、`huggingface/transformers`（200 万行）、`ghc/ghc`（100 万行）、`jsdom/jsdom`（100 万行）、`scikit-learn`（40 万行）等 14 个高标准同行评审仓库上平均深耕 **5 年（占仓库寿命 `59%`）**；93% 具网页 LLM 经验，44% 具既往 Cursor 经验，全员接受 Cursor Agent 实操培训。
   - **随机分配与事前难度校准**：246 个真实任务（平均约 2.0 小时）在随机化**之前**界定并由开发者预测有/无 AI 耗时，随即抛硬币分入 **AI 允许组（$n = 136$，`55.3%`）** 与 **AI 禁用组（$n = 110$，`44.7%`，平衡检验 $p = 0.28$）**。44 段有效标注录像证实开发者调用当时最前沿模型（Claude 3.7 Sonnet 常规 `34%` + Thinking `25%`、Claude 3.5 Sonnet `23%`、GPT-4o `11%`；`55%` 用 Cursor Agent/Composer，`ch07#L457-L459`, `ch08#L11-L15`）。
2. **+19% 净减速稳健性与四重预测倒置（Sec. 3.1, App. C.3, D & E, `ch02#L26-L58`, `ch07#L491-L575`, `ch09#L97-L122`, `ch10#L20-L44`, `[PDF pp. 8–9, 26–34]`）**：
   - **主估计与稳健性**：控制事前无 AI 预测耗时对数的 OLS 回归得出允许 AI 使总实现时间（含 PR 评审后修改）**增加 `+19%`**（原始未调整均值比为 `+34%` 减速；Loom 屏幕录像客观时长核验为 **`+25%` 减速**；同 IDE 子集 **`+24%`**；零退单子集 **`+21%`**；纯抛硬币子集 **`+20%`**；16 人中 12 人 [`75%`] 呈现减速）。同时 AI 允许组每预测小时多产出 **`47%` 代码行数**（$p=0.16$，`ch07#L321`），实证揭穿以代码行数衡量生产力的冗余幻觉。
   - **感知倒置链**：34 名经济学家预测 `-38.7%`（快 39%），54 名 ML 专家预测 `-38.0%`（快 38%，最大值 `0.0%` 即零人预测减速），开发者事前预测快 `24%`（尽管其任务耗时预测与实测相关达 $r = 0.64 / 0.59$），**事后复盘仍自评快了 `20%`**，且 **69%** 实验后继续使用 Cursor（`ch07#L370-L373`）。
3. **84 小时 10 秒级录像分解与五大减速机制（Sec. 3.2–3.3 & App. C.1, `ch02#L60-L69`, `ch03#L44-L74`, `ch07#L135-L250, #L412-L449`, `[PDF pp. 9–11, 18–20, 24–25]`）**：
   - 对 74 段干净录像（84 小时）逐 10 秒标注显示：主动写代码与查资料时间减少，但转变为**审查清理 AI 输出（占总工时 `9%`）**、**等待生成（`4%`）**、写提示词及更高的走神空闲时间。
   - 检验 21 项假设后确认 **5 项核心减速驱动因子**：（1）**过度乐观致过度调用 AI**（`C.1.1`）；（2）**维护者高仓库熟悉度抬升人工基准**（`C.1.2`，高任务暴露度与低外部资料需求任务减速更重）；（3）**百万行复杂仓库令 AI 频改错位置或引入新错**（`C.1.3`）；（4）**AI 可靠性低与审查清理重税**（`C.1.4`：Cursor 生成采纳率 **`<44%`**，**75%** 逐行审读，**56%** 需做重大重构清理，**100%** 需手动修改）；（5）**未成文的隐性代码库语境**（`C.1.5`，数据形态与向后兼容边界难以提示词化）。此外，前 50 小时 Cursor 经验无学习改善，且补入漏报 `>100` 小时经验者后高经验桶提速归零（`ch07#L420-L424` Footnote 15）。

## 原文直引（Verbatim Quote）
> "16 developers with moderate AI experience complete 246 tasks in mature projects on which they have an average of 5 years of prior experience. Each task is randomly assigned to allow or disallow usage of early-2025 AI tools. When AI tools are allowed, developers primarily use Cursor Pro, a popular code editor, and Claude 3.5/3.7 Sonnet. Before starting tasks, developers forecast that allowing AI will reduce completion time by 24%. After completing the study, developers estimate that allowing AI reduced completion time by 20%. Surprisingly, we find that allowing AI actually increases completion time by 19%—AI tooling slowed developers down. This slowdown also contradicts predictions from experts in economics (39% shorter) and ML (38% shorter)." `[PDF p. 1, ch00_introduction.md#L15-L25]`

> "When using Cursor, developers accept <44% of the generations. ... Developers further note that even when they accept AI generations, they spend a significant amount of time reviewing and editing AI generated code to ensure it meets their high standards. 75% report that they read every line of AI generated code, and 56% of developers report that they often need to make major changes to clean up AI code—when asked, 100% developers report needing to modify AI generated code. ... Quantitatively, on the subset of 44 issues with valid labeled screen recordings, we find that when AI is allowed, developers spend approximately 9% of their time reviewing and cleaning AI generated outputs when working with AI." `[PDF p. 20, ch07_factor_analysis.md#L219-L235]`

> "Another developer notes that while 'we [..] know the data that will interact with the code, but the model doesn't know the data. It doesn't know we need to take care of this weird case of backwards compatibility and [thus] keep this specific line. And this is very hard to give as [context to the model].'" `[PDF p. 20, ch07_factor_analysis.md#L242-L245]`

## 语境说明与局限提示
作者在附录 B（Table 2，`ch06#L14-L58`, `[PDF p. 17]`）与第 4.1 节（`ch04#L9-L31`, `[PDF p. 12]`）严格划定了六条反过度外推护栏：（1）本结果**并不证明**当前 AI 无法在绿地项目、低质量门槛任务或开发者不熟悉的代码库中提升效率（事实上受访者在陌生子任务如首次写前端测试或 Git hooks 时亦报告受益）；（2）样本聚焦 2025 年 2–6 月的商业标准配置（主要为 Claude 3.5/3.7 Sonnet + Cursor 单轨迹低 Token 采样），未测试 Claude 4 Opus 等后续模型、高推理算力并行采样或仓库专属微调；（3）任务被建议拆分为 $\le 2$ 小时实现工作，不含架构设计讨论与同行 PR 评审本身。同时，作者关于“长期依赖 AI 可能导致无 AI 裸写技能萎缩从而虚增相对提速”（`[PDF p. 25]`）的警示，与 2026 年去技能化实证形成了直接方法论呼应。
