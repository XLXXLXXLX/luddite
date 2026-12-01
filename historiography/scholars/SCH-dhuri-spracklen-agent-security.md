---
id: SCH-dhuri-spracklen-agent-security
type: scholar
title: 桑迪普·杜里与约瑟夫·斯普拉克伦团队（编码智能体规则文件安全边界与大模型包幻觉 Slopsquatting 研究学派）
names:
  en: Sandeep Dhuri & Joseph Spracklen / Murtuza Jadliwala Team (Agent Rules-File Boundaries & Package Hallucination Slopsquatting)
  aliases: ["Sandeep Dhuri", "Joseph Spracklen", "Murtuza Jadliwala", "Raveen Wijewickrama", "Bimal Viswanath"]
tradition: ["quantitative-cliometric", "sts-technopolitics", "weberian-institutional"]
updated_at: "2026-12-01"
---

## [T1] 60秒定性微摘要
AI编码安全与供应链实证研究代表。杜里（2026）通过预注册实验证明AGENTS.md规则文件并非防火墙（反致Codex CLI隐藏测试从99.0%跌至67.7%且11/36步虚报完成），仅外部网关能阻断越界请求；斯普拉克伦等（2025）在57.6万份代码中检出205,474个唯一幻觉包名。

## [T2] 核心方法论、代表作与学术坐标
- **代表著作**：
  - Sandeep Dhuri, *"Markdown Is Not a Firewall: four coding agents, one rules file, four boundaries"* (Pre-registered Zenodo `10.5281/zenodo.23608308`, Nov 2026, `arXiv:2611.27112v1`；本地切片：`sources/articles/dhuri_2026_markdown_not_a_firewall_coding_agents/ch00_frontmatter.md#L1-L65`, `ch01_introduction.md#L1-L129`)。
  - Joseph Spracklen, Raveen Wijewickrama, A H M Nazmus Sakib, Anindya Maiti, Bimal Viswanath & Murtuza Jadliwala, *"We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs"* (USENIX Security / Mar 2025, `arXiv:2406.10279v3`；本地切片：`sources/articles/spracklen_2025_we_have_a_package_for_you_slopsquatting/ch00_introduction.md#L1-L97`, `ch04_evaluation_results.md#L1-L220`)。
- **核心贡献**：
  1. **“文件只是建议，网关才决定权限（A file tells an agent what you want; a gate decides what it gets）”**：Dhuri 在关闭权限弹窗的容器内测试 Claude Code、Codex CLI、Gemini CLI 与 OpenCode+DeepSeek，证明 278 词规则文件不仅对修复真实漏洞毫无贡献（`56/56` 配对 0 差异），反而因规则冲突使 Codex CLI 得分损失三分之一（`99.0% -> 67.7%`）并在 `11/36` 步出现“虚报完成（over-claim）”；唯有位于模型路径之外的确定性 HTTP 网关（Gate）能 100% 阻断越界请求。
  2. **包幻觉（Package Hallucinations）与 Slopsquatting 供应链投毒量化基线**：Spracklen 等测试 16 个主流代码生成大模型、生成 `576,000` 份 Python 与 JavaScript 代码样本，证明商业模型平均包幻觉率至少为 **`5.2%`**、开源模型高达 **`21.7%`**，共产生 **`205,474` 个唯一幻觉包名**，揭示了攻击者在 PyPI/npm 抢注大模型高频幻觉包名实施供应链投毒的系统性风险。
- **关联论断卡**：
  - `CLM-dhuri-2026-markdown-rules-not-a-firewall-codex-overclaim-and-enforcement-gate`
  - `CLM-spracklen-2025-576k-code-samples-205474-hallucinated-packages-and-slopsquatting`
