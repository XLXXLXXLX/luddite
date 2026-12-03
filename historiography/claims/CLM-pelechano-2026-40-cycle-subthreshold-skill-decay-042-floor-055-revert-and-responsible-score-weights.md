---
id: CLM-pelechano-2026-40-cycle-subthreshold-skill-decay-042-floor-055-revert-and-responsible-score-weights
title: "佩莱查诺等2026年标定40周期亚阈值技能退化（0.42地板/0.55回退门限）与四维责任得分RS权重"
scholar: SCH-rajpal-pelechano-elish-ai-validation-compounding-trap-and-handover-governance
source_work: "Vicente Pelechano et al. (2026), 'The Handover Problem: Autonomy Governance in Human–AI Systems'"
local_source_path: sources/articles/pelechano_2026_handover_problem_autonomy_human_ai/ch04_results.md
source_locator: 'ch04_results#L8-L95'
source_tier: A
claim_type: empirical-software-engineering
supports_debates:
- DEB-software-engineering-labor-process-and-ai-coding
related_cards:
- CON-accountability-sink-and-moral-crumple-zone
- CON-technological-determinism
- EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
created_at: '2026-12-03'
---

## [T1] 原子论断一句话核心（≤150字）
Pelechano等（2026）在40周期亚阈值退化实验中设第15周期起技能按0.010/周期衰减（地板0.42）、疲劳按0.012/周期累积（封顶0.80），证将HRS回退门限提至0.55并以责任得分RS治理可保移交准确率>=0.75。

## [T2] 论证逻辑、量化支点与史学坐标
1. **稳定操作域 $\Omega$（移交准确率 $\ge 0.75$）与 40 周期亚阈值慢性退化协议（Table III, `#L8-L82`）**：
   - 定义稳定操作区域 $\Omega$ 为**人机移交准确率 $\ge 0.75$**；在 **`40` 周期亚阈值退化实验**中，常规 AI 暴露下人类软件技能按 **`0.002–0.004`/周期**衰减，自第 $t_0 = 15$ 周期起加速至 **$\Delta\sigma = 0.010$/周期（常态的 `2.5–5` 倍，地板 `0.42`）**，疲劳按 **$\Delta f = 0.012$/周期**累积（封顶 **`0.80`**），全程潜伏在单变量反应式守卫阈值（$f > 0.85, d > 0.60$）之下；
   - 将 HRS 降级回退阈值从 $\tau_\downarrow = 0.40$ 提高至 **`0.55`** 后，主动治理机制成功在移交准确率跌破 `0.75` 前触发预防性降级。
2. **四维加权责任得分（Responsible Score, RS）公式（`#L83-L95`）**：
   - 确立综合评估人机自主治理质量的**责任得分** $RS = 0.40\,\text{PB} + 0.20\,\text{SM} + 0.25\,\text{HR} + 0.15\,\text{AR}$（预防性行为 PB 权重 `0.40`、安全裕度 SM `0.20`、人类就绪度 HR `0.25`、自主适当性 AR `0.15`）。
