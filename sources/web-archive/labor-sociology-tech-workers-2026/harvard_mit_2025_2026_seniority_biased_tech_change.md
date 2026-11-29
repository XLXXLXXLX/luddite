---
title: "Seniority-Biased Technological Change & Enterprise Coding Assistant Labor Demand (Harvard, MIT & Microsoft Research 2025–2026)"
author: "Seyed M. Hosseini, Guy Lichtinger; Lindsey Raymond, Eleanor Wiske Dillon; Dora Zhao, Lin Ai, Pranav Khadpe, Siddharth Suri, Scott Counts; Li Gan"
publication: "MIT Economics Working Paper (Nov 2026); SSRN Working Papers; arXiv Working Papers"
published_date: "2026-11-06"
source_url: "https://economics.mit.edu/sites/default/files/2026-11/AILaborDemand_06Nov2026.pdf"
retrieved_at: "2026-11-28"
edition_note: "主核本为 MIT 经济系公开的 Raymond & Dillon (2026-11-06) 工作论文完整 PDF（72 页），并置哈佛大学 Hosseini & Lichtinger (2025, SSRN 5425555)、微软研究院 Zhao, Suri et al. (2026-11-06, arXiv:2611.09870v1) 与 Li Gan (2026-10-23, arXiv:2607.20807v2) 开放摘要与公开指标。不转载工作论文全文。"
source_tier: "A级"
epistemic_tier: "A级"
archive_mode: "structured_research_dossier"
language: "zh"
---

# 资历偏向型技术变革与企业级编程助手劳动需求因果识别（Harvard / MIT / Microsoft Research, 2025–2026）

> **归档说明**：结构化研究档案（`A级` 经济学与计算社会科学工作论文群）。聚焦 2025 年至 **2026 年 11 月**从企业采购自然实验、全国简历—招聘微观大数据与 O*NET 任务分解三个维度对“初级程序员招聘收缩—资深架构/评估溢价”作出的因果与结构测算。

## 一、核心文献题录与开放源核验

1. **Raymond, Lindsey (MIT) & Eleanor Wiske Dillon (Microsoft Research)**, *"AI-Assisted Programming and Labor Demand"*, MIT Economics Working Paper, **November 6, 2026**（72 pp.），开放 PDF：`https://economics.mit.edu/sites/default/files/2026-11/AILaborDemand_06Nov2026.pdf`（另登记于 SSRN `10.2139/ssrn.7683628`）。
2. **Hosseini Maasoum, Seyed Mahdi & Guy Lichtinger (Harvard University)**, *"Generative AI as Seniority-Biased Technological Change: Evidence from U.S. Résumé and Job Posting Data"*, SSRN Working Paper `5425555`（2025；DOI: `10.2139/ssrn.5425555`；公开页面：`https://doi.org/10.2139/ssrn.5425555`）。
3. **Zhao, Dora, Lin Ai, Pranav Khadpe, Siddharth Suri & Scott Counts (Microsoft Research)**, *"AI Exposure and the Changing Responsibilities in Job Postings"*, `arXiv:2611.09870v1`, **November 6, 2026**（`http://arxiv.org/abs/2611.09870v1`）。
4. **Gan, Li**, *"Execution and Evaluation: Task Content, Labor Demand, and the Evaluator Pipeline"*, `arXiv:2607.20807v2`, 首发 2026-07-23，修订 **October 23, 2026**（`http://arxiv.org/abs/2607.20807v2`）。

---

## 二、MIT & Microsoft Research（Raymond & Dillon, 2026-11-06）：企业采购周期工具变量下的因果识别

此前微观随机实验（如客服或单次编程任务）证明生成式 AI 能显著拉升新手单兵产出（“技能压缩”），但无法观测企业层面的真实岗位重组。Raymond 与 Dillon（其中 Raymond 即 2023 年客服经典论文 *Generative AI at Work* 共同作者）首次利用**跨国企业软件集中采购周期自然实验**识别了企业引入 **GitHub Copilot** 对技术劳动力需求的净因果效应（pp. 1–3）：

### 1. 样本分母与时间窗
- **企业与雇员规模**：**5,414 家跨国企业**，全球合计雇佣 **4,500 万名工人**，囊括**全美 38% 的程序员劳动力（38% of the U.S. programming workforce）**，样本集中于美洲与欧洲并匹配 Revelio Labs 月度面板。
- **观测时间窗**：**2021 年 1 月至 2025 年 6 月**月度面板（覆盖 2023 年 1 月 GitHub Copilot 企业版上线前 2 年及上线后 2.5 年；该窗口早于 Cursor 与 Claude Code 企业版大规模铺开，故能干净剥离单一主流编程助手冲击）。
- **内生性排雷与工具变量（IV）**：大企业开发者无法私自部署企业级代码工具，须经法务、安全与采购部门在**预设年度合同审查日（predetermined software procurement contract review cycles）**集中审批。作者指出，在 Copilot 上线前，早期采纳企业原本招聘增速更快、规模更大、技术密集度更高且初级员工占比更低；与此同时，从 2022 年 1 月到 2024 年 12 月，**从未采纳 Copilot 的对照组企业**月均技术招聘率也因科技业周期收缩从 **2.7% 降至 1.8%**（p. 3）。纯描述对比会严重混淆周期冲击与技术效应，故必须借助合同到期审查时间点构造外生工具变量。

### 2. 核心因果发现
- **季度技术招聘骤降 29%，但无裁员潮**：在合同审查诱导采纳 Copilot **一年后**，受诱导采纳企业的**季度技术岗位招聘量（quarterly technical hiring）因果性下降 29%**；但对**离职/裁员率（separations）、既有技术总头数（overall technical headcount）及职位空缺持续期（vacancy duration）均无显著影响**（p. 1, p. 3）。
- **精确打击纯编码密集型初级岗**：招聘减速高度集中在**编码任务占比最高的初级技术岗位（subset of junior technical roles that involve the highest share of coding work）**。
- **需求向资深与复合设计岗转移**：原文结论指出：*“Overall, AI coding assistance causes firms to shift demand towards more experienced workers and roles that pair some coding with broader design responsibilities.”*（p. 1）——即企业用 AI 吸收初级编码执行，同时将新增用工配额转向兼具编码与系统架构设计职责的资深工程师。

---

## 三、Harvard（Hosseini & Lichtinger, 2025）：“资历偏向型技术变革（SBTC）”全景微观证据

与传统“技能偏向型技术变革（Skill-Biased Technological Change）”不同，Hosseini 与 Lichtinger 正式提出生成式 AI 构成**“资历偏向型技术变革（Seniority-Biased Technological Change）”**：

- **数据分母**：美国简历与在线招聘微观大数据（LinkedIn / Revelio / LinkUp 体系），覆盖 **2015 年至 2025 年**逾 **280,000（约 28.5 万）家企业**、约 **6,200 万至 6,500 万名工人**的企业内职级流动轨迹。
- **企业采纳识别口径**：通过招聘文本挖掘识别设立专职 **“GenAI 整合官/开发岗（AI integrator roles）”** 的企业作为活跃采纳处理组，采用双重差分（DiD）与三重差分（DDD）设计控制行业与宏观冲击。
- **核心发现**：
  1. **2023 年初起剪刀差张开**：采纳生成式 AI 的企业自 2023 年初起**初级岗位（junior employment）相对非采纳企业急剧萎缩**，而同一批企业内部的**资深岗位（senior employment）保持稳健增长或不变**。
  2. **招聘端冻结与职责掏空**：初级头数收缩主要源于**新招放缓（slower hiring）**而非存量裁员；在高暴露职业内部，原本归属初级员工的常规练手任务被系统性地从招聘说明书中剔除。
  3. **院校层级 U 型分化**：按毕业院校精英度拆分，受冲击最剧烈的是**中等梯队高校毕业生（mid-tier college graduates）**，而顶尖名校毕业生（凭高阶架构/算法信号获互补溢价）与底层院校毕业生相对降幅较缓，呈 **U 型分布**。

---

## 四、2026 年下半年任务重组与“评估者管道危机”新证

### 1. Zhao, Ai, Khadpe, Suri & Counts（Microsoft Research, `arXiv:2611.09870v1`, 2026-11-06）
- **样本分母**：**2023 年至 2025 年**来自 **33 家企业**的 **50,000 份招聘广告**，抽取具体岗位职责映射至 O*NET 标准化“中间工作活动（Intermediate Work Activities, IWAs）”，并与基于 **GitHub Copilot 与 Claude 真实遥测**构造的活动级 AI 暴露度挂钩。
- **核心指标**：招聘广告中显式提及 AI 的比例激增 **66%**（但大量增长位于任职资格/企业宣传而非核心职责描述）；在具体工作职责中，高 AI 暴露活动的广告出现率呈温和下降，且**越来越多与“使用 AI 执行该职责”绑定**——表明雇主并未取消相关业务功能，而是要求更少的应聘者直接携带 AI 协同交付能力上岗。

### 2. Li Gan（`arXiv:2607.20807v2`, 2026-10-23）：*Execution vs. Evaluation* 与“评估者管道（Evaluator Pipeline）”
- **样本分母**：对全部 **19,265 条 O*NET 任务陈述**按固定量表区分打分：**“执行（execution：产出初稿）”** vs **“评估（evaluation：判断结果是否正确）”**（200 项随机盲审与四名人类编码员均值相关性达 **0.81**）。
- **核心结构矛盾**：就业增长在“重执行”职业中显著更低，而在“重评估”职业中保持韧性。但资深“评估者”的判断力原本是在初级“执行者”阶段通过反复试错习得的——当企业削减初级执行岗却依赖资深评估岗把关 AI 产出时，便内生出**“评估者培养管道断裂（evaluator pipeline bottleneck）”**的跨期生产体制悖论。
