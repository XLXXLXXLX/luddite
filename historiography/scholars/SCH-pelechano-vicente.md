---
id: SCH-pelechano-vicente
type: scholar
title: 文森特·佩莱查诺（及梅斯特雷等瓦伦西亚人机自主权交接团队）
names:
  en: Vicente Pelechano, Antoni Mestre, Manoli Albert & Miriam Gil
  aliases: ["Pelechano, Vicente", "Mestre, Antoni", "Albert, Manoli", "Gil, Miriam", "文森特·佩莱查诺"]
tradition: ["sts-technopolitics", "quantitative-cliometric", "weberian-institutional"]
updated_at: "2026-11-30"
---

## [T1] 60秒定性微摘要
西班牙瓦伦西亚理工大学软件工程与人机交互学者文森特·佩莱查诺团队。形式化界定人机协作多周期“交接难题（Handover Problem）”，提出四维交接就绪度分数（HRS），以50随机种子仿真证明单指标硬护栏对亚阈值渐进退化0/50失明而HRS达50/50预防回退。

## [T2] 核心方法论、代表作与学术坐标
- **代表著作与论文**：
  - Vicente Pelechano, Antoni Mestre, Manoli Albert & Miriam Gil, *The Handover Problem: Governing Autonomy Transitions in Human–AI Collaboration*（`arXiv:2610.10352`, 2026；本库精读 `RN-wave25-2026-ax-context-health-handover-readiness-and-ai-reviewer-effort`，`A级`）。
- **核心建模与仿真贡献**：
  - **硬护栏（Hard Guards）静默盲区诊断**：揭示传统反应式单指标阈值（疲劳 $f_t > 0.85$、信任 $\tau_t < 0.25$、去技能化 $d_t > 0.60$、连续失败 $\ge 3$）虽能在稳态下将全自动模式占比从 `63%` 压至 `42%`（转入 `SUPERVISED` `19% → 29%`），但在亚阈值多信号渐进技能衰减（$\Delta\sigma = 0.010/\text{cycle}$）下完全处于“静默区（guard-silent regime）”，50 个随机种子回退率为 **`0/50`**。
  - **四维复合 HRS 与迟滞回差治理**：综合人类状态 $H_t$、关系信任校准 $R_t$、学习稳定性 $L_t$ 与模式任期 $S_t$ 的 $\text{HRS}_t$ 在亚阈值退化下实现 **`50/50`（100%，中位延迟 `18.5` 周期，比单项去技能护栏早约 18 周期）**预防性降级回 `COPILOT`/`HUMAN-ONLY`，并在无退化对照组中保持 **`0/50` 假阳性**（单信号 `Ht-only` 假阳性高达 `50/50`）。
- **方法边界**：实证数据来自 HAAS Studio 多周期计算仿真（50 随机种子），尚未在真实工业开发团队中开展纵向真人干预试验。
- **主要关联争鸣与论断**：
  - 争鸣：`DEB-software-engineering-labor-process-and-ai-coding`。
  - 论断：`CLM-pelechano-2026-handover-readiness-score-guard-silent-erosion`、`CLM-fu-dhuri-pelechano-2026-ax-context-health-rules-firewall-and-handover`。
