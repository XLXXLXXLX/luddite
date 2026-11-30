---
id: CLM-shen-2026-claude55-reviewer-effort-false-success-and-fix-recall
type: claim
title: "Claude 5.5 代码审查 810 次容器实验：高努力度仍漏放 45%–51%“貌似合理实则错误”补丁与上游修复记忆反增漏检悖论"
scholar: SCH-shen-zax
work_title: "Zax Shen, Hanling Zhang & Zixu Wang, 'How Much Effort Does an AI Code Reviewer Need? Evidence from Claude 5.5 Models on Plausible-but-Wrong Patches' (arXiv:2611.33639, 2026)"
publication_year: 2026
source_tier: A
local_source_path: "sources/articles/shen_2026_ai_code_reviewer_effort_plausible_wrong/ch00_abstract.md#L1-L112; ch03_3_method.md#L1-L370; ch04_4_results.md#L1-L850"
original_pages: "pp. 1–10 (PDF ch00, ch03–ch04)"
reading_note: "reading-notes/RN-wave25-2026-ax-context-health-handover-readiness-and-ai-reviewer-effort.md"
targets_cards:
  - CON-vibe-coding-and-agentic-verification-tax
  - EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
  - CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing
debate: DEB-software-engineering-labor-process-and-ai-coding
perspectives:
  - quantitative-cliometric
  - sts-technopolitics
  - marxist-labor-process
supports:
  - CLM-goel-shen-2026-agent-over-editing-and-plausible-wrong-review-effort
  - CLM-kim-yegge-2025-reward-hacking-test-deletion-and-review-ratio
verdict: verified
confidence: high
last_audited: "2026-11-30"
---

## 一、核心论断命题

基于 Zax Shen、Hanling Zhang 与 Zixu Wang（`SCH-shen-zax`，2026）对 Claude Opus 5.5（预注册确认性实验）、Sonnet 5.5 与 Haiku 5.5（探索性实验）在 `low`、`medium`、`high` 三档努力度下审查 SWE-bench Verified 中 **90 个智能体编写的 Django 补丁**（经强化测试 SWE-ABS 与 7 条规则核定为 **55 个“貌似合理实则错误 plausible-but-wrong”补丁 + 35 个正确补丁**，共 **810 次密封容器审查**）的配对实验，可确立“以 AI 审查 AI 代码”的治理边界如下：

1. **高努力度虽降低漏检但仍放行 45%–51% 错误补丁，且低努力度频发“零思考秒过”（`ch04_4_results.md#L15-L150, #L380-L465`，Tables 3–4 & Fig. 1）**：
   - 提升推理努力度在三款模型中均降低了对 55 个错误补丁的误放行率（**假成功 False Success**）：**Opus 5.5 由 `low` 的 `67%`（37/55）降至 `medium` 的 `47%`（26/55）与 `high` 的 `45%`（25/55）**（H1 精确 McNemar $p = .0009$；`medium` 与 `high` 仅差 `.018` 满足 H2 非劣效 $p = .0052$，但几何平均成本仅降 20% [比值 `.798`] 未达省 30% 的 H3 门槛）；**Sonnet 5.5 由 `65%`（36/55）→ `60%`（33/55）→ `49%`（27/55）**；**Haiku 5.5 由 `78%`（43/55）→ `64%`（35/55）→ `51%`（28/55）**（$p = .0001$）。
   - **核心警示**：即便开到最高努力度（`high`），三款模型依然漏放了 **45%–51%** 通过了原基准测试但未能通过强化测试的错误补丁！在 `low` 档，Opus 有 **18/90 次审查（含 6 个错误补丁）消耗了 0 个思考 Token 且 100% 直接给 Pass**、23/90 次未运行任何测试；且 Opus 从 `low → medium` 每多抓 1 个错误补丁仅需 **`$0.41`**，从 `medium → high` 边际成本则飙升至 **`$2.30`/个**（`Haiku at high` 单次仅 `$0.0078`、抓出 27/55 个错补丁性价比最高，但 `Haiku at medium` 假警报达 `7/35 [20%]` 突破安全护栏，且 Sonnet/Haiku 共产生 15 次格式损坏判决）。
2. **训练数据记忆锚定悖论——“记起官方修复的审查反而更易放过错误补丁”（`ch04_4_results.md#L505-L548`，Section 4.7）**：
   - 在主实验前仅给 Issue 文本、不给代码或工具的**记忆探针测试（recall test）**中，Opus 5.5 凭预训练记忆直接默写出 **67.0%**（主实验后二次测试为 **73.5%**）不在 Issue 描述中的官方修复改动行，对 67 个 Issue 中的 **38 个**实现了 100% 完整复现。
   - 双盲编码（$\kappa = .77$）显示，270 次 Opus 审查中有 **107 次**（`low` 41、`medium` 37、`high` 29）在思考或判词中依赖了上游官方修复记忆；然而**调用了官方修复记忆的审查对错误补丁的误放行率高达 `71%`（34/48），反而显著高于未调用记忆审查的 `46%`（54/117）**——当智能体补丁表象贴近模型背熟的官方答案时，AI 审查员更容易因“先验记忆匹配”而忽略补丁中的细微破坏性偏差。
3. **“写出缺陷却照样点通过”的判词分裂与补丁主导方差（`ch04_4_results.md#L550-L715`，Sections 4.6, 4.8 & 4.9）**：
   - 在全部 **290 次**对错误补丁给出“通过（Pass）”的审查中，有 **163 次（56.2%）在反馈中点出了具体功能隐患、111 次直接描述了强化测试所检验的缺陷行为**（如 `Haiku at high` 放行的 28 个错补丁中有 16 次已在评语中点出缺陷），却因自行揣测“Issue 未必强制要求该边缘行为”而予以放行（55 个错补丁中仅 6 个的失败测试属 Issue 明文要求，剔除 32 个超纲测试补丁后高/低努力度差异均不再显著）。方差分解证实，**哪个补丁自身更难审（$\eta^2 = .56$）对捕获结果的解释力是模型与努力度设置（$\eta^2 = .05$）的 11 倍以上**。

## 二、原文直引锚点

> "In every model, high effort accepted fewer wrong patches than low: false success fell from .67 to .45 for Opus, from .65 to .49 for Sonnet and from .78 to .51 for Haiku (Table 3, Figure 3)... Every review that used no thinking tokens returned a pass, and 12 of the 33 correct patches Opus accepted at low, with 6 of the 37 wrong ones, were accepted without thinking."（Shen, Zhang & Wang 2026, `ch04_4_results.md#L28-L45`, p. 5）

> "The coders flagged 107 of the 270 Opus reviews as ones where memory of the fix was decisive in the thinking or appeared in the final reasons: 41 at low, 37 at medium and 29 at high (agreement on 60 double-coded reviews, κ = .77). Flagged reviews accepted 34 of 48 wrong patches (.71) against 54 of 117 (.46) for unflagged ones... From the issue text alone, before the main run, it reproduced 67.0% of the official fixes' changed lines that do not appear in the issue, and all of them for 38 of 67 issues... Of the 290 accepted reviews of wrong patches, 111 named a reference behavior in their feedback and 64 more named one in part; 163 named a specific functional concern but passed the patch"（Shen, Zhang & Wang 2026, `ch04_4_results.md#L510-L535, #L635-L642`, pp. 8–10）
