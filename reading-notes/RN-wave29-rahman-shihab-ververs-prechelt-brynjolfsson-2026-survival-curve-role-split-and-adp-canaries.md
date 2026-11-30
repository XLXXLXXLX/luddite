---
id: RN-wave29-rahman-shihab-ververs-prechelt-brynjolfsson-2026-survival-curve-role-split-and-adp-canaries
type: reading_note
title: "Wave 29 精读札记：Rahman & Shihab (2026) 88 规格生存曲线（Devin 聚类零效应与 87.7% 人类维护）、Ververs & Prechelt (2026) 242 人角色分配调查与 Brynjolfsson 等 (2026.08) ADP 22–25 岁青年 19% 就业缺口"
sources:
  - "sources/articles/rahman_shihab_2026_survival_agent_attributed_code/ch00_abstract.md"
  - "sources/articles/rahman_shihab_2026_survival_agent_attributed_code/ch10_10_synthesis_the_specification_curve_and.md"
  - "sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch00_abstract.md"
  - "sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch06_6_results_2_quantitative_survey_results.md"
  - "sources/articles/brynjolfsson_chandar_chen_2026_canaries_in_the_coal_mine/ch00_frontmatter.md"
updated_at: "2026-12-01"
---

# Wave 29 精读札记：2026 年智能体代码生存规格曲线、人机分工问责调查与 ADP 行政薪资青年就业金丝雀

## 1. Rahman, Begoug & Shihab (2026.11)《重审智能体归属代码的生存期：度量选择如何决定裁决》
- **AIDev 数据集 `854,139` 行代码与 `88` 规格生存曲线（Specification Curve）**：作者（`sources/articles/rahman_shihab_2026_survival_agent_attributed_code/ch00_abstract.md#L12-L28`, `ch10_10_synthesis_the_specification_curve_and.md#L43-L120`）针对此前关于 AI 智能体代码合并后留存期相互矛盾的结论（Xia & Miller 认为留存率相近但纠错维护更多、Popescu 等认为人类代码留存更久、Kraishan 认为部分智能体代码流失更少），在 AIDev 数据集 **`215` 个仓库、`2,802` 个已合并 PR 新增的 `854,139` 行代码**上系统变换 9 项度量选择（行追踪器、是否剔除 vendored/生成代码、抽样 vs 全量、按行/按块 hunk/按 PR 为单位、语法修改 vs AST 结构修改、跨仓库 vs 仓库内对比），构建了 **`88` 个生存分析规格**。
- **Devin 全自主代码的“更快被修改”假象与仓库聚类标准误校正**：跨仓库比较时，若将每行代码视为统计独立样本（model-based），`22` 个规格中有 **`15` 个**报告全自主智能体 **Devin** 的代码比人类代码更快被修改；但一旦采用**按仓库聚类标准误（standard errors clustered by repository）**，全 `44` 个跨仓库/仓库内规格中仅 **`3` 个**报告更快修改（`1` 个留存更长、`40` 个无显著差异、`3` 个更快修改），不高于随机打乱标签（permuted labels）的假阳性水平；而在**同一仓库内部对比（within-repository）中，`22/22` 个规格均未检测到 Devin 与人类代码有任何生存期差异（中位风险比 `HR = 0.91`）**（`ch00#L19-L23`, `ch10#L51-L119`）。
- **分类器方法论断裂（关键词 $\kappa = 0.38$ vs LLM $\kappa = 0.69–0.72$）与人类承担 `87.7%` 合并后维护提交**：在修改意图分类上，传统关键词规则与人工标注的一致性仅 **$\kappa = 0.38$**（错误得出智能体修改中纠错型占比更高的结论：`46.9% vs 33.4%`），而 LLM 分类器与人工标注高度一致（**$\kappa = 0.69–0.72$**），并在 `618` 个标注提交中证实智能体做出的修改更多是**预防性（preventive, `16.7% vs 8.2%`）而非完善性（perfective, `13.3% vs 26.7%`, $p = 0.040$）**（`ch00#L22-L24`, `ch10#L9-L23`）。更重要的是，在所有统计单位与时间窗口下，**人类开发者完成了智能体归属代码合并后 `87.7%` 的修改提交**（复现 Sawada 等的设计为 `88.2%`；合并后 30 天内全部跟进 PR 中，智能体在 Devin 代码上仅占 `25.5%`，在人类监督智能体代码上仅占 `13.3%`，`ch10#L25-L41`）。在相同数据上重跑 `5` 项已发表研究，每一项仅改变单一路径选择即可逆转其核心结论。

## 2. Ververs, Dadkhah & Prechelt (2026.11)《开发者如何与编码智能体划分角色以及“协作”意味着什么》
- **三步混合方法与 `N = 242` 开发者样本画像**：柏林自由大学团队（`sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch00_abstract.md#L13-L26`, `ch06_6_results_2_quantitative_survey_results.md#L9-L130`）先对 2025 年早期采用者博客进行开放编码提取角色预测，再于 2026 年对 **`242` 名软件从业者**开展定量与自由文本调查（`41%` 每天多次使用编码智能体、`12%` 每天约一次、`15%` 每周数次、`12%` 从不使用；`66%` 使用聊天助手、`59%` 使用终端编码智能体、`27%` 运行自托管 LLM；`63%` 德国受访者与 `37%` 其他国家受访者结果高度一致）。
- **2025 $ightarrow$ 2026 角色边界漂移（`T07` 与 `T13`）与人类兜底问责铁律（`R01`）**：在 `1–5` 角色分配量表（`<2.5` 人类 `H`、`2.5–3.5` 共享 `E`、`>3.5` 智能体 `A`）上，2025 年预测的绝大多数纯人类高阶任务与辅助角色边界在 2026 年依然成立，**唯有 `2` 项原属纯人类（`H`）的任务被推翻并演变为人机共享（`E`）任务：依赖智能体自动上下文管理改进的 `T07`，以及依赖智能体规划能力提升的 `T13`**（非用户组则全面偏向人类一侧，未确认任何一项纯智能体 `A` 任务，`ch06#L98-L117`）。然而在问责制问题（`R01`）上，**用户与非用户近乎全票一致认定：人类开发者必须为编码智能体的错误承担责任**（`ch06#L118-L123`）。
- **“协作”的三重分裂定义与团队摩擦预警**：开放编码揭示开发者对“与智能体协作”持有三种截然不同的理解：(1) 按明确条件与目标切分纯人类、纯智能体与协作步骤；(2) 无工程理由地迁就个人偏好；(3) 覆盖开发全流程的整体协作观——作者警告这种认知分裂将成为软件团队内部冲突的新引爆点（`ch00#L21-L26`）。

## 3. Brynjolfsson, Chandar & Chen (2026.08)《煤矿中的金丝雀？人工智能近期就业效应的六大事实（截至 2026 年 6 月 ADP 数据）》
- **22–25 岁青年在高暴露职业的就业同步缺口从 `15%` 扩大至 `19%`**：斯坦福团队（`sources/articles/brynjolfsson_chandar_chen_2026_canaries_in_the_coal_mine/ch00_frontmatter.md#L15-L126`）利用覆盖数百万美国工人的 ADP 高频行政发薪数据追踪至 **2026 年 6 月**，提炼出生成式 AI 时代的**六大描述性事实**：(1) 未发现全经济范围的普遍失业；(2) **AI 高暴露职业中 `22–25` 岁青年工人的就业比同龄低暴露群体的同步增长水平低 `19%`**（在绝对水平上，2022 年 11 月至 2026 年 6 月间，最暴露的两个五分位职业青年就业**下降约 `11%`**，而最不暴露的三个五分位青年就业**增长约 `10%`**），但**有经验的年长工人（experienced workers）在高/低暴露职业间完全没有类似差距**；(3) 这一青年就业缺口自 2025 年 8 月首次报告以来持续扩大（按相同描述性口径，2025 年 7 月数据版本缺口为 **`15%`**［控制企业冲击回归估计为 `13%`，2025 年 9 月版为 `16%`］，到 2026 年 6 月扩大至 **`19%`**，`#L79-L86`）；(4) **主要通过削减青年新招（reduced hiring）而非增加离职/裁员（separations）实现**；(5) **就业下滑高度集中在 AI 被用于替代人类任务（automating/substituting）及依赖编码化知识（codified knowledge）的职业**，而在 AI 互补（complementing）与依赖默会知识（tacit knowledge）的职业中，有经验工人的就业持平或更快增长；(6) **劳动力市场调整通过就业人数而非基本薪酬（base compensation）发生**（`#L87-L99`）。该分化在剔除科技企业、剔除计算机职业、控制利率敏感度与远程办公后依然稳健（`#L100-L126`）。
