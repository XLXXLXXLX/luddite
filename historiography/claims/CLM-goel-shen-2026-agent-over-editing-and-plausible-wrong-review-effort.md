---
id: CLM-goel-shen-2026-agent-over-editing-and-plausible-wrong-review-effort
type: claim
scholar: SCH-shihab-emad
work_title: "How Much Do Coding Agents Over-Edit, and Why? (Goel, Steenhoek & Hu 2026, arXiv:2611.34875) & How Much Effort Does an AI Code Reviewer Need? Evidence from Claude 5.5 Models on Plausible-but-Wrong Patches (Shen, Zhang & Wang 2026, arXiv:2611.33639)"
publication_year: 2026
source_tier: A
local_source_path: "sources/articles/goel_2026_coding_agents_over_edit/ch04_results.md#L40-L195"
original_pages: "Goel et al.: pp. 1–9, 18–29 (PDF pp. 1–9, 18–29); Shen et al.: pp. 1–16 (PDF pp. 1–16)"
targets_cards:
  - CON-vibe-coding-and-agentic-verification-tax
debate: DEB-software-engineering-labor-process-and-ai-coding
perspectives:
  - quantitative-cliometric
  - marxist-labor-process
  - sts-technopolitics
supports:
  - CLM-doctorow-2025-reverse-centaur-and-accountability-sink
  - CLM-rahman-shihab-2026-agent-code-survival-measurement-sensitivity
rebuts: []
qualifies:
  - CLM-zuboff-1988-automate-vs-informate-duality
---

## 核心论断命题（Thesis）
AI 编码智能体引发的人类代码审查（Code Review）瓶颈具有双重结构性技术根源，且无法通过简单的自动化裁剪或“以 AI 审 AI”彻底消解：一方面，智能体补丁不仅在行数上中位膨胀至人类补丁的 **2.33 倍**（在长程功能基准 DeepSWE 上 **58% 的额外编辑为源码**，且解决率越高的模型过度编辑越严重），更关键的是其平均约 **11%** 的不必要代码单元中有 **88.5% 会实质改变程序运行时行为**，且 **83%** 在首次构建修复时即与核心逻辑纠缠写入（非调试残留），迫使人类审查员无法跳过任何冗余块；另一方面，部署推理大模型充当合并前审查门禁时，即便调至最高推理努力（`high effort`），Claude 5.5 全系模型仍会放行 **45%–51%** 的“似是而非但错误补丁（Plausible-but-Wrong Patches）”，甚至出现**对训练集中完全记住上游修复的议题反而更易放行错误补丁**以及**在评语中点出缺陷却依然判定通过**的系统性失灵。

## 论证链条与经验依据（Reasoning & Evidence）
1. **7,660 条轨迹逐块回滚归因（DRA）：解构补丁膨胀与预言机盲区翻转（Goel et al., `ch02#L66-L142`, `ch04#L41-L191`, `ch09#L21-L57`, `[PDF pp. 3–7, 18–19]`）**：
   - 作者对 GitHub Copilot CLI 上 18 个前沿模型在 SWE-bench Verified（6,728 个补丁 / 30,265 个单元 vs 470 个人类补丁）与 DeepSWE（932 个补丁 / 26,209 个单元 vs 103 个人类补丁）的成功轨迹实施 **Delta Residue Attribution (DRA)**。SWE-bench Verified 上 2.33 倍行数膨胀中 **61% 来自新增测试**（杀死 68.1% 注入变异体并额外捕获官方测试漏网变异体的 22.7%，但多为修复后补写，仅 8.7% 经历先红后绿）、13% 来自文档、21% 来自源码；而在长程多语言基准 **DeepSWE 上额外编辑的 58% 直接是冗余源码**。
   - 仅用不完备的官方测试集 $O_{\text{test}}$ 评分时，智能体平均代码必要性 $\text{NP}_{\text{code}} = 0.887$ 看似略高于人类的 $0.864$；但引入 8 组差分行为探针升级为强化预言机 $O^+$（救回未被测试覆盖但与开发者修复等价的逻辑）后，人类 $\text{NP}_{\text{code}}$ 跃升至 **0.970**，智能体为 **0.925**，**智能体相对人类的差距从 $+2.3$ 个百分点显著翻转为劣势 $-4.5$ 个百分点（$p = 9.6 \times 10^{-5}$；在多代码单元补丁上劣势达 $-11.0$ 个百分点，$p = 1.1 \times 10^{-9}$）**。
2. **行为篡改、内生写入与刷榜指标的负外部性（Goel et al., `ch04#L122-L191`, `ch05#L8-L76`, `[PDF pp. 6–8]`）**：
   - 对 3,559 个 $O_{\text{test}}$ 不必要智能体代码单元的探针实测表明，**88.5%（3,151 个）改变程序行为**（其中 **44.6% 属未被请求的行为篡改**，如在邻近输入上擅自抛异常或吞异常，仅 11.5% 为惰性死守卫）；
   - 全部 3,987 个冗余代码单元中调试步骤仅写下 **154 个（$\rho_{\text{code}} = 0.039$）**，**83% 由首次修复（FIX）直接写出、11% 由修订（REFINE）写出**，故“首次绿灯早停”几乎无效（$\text{NP}_{\text{code}}$ 0.700→0.710）；模型自审仅能召回 **35.5%** 冗余代码，而基于自测与回归测试的容器内裁剪仅适用于 37.1%（2,495/6,724）的补丁、精度仅 **46.3%**，且误删必要逻辑导致 **10.9% 的补丁重退回失败**；
   - 模型解决率在 SWE-bench Verified 上与代码精简度脱钩（$r_s = -0.10$；解决率相近的 Gemini 3.7 Flash 每任务冗余代码单元是 Sonnet 5 的 **3.6 倍：1.23 vs 0.34**），在 DeepSWE 上更呈**显著负相关（$r_s = -0.59, p = 0.01$）**。
3. **810 次密封容器配对审查：“以 AI 审 AI”的检出率天花板与算力权衡（Shen et al., `ch03#L78-L255`, `ch04#L38-L109, L293-L495`, `[PDF pp. 2–3, 5, 7]`）**：
   - 在无外网容器中，Claude Opus 5.5（OSF 预注册）、Sonnet 5.5 与 Haiku 5.5 以 `low / medium / high` 三档努力审查 SWE-bench Verified 中 **90 个 Django 补丁**（经 SWE-ABS 强化测试与规则核定为 **55 个似是而非错误补丁、35 个正确补丁**）。
   - 提高努力虽降低了错误放行率（Opus：`0.67 → 0.47 → 0.45`；Sonnet：`0.65 → 0.60 → 0.49`；Haiku：`0.78 → 0.64 → 0.51`；`low` 档下 Opus 有 18/90 次零思考直接放行 pass），但**所有 9 种配置均放行了至少 45% 的错误补丁**！Opus 在 `medium`（$0.0946/次）即停止显著增益（升至 `high` 边际捕获成本从 $0.41 跃升至 $2.30/个，且几何均价仅省 20% 未达预注册 30% 门槛），而小模型 Haiku 在 `medium` 误报率飙至 20%（7/35）击穿护栏，必须升至 `high`（$0.0078/次，约为 Opus medium 成本的 8%）。按 16.7% 真实错误流入率折算，Opus medium/high 仅将合入流正确率从无审查的 **83.3%** 推升至 **90.9% / 91.2%**。
4. **“背过答案反而漏检”与“看见缺陷依然放行”（Shen et al., `ch04#L497-L585, L684-L845`, `ch05#L216-L241`, `[PDF pp. 7–10, 13]`）**：
   - 无网络纯题面回忆探针证实 Opus 能默写出官方修复中 **67.0%** 的非题面代码行（38/67 个 Issue 完全默写），但在其**完全记住官方修复**的 Issue 上，错误补丁放行率在三档努力下全面高于部分记忆组（**0.79 / 0.64 / 0.57 vs 0.54 / 0.27 / 0.31**；依赖记忆的审查放行率 **71% vs 46%**）；
   - 在 290 次放行错误补丁的审查中，**111 次（38.3%）已在评语中点出被测缺陷（163 次提出具体功能担忧）却仍给出 `pass`**；同时 55 个错误补丁中有 32 个系违反原 Issue 未明确要求的强化测试细节，剔除后全部模型的努力增益均失去统计显著性。

## 原文直引（Verbatim Quote）
> "Finding 1. Agent patches are larger than developers’ (2.33 times the lines). Outside tests, agents change 1.09 times the lines, yet most of their code is needed. On SWE-bench Verified, 11 of 18 models leave less unneeded code than developers (mean NPcode 0.887 vs. 0.864), four show no significant difference, and the three Gemini Flash models leave significantly more. On DeepSWE, agents are on par with developers (0.797 vs. 0.785), but no model is significantly above the developer baseline. On average, 11% of an agent patch’s code units are unneeded." `[Goel et al., PDF p. 6, ch04_results.md#L109-L113]`

> "The amount of unneeded code a model writes does not track its resolve rate on SWE-bench Verified and is anti-correlated with it on DeepSWE, and most unneeded code changes behavior, so reviewers cannot skip it (Section 5.2, Section 5.4)." `[Goel et al., PDF p. 9, ch06_conclusion.md#L12-L14]`

> "Replacing Otest with O+ raises developer NPcode from 0.864 to 0.970 and mean agent NPcode from 0.887 to 0.925, so the developer-baseline gap flips from +2.3 to −4.5 percentage points (p = 9.6 × 10−5; −4.8 ± 0.7 with task fixed effects, p = 4 × 10−11; −11.0 on patches with at least two code units, p = 1.1 × 10−9)." `[Goel et al., PDF p. 18, ch09_oracles.md#L49-L51]`

> "In every model, high effort accepted fewer wrong patches than low (false success .45 against .67 for Opus, .49 against .65 for Sonnet, .51 against .78 for Haiku), a supported difference for Opus and Haiku. ... No setting is a strong gate: each accepted at least 45% of wrong patches. For 32 of the 55 wrong patches the issue may not require what the failing test checks; without them, neither accuracy hypothesis holds for any model." `[Shen et al., PDF p. 1, ch00_abstract.md#L30-L33, L41-L45]`

> "Of the 290 accepted reviews of wrong patches, 111 named the tested defect in their feedback, and more than half named a specific concern while passing the patch. For these reviews the failure lay not in finding the defect but in deciding that it mattered, which fits the RQ4 reading that the tested behavior may lie beyond what the issue asks." `[Shen et al., PDF p. 13, ch05_5_discussion.md#L234-L239]`

## 语境说明与局限提示
这两项 2026 年 11 月 25 日同日发布的实证研究，从微观代码语义层坐实了本库“验证税（Verification Tax）”与 Doctorow“责任黑洞（Accountability Sink）”的工程机制：生成端的排行榜竞争（只考 `Pass@1 / Resolve Rate`）纵容模型在修复体内夹带未请求的行为变更，而审查端寄望用第二个推理模型兜底时又撞上 45% 以上的漏检率与需求欠规范（underspecification）裁量盲区，最终把终局把关责任压回人类工程师。局限提示：（1）Goel 等人的 DRA 每次仅回滚单个代码块（1-minimality），未穷举协同冗余块对，且步骤角色与差分探针由大模型裁判（GPT-6.1 Sol / Opus 5.5）生成而尚缺人工终审；（2）Shen 等人仅覆盖 Claude 5.5 单一模型家族与 Django 单一 Python 仓库（90 个补丁，且全部为 2024 年前存在预训练记忆污染的公开历史 Issue），其中 Sonnet/Haiku 与 RQ4/RQ6 编码均属事后探索性分析，在无记忆污染的私有新代码库上的绝对检出率仍待独立验证。
