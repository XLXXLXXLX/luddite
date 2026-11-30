---
id: SCH-shen-zax
type: scholar
title: 沈扎克斯（及张瀚霖、王子旭 AI 代码审查实验团队）
names:
  en: Zax Shen, Hanling Zhang & Zixu Wang
  aliases: ["Shen, Zax", "Zhang, Hanling", "Wang, Zixu", "沈扎克斯"]
tradition: ["quantitative-cliometric", "sts-technopolitics", "marxist-labor-process"]
updated_at: "2026-11-30"
---

## [T1] 60秒定性微摘要
Trust My Bot 与独立软件工程实证研究团队（Zax Shen、Hanling Zhang、Zixu Wang）。通过810次密封容器预注册配对实验，检验Claude 5.5全系模型审查90个Django补丁的努力度效应，揭示高努力度仍漏放45%–51%错误补丁及训练记忆锚定悖论。

## [T2] 核心方法论、代表作与学术坐标
- **代表著作与论文**：
  - Zax Shen, Hanling Zhang & Zixu Wang, *How Much Effort Does an AI Code Reviewer Need? Evidence from Claude 5.5 Models on Plausible-but-Wrong Patches*（`arXiv:2611.33639`, 2026；本库精读 `RN-wave25-2026-ax-context-health-handover-readiness-and-ai-reviewer-effort`，`A级`）。
- **核心实验设计与实证贡献**：
  - **810 次密封容器配对实验与预注册透明披露**：以 SWE-bench Verified 中通过原测试但面对 SWE-ABS 强化测试存在 55 错 35 对的 90 个智能体 Django 补丁为对象，对 Claude Opus 5.5（预注册）、Sonnet 5.5 与 Haiku 5.5 在 `low`/`medium`/`high` 三档努力度下执行严格配对测试，并公开全部 14 项预注册偏离表（Table 2）与花费账单。
  - **AI 审查漏检底线与记忆污染悖论**：（1）高努力度虽将假成功（漏检率）从 `low` 的 `65%–78%` 压至 `45%–51%`（Opus `.67 → .47 → .45`，Sonnet `.65 → .60 → .49`，Haiku `.78 → .64 → .51`），但仍有近半数“貌似合理实则错误”补丁逃过最高档 AI 审查，且 `Opus at low` 出现 18/90 次“零思考 Token 秒过”；（2）记忆探针证实在主实验前 Opus 仅凭 Issue 文本即可默写 **67.0%** 的官方修复代码行，而在 107 次调用了上游修复记忆的审查中，错误补丁误放行率高达 **`71%`（34/48），显著高于未调用记忆审查的 `46%`（54/117）**；（3）290 次错误补丁放行判决中有 **163 次（56.2%）** 在评语里写出了功能隐患却照样给 Pass。
- **主要关联争鸣与论断**：
  - 争鸣：`DEB-software-engineering-labor-process-and-ai-coding`。
  - 论断：`CLM-shen-2026-claude55-reviewer-effort-false-success-and-fix-recall`、`CLM-goel-shen-2026-agent-over-editing-and-plausible-wrong-review-effort`。
