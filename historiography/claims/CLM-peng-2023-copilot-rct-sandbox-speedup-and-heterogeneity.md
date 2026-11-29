---
id: CLM-peng-2023-copilot-rct-sandbox-speedup-and-heterogeneity
type: claim
scholar: SCH-peng-sida
work_title: "The Impact of AI on Developer Productivity: Evidence from GitHub Copilot"
publication_year: 2023
source_tier: A
perspectives: ["quantitative-cliometric", "weberian-institutional"]
local_source_path: "sources/articles/peng_2023_github_copilot_developer_productivity/ch00_pages_1-19.md#L14-L266"
original_pages: "pp. 1–8, 11–19 [PDF pp. 1–8, 11–19] (arXiv:2302.06590v1, 2023-02-13)"
targets_cards: ["CON-vibe-coding-and-agentic-verification-tax", "CON-deskilling-labor-process"]
debate: DEB-software-engineering-labor-process-and-ai-coding
supports: ["CLM-brynjolfsson-2024-genai-skill-compression-novice-gains", "CLM-autor-2024-ai-expertise-democratization-hypothesis"]
rebuts: []
qualifies: ["CLM-acemoglu-restrepo-2022-task-displacement-wage-inequality"]
---

## 核心论断命题（Thesis）
在首个测量生成式 AI 编程工具（基于 OpenAI Codex 的 GitHub Copilot）职业生产力效应的随机对照实验（Upwork 招募 **$N = 95$** 名自由职业程序员，执行标准化绿地沙盒任务“用 JavaScript 实现一个通过 12 项预设自动测试的 HTTP 服务器”）中，获准使用 Copilot 的处理组完赛耗时较对照组大幅缩短 **`55.8%`**（均值 **`71.17` 分钟 vs `160.89` 分钟**，$p = 0.0017$），且呈现显著的**经验压缩型异质性收益**——职业编程年限越短、日常编码时长越重及 25–44 岁年长组开发者获益更大；但这一常被业界直接外推为普遍软件生产力跃升的基准数字，严格受限于**自包含绿地沙盒任务、公开固定测试集与未测代码质量/安全性**的实验边界，绝不可直接外推至大型存量专有或开源代码库的协作维护场景。

## 论证链条与经验依据（Reasoning & Evidence）
1. **招募样本、随机分组与完赛分母隔离（Study Design & Results, `ch00_pages_1-19.md#L60-L141`, `[PDF pp. 3–5, 11–16]`）**：
   - **实验窗口与招募口径**：2022 年 5 月 15 日至 6 月 20 日（Copilot 正式全面上线前夕）通过 Upwork 发布外包岗位发出 166 份邀约，**$N = 95$ 名**职业自由职业开发者签约入组，随机分为**处理组 `45` 人**（观看 1 分钟教学视频并获 Copilot 权限；后台遥测核实除 `5` 人未完成注册即直接开始任务外均配置并采纳了建议）与**对照组 `50` 人**（禁用 Copilot，可自由使用搜索引擎与 Stack Overflow）。
   - **完赛分母与人口学特征**：两组各有 **`35` 人**（处理组 `35/45 = 77.8%`，对照组 `35/50 = 70.0%`，合计 `70` 人）完成编码任务与出口问卷；处理组任务成功率高出 **7 个百分点**但统计不显著（`95% CI: [-0.11, 0.25]`）。受试者主体年龄 25–34 岁，主要来自印度与巴基斯坦，年收入中位数 `$10,000–$19,000`，多数具四年制本科及以上学历，平均职业编程经验 **6 年**、自报工作日日均编码 **9 小时**。
2. **GitHub Classroom 绿地沙盒计时与 55.8% 提速估计（`ch00_pages_1-19.md#L93-L140`, `[PDF pp. 4–5, 17]`）**：
   - 每位受试者获得含 `index.js` 骨架代码与 **12 项公开可见、不可修改自动测试**的私人模板仓库，按完赛速度阶梯计酬；以模板仓库创建时间戳至首次提交通过全部 12 项测试的时间戳测算完赛时长。
   - 在完赛样本（$35$ vs $35$）下，处理组均值 **`71.17` 分钟**，对照组均值 **`160.89` 分钟**，耗时缩减 **`55.8%`**（$t$ 检验 **`p = 0.0017`**，**`95% CI: [21%, 89%]`**；剔除对照组 4 个 $>300$ 分钟极端值后依然稳健）。
3. **Horvitz-Thomson 异质性处理效应与主观感知偏差（Table 1 & Exit Survey, `ch00_pages_1-19.md#L145-L229`, `[PDF pp. 6–7, 18–19]`）**：
   - 采用 Horvitz-Thomson 变换线性回归（Table 1）：`Programming experience (years)` 系数为 **`+8.23` 分钟**（`SE = 4.36`, $t = 1.90$, **`p = 0.0629`**），即经验每少 1 年从 Copilot 额外多省 8.23 分钟；`Hours of programming per day` 为 **`-11.70` 分钟**（`SE = 4.74`, $t = -2.47$, **`p = 0.0168`**）；`Age: 25-44` 为 **`-74.55` 分钟**（`SE = 33.52`, $t = -2.22$, **`p = 0.0303`**）。
   - 出口调查中，处理组与观看 1 分钟演示视频后的对照组平均均自估提速 **`35%`**（低估了沙盒实测的 `55.8%`），但处理组月度最高关注价格（WTP 上界）达 **`$27.25`/月**，显著高于对照组的 **`$16.91`/月**（95% 水平显著）。

## 原文直引（Verbatim Quote）
> "A total of 166 offers were sent during the experiment, and 95 were accepted. The 95 developers were randomly assigned into control and treated groups, with 45 in the treated group and 50 in control. Thirty-five developers from both the treated and control groups completed the task and survey." `[PDF p. 5, ch00_pages_1-19.md#L124-L127]`

> "Conditioning on completing the task, the average completion time from the treated group is 71.17 minutes and 160.89 minutes for the control group. This represents a 55.8% reduction in completion time. The p-value for the t-test is 0.0017, and a 95% confidence interval for the improvement is between [21%, 89%]." `[PDF p. 5, ch00_pages_1-19.md#L134-L137]`

> "This study examines a standardized programming task in an experiment to obtain a precise measure of productivity, instead of a task where developers collaborate on large projects in professional proprietary and/or open-source settings. Productivity benefits may vary across specific tasks and programming languages, so more research is needed to understand how our results generalizes to other tasks. Finally, this study does not examine the effects of AI on code quality. AI assistance can increase code quality if it suggests code better than the programmer writes, or it can reduce quality if the programmer pays less attention to code." `[PDF pp. 7–8, ch00_pages_1-19.md#L237-L248]`

## 语境说明与局限提示
本研究与 Brynjolfsson, Li & Raymond（2024）的客服准实验共同构成了早期“生成式 AI 压缩技能差距、大幅提升新手效率”叙事的两大微观支柱。然而必须严守三重方法论边界：（1）实验任务系高度标准化、无历史依赖且极可能密集出现在 Codex 训练语料中的基础 JS HTTP 服务器（Becker et al. 2025 `ch00#L115-L118` 对此作出直接方法论批评），完全不含阅读百万行遗留代码、遵循隐性架构不变量与同行 PR 审查的摩擦成本；（2）样本集中于南亚中低收入自由职业者短期计速外包，经验项异质性仅在 $p = 0.0629$（10% 水平）边际显著；（3）未追踪长期依赖补全是否侵蚀初级工程师的基础排错心智模型（详参 `CLM-yu-moon-2026-junior-to-senior-pathway-erosion-in-se`）。
