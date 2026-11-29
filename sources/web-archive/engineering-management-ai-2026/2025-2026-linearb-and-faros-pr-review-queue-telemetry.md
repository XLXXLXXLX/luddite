---
title: "工程智能遥测双璧（LinearB 2026 基准报告 811 万 PR 与 Faros AI 生产力悖论报告 10,000+ 开发者）：PR 膨胀、接单排队 5.2 倍与合入率腰斩"
source_url: "https://linearb.io/library/engineering-benchmarks-and-research"
retrieved_at: "2026-11-28"
published_date: "2026-05-01"
author: "LinearB Research Team & Faros AI Research Team"
source_tier: "B级"
epistemic_tier: "B级（大型商业软件工程智能 SEI 平台脱敏生产遥测：LinearB 覆盖 4,813 团队 8,109,244 个 PR；Faros AI 覆盖 1,255 团队 10,000+ 开发者；均须注意 SEI 付费客户群体相对行业均值的正向选择偏误）"
archive_mode: "structured_research_dossier"
edition_note: "直接读取并核验两份完全开放的一手遥测基准文献：(1) LinearB 第五届年度《2026 Software Engineering Benchmarks Report》官方基准库（https://linearb.io/library/engineering-benchmarks-and-research，返回 HTTP 200）；(2) Faros AI《The AI Productivity Paradox Report》（https://www.faros.ai/blog/ai-software-engineering 及原始 14 页 PDF AI_Engineering_Impact_Report_July_2025_Faros_AI.pdf，返回 HTTP 200）。"
---

# 811 万个合并请求（PR）的车间真相：AI 让单人 PR 暴涨，却制造 32.7% 超低合入率与“大变更草率放行”悖论

## 1. 两份大规模工程遥测的分母与统计分位口径

| 机构与报告名称 | 采样规模（统计分母） | 核心汇总口径警示 |
| :--- | :--- | :--- |
| **LinearB**：*2026 Software Engineering Benchmarks Report*（第 5 届年度基准） | **42 个国家**、**4,813 个研发团队**、**163,820 名活跃贡献者**、共计 **8,109,244 个 Pull Requests（811 万 PR）** + 《2026 AI 工程领导力调查》定性层 | 时间与 PR 体积默认报告 **第 75 分位数（P75）**（抗极值干扰），绝不可与算术均值混算；严格区分 **Agentic AI（智能体生成）**、**AI-Assisted（AI 辅助）** 与 **Unassisted（纯人工）** 三类 PR |
| **Faros AI**：*The AI Productivity Paradox: AI Coding Assistants Increase Developer Output, But Not Company Productivity*（2025-07-23） | 领先软件组织中 **1,255 个研发团队**、超过 **10,000 名软件开发者**的全链路遥测面板 | 对比高 AI 采用团队与低采用团队的均值变化，并检验团队级指标向公司级（company-level）DORA 及质量 KPI 聚合时的跨层衰减 |

---

## 2. LinearB 2026 基准（8,109,244 PRs）：三类 PR 贡献画像与“大包走马观花”隐患

LinearB 在 2026 年度报告中首次将 811 万个 PR 拆分为“智能体生成”、“AI 辅助”与“纯人工未辅助”三条独立轨道，揭示出极具震撼力的结构失衡：

### 2.1 三类 PR 核心遥测对照表（LinearB 2026 官方数据）

| PR 贡献类型（Pull Request Type） | 中位体积（Median Size, 行） | P75 体积（P75 Size, 行） | P75 等待审阅人接单耗时（Pickup Time P75, 小时） | P75 重构率（Refactor Rate P75） | 30 天内成功合入率（30-Day Acceptance/Merge Rate） |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **Agentic AI（自主智能体 PR）** | **89 行** | **293 行**（人工 1.87x） | **17.6 小时**（人工 **5.18x**） | **0.17（17%）** | **32.7%**（AI 总体口径） |
| **AI-Assisted（AI 辅助编码 PR）** | **96 行** | **408 行**（人工 **2.60x**） | **8.3 小时**（人工 2.44x） | **0.22（22%）** | 同上（极难突破 60%，精英线 >71%） |
| **Unassisted（纯人工编写 PR）** | **26 行** | **157 行**（基准 1.00x） | **3.4 小时**（基准 1.00x） | **0.37（37%）** | **84.4%**（精英线 >95%） |

### 2.2 四重关键机制解析與原文直引
1. **30 天合入率腰斩（32.7% vs. 84.4%）——三分之二的 AI PR 沦为废弃噪音或长期搁浅**：
   纯人工 PR 在 30 天内顺利合入主干的比例高达 **84.4%**，而 AI 生成/辅助 PR 仅有 **32.7%** 能在 30 天内合入，逾三分之二因上下文错位、范围蔓延或无人敢审而被弃置或长期滞留。
2. **接单排队时间暴增 5.2 倍，但进入活跃审查后反而“审得更草率”**：
   由于 AI 辅助 PR 的 P75 体积高达 **408 行**（纯人工仅 157 行，膨胀 **2.6 倍**），人类审阅人面对庞大的代码变更产生强烈畏难推诿心理，导致 Agentic PR 等待接单时间长达 **17.6 小时**（纯人工 3.4 小时）；然而一旦开始审阅，**体积大得多的 AI 辅助 PR 平均仅耗费 3.2 小时便草草通关，反短于纯人工小 PR 的 4.2 小时**！LinearB 原文一针见血地指出这一认知过载下的“橡皮图章效应（rubber-stamping）”：
   > "Manual pull requests merge at 84.4% against 32.7% for AI pull requests, and the elite threshold differs by type, sitting above 95% for manual work and just above 71% for AI work. Exceeding 60% acceptance for AI pull requests is difficult across the data set. Review time inverts the pickup order, with AI-assisted pull requests clearing in 3.2 hours against 4.2 hours for unassisted work, so the largest changes receive the least review time."
   > （中文解析：纯人工 PR 30 天合入率为 84.4%，而 AI PR 仅为 32.7%。更反常的是，活跃审查耗时颠倒了接单等待顺序——AI 辅助 PR 仅用 3.2 小时即告放行，少于未辅助代码的 4.2 小时，意味着**改动体量最大的 AI 代码块反而受到了最少的实质审查时间**。）
3. **44.7% 的工程组织处于“盲飞状态”**：
   在配套的 2026 工程领导力调查中，尽管 **88.3%** 的受访企业每天或每周多次使用 AI 辅助工具（较 2024 年初的 71.6% 大幅跃升），且 **76.1%** 的高管主观宣称看到了生产率改善，但高达 **44.7% 的组织根本没有对 AI 影响做任何正式度量**；同时仅 **6.4%** 对 AI 代码质量“极度自信”，**64.5%** 承认内部数据尚未准备好支撑 AI 工作流。
4. **迭代规划失真（73.1% 团队系统性低报承诺）**：
   LinearB 2026 项目管理基准同时揭示，**73.1%** 的研发团队在迭代规划中采取防御性“低报承诺（under-commit）”，仅 **14.7%** 落在承诺与交付匹配的准确区间——当管理层单看表面迭代达成率时，极易把防御性缩水误读为可预测交付。

---

## 3. Faros AI《AI 生产力悖论报告》（1,255 团队、10,000+ 开发者）：阿姆达尔定律在研发车间的应验

Faros AI 的全链路遥测（`AI_Engineering_Impact_Report_July_2025_Faros_AI.pdf`）为哈佛大学 Chen & Stratton (2026) 论文提供了完美吻合的跨平台互证：
- **个人与团队产出激增**：高 AI 采用率团队的开发者平均多完成 **+21%** 的任务，多合入 **+98%** 的 Pull Requests；每天并行触碰的任务数增加 **+9%**（任务上下文切换相关系数 $\rho = +0.22$），日均交互 PR 数激增 **+47%**（开发者角色从写作者转向多工作流编排与救火员）。
- **审查与缺陷同步爆表**：**PR 审查总耗时飙升 `+91%`**，**平均每个 PR 的代码体积暴涨 `+154%`**，**每名开发者引入的软件缺陷数（bugs per developer）上升 `+9%`**。
- **公司级净效应归零（Amdahl's Law）**：
  > "Developers on teams with high AI adoption complete 21% more tasks and merge 98% more pull requests, but PR review time increases 91%, revealing a critical bottleneck: human approval. AI-driven coding gains evaporate when review bottlenecks, brittle testing, and slow release pipelines can’t match the new velocity—a reality captured by Amdahl’s Law: a system moves only as fast as its slowest link... Despite these team-level changes, we observed no significant correlation between AI adoption and improvements at the company level."
  > （中文解析：高 AI 采用团队虽多合入 98% 的 PR，但 PR 审查时间暴涨 91%，暴露出人类审批这一致命卡点。正如计算机体系结构中的**阿姆达尔定律（Amdahl's Law）**所示，系统的整体速度受限于其最慢的串行环节；当汇总到整个公司层级时，AI 采用率与交付吞吐量、变更前置时间（lead time）及变更失败率（CFR）之间**不存在任何统计显著的正相关**——“写代码也许变快了，但软件交付并没有变快”。）
