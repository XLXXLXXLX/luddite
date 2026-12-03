---
id: "RN-wave47-dao-2026-quartile-auc-fu-houck-2026-11pt-rubric-shen-2026-810-review-cost-and-peng-2023-wtp"
title: "陶等（2026）按代码规模四分位 AUC 与无计划蔓延弃单、傅与霍克（2026）11 分制 AX 摩擦量表、沈等（2026）810 次审查成本比及彭等（2023）Copilot 支付意愿实验"
date: "2026-12-03"
wave: 47
sources:
  - "sources/articles/dao_2026_review_effort_ai_pull_requests/ch04_4_robustness_evaluation.md#L1-L100"
  - "sources/articles/fu_houck_2026_devex_humans_ax_agents/ch04_4_results.md#L1-L98"
  - "sources/articles/shen_2026_ai_code_reviewer_effort_plausible_wrong/ch05_5_discussion.md#L1-L95"
  - "sources/articles/peng_2023_github_copilot_developer_productivity/ch00_pages_1-19.md#L170-L265"
related_cards:
  - "CON-vibe-coding-and-agentic-verification-tax"
  - "CON-ai-sop-and-prompt-taylorism"
  - "EVT-2025-2026-agentic-coding-transition-and-junior-squeeze"
  - "CON-software-routinization-and-structured-programming"
  - "CON-technological-determinism"
  - "DEB-software-engineering-labor-process-and-ai-coding"
---

# 陶等（2026）按代码规模四分位 AUC 与无计划蔓延弃单、傅与霍克（2026）11 分制 AX 摩擦量表、沈等（2026）810 次审查成本比及彭等（2023）Copilot 支付意愿实验

## 一、四篇软件工程与 AI 编码实证论文行号锚定精读

### 1. 陶明等（Minh Dao et al. 2026, MSR '26）《AI 生成拉取请求审查负担的早期预测》第 4 节稳健性评估（`ch04_4_robustness_evaluation.md#L1-L100`）
- **排除规模同义反复的四分位内预测表现（Within-Size-Quartile Performance, Table 4 & Table 5，`#L19-L53`）**：
  - 为证明高审查负担预测器并非仅靠“代码行数多所以审查慢”的规模同义反复（size tautology），作者在四个变更规模四分位内分别检验模型区分度：小型 PR（`Q1: <51 LOC`, $N=1,699$）**AUC 达 `0.96`**、中型 PR（`Q2: 51–124 LOC`, $N=1,666$）**AUC `0.88`**、大型 PR（`Q3: 124–324 LOC`, $N=1,682$）**AUC `0.82`**、超大型 PR（`Q4: >324 LOC`, $N=1,680$）**AUC `0.88`**；
  - 在 `Precision@20%` 上（Table 5），完整模型相对于纯代码规模基线（Size-Only）在**大型 PR 四分位（Large Q3）实现了高达 `+17.5` 个百分点的精度跃升（从 `0.329` 升至 `0.504`）**，在中型与小型四分位也分别提升 `+7.5pp`（`0.495 -> 0.570`）与 `+2.7pp`（`0.824 -> 0.851`）。
- **“触碰多于言说”断路器（拦截 69% 高负担 PR）与双态幽灵弃单（`28.3%` 瞬时合并 vs `68.7%` 非瞬时接受率，`#L54-L100`）**：
  - **Finding 1（Circuit Breaker）**：编码智能体往往“言少而触多（'tell' less than they 'touch'）”——开源维护者若忽略粉饰太平的 PR 文本描述、直接按文件触碰足迹设卡，可**在提交瞬间立即拦截 `69%` 的高审查负担 PR**；
  - **Finding 2（Two-Regime Ghosting & "Plan-less Sprawls"）**：智能体 PR 呈现显著双态分化——**`28.3%`** 的简单单次任务 PR 几乎瞬时合并，但一旦进入需要多轮交互的非瞬时审查阶段，接受率便骤降至 **`68.7%`** 并频发“静默弃单（silent abandonment / ghosting）”；特征 `has_plan` 是幽灵弃单的强负向预测因子，缺乏显式计划的跨文件变更（`"plan-less sprawls"`）实质上是极易违约的“交互债务（interaction debts）”。

### 2. 傅等（Michael Fu, Eitan Beitler & Brian Houck 2026）《从人类开发者体验（DevEx）到智能体体验（AX）》第 4 节实验结果（`ch04_4_results.md#L1-L98`）
- **三大前沿评审模型、48 次评分序列与高摩擦诊断标志 $F_{jcd}$（`#L7-L62`）**：
  - 使用 **GPT-6 Luna、GPT-6.1 Terra 与 Claude Opus 5.5** 三个前沿评审模型对固定 Rovo 智能体会话进行交叉盲评，每条评分序列涵盖 **`48` 个评分（`12` 次运行：含 `20` 项靶向评估与 `28` 项非靶向评估）**；
  - 定义高摩擦诊断触发标志 $F_{jcd} = \mathbb{1}[s_{jcd} < 3 \lor b_{jd} - s_{jcd} \ge 2]$（即单维得分低于 `3` 分，或相对于无注入摩擦基线跌幅 $\ge 2$ 分）。
- **7 项二元检查构成的 11 分制加权自动检查点量表（`#L83-L93`）**：
  - 为独立校验最终分析产出是否因工具摩擦而失真，构建了由 **`7` 项二元检查组成的 `11` 分制加权量表（归一化为 `100` 分）**，各项权重依次为 **`2, 2, 3, 1, 1, 1, 1`**：分别考核两个目标群组样本量是否正确（各 `2` 分）、数值活动估计值是否落入容差区间（`3` 分）、全组对比方向是否一致（`1` 分）、是否识别出差距最小指标（`1` 分）、显著对比项数量是否正确（`1` 分）以及是否杜绝捏造伪影（`1` 分）。

### 3. 沈等（Shen, Zhang & Wang 2026）《AI 代码审查员需要多少努力？》第 5 节讨论（`ch05_5_discussion.md#L1-L95`）
- **810 次审查的几何平均 API 标价成本与唯一越过 `.70` 门槛的 Opus 5.5（Figure 4，`#L8-L50`）**：
  - 在 **`810` 次 AI 代码审查（每个模型与推理努力档位各 `90` 次）**中，按官方 API 标价计算的每次审查几何平均成本分别为：**Claude Opus 5.5**（低档 `$0.0397`、中档 `$0.0805`、高档 `$0.1009`，中/高档成本比为 **`0.798`**，95% BCa 置信区间 `[0.750, 0.849]`，是唯一高出预注册 `.70` H3 门槛的模型）、**Sonnet 5.5**（低档 `$0.0210`、中档 `$0.0241`、高档 `$0.0392`，中/高成本比 **`0.614`** `[0.573, 0.656]`）以及 **Haiku 5.5**（低档 `$0.0021`、中档 `$0.0031`、高档 `$0.0063`，中/高成本比 **`0.487`** `[0.447, 0.531]`）。
- **232 次拒绝中的 216 次具体复现与 27 次误报中 18 次检出 Django 官方补丁共有缺陷（`#L51-L89`）**：
  - 在全部 **`232` 次拒绝补丁的审查中，有 `216` 次附带了具体复现案例（concrete reproduction）**；若剔除 `5` 个仅靠阅读代码即可看穿错误的补丁，Opus 从中档升至高档推理便不再有识别增益（`50` 题中 `20` vs `19`）；
  - 更具启发意义的是，在对正确补丁发出的 **`27` 次“误报拒绝（false-alarm rejections）”**中，有 **`18` 次实际指出了连 Django 官方修复补丁本身也未能幸免的真实伴生缺陷**，另有 `5` 次指出了超出当前 Issue 范围的真实缺陷（人工编码中有 `17` 项被归为超出任务目标，编码者间信度 $\kappa = .20$）。

### 4. 彭思达等（Sida Peng et al. 2023）《GitHub Copilot 开发者生产力实验》异质性效应与支付意愿（`ch00_pages_1-19.md#L170-L265`）
- **Horvitz–Thomson 变换异质性处理效应与每月 $27.25 vs $16.91 支付意愿（Table 1 & Figure 6，`#L170-L230`）**：
  - 运用 Athey & Imbens (2015) 的 **Horvitz–Thomson 变换**估计异质性处理效应（Table 1）表明：编程资历较浅、日常编码负荷较重以及年龄在 **`25–44` 岁**的开发者从 Copilot 中获益更大（偏好 Python 者点估计节省 `+22.90` 分钟，偏好 Java 者为 `-11.77` 分钟）；
  - 实验后问卷显示，尽管实验组与对照组均将生产力提升主观低估为 **`35%`**（实际完成时间提速 **`55.8%`**），但真正体验过 Copilot 的**实验组开发者每月“无感价格（irrelevant price）”支付意愿均值达 `$27.25`/月，显著高于对照组的 `$16.91`/月**（95% 统计显著）。
- **全美 460 万计算机与数学从业者 4,648 亿美元工资盘子与未测量的代码质量隐患（`#L245-L265`）**：
  - 作者引述 **2021 年美国劳工统计局（BLS）**数据指出，全美计算机与数学职业从业者逾 **`460 万`人（4.6 million）**，年度工资总额高达 **`4,648 亿美元`（占美国 GDP 约 `2%`）**，同时坦承该绿地 HTTP 服务器微任务实验尚未测量 AI 生成代码对**长期代码质量、安全性与下游维护审查负担**的潜在负面冲击。
r
