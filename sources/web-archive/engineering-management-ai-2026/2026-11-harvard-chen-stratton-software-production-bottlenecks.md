---
title: "哈佛大学—Jellyfish 企业研发微观计量论文（2026-11-19）：《企业中的人工智能：软件生产的瓶颈》"
source_url: "https://fion.ac/jellyfish.pdf"
retrieved_at: "2026-11-28"
published_date: "2026-11-19"
author: "Fiona Chen & James Stratton (Harvard University)"
source_tier: "A级"
epistemic_tier: "A级（哈佛大学经济学博士求职论文 Job Market Paper，由 Erik Brynjolfsson、Raj Chetty、Larry Katz、Mandy Pallais、Jesse Shapiro 指导；基于 655 家企业、720,542 名员工、4.45 亿条真实工程事件面板的交错双重差分估计）"
archive_mode: "structured_research_dossier"
edition_note: "直接在线读取作者主页公开托管的最新全本 PDF（https://fion.ac/jellyfish.pdf，共 122 页，初稿日期 2026-01-07，当前版本日期 2026-11-19）。同时对照 Ars Technica 2026-10-09 对该文早期版本（截至 2026-03、约 3 亿事件样本）的报道（https://arstechnica.com/ai/2026/10/ai-coding-agents-generate-more-code-but-not-more-software/），精确厘清两版点估计（如 PR 审查耗时 +49% vs +56.1%）的样本窗口差异。"
---

# 4.45 亿条企业研发事件实证：为什么 AI 编码智能体让代码暴涨 44%，却卡死在人类 Code Review 瓶颈？

## 1. 样本分母、识别策略与两版草稿口径防混同

- **题名与作者**：Fiona Chen, James Stratton (Harvard University), *Artificial Intelligence in the Firm: Bottlenecks in Software Production*, Current version: **November 19, 2026** (First version: January 7, 2026)。
- **核心微观遥测分母（2026-11-19 最新定稿，覆盖 `2021-01` 至 `2026-08`）**：
  - 数据源：工程分析平台 **Jellyfish** 经客户授权用于学术研究的脱敏企业面板（协议规定数据合作方仅审查商业机密脱敏，不干预学术结论）；
  - 样本规模：**655 家企业（firms）**、**720,542 名员工（workers）**、共计 **4.45 亿条（445M）工作事件**（整合 GitHub 代码提交与 PR 审查日志、Jira/Azure DevOps 需求工单与 Epic 流转、以及 Google Calendar 日历时间分配）；
  - 辅助校验：**100 名** Prolific 软件工程师时间分配核验问卷 + **21 名**在职软件公司员工深度定性访谈。
- **两版草稿数字对照警示（防二手引用混同）**：
  - 2026 年 10 月媒体（如 *Ars Technica* `2026-10-09`）广泛报道的早期草稿数据截至 `2026-03`（约 3 亿条事件），其中智能体引入后代码行数 `+30%`、提交 `+20%`、PR `+23%`、PR 提交至合入总审查耗时 **`+49%`**；
  - `2026-11-19` 最新 122 页版本将数据窗口扩展至 **`2026-08`**（4.45 亿条事件），随着 2026 年春夏企业大规模铺开编码智能体，各项效应与下游拥堵进一步加剧：代码行数 **`+44.0%`**、提交 **`+36.0%`**、PR **`+35.7%`**、PR 提交至合入总耗时暴涨 **`+56.1%`**。两套数字同源异期，引用时必须标明版本日期！

---

## 2. 核心实证发现：两代 AI 工具（Assistants vs. Agents）的产出传导断裂

作者利用各企业采购安全/法务审批周期外生差异构成的交错双重差分（staggered DiD）设计，严格区分 2022 年末问世的**第一代 AI 编码助手（AI coding assistants，局部自动补全）**与 2024 年末兴起的**第二代 AI 编码智能体（AI coding agents，半自主长任务执行）**：

| 评估维度与具体指标 | 第一代：AI 编码助手（采用 12 个月后） | 第二代：AI 编码智能体（额外净效应） | 统计与业务含义 |
| :--- | ---: | ---: | :--- |
| **中间代码产出**：新增代码行数（LOC added） | **+30.4%** | **+44.0%** | 键盘端与智能体端原始代码生成量剧增 |
| **中间代码产出**：代码提交数（Commits） | **+16.8%** | **+36.0%** | 增量保存频次显著上升 |
| **中间代码产出**：发起合并请求数（PRs opened） | **+20.9%** | **+35.7%** | 涌向下游审查队列的变更包激增逾三分之一 |
| **最终软件交付**：Jira 工单解决数（Issues resolved） | **−1.5%**（近乎为零） | **+13.7%**（仅边缘显著） | 30%–44% 的代码激增在传导至生产交付时严重衰减（已排除单张工单变大的构成漂移） |
| **最终软件交付**：Jira 大型项目完成数（Epics resolved） | **+3.4%**（不显著） | **+18.0%** | 整体特性交付远低于中间代码增幅 |
| **企业工程就业人数**（Active workers on Jellyfish） | **+3.0%**（排除 `< -4.7%`） | **−2.6%**（排除 `< -15.6%`） | **短期至中期未观测到统计显著的净裁员效应** |

原文核心论断（Abstract & Page 4）：
> "AI substantially increases code output but has small effects on final software output and no detectable effect on employment. Code review becomes the bottleneck. Code waits longer to reach a reviewer, spends longer in active review, and receives more requested changes."
> （中文解析：AI 大幅推高了中间代码产量，但对最终软件交付产出的拉动极小，且未对企业工程就业产生可检出的净冲击。症结在于**代码审查（Code Review）变成了整条生产链的硬瓶颈**：代码等待审阅人接单的时间更长、处于活跃审查中的耗时更久、且被打回要求修改的频次更高。）

---

## 3. 解剖 Code Review 瓶颈：排队暴涨 59.9%、评论激增 38.6% 与“AI 审代码无法替人担责”

### 3.1 工时结构与审查不可替代性
通过日历与遥测归算及问卷核验，作者发现软件工程师仅将 **30%–40%** 的工时用于“写代码（writing code）”，其余 **60%–70%** 均投入上游规划与下游审查测试等互补环节。更重要的是，审查者并非可随意调配的同质化劳动力：
- **82.8%** 的代码审查由熟悉该代码模块的工程师完成（随机分配基准仅为 17.2%）；
- 高级工程师编写的代码有 **75.7%** 必须由另一名高级工程师审查（初级工程师代码该比例为 32.8%）。

### 3.2 智能体冲击下的下游拥堵精确幅度（Section 5 / Page 5）
企业引入 AI 编码智能体后，下游审查管线全面亮起红灯：
1. **PR 从提交审查到正式合入（submission to merge）平均总耗时增加 `+56.1%`**；
2. **积压排队等待时间（time waiting in backlog）暴涨 `+59.9%`**；
3. **进入活跃审查后的处理耗时（time in active review）增加 `+58.5%`**（直接反映单位代码的审查难度上升、审查生产率下降）；
4. **至少收到一条审查评论的代码变更比例上升 `+13.1%`，每个代码变更收到的审查评论总数激增 `+38.6%`**；
5. **79.1% 的企业已部署 AI 代码审查工具，但未能消除瓶颈**：
   > "This bottleneck is not eliminated by adoption of AI tools in the review process — 79.1% of firms have adopted AI code review tools, but still largely keep humans in the loop, with the overwhelming majority of reviews and comments being written by humans."
   > （中文解析：高达 **79.1%** 的样本企业其实已经采购并启用了 AI 代码审查工具，但瓶颈丝毫未被消除——企业依然强制保留“人在回路（humans in the loop）”，绝大多数实质性审查与评论仍由人类工程师亲自撰写。）

### 3.3 一线工程师亲历证词：AI 引发生产宕机后的“高级工程师审批锁死”
论文第 5 页收录了一段极具代表性的受访工程师一线证词（区分亲历者在场见证与宏观推论：此为受访者对其所在项目制度反应的直接现场陈述）：
> "People could make a huge number of commits quickly, but code review was still the bottleneck. On one project, only one senior engineer was allowed to approve changes because he was the expert on the codebase. He was so bandwidth constrained that he could only review my code once a week. After some outages that were caused by AI-generated commits, there were also new rules requiring senior engineer approval for AI-generated code, which created even more review bottlenecks."
> （中文解析：大家都能飞快地制造海量提交，但代码审查始终卡住咽喉。在某个项目里，只有唯一一名熟悉代码库的高级工程师拥有审批权，他带宽极度透支，每周只能审一次代码；而在几起由 AI 生成提交引发的生产宕机事故后，公司又出台新规强制要求所有 AI 生成代码必须经高级工程师签字批准，导致审查拥堵雪上加霜。）

---

## 4. 结构模型校准与 2031 长期就业/产出模拟：劳动从“写代码”向“审代码”大转移

作者采用最小距离法（minimum distance）对互补投入企业生产模型进行结构参数反推（Page 5–6）：
- **隐含纯生产率冲击**：AI 编码智能体使纯粹的**编码生产率提升 `+73.7%`**，但同时使**审查生产率下降 `−7.0%`**（因进入审查的代码质量下降、隐藏缺陷增多）；
- **企业内部劳动再配置（Labor Reallocation）**：为疏通审查堰塞湖，企业被迫将人力从写代码抽调去审代码——**投入编码环节的劳动量削减 `−22.7%`，而投入审查环节的劳动量暴增 `+43.4%`**！这解释了为何短期内总就业人数不变，但工程师的日常劳动体验从“创造者”迅速滑向“全职代码审计员”。
- **需求价格弹性阈值与 2031 年情景推演**：
  - 模型推导出软件产品市场需求弹性临界值 $\varepsilon^* = 3.68$（弹性高于 3.68 时提效降价能扩大市场并增加总就业，低于 3.68 则缩减就业）。既有实证文献测算的软件产品需求弹性区间为 $1.50 \sim 3.73$，均值 $\varepsilon = 2.27 < 3.68$。在均值弹性下，企业完成中长期调整后预计产出增加 **+16.1%**、工程就业下降 **−13.2%**。
  - 展望至 **2031 年**的五年动态模拟显示，**人类审查瓶颈是否持续**是决定软件工程师命运的分水岭：若审查生产率维持停滞（仍需人类专家把关），到 2031 年行业总产出增长封顶于 **+57.8%**、就业仅温和下降 **−10.3%**；唯有当 AI 在代码验证与审查上的提效速度完全追平代码生成速度时，产出才会暴涨 **+341.4%**、同时触发高达 **−76.2%** 的剧烈就业替代。
