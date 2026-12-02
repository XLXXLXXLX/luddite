---
id: "SCH-dao-rajpal-2026-ai-pr-review-effort-and-validation-deskilling"
name: "Dao Sy Duy Minh et al. & Nakul Rajpal (2026 AI PR Review Effort Circuit-Breaker & Producing-to-Validating Deskilling)"
tradition: "经验软件工程（MSR）维护者注意力税与断路器治理派 & 人机交互（CHIWork）零工认知验证去技能化批判派"
representative_works:
  - "Dao Sy Duy Minh, Huynh Trung Kiet et al. (2026), 'Early-Stage Prediction of Review Effort in AI-Generated Pull Requests' (MSR '26)"
  - "Nakul Rajpal (2026), 'From Producing to Validating: How AI Is Deskilling Freelancers' (CHIWork '26)"
related_cards:
  - "CON-vibe-coding-and-agentic-verification-tax"
  - "CON-accountability-sink-and-moral-crumple-zone"
  - "CON-deskilling-labor-process"
  - "EVT-2025-2026-agentic-coding-transition-and-junior-squeeze"
  - "CON-software-routinization-and-structured-programming"
related_debates:
  - "DEB-software-engineering-labor-process-and-ai-coding"
  - "DEB-automation-productivity-bandwagon"
source_tier: "A"
created_at: "2026-12-02"
---

## [T1] 核心学术标签与一句话定位
2026年智能体PR注意力税与验证去技能化学者：Dao等基于33,707个智能体PR揭示双峰幽灵弃单并构建AUC 0.96断路器，Rajpal阐明“从生产到验证”的复合去技能化陷阱。

## [T2] 核心理论贡献、方法论与史学坐标
- **Dao Sy Duy Minh 等 (2026, MSR '26) 的 33,707 个智能体 PR 双峰分布与“幽灵弃单（Ghosting）”注意力税**：
  - 越南国家大学胡志明市自然科学大学 **Dao Sy Duy Minh** 团队对 AIDev v1.0 中 `2,807` 个高星仓库的 **`33,707` 个智能体生成 PR** 展开大规模实证，揭示自主编码智能体呈现极端双峰分布：**`28.3%` 的窄域 PR 瞬时合并**（其中 Codex 达 `42.9%`），但在收到人类主观审查反馈的 `2,364` 个被拒 PR 中，智能体频繁在反馈后逾 14 天无跟进提交而“幽灵弃单”（全样本严格弃单率 `3.8%`，Codex 高达 **`10.0%`**，Claude 3.5 为 `3.1%`，GitHub Copilot 为 `2.3%`，Devin 为 `0.9%`）。
  - 证明静态结构足迹（增删行、文件类型、熵、`has_plan`）预测高维护负担 PR 的能力（LightGBM 时序划分 **`AUC 0.9571`**、跨仓划分 **`AUC 0.8345`**）远超语义文本模型 **`CodeBERT`（`AUC 0.52`）**，在 **`20%` 审查预算**下即可拦截 **`69%` 的高成本智能体 PR**。
- **Nakul Rajpal (2026, CHIWork '26) 的“从生产到验证（From Producing to Validating）”复合去技能化陷阱**：
  - 美国东北大学 **Nakul Rajpal** 对比机器翻译译后编辑（MTPE）与生成式 AI 编程，指出平台客户正将自由职业者与零工从“原创编写”转向按折扣计价的“验证与修补 AI 草稿”；由于排查表面流畅却暗藏漏洞的 AI 代码比从头编写需要更高的认知警觉，劳动者陷入**“干更难的认知验证、拿更低的修补折扣价”**的倒挂窘境，且因长期脱离原创实践导致技艺用进废退，最终在验证层本身被端到端智能体吞没时面临双重淘汰。

## [T3] 代表性论断与卡片挂载索引
- **已挂载核心论断卡**：
  - `CLM-dao-2026-33707-agent-prs-two-regime-ghosting-and-auc-096-circuit-breaker`
  - `CLM-rajpal-2026-producing-to-validating-mtpe-coding-deskilling-and-elish-2019-moral-crumple-zones`
- **关联读书札记**：
  - `reading-notes/RN-wave37-dao-2026-ai-pr-circuit-breaker-rajpal-2026-validating-deskilling-elish-2019-moral-crumple-zones.md`
