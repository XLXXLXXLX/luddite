---
id: CLM-spracklen-2025-576k-code-samples-205474-hallucinated-packages-and-slopsquatting
type: claim
title: "Spracklen 等 (2025) 基于 16 个大模型 576,000 份代码样本论商业模型 5.2% vs 开源模型 21.7% 包幻觉率与 205,474 个唯一幻觉包名（Slopsquatting）"
scholar: SCH-dhuri-spracklen-agent-security
work: "We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs (2025)"
year: 2025
debate: DEB-software-engineering-labor-process-and-ai-coding
stance: Cognitive_Debt_And_Comprehension_Erosion
confidence: High
local_source_path: "sources/articles/spracklen_2025_we_have_a_package_for_you_slopsquatting/ch00_introduction.md#L21-L97"
targets_cards:
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
  - CON-vibe-coding-and-agentic-verification-tax
  - EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
supports:
  - CLM-dhuri-2026-markdown-rules-not-a-firewall-codex-overclaim-and-enforcement-gate
updated_at: "2026-12-01"
---

> **[T1]** Spracklen 等 (2025) 测试 16 个代码生成大模型、分析 576,000 份 Python 与 JS 代码样本发现：商业模型平均包幻觉率至少达 5.2%，开源模型高达 21.7%，共产生 205,474 个唯一幻觉包名，构成可被攻击者在 PyPI/npm 抢注投毒的“Slopsquatting”供应链威胁。

## 1. 核心论断与定量证据 (Core Claim & Quantitative Evidence)
- **`16` 个大模型 × `576,000` 份 Python/JS 代码样本的大规模评测**：Spracklen、Wijewickrama、Sakib、Maiti、Viswanath 与 Jadliwala (`sources/articles/spracklen_2025_we_have_a_package_for_you_slopsquatting/ch00_introduction.md#L21-L97`) 针对高达 `97%` 开发者使用生成式 AI、约 `30%` 新增代码由 AI 生成的行业背景（`#L67-L71`），使用两套独特提示词数据集驱动 **`16` 个主流商业与开源代码生成 LLM**，生成并检验了 **`576,000` 份 Python 与 JavaScript 代码样本**（`#L36-L39`）。
- **商业模型 `5.2%` vs 开源模型 `21.7%` 的包幻觉率与 `205,474` 个唯一幻觉包名**：实证结果显示，大模型在生成代码时推荐或导入根本不存在软件包的“包幻觉（package hallucination）”是普遍且系统性的：**商业闭源模型的平均包幻觉率至少为 `5.2%`，开源代码大模型的平均包幻觉率高达 `21.7%`**，在实验中共产生了令人震惊的 **`205,474` 个唯一幻觉包名（unique examples of hallucinated package names）**（`#L39-L44`）。
- **“Slopsquatting”新型软件供应链包混淆攻击机制**：由于代码生成 LLM 的包幻觉并非完全随机噪声，而是在同类编程提示下呈现跨会话的可重复性，攻击者可在 PyPI 或 npm 等中心化包仓库预先注册大模型高频幻觉出的虚构包名并植入恶意载荷；当陷入“Vibe Coding”或自动化流水线的开发者与编码智能体不加核验地执行安装指令时，即触发供应链远程代码执行危机（`#L22-L35, #L92-L97`）。

## 2. 文献溯源与知识图谱定位 (Provenance & Graph Positioning)
- **原典定位**：`sources/articles/spracklen_2025_we_have_a_package_for_you_slopsquatting/ch00_introduction.md#L21-L97`。
- **史学增量**：为 `sources/articles/spracklen_2025_we_have_a_package_for_you_slopsquatting` 建立了专属定量论断卡，将 `576,000` 样本、`5.2% vs 21.7%` 幻觉率与 `205,474` 个虚构包名精确锚入开源 AI Slop 与供应链安全图谱。
