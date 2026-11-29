---
source_url: "https://arxiv.org/abs/2406.10279"
retrieved_at: "2026-11-28"
published_date: "2025（Spracklen 等论文发表于 USENIX Security 2025，预印本 arXiv:2406.10279；Slopsquatting 术语由 Seth Larson 于 2025-04 提出）"
author: "Joseph Spracklen 等（USENIX Security 2025）; Seth Larson（PSF）; Andrew Nesbitt; Socket.dev 安全研究团队"
edition_note: "结构化对勘卷宗，整合 A 级同行评议安全顶会论文（USENIX Security 2025 / arXiv:2406.10279）的完整实验分母与 B 级开源供应链安全研究者（Seth Larson、Andrew Nesbitt、Socket.dev）的概念界定。弥补前序 programmer-blogs-twitter-hn-2026 简报中“Slopsquatting 原帖与实证未展开”之缺口。"
epistemic_tier: "A级"
title: "Slopsquatting（幻觉包抢注投毒）：Seth Larson 概念界定与 USENIX Security 2025（57.6 万代码样本）实证研究"
---

# Slopsquatting：当大模型系统性幻觉沦为开源软件供应链的新型投毒通道

## 1. 概念溯源：从 Typosquatting 到 Slopsquatting（2025.04）

- **术语提出者**：Python 软件基金会（PSF）驻场安全开发者 **Seth Larson**（`sethmlarson.dev`）于 2025 年 4 月合成 **“AI slop” + “typosquatting”** 创制 **`Slopsquatting`** 一词，经开源生态数据平台 Ecosyste.ms 创建者 **Andrew Nesbitt**（`nesbitt.io`）及供应链安全机构 **Socket.dev**（`<https://socket.dev/blog/slopsquatting>`）分析后成为行业标准术语。
- **攻击机制差异**：
  - 传统 **Typosquatting（拼写抢注）** 赌的是人类程序员手滑敲错字母（如把 `requests` 敲成 `reqeusts`）；
  - **Slopsquatting（幻觉抢注）** 利用的是代码生成大模型在给出安装指令（`pip install ...` / `npm install ...`）时，以高度自信的语气**捏造在 PyPI 或 npm 上根本不存在的软件包名**。攻击者只需批量诱导模型吐出常见幻觉包名并提前在公共仓库注册同名恶意载荷，任何直接复制粘贴或开启编码智能体自动执行（auto-run bash）的开发者就会将木马直接拉入生产环境。

---

## 2. A 级实证基准：Spracklen 等（USENIX Security 2025）《We Have a Package for You!》

- **论文全称**：*We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs*（Joseph Spracklen, Raveen Wijewickrama, A H M Nazmus Sakib, Anindya Maiti, Bimal Viswanath, Murtuza Jadliwala；预印本 `<https://arxiv.org/abs/2406.10279>`，正式录用于 **USENIX Security Symposium 2025**）。

### 核心实验分母与定量发现

| 统计维度 | 实验实测数值 | 采样边界与技术含义 |
| :--- | :--- | :--- |
| **被测代码大模型数量** | **16 个主流模型** | 涵盖商业闭源模型（GPT-4 / GPT-3.5 等）与主流开源代码模型（CodeLlama、DeepSeek-Coder、Mistral 等） |
| **总生成代码样本分母** | **576,000 份代码样本** | 横跨 **Python** 与 **JavaScript** 两大包生态，覆盖多类编程任务提示集 |
| **唯一幻觉包名总数** | **205,474 个** | 模型推荐但在真实公共注册表（PyPI / npm）中当时完全不存在的独立包名总量，揭示出庞大的潜在抢注攻击面 |
| **总体幻觉率分化** | **商业模型均值 5.2% vs. 开源模型均值 21.7%** | 开源权重模型的包名幻觉率约为商业前沿模型的 **4 倍以上** |
| **跨轮次重复再现率** | **约 43%** | 对相同提示词重复采样 10 次时，**43% 的幻觉包名会跨轮次稳定复现**（且相当比例在不同模型家族间共享相似命名拼合规律） |

## 3. 工程安全与劳动过程启示

1. **为什么“稳定复现率 43%”是致命信号**：如果模型幻觉只是完全随机的乱码，攻击者提前抢注的命中率极低；正因为大模型基于语料统计规律把常见前缀/后缀拼合成看似极其合理的包名（如 `fastapi-auth-jwt` 之类虚构组合），且 43% 具备跨轮次确定性重现特征，Slopsquatting 从偶发恶作剧变成了**可规模化测绘、低成本预埋的系统性武器**。
2. **自主循环（Agentic Auto-Run）放大风险**：在传统聊天模式下，资深程序员看到陌生的 `pip install` 包名尚可能去仓库核验下载量与维护者；而在 2025–2026 年盛行的 Vibe Coding 与无人值守外层循环（允许智能体自动运行终端命令安装缺失依赖以跑通测试）中，人类最后一道视觉审查防线被直接短路，软件“低摩擦生成”的代价直接转化为供应链底层投毒脆弱性。
