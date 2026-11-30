---
id: SCH-rahman-begoug-shihab
type: scholar
title: 穆斯菲库尔·拉赫曼、马希·贝古格与伊马德·希哈布（康考迪亚大学智能体代码合并后生存分析与规格曲线团队）
names:
  en: Musfiqur Rahman, Mahi Begoug & Emad Shihab (Concordia University Agent Code Survival & Specification Curve Team)
  aliases: ["Musfiqur Rahman", "Mahi Begoug", "Emad Shihab", "Concordia DATA Lab Survival Curve Team"]
tradition: ["quantitative-cliometric", "sts-technopolitics", "marxist-labor-process"]
updated_at: "2026-12-01"
---

## [T1] 60秒定性微摘要
加拿大康考迪亚大学软件仓库挖掘团队。2026年对AIDev数据集215个仓库、2,802个PR的854,139行代码构建88种规格生存曲线，证明Devin代码“更快被改”在按仓库聚类标准误后退化为随机噪声（仓库内22种规格0显著），且人类承担了合并后87.7%的修改提交。

## [T2] 核心方法论、代表作与学术坐标
- **代表著作**：
  - Musfiqur Rahman, Mahi Begoug & Emad Shihab, *"Revisiting the Survival of Agent-Attributed Code: How Measurement Choices Decide the Verdict"* (Nov 2026, `arXiv:2611.21784v2`；本地切片：`sources/articles/rahman_shihab_2026_survival_agent_attributed_code/ch00_abstract.md#L1-L54`, `ch10_10_synthesis_the_specification_curve_and.md#L1-L120`)。
- **核心贡献**：
  1. **88 规格生存曲线（Specification Curve）与仓库聚类标准误拆穿度量伪影**：在 `854,139` 行代码上交叉检验 9 项度量选择，发现若将代码行视为独立样本，`15/22` 规格报告全自主智能体 **Devin** 代码更快被修改；但一旦按仓库聚类标准误（clustered by repository），仅 `3/22`（全 44 规格中仅 `1` 更长、`40` 无差异、`3` 更快修改）达显著，与随机打乱标签无异；**同一仓库内部对比（within-repository）`22/22` 规格均检测不到任何生存差异（中位 `HR = 0.91`）**。
  2. **意图分类器效度与人类承担 `87.7%` 合并后维护重担**：证明传统关键词规则与人工标注的一致性极低（$\kappa = 0.38$，而 LLM 分类器达 $\kappa = 0.69–0.72$），且无论采用何种统计口径与时间窗口，**人类开发者完成了智能体代码合并后 `87.7%` 的修改提交**（30 天内全部后续 PR 中智能体仅占 Devin 的 `25.5%`、人类监督智能体的 `13.3%`）；复现 5 项已发表研究证实每一项仅改变单一路径选择即可翻转核心结论。
- **关联论断卡**：
  - `CLM-rahman-shihab-2026-88-spec-curve-devin-cluster-null-and-87-7pct-human-maintenance`
