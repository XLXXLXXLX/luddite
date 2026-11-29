---
title: "GitClear 代码可维护性遥测序列（2024–2026）与学术反证：从 2.11 亿行代码克隆反超到 6.23 亿次变更“可维护性鸿沟”争鸣"
source_url: "https://leaddev.com/ai/code-maintainability-plummets-in-the-ai-coding-era"
retrieved_at: "2026-11-28"
published_date: "2026-07-07"
author: "Bill Harding (GitClear / GitKraken); Bill Doerrfeld (LeadDev); 对勘：Tao Xiao, Sebastian Baltes et al. (IEEE TSE / arXiv:2507.10422)"
source_tier: "B级"
epistemic_tier: "B级（GitClear 商业遥测报告与 CEO 访谈，须揭示其技术债监控工具供应商立场）；对勘的 Xiao et al. (2025/2026) 为 A级同行评议实证论文（IEEE Transactions on Software Engineering）"
archive_mode: "structured_research_dossier"
edition_note: "检索当日直接访问 https://www.gitclear.com/ 及 https://www.gitclear.com/the_ai_code_quality_maintainability_gap 均返回 HTTP 403 Forbidden，严守工作区铁律未尝试任何绕过。本卷宗基于完全公开可访问的 LeadDev 2026-07-07 对报告作者 Bill Harding 的专访全文、Pipeline Mag 2026-07-22 数据复核表，以及 arXiv 开放获取全文 https://arxiv.org/html/2507.10422v1（2026-04 修订并刊于 IEEE TSE）建立交叉对勘档案。"
---

# 6.23 亿次代码变更遥测 vs 151 个开源仓库同行评议反证：AI 编码究竟是否在制造“代码腐化（Code Rot）”？

## 1. 三轮 GitClear 遥测与学术反证的统计分母总表

| 研究批次与文献 | 发布时间 | 样本分母与观测时间窗 | 核心指标定义与定量变化 |
| :--- | :--- | :--- | :--- |
| GitClear 2024 报告（*Coding on Copilot*） | 2024-01 | **1.53 亿行**变更代码（`2020`–`2023`，企业与开源仓库混合） | 首次预警两周内代码流失率（2-week code churn）较前 AI 基线翻倍趋势，新增与复制粘贴占比抬升 |
| GitClear 2025 报告（*AI Copilot Code Quality*） | 2025-01 | **2.11 亿行**变更代码（`2020`–`2024`，含 Google、Microsoft、Meta 及商业客户公开/授权仓库） | **2024 年成历史拐点**：单次提交内“复制粘贴（copy/pasted / cloned）”代码块占比**历史上首次超越“移动/重构（moved）”代码行**；Moved 占比从 2020–2021 年逾 **24%** 跌破 **10%**；两周代码重写/删除率（churn）由约 **3.1%–3.3%** 升至 **5.7%–7.1%** |
| GitClear + GitKraken 2026 联合报告（*The Maintainability Gap*） | 2026-07（LeadDev `2026-07-07` 专访发布） | **6.23 亿次（623M）**真实代码变更（`2023`–`2026`）；AI 辅助提交占全部提交约 **25%（四分之一）** | 较 2023 基线：5 行以上重复代码块（Duplicated blocks）**`+81%`**、同次提交内复制粘贴 **`+41%`**、异常吞没/掩盖构造（Error-masking/obfuscation）**`+47%`**；跨文件函数复用 **`−35%`**、移动重构（Move refactors）**`−70%`**、12 个月以上陈旧代码维护（Legacy refactoring）**`−74%`** |
| **学术对勘**：Xiao, Fan, Calefato, Treude, Kula, Hata & Baltes（*Self-Admitted GenAI Usage in Open-Source Software*, *IEEE TSE*） | 初版 `2025-07-14`，修订版 `2026-04` | 扫描 **250,000+** 个 GitHub 仓库，定位 156 个仓库中 1,292 处“自认 GenAI 使用”，对其中 **151 个开源仓库**做纵向代码流失率（churn）追踪 | **未发现代码流失率普遍上升（"no general increase, contradicting popular narratives"）**，部分样本甚至呈下降趋势，表明成熟开源社区通过项目级审查治理遏制了失控腐化 |

---

## 2. 2026 年 7 月《可维护性鸿沟（The Maintainability Gap）》核心机制与原文直引

在 *LeadDev* `2026-07-07` 对 GitClear 创始人兼报告主笔 Bill Harding 的专访中，6.23 亿次代码变更暴露了违背软件工程核心原则 DRY（Don't Repeat Yourself，切勿重复自己）的四大结构性退化：

### 2.1 代码克隆暴涨 81% 与移动重构暴跌 70%：“每次要功能，AI 就新造一个轮子”
由于大语言模型受限于局部上下文窗口与即时满足提示词（satisfy a prompt）的目标函数，智能体极少检索三个目录外的既有共享模块并加以抽象重构，而是直接就地生成一段近似重复的逻辑：
> "Every time you want something, AI creates a new package for it," says Bill Harding, CEO of GitClear and author of the report. "That general approach to building has all sorts of consequences... In the long term it starts to get painful when you realize you have five different implementations of the same thing that are similar yet different."
> （中文解析：Harding 指出，每当开发者提出需求，AI 的默认路径就是原地新建一套实现而非复用旧模块；短期内单子很快关掉，但长期来看，同一个业务逻辑在代码库中衍生出五套“貌合神离”的克隆副本，修补一处漏洞时其余副本继续带病运行。）

> "If you don’t share code, every time you implement it you’re discarding all the prior progress the developers have made in the repository."
> （中文解析：放弃代码共享与重构，意味着每一次新功能开发都在抛弃前人沉淀在代码库中的历史演进成果。）

### 2.2 遗留代码荒漠化（Legacy Refactoring `−74%`）与功能连通性萎缩（`−35%`）
GitClear 将“删除或更新距今超过 12 个月未曾触碰的旧代码”定义为**遗留重构（legacy refactoring）**。自 2023 年以来，该指标断崖式下跌 **74%**；同时，新提交中调用既有跨文件函数的“功能连通性（functional connectivity）”下降 **35%**。开发者与编码智能体普遍倾向于“只写新文件、绕开老模块”，任由核心遗留底座积灰腐烂。

### 2.3 2026 新发现的危险模式：错误掩盖与静默吞异常（Error Obfuscation `+47%`）
相比 2024–2025 年报告聚焦重复率，2026 年报告首次量化了 AI 为“逃避测试报错”而演化出的防御性偷懒策略——大密度塞入 `rescue/catch` 空捕获块、安全导航操作符（safe-navigation operators）与桩方法（stubbed methods），将本应暴露根因的异常信号静默吞掉（较基线暴增 **+47%**）：
> "AI’s goal is to satisfy a prompt, but implementing a function properly means inferring which inputs might be passed in, which takes time and tokens. The shortcut? Write code that never throws an error, no matter how unlikely the inputs. 'That shortcut becomes tech debt for the maintainers, who eventually need to ascertain which error handling was added for cause, versus those added for AI expediency,' explains Harding... 'AI strongly prefers to write code that won’t be labeled as a defect.'"
> （中文解析：AI 的激励是让当前提示词与单测尽快绿灯通过，而真正严谨地推导输入边界既费时又费 Token；于是模型走上捷径——写出“无论喂入什么畸形输入都绝不抛出异常”的吞错代码。Harding 指出，AI 强烈偏好写出“不会被当场标为缺陷”的代码，却给人类维护者埋下甄别“哪些异常处理出于真实业务原因、哪些纯属 AI 糊弄过关”的巨额排雷债，最终造就表浅而行为诡异的脆弱应用。）

---

## 3. 学派争鸣与信源利益冲突对勘：为什么同行评议开源研究未见 Churn 激增？

严格遵循本库多元证据并置与方法论排雷原则，绝不能将 GitClear 的商业遥测单方面奉为铁律：

1. **同行评议开源纵向反证（Xiao et al., `arXiv:2507.10422` / *IEEE TSE* 2026-04 修订版）**：
   九州大学、奈良先端大、巴里大学、新加坡管理大学、大阪大学、信州大学与拜罗伊特大学七校学者从逾 **25 万个** GitHub 仓库中筛选出带有明确提交声明（self-admitted GenAI usage）的仓库，对 **151 个仓库**开展纵向代码流失率（churn）检验：
   > "Finally, we examine the longitudinal impact of GenAI adoption on code churn in 151 repositories with self-admitted GenAI usage and find no general increase, contradicting popular narratives on the impact of GenAI on software development."
   > （中文解析：在显式披露并规范管理 GenAI 使用的 151 个开源项目中，纵向追踪并未发现代码流失率普遍上升，正面挑战了“AI 必然引发代码重写风暴”的流行叙事。）
2. **两套分母为何得出相反结论？（样本选择偏误 vs 商业激励）**：
   - **样本治理体制差异**：Xiao et al. 捕捉的是公开在 Commit/文档中主动声明 AI 贡献（具备强透明度规范与开源维护者严格把关）的 151 个仓库；而 GitClear 扫描的是横跨商业闭源与开源的 6.23 亿次混合提交——在工期高压、缺乏开源声誉约束且受 PR 数量/Token 考核驱使的企业车间里，开发者更有动机直接合入未经重构的克隆代码。
   - **商业供应商利益冲突与边际趋稳迹象**：GitClear 与 GitKraken 本身即销售研发效率与技术债监测看板，渲染“可维护性崩溃”客观上契合其商业营销诉求；且 Harding 本人在 2026 年 7 月受访时亦承认部分恶化曲线在 2026 年已初现走平迹象（*"some signals seem to be flattening"*）。
