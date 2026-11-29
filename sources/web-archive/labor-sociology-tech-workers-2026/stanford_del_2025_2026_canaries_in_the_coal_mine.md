---
title: "Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence (August 2026 Revision)"
author: "Erik Brynjolfsson, Bharat Chandar, Ruyu Chen"
publication: "Stanford Digital Economy Lab & Stanford Institute for Economic Policy Research (SIEPR) Working Paper"
published_date: "2026-08"
source_url: "https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf"
retrieved_at: "2026-11-28"
edition_note: "首版发布于 2025-08（SIEPR 落地页摘要仍保留首版 13% 回归口径）；本档案直接核读 2026-08 公开修订版 PDF（共 140 页，ADP 薪资面板追踪延长至 2026-06），并并置 Max Stöber (2026, SSRN 7631238) 基于全国代表性抽样调查的方法论对勘。研究档案不转载工作论文全文。"
source_tier: "A级"
epistemic_tier: "A级"
archive_mode: "structured_research_dossier"
language: "zh"
---

# Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence（Brynjolfsson, Chandar & Chen, 2025–2026）

> **归档说明**：结构化研究档案（`A级` 开放学术工作论文）。全部统计分母、时间窗与回归系数均自斯坦福数字经济实验室（Stanford Digital Economy Lab）2026 年 8 月修订版 PDF 原文（pp. 1–22, 56, 62）核出，并与 SIEPR 原始工作论文落地页及 2026 年 CPS 代表性样本复核文献对照。

## 一、书目与版本演进核验

- **2026 年 8 月最新修订版 PDF（主核本）**：`https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf`（140 页，数据截至 **2026 年 6 月**）。
- **SIEPR 工作论文门户页（首版摘要留存）**：`https://siepr.stanford.edu/publications/working-paper/canaries-coal-mine-six-facts-about-recent-employment-effects-artificial`（标示首版日期 `August, 2025`）。
- **配套公共追踪指标库**：Stanford AI Economic Indicators，`https://digitaleconomy.stanford.edu/project/indicators/`。
- **跨版本核心指标修订轨迹（原文 p. 3 显式交代）**：
  1. **控制企业层面冲击的回归估计口径（Regression estimates adjusting for firm-level shocks）**：2025 年 8 月首版（基于截至 2025 年 7 月数据）报告 22–25 岁高暴露职业相对下降 **13%**；2025 年 11 月版（截至 2025 年 9 月数据）扩大至 **16%**。
  2. **无需模型设定的描述性“同步基准缺口”口径（Kept-pace shortfall，2026 年 8 月版主标题口径）**：按同一无模型设定口径，2025 年 7 月数据切片时缺口为 **15%**，至 **2026 年 6 月**已持续拉大至 **19%**。

## 二、精确统计分母与样本边界（原文 Section 1.1, p. 6）

| 统计维度 | 精确口径与边界 |
| :--- | :--- |
| **底层数据源** | 美国最大薪资软件服务商 **ADP** 匿名化高频行政薪资记录（ADP 全量客户覆盖逾 **2,600 万**美国雇员） |
| **核心分析面板（ADP analysis sample）** | **2021 年 1 月至 2026 年 6 月**按月连续观测的企业平衡面板（balanced panel of firms），每月包含 **350 万至 500 万名**全职雇员（full-time workers under age 70 with positive earnings）；另设 **2018 年 1 月至 2026 年 6 月**扩展平衡面板检验前 ChatGPT 趋势 |
| **就业计数定义** | 雇员—企业匹配对（worker-firm match）；单月内在样本多家企业同时任全职者不足 **0.1%** |
| **职业映射与缺失插补** | 依 ADP 内部职位分类映射至 **2010 SOC（标准职业分类，回归覆盖 621–675 个职业）**；约 **30%** 样本缺失职位名称，采用同一工人最近一期非缺失职业码前后向插补（Online Appendix A.1 验证核心事实对插补不敏感） |
| **样本代表性偏误（原文自陈）** | 相对美国人口普查局 BDS 与 CPS/ACS，ADP 平衡面板**高估制造业与批发业、低估零售与住宿餐饮业**，**高估 10 人以上中大型企业**，且对男女两性均**高估高 AI 暴露度职业** |

## 三、“煤矿中的金丝雀”六大核心经验事实（2022-11 至 2026-06）

原文摘要（p. 1）与引言（p. 3）确立了生成式 AI 扩散后的六项劳动市场描述性事实：

1. **总量无全面替代冲击（Fact 1）**：全经济体加总层面未见普遍的岗位净毁灭（no evidence of widespread, economy-wide job displacement）。
2. **早期职业青年群体（22–25 岁）出现显著断层（Fact 2）**：截至 **2026 年 6 月**，处于高 AI 暴露职业的 **22–25 岁**青年工人就业人数，比“假定其与低暴露同龄人保持同步增长”的反事实水平**低 19%**（*“employment of young workers (ages 22–25) in AI-exposed occupations now stands 19% below where it would be had it kept pace with that of their less-exposed peers”*）；**31 岁以上资深工人在同一批高暴露职业中未出现可比缺口**。
   - **绝对水平拆解（p. 3, p. 10）**：2022 年 11 月至 2026 年 6 月间，GPT-4 $\beta$ 暴露度最高两个五分位（top 2 quintiles）的 22–25 岁就业绝对水平**下降约 11%**，而最低三个五分位（bottom 3 quintiles）的同龄人就业**增长约 10%**（两者相对裂口即约 19%）。
   - **软件开发与客服典型个案（p. 22, p. 56, p. 62 Fig. B.3）**：`Software Developers, Systems Software` 与 `Customer Service Representatives` 位列高暴露核心职业；Fig. B.3 显示软件开发者中 `Early Career 1 (22–25)` 头数自 2022 年末峰值显著下挫（幅度近 20%），而 `Mid-Career (35–49)` 与 `Senior (50+)` 保持平稳或上升。
3. **代际剪刀差持续走阔（Fact 3）**：自 2025 年 8 月首次记录以来，青年与资深员工的就业分化在高利率见顶回落后仍持续扩大至 2026 年中，排除了单纯后疫情均值回归或利率周期假说（pp. 3–4）。
4. **调整机制是“冻结初级招聘”而非“裁撤在岗者”（Fact 4）**：青年就业相对萎缩主要通过**减少新进青年招聘（reduced hiring）**实现，而非离职率或解雇率（separations）上升。
5. **自动化替代 vs 增强互补的显著分流（Fact 5）**：就业下滑高度集中于 AI 主要执行**任务替代/自动化（automative）**的职业；而在 AI 主要发挥**互补增强（augmentative）**的职业中，就业持平或上升，且资深员工获益尤著。
6. **数量调整先于价格调整（Fact 6）**：市场出清主要体现在雇佣头数（employment）而非基本薪资（base compensation）。唯一局部例外是年轻软件开发者的留存者薪资在 ChatGPT 后一度增长略快于年长者（反映筛选门槛抬升后的高技能幸存者偏差），但该溢价在样本末期已收窄（p. 22 fn. 22）。

## 四、自动化暴露 vs 增强暴露的计量分流（原文 Table 3, p. 20）

作者将 Eloundou et al. (2024) 的理论暴露度与 **Anthropic Economic Index**（Handa et al., 2025；Appel et al., 2025, 2026；Massenkoff et al., 2026）的真实 Claude 查询分类相联结，对 **621–675 个职业**在 **2022 年 11 月至 2026 年 6 月**期间的就业百分比变化进行分年龄组就业加权回归（自变量为标准化后的“自动化查询占比”、“增强互补查询占比”与“总体使用强度”三项联合入模）：

| 年龄组 | Panel A（2025-03 AEI 版本）：自动化系数 | Panel A：增强互补系数 | Panel B（合并 2025-09、2026-01、2026-04 AEI 版本）：自动化系数 | Panel B：增强互补系数 |
| :--- | :---: | :---: | :---: | :---: |
| **22–25 岁（Early Career 1）** | **$-0.098^{***}$** $(0.018)$ | $+0.016$ $(0.021)$ | **$-0.084^{***}$** $(0.014)$ | $-0.010$ $(0.019)$ |
| **26–30 岁（Early Career 2）** | **$-0.036^{***}$** $(0.013)$ | $+0.010$ $(0.019)$ | **$-0.041^{***}$** $(0.011)$ | $-0.002$ $(0.015)$ |
| **31–34 岁（Developing）** | $-0.017$ $(0.011)$ | $+0.014$ $(0.015)$ | $-0.018^{*}$ $(0.009)$ | $-0.001$ $(0.013)$ |
| **35–40 岁（Mid-Career 1）** | $-0.014$ $(0.011)$ | $+0.004$ $(0.014)$ | $-0.018^{**}$ $(0.008)$ | $-0.012$ $(0.010)$ |
| **41–49 岁（Mid-Career 2）** | $-0.008$ $(0.010)$ | **$+0.024^{**}$** $(0.010)$ | $-0.008$ $(0.008)$ | **$+0.024^{***}$** $(0.008)$ |
| **50 岁以上（Senior）** | $-0.006$ $(0.009)$ | **$+0.015^{*}$** $(0.008)$ | $-0.004$ $(0.007)$ | **$+0.014^{**}$** $(0.006)$ |

- **机制阐释（原文 p. 3, p. 5）**：AI 更擅长替代经学校正规教育传递的**编码化知识（codified knowledge）**与可核验的流程化任务（checkable, process-intensive tasks）——这恰是过去企业雇佣初级员工的经济学理由；相反，资深员工沉淀的**隐性经验知识（tacit, experience-based knowledge）**与 AI 形成互补，在知识层级模型（Garicano & Rayo, 2025；Ide, 2025）中放大了资深者的管理与审核杠杆。

## 五、方法论限制与学界对勘（CPS 全国抽样 vs ADP 大中企业面板）

1. **作者自陈的非因果边界（pp. 1, 4）**：作者明确声明本文提供的是**描述性先行指标（descriptive indicators）而非严格因果识别**；当控制职业受教育年限后，估计值有所衰减（attenuate），且部分分化苗头在疫情期间已现端倪。
2. **全国代表性抽样对勘——Max Stöber (2026)**：
   - 题录：Max Stöber, *"Underperformance without Contraction: Entry-Level Employment and AI Exposure in Nationally Representative Data"*, SSRN Working Paper `7631238`（DOI: `10.2139/ssrn.7631238`）。
   - 核心分歧：Stöber 利用美国全国代表性家庭抽样数据（CPS 等）复核发现，高暴露初级岗位的表现更多体现为相对增长滞后（underperformance）而非绝对剧烈萎缩；这与 Brynjolfsson 等人在 p. 4 与 Section 5 的自查一致——**“断梯效应”在 ADP 所偏向的大中型正规企业薪资面板中显著强于包含大量小微企业与非正规就业的全国抽样调查**。
