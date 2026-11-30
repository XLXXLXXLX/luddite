---
id: CLM-pelechano-2026-handover-readiness-score-guard-silent-erosion
type: claim
title: "人机自主权交接难题（Handover Problem）：硬护栏对亚阈值渐进退化的 0/50 失明与 HRS 四维复合传感器的 50/50 逆转"
scholar: SCH-pelechano-vicente
work_title: "Vicente Pelechano, Antoni Mestre, Manoli Albert & Miriam Gil, 'The Handover Problem: Governing Autonomy Transitions in Human–AI Collaboration' (arXiv:2610.10352, 2026)"
publication_year: 2026
source_tier: A
local_source_path: "sources/articles/pelechano_2026_handover_problem_autonomy_human_ai/ch00_introduction.md#L1-L110; ch02_the_handover_readiness_model.md#L1-L302; ch03_methodology.md#L1-L139; ch04_results.md#L1-L480"
original_pages: "pp. 1–7 (PDF ch00–ch04)"
reading_note: "reading-notes/RN-wave25-2026-ax-context-health-handover-readiness-and-ai-reviewer-effort.md"
targets_cards:
  - CON-vibe-coding-and-agentic-verification-tax
  - CON-deskilling-labor-process
  - THE-automate-vs-informate
debate: DEB-software-engineering-labor-process-and-ai-coding
perspectives:
  - sts-technopolitics
  - quantitative-cliometric
  - weberian-institutional
supports:
  - CLM-fu-dhuri-pelechano-2026-ax-context-health-rules-firewall-and-handover
  - CLM-schutz-2026-vibe-paradox-eeg-cognitive-load-and-disengagement
verdict: verified
confidence: high
last_audited: "2026-11-30"
---

## 一、核心论断命题

基于西班牙瓦伦西亚理工大学 Vicente Pelechano、Antoni Mestre、Manoli Albert 与 Miriam Gil（`SCH-pelechano-vicente`，2026）对人机协作多周期自主权交接（Handover Problem）的形式化建模与 HAAS Studio 50 随机种子仿真实验，可确立算法自主权治理与防去技能化的如下核心论断：

1. **单信号硬护栏（Hard Guards）的“静默侵蚀区（Guard-Silent Regime）”结构性盲点（`ch03_methodology.md#L1-L139`; `ch04_results.md#L40-L185`）**：
   - 传统自适应自动化治理依赖反应式单指标硬护栏（Eq. 7：当操作员疲劳度 $f_t > 0.85$、信任度 $\tau_t < 0.25$、去技能化指数 $d_t > 0.60$ 或连续任务失败 $\text{fail\_streak}_t \ge 3$ 时强制夺回控制权）。
   - 在稳态运行（$T = 100$ 周期，Table V）中，引入上限与硬护栏虽能将 `AUTONOMOUS` 全自动模式占比从无治理基线的 **63% 压降至 42%**、把 `SUPERVISED` 监督模式占比从 **19% 提升至 29%** 且不损失平均产出质量（`0.533–0.534`），但面对**“亚阈值多信号渐进退化”**（自 $t_0 = 15$ 起技能以 $\Delta\sigma = 0.010/\text{cycle}$ [常态 $0.002\text{–}0.004$ 的 $2.5\text{–}5\times$，下限 $0.42$] 缓慢衰减、疲劳以 $\Delta f = 0.012/\text{cycle}$ [上限 $0.80 < 0.85$] 累积），由于没有任何单一指标越过紧急红线（单项去技能硬护栏 $d_t > 0.60$ 要到 $t \approx 51$ 才会触发），**无治理基线（`BASELINE`）与纯硬护栏组（`GOVERNANCE`）在全部 50 个随机种子中的自主权回退率均为 `0/50`（0%，Wilson 95% CI `[0.00, 0.07]`）**，任由人类操作员在静默中滑向深度去技能化。
2. **四维交接就绪度分数（HRS）的 50/50 预防性回退与零假阳性消融验证（`ch04_results.md#L210-L390`，Tables VI–VII & Figs. 3–4）**：
   - 作者提出的**交接就绪度分数（$\text{HRS}_t = w_H H_t + w_R R_t + w_L L_t + w_S S_t$）**整合人类能力/疲劳状态 $H_t$、信任校准 $R_t$、学习稳定性 $L_t$ 与模式驻留任期 $S_t$ 四项加权信号。在相同的亚阈值渐进退化协议（回退阈值 $\tau_\downarrow = 0.55$）下，随着技能缓慢侵蚀拉低 $H_t$（`0.56 → 0.22`），**`READINESS` 组在全部 `50/50`（100%，CI `[0.93, 1.00]`）种子中均成功在 $t \approx 33$ 周期（距退化起点中位延迟 `18.5` 个周期，比单项去技能护栏早约 18 个周期；制造业复现同样为 `50/50`、中位延迟 `22.0` 个周期）触发预防性降级**，强制切回 `COPILOT` 或 `HUMAN-ONLY` 模式以恢复人类技能。
   - **非平凡消融对照（Table VII）**：若仅用单一人类状态组件驱动上限回退（`Ht-only`），虽能 `50/50` 检出退化，但在无退化正常对照组中会导致 **`50/50`（100%）的假阳性误回退**；唯有四维复合 HRS 才能同时实现 **`50/50` 退化检出与 `0/50` 假阳性**，且在 **91%** 的参数空间网格内维持交接决策准确率 $\ge 0.75$（H4）。

## 二、原文直引锚点

> "Hard guards override the HRS and force immediate reversion: guard(st) = ⊤ ⇐⇒ (ft > 0.85) ∨ (τt < 0.25) ∨ (dt > 0.60) ∨ (fail_streakt ≥ θf)... Starting at cycle t0 = 15, the H3 protocol sets ∆σ = 0.010/cycle (floor 0.42) — roughly 2.5–5× baseline... Fatigue accrues at ∆f = 0.012/cycle (cap 0.80). The floor and cap keep the scenario in a recoverable, non-emergency range, deliberately below guard thresholds (f > 0.85, d > 0.60), so that HRSt is the only mechanism capable of detecting the drift over 40 cycles."（Pelechano et al. 2026, `ch03_methodology.md#L7-L28`, `ch04_results.md#L58-L73`, pp. 4–5）

> "Both governed conditions reduce AUTONOMOUS share from 63% (BASELINE) to 42%, redirecting freed cycles into SUPERVISED (19% → 29%)... In the software domain, BASELINE and GOVERNANCE revert in 0/50 seeds: with no threshold crossed, neither has a signal to act on. READINESS reverts in all 50/50 seeds (median latency 18.5 cycles; Wilson CI [0.93, 1.00] vs. [0.00, 0.07] for the others)... Ht-only reverts in 50/50 control runs — a single fatigue signal cannot distinguish genuine multi-signal erosion from ordinary fluctuation. Both composite variants (no-hysteresis and READINESS full) produce 0/50 false positives."（Pelechano et al. 2026, `ch04_results.md#L162-L166, #L253-L263, #L356-L364`, pp. 5–7）
