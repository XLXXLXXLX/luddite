---
title: "Cognitive Offloading, Critical Thinking Reductions, and Task Stewardship in GenAI Knowledge Work (CHI 2025–2026)"
author: "Hao-Ping (Hank) Lee, Advait Sarkar, Lev Tankelevitch, Ian Drosos, Sean Rintel, Richard Banks, Nicholas Wilson; Thomas Şerban von Davier, Jodi Forlizzi, Sauvik Das"
publication: "Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems (ACM); arXiv Working Papers (2412.15030, 2603.19975)"
published_date: "2025-04-25"
source_url: "https://doi.org/10.1145/3706598.3713778"
retrieved_at: "2026-11-28"
edition_note: "主核本为卡内基梅隆大学（CMU）与微软剑桥研究院（Microsoft Research Cambridge）发表于 ACM CHI 2025 的开放获取论文（DOI: 10.1145/3706598.3713778），并置同团队前导理论稿 When Copilot Becomes Autopilot (arXiv:2412.15030) 与 2026 年 3 月干预研究稿 (arXiv:2603.19975)。"
source_tier: "A级"
epistemic_tier: "A级"
archive_mode: "structured_research_dossier"
language: "zh"
---

# 生成式 AI 下的认知卸载、批判性思维萎缩与“任务管家化（Task Stewardship）”（CHI 2025–2026）

> **归档说明**：结构化研究档案（`A级` 人机交互顶会 ACM CHI 同行评议论文及配套预印本）。从微观认知与日常工作流层面实证刻画知识工人（含程序员与数据工作者）如何从“直接生产执行者”转变为“信息核验员与任务看护人”，以及自信心错配如何诱发隐性去技能化。

## 一、书目与核验信息

1. **Lee, Hao-Ping (Hank), Advait Sarkar, Lev Tankelevitch, Ian Drosos, Sean Rintel, Richard Banks & Nicholas Wilson** (CMU & Microsoft Research), *"The Impact of Generative AI on Critical Thinking: Self-Reported Reductions in Cognitive Effort and Confidence Effects From a Survey of Knowledge Workers"*, *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems (CHI '25)*, April 2025, DOI: `10.1145/3706598.3713778`（开放获取 PDF：`https://dl.acm.org/doi/pdf/10.1145/3706598.3713778`）。
2. **Sarkar, Advait, Xiaotong Xu, Neil Toronto, Ian Drosos & Christian Poelitz** (Microsoft Research), *"When Copilot Becomes Autopilot: Generative AI's Critical Risk to Knowledge Work and a Critical Solution"*, `arXiv:2412.15030v1`, 2024-12-19，`https://arxiv.org/abs/2412.15030`。
3. **von Davier, Thomas Şerban, Hao-Ping Lee, Jodi Forlizzi & Sauvik Das** (CMU), *"Promoting Critical Thinking With Domain-Specific Generative AI Provocations"*, `arXiv:2603.19975`, **2026-03-20**，`https://arxiv.org/abs/2603.19975`。

---

## 二、精确统计分母与研究设计（Lee, Sarkar et al., CHI 2025）

- **受访者分母**：**319 名知识工作者（knowledge workers）**，每周至少在工作中使用一次生成式 AI（涵盖软件开发/IT、数据分析、工程、研究与商业管理等岗位）。
- **任务实例分母**：受访者共提供 **936 个一手真实工作任务使用实例（first-hand examples of using GenAI in work tasks）**，依据布鲁姆认知分类学（Bloom's Taxonomy：记忆、理解、应用、分析、评估、创造）逐项测量认知投入强度变化。

---

## 三、三大核心机制发现：劳动过程的微观重构

### 1. 双向自信心分流效应（Confidence Divergence）
定量混合效应回归表明，工人在生成式 AI 辅助任务中是否启动批判性思维及其投入程度，受两类自信心反向支配：
- **对 AI 系统的信任度越高（higher confidence in GenAI） $\rightarrow$ 批判性思维启动率越低、认知努力显著下降**（认知卸载与“自动驾驶化”）；
- **工人对自身任务能力的自信心越高（higher task-specific self-confidence） $\rightarrow$ 批判性思维启动率越高、审查与重构努力越强**。
- **劳动分层推论**：缺乏深厚领域根基的初级从业者（低自我效能感、高模型依赖）最易滑向被动接受模型输出的“自动驾驶陷阱（autopilot）”，导致基础排查与建构能力萎缩；而唯有已具备独立完成任务底气的资深从业者才能维持高强度审慎把关。

### 2. 从“任务执行（Task Execution）”向“任务管家化（Task Stewardship）”转型
定性编码揭示，生成式 AI 并未消灭认知劳动，而是将人类认知重心强行重塑为三大监管职能：
1. **信息核验（Information Verification）**：交叉查证外部文档、测试边界条件以甄别幻觉与似是而非的错误；
2. **响应整合（Response Integration）**：将模型吐出的孤立代码片段或文本修剪、重构并缝合进既有组织架构与上下文；
3. **任务管家/监护（Task Stewardship）**：事前拆解提示词规范，事中监控代理执行轨迹并在偏航时介入纠偏。

### 3. “当副驾驶变成自动驾驶”（Sarkar et al., `arXiv:2412.15030` & von Davier et al., 2026-03）
- Sarkar 等人指出，生成式 AI 对知识工作的头号长期威胁**并非模型幻觉（hallucinations）本身**——随着模型能力提升，表面错误会减少，反而使更多工作被“安全地”委托出去；**真正的结构性风险在于人类在长期退居被动签字位后，整体评估问题空间与替代方案的批判性思维肌群发生退化（mechanized convergence & skill atrophy）**。
- 2026 年 3 月 CMU 团队（`arXiv:2603.19975`）进一步实验证明，通用型“请谨慎核实 AI 输出”免责提示几乎无效，唯有在界面中嵌入针对具体领域逻辑缺陷的**对抗性质疑（domain-specific AI provocations）**，才能部分唤醒人类审查者的深层推理。
