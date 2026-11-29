---
title: "METR Autonomous Software Task Horizons & Experienced Developer Productivity Paradox (2025–2026)"
author: "Joel Becker, Nate Rush, Elizabeth Barnes, David Rein; Thomas Kwa et al. (METR); Feiyang Xu, Poonacha K. Medappa, Murat M. Tunc, Martijn Vroegindeweij, Jan C. Fransoo"
publication: "arXiv Working Papers (2507.09089v2, 2503.14499v4, 2510.10165) & METR Research Blog (Time Horizon 1.1)"
published_date: "2026-07-10"
source_url: "https://arxiv.org/abs/2507.09089"
retrieved_at: "2026-11-28"
edition_note: "整合核验 METR 两项核心实证研究——资深开源开发者随机对照试验（arXiv:2507.09089v2，2025-07-25）与长周期软件任务时间跨度评估（arXiv:2503.14499v4，2026-07-10 更新；配套 Time Horizon 1.1，2026-01-29）——并并置 Xu et al. (arXiv:2510.10165) 关于开源项目核心维护者审查负担转移的面板研究。"
source_tier: "A级"
epistemic_tier: "A级"
archive_mode: "structured_research_dossier"
language: "zh"
---

# 智能体自主任务时间跨度倍增与资深开发者“减速 19% vs 主观提速 20%”悖论（METR & Xu et al., 2025–2026）

> **归档说明**：结构化研究档案（`A级` 开放获取预印本与实证评估基准）。通过并置 METR 的模型能力时间跨度评估与真实成熟代码库随机对照试验（RCT），揭示“基准测试任务跨度指数增长”与“真实复杂软件工程维护减速及技术债转嫁”之间的结构张力。

## 一、核心文献题录与开放源核验

1. **Becker, Joel, Nate Rush, Elizabeth Barnes & David Rein (METR)**, *"Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity"*, `arXiv:2507.09089v2`（首发 2025-07-12，v2 更新 **2025-07-25**），`https://arxiv.org/abs/2507.09089`。
2. **Kwa, Thomas, Ben West, Joel Becker et al. (METR, 26 authors)**, *"Measuring AI Ability to Complete Long Software Tasks"*, `arXiv:2503.14499v4`（首发 2025-03-18，v4 更新 **2026-07-10**），`https://arxiv.org/abs/2503.14499`；配套协议更新：**METR**, *"Time Horizon 1.1"*, **2026-01-29**，`https://metr.org/blog/2026-01-29-time-horizon-1-1/`（HTTP 200 核验）。
3. **Xu, Feiyang, Poonacha K. Medappa, Murat M. Tunc, Martijn Vroegindeweij & Jan C. Fransoo**, *"AI-assisted Programming May Decrease the Productivity of Experienced Developers by Increasing the Technical Debt and Maintenance Burden"*, `arXiv:2510.10165` / SSRN `5521379`（2025-10），`https://arxiv.org/abs/2510.10165`。

---

## 二、资深开源开发者真实代码库 RCT：“客观耗时增加 19%”与“主观感知快 20%”的认知错觉（`arXiv:2507.09089v2`）

不同于早期针对孤立玩具问题（toy tasks）或新手程序员的实验室测试，Becker 等人在真实大型成熟开源仓库中开展了严格的随机对照试验：

### 1. 实验样本与统计分母
- **受试者样本**：**16 名**具有中等 AI 工具使用经验的**资深开源项目核心开发者**，在其所维护的成熟开源代码库上平均拥有 **5 年**既往开发经验（熟悉架构历史与质量标准）。
- **任务样本**：**246 项真实开发任务**（2025 年 2 月–6 月前沿工具窗口），每项任务随机分配至“允许使用 AI 工具”组或“禁止使用 AI 工具”组。
- **工具栈**：允许组主要使用 **Cursor Pro** 编辑器配合 **Claude 3.5 Sonnet / Claude 3.7 Sonnet**。

### 2. 四组关键时间预测与实测对比

| 评估主体与时点 | 对允许使用 AI 后的任务完成时间预期 / 实测值 | 方向 |
| :--- | :---: | :--- |
| **经济学专家事前预测（Economics experts forecast）** | **缩短 39%**（$-39\%$） | 预期大幅提速 |
| **机器学习专家事前预测（ML experts forecast）** | **缩短 38%**（$-38\%$） | 预期大幅提速 |
| **受试开发者实验前自我预测（Pre-task developer forecast）** | **缩短 24%**（$-24\%$） | 预期显著提速 |
| **受试开发者完成实验后主观回溯（Post-study developer estimate）** | **缩短 20%**（$-20\%$） | **体验上仍深信被提速** |
| **随机对照客观计时结果（Actual RCT completion time）** | **增加 19%**（**$+19\%$**） | **实际显著减速（slowed developers down）** |

### 3. 机制解释与 2026 年后续追踪困境
- **“省力感”替代“真速度”**：编写提示词、等待生成与审阅看似合理的代码减轻了从零敲击键盘的主观认知吃力感（cognitive effort relief），制造了强烈的流畅错觉；但在高标准、大规模遗留代码库中，**验证、定位微妙逻辑偏差、清理不合项目隐性规范的代码所耗费的时间超过了亲手编写节省的时间**。作者检验了项目规模、质量门槛与既往 AI 熟练度等 20 项特征，确认减速效应稳健。
- **2026 年对照组枯竭（文化的不可逆锁定）**：即便客观计时显示减速，至 2025 年末—2026 年，METR 在后续开发者追踪中指出，由于大量职业开发者已拒绝在无 AI 辅助条件下工作，传统“无 AI 对照组”在田野招募中几近无法维持——揭示了劳动过程一旦习惯认知卸载后的路径依赖。

---

## 三、核心维护者的审查负担转嫁：外围提效与核心失速（Xu et al., `arXiv:2510.10165`）

Xu 等人对引入 GitHub Copilot 后的开源软件（OSS）项目面板分析，从团队分工结构上打通了“新手提速”（Brynjolfsson et al. 2023）与“专家减速”（Becker et al. 2025）之间的表面矛盾：

- **总体产出上升的结构假象**：项目整体提交量确有增加，但**增量主要由经验较少的外围贡献者（peripheral developers）驱动**。
- **返工率与技术债累积**：AI 采纳后提交的代码需要**显著更多的返工（rework）**才能达到仓库合并标准。
- **审查税精确压向资深核心维护者**：额外的质量把关负担落在了少数资深核心开发者（core developers）肩上——Copilot 引入后，**核心开发者的代码审查量增加了 6.5%（review 6.5% more code），而其自身原创代码产出率下降了 19%（19% drop in their original code productivity）**。作者警告：AI 的短期生产率表象掩盖了“日益萎缩的专家池背负日益膨胀的维护债务”的系统可持续性危机。

---

## 四、长周期软件任务自主时间跨度（50% Time Horizon）演进（`arXiv:2503.14499v4` & `TH1.1` 2026-01-29）

1. **指标定义**：METR 提出以人类领域专家完成同类任务所需的基准工时作为标尺，定义 **“50% 任务完成时间跨度（50%-task-completion time horizon）”**——即 AI 智能体能以 **50% 成功率**独立完成的软件/研究任务对应的人类专家工时。
2. **指数倍增轨迹（2019–2026）**：
   - 基于 RE-Bench、HCAST 与 66 项新增短任务的初始基准（共 170 项任务），自 2019 年至 2025 年初，前沿模型 50% 时间跨度平均**每约 7 个月翻一番**（2024–2025 年推理与工具调用模型出现加速迹象）；例如 2025 年初 Claude 3.7 Sonnet 的 50% 跨度约为 **50 分钟**。
   - **2026 年 1 月 29 日 *Time Horizon 1.1* 协议升级**：METR 将评估基础设施从内部 Vivaria 迁移至英国 AI 安全研究所（UK AISI）开源框架 **Inspect**，并将任务池从 **170 项扩充至 228 项**（新增 73 项通过质检的 HCAST 任务，剔除 15 项描述歧义或易被模型钻评分漏洞“reward-hack”的任务，更新 53 项），其中**人类耗时 8 小时以上的长任务从 14 项倍增至 31 项**，重新标定了 14 个前沿模型的多小时自主跨度。
3. **外部效度边界（原文显式警示）**：METR 在 `2503.14499v4` 中明确强调，基准评估任务具有**自包含（self-contained）、明确自动评分函数（automatic scoring）与低组织上下文耦合**的特征；将此 7 个月倍增曲线直接外推至充斥隐性制度约束与跨团队协调的真实企业代码库时存在显著外部效度折损——这也恰解释了为何同一机构在真实开源维护 RCT 中测得 $+19\%$ 减速。
