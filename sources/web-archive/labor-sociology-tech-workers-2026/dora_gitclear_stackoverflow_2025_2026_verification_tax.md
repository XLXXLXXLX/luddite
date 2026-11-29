---
title: "Industry Telemetry on AI Code Delivery Instability, Trust Gap, and Refactoring Collapse (DORA 2025, Stack Overflow 2025–2026 & GitClear)"
author: "DORA Research Team (Derek DeBellis, Kevin M. Storer et al., Google Cloud); Stack Overflow Research; GitClear"
publication: "State of AI-assisted Software Development 2025 (v. 2025.2); Stack Overflow Developer Survey 2025 & 2026; GitClear Code Quality Research"
published_date: "2026"
source_url: "https://survey.stackoverflow.co/2026/ai"
retrieved_at: "2026-11-28"
edition_note: "直接通过 HTTP 200 核读 Google Cloud DORA 2025 报告完整公开 PDF（142 页，v. 2025.2）、Stack Overflow 2026 开发者调查 AI 专页（`survey.stackoverflow.co/2026/ai`）及官方博客信任鸿沟分析（2026-02-18）。GitClear 官网报告页 `gitclear.com/ai_assistant_code_quality_2025_research` 于 2026-11-28 直连返回 HTTP 403 Forbidden，严守铁律未绕过，仅采录公开检索索引中可交叉验证的核心分母（2.11 亿行代码变更）并标注 403 边界。按本库规范统一标为 B 级行业遥测报告。"
source_tier: "B级"
epistemic_tier: "B级"
archive_mode: "structured_research_dossier"
language: "zh"
---

# 软件工程行业遥测中的“吞吐量—稳定性悖论”、“信任鸿沟”与“验证税”（DORA 2025 / Stack Overflow 2025–2026 / GitClear）

> **归档说明**：结构化研究档案（`B级` 行业大规模问卷与代码仓库遥测报告）。三套独立行业指标体系共同印证：2025–2026 年 AI 编程工具在微观生成环节已近乎全员普及，但下游**系统交付不稳定性上升、重构率坍塌与开发者低信任度（“验证税”）**构成了当代程序员日常劳动摩擦的核心症结。

## 一、DORA《2025 年 AI 辅助软件开发现状报告》（v. 2025.2，Google Cloud）

- **公开原件 URL**：`https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf`（142 页，HTTP 200 直接核读 pp. 1–6, 13–17, 34–35, 103–104, 113–114）。
- **精确统计分母与抽样时间窗**：
  - **调查采集时间窗**：**2025 年 6 月 13 日至 7 月 21 日**（p. 4）。
  - **受访者总样本（N）**：全球各行业 **4,867 名**在职技术专业人员（p. 103；年龄中位数 **41 岁**，男性 62.8%、女性 19.2%、非二元 1.1%，提供英/西/法/葡/日/简中六语种问卷并随机分配至 AI、平台工程、社会认知、AI 能力四条深访流，pp. 104, 114）。

### 核心实测指标与跨年度（2024 vs 2025）对比
1. **近乎全员采纳与低信任并存（p. 4, p. 34）**：
   - **90%** 的受访技术从业者在工作中使用 AI，**超过 80%** 主观认为 AI 提升了个人生产率；
   - 然而，仍有**高达 30% 的受访者对 AI 生成的代码“几乎没有或完全没有信任（little to no trust）”**，凸显批判性验证技能成为刚性负担。
2. **从“双降”到“提速但依然失稳”（Throughput vs. Instability Paradox, p. 4, p. 35）**：
   - **2024 年 DORA 基准回顾（p. 35）**：AI 采纳率每提高 **25%**，软件交付吞吐量（throughput）估计**下降 1.5%**，而**软件交付不稳定性（software delivery instability，含变更失败率与返工恢复）激增 7.2%**。
   - **2025 年关键演变（p. 4）**：至 2025 年中，随着团队适应工具，AI 采纳已开始**正向改善交付吞吐量（improves software delivery throughput）**；但**仍然推高软件交付不稳定性（still increases delivery instability）**。报告直言：*“while teams are adapting for speed, their underlying systems have not yet evolved to safely manage AI-accelerated development.”*
3. **“AI 是放大器而非解药”（The AI Mirror / Amplifier）**：高水平内部平台工程（90% 组织已采用）与价值流管理（VSM）能将局部编码提速转化为产品绩效；而在遗留系统瓶颈严重的团队（如报告识别的 7 类团队画像中的第 1–3 簇，合计占受访者 **38%**），AI 加速生成反而放大了下游代码评审积压、倦怠（burnout）与线上回滚风险（pp. 16–17）。

---

## 二、Stack Overflow 开发者调查（2025 & 2026）：高强度使用与“有条件人工把关”

- **公开核验 URL**：
  1. Stack Overflow 2026 调查 AI 专章：`https://survey.stackoverflow.co/2026/ai`（HTTP 200 核读）；
  2. Stack Overflow 官方博客深度复盘（Alexandra Francis, **2026-02-18**）：*"Mind the gap: Closing the AI trust gap for developers"*，`https://stackoverflow.blog/2026/02/18/closing-the-developer-ai-trust-gap/`（HTTP 200 核读）。

### 1. 2025 年“使用率飙升 vs 信任率跳水”裂口（2026-02-18 官方复盘核实）
- **使用率**：超过 **84%** 的受访开发者正在使用或计划使用 AI 工具（较 2024 年的 **76%** 与 2023 年的约 **70%** 持续攀升，其中 47% 每日使用）。
- **信任率骤降 11 个百分点**：仅 **29%** 的 2025 年受访者表示信任 AI 输出的准确性（较 2024 年大幅下跌 **11 个百分点**；主动不信任比例近 46%）。首要痛点是 AI 代码“看似几乎正确但暗藏微妙缺陷（almost right, but not quite）”，导致调试修复耗时抵消生成红利。

### 2. 2026 年最新调查：智能体嵌入式基建化与“易核验边界内的信任”（`survey.stackoverflow.co/2026/ai`）
- **编码助手与智能体反超通用聊天机器人**：2026 年调查显示，**编码助手与智能体（coding assistants and agents，66%）** 已正式超越通用 LLM 聊天机器人（**63%**），成为开发者头号 AI 用例；**73%** 的受访者每日使用编码助手与智能体。
- **每日 AI 使用时长分布（精确分母：`All Respondents, n = 10,926`）**：

| 每日使用 AI 时长分档 | 受访人数（Respondents） | 精确占比（Percent） |
| :--- | ---: | ---: |
| **每天 4 小时以上（4+ hours/day）** | 3,378 | **30.9%**（报告正文四舍五入为 31%） |
| **每天 2–4 小时（2–4 hours/day）** | 2,636 | **24.1%** |
| **每天 1–2 小时（1–2 hours/day）** | 2,765 | **25.3%** |
| **每天不足 1 小时（<1 hour every day）** | 1,335 | **12.2%** |
| **非每日且不足 1 小时（<1 hour and not every day）** | 763 | **7.0%** |
| **不使用（None）** | 49 | **0.5%** |

- **有条件信任（Conditional Trust）的精确阈值**：当被问及何时可以信任 AI 时，**48%** 的受访者明确表示**“仅在自己能够轻松快速验证答案时才信任 AI（trust AI when they can easily validate the answers）”**，仅 **16%** 愿将信任扩展至非关键决策的大多数常规任务；使用场景高度锚定在开发者自身已充分理解上下文的领域，如**熟悉代码库开发（67%）**与**调试/重构（61%）**。切换 AI 工具的原因中，**25%** 出于追求更高输出质量，**11%** 系所在企业强制要求（organization required it）。

---

## 三、GitClear 代码质量遥测：重构萎缩、克隆代码反超与短期翻修率（403 边界记录）

- **目标 URL 与门禁记录**：`https://www.gitclear.com/ai_assistant_code_quality_2025_research` 于 **2026-11-28** 直接请求返回 **`HTTP Error 403: Forbidden`**；严守本库不绕过反爬/验证门禁铁律，未抓取受限正文。
- **经公开检索索引与学术转引交叉核实的核心指标口径**：
  - **样本分母**：**2020 年至 2024 年**跨 Google、Microsoft、Meta 及企业级商业仓库的 **2.11 亿行（211 million lines）** 变更代码。
  - **重构（Moved lines）坍塌与复制粘贴（Copy/Pasted）首次反超**：代表代码复用与模块化重构的“移动代码行”占比从 AI 前基准（2020–2021 年）的约 **24%–25%** 跌至 2024 年的**不足 10%**；与此同时，重复/克隆代码块激增，有记录以来首次出现“复制粘贴行”频率反超“重构移动行”（违背软件工程 DRY 原则）。
  - **代码短期翻修率（Code Churn，提交后两周内即被重写或删除）攀升**：从 AI 前约 **3.3%** 的基准线升至 **5.7%–7.1%** 区间，印证“写后即弃（write-only code）”与技术债隐性堆积。
