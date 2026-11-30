---
id: CLM-xiao-2026-oss-code-churn-rdd-vs-gitclear
type: claim
scholar: SCH-xiao-tao
work_title: "Self-Admitted GenAI Usage in Open-Source Software"
publication_year: 2026
source_tier: A
local_source_path: "sources/articles/xiao_2026_self_admitted_genai_usage_oss/ch04_impact_of_genai_usage_on_code_churn.md#L331-L349"
original_pages: "pp. 10–14 (PDF pp. 10–14)"
targets_cards:
  - CON-vibe-coding-and-agentic-verification-tax
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
  - CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing
debate: DEB-software-engineering-labor-process-and-ai-coding
perspectives:
  - quantitative-cliometric
  - sts-technopolitics
  - weberian-institutional
supports:
  - CLM-rahman-shihab-2026-agent-code-survival-measurement-sensitivity
rebuts: []
qualifies:
  - CLM-chen-stratton-amazon-2026-pr-review-bottleneck-and-tokenmaxxing-reversal
  - CLM-becker-metr-2025-experienced-oss-slowdown-and-perception-inversion
---

## 核心论断命题（Thesis）
在显式披露使用生成式 AI（ChatGPT 与 GitHub Copilot）的 **151 个工程化开源 GitHub 仓库**中，沿用 GitClear 报告的 14 天代码流失率（code churn）定义并在项目各自首次自认 GenAI 提交（$t_{\text{mention}}$）前后各 360 天内执行配对检验与断点回归设计（RDD），**并未发现 GenAI 采纳导致开源项目代码流失率普遍上升**——恰恰相反，整体平均流失率呈下降趋势，且绝大多数仓库在断点回归中未呈现显著跃升；真正表现出更高返工倾向的仅集中在**代码/测试等“生成类（Generation）”任务**，而非优化或维护任务。这直接构成对 GitClear 行业报告（2024/2025）“AI 必然引发普遍代码流失与质量下行”单线叙事的同行评议对勘，表明 GenAI 对代码稳定性的影响高度依赖项目治理语境与具体任务类型，而非模型本身的必然宿命。

## 论证链条与经验依据（Reasoning & Evidence）
1. **样本漏斗与项目级截断点设计（`ch01#L88-L257`, `ch04#L58-L138`, `[PDF pp. 2–3, 10]`）**：
   - 从 Python、JavaScript、TypeScript、Java、C# 五大语言的 **207,062 个**非 Fork、创建于 ChatGPT 发布（2022-11-30）之前且此后仍有提交的 GitHub 仓库出发，按标准软件许可证、有版本发布、$\ge 2$ 名贡献者、未归档、剔除各语言 PR/Issue/LoC 底四分位（Q1）及代码注释比 97% 置信区间外异常值，于 2024 年 2 月筛得 **14,785 个工程化软件仓库**；
   - 经正则检索与人工核验在 **156 个仓库**中确认 1,292 条自认 GenAI 使用记录，剔除 RQ2 识别出的 5 个禁用 GenAI 仓库后，锁定 **151 个仓库**开展前后配对流失率检验（其中 **149 个仓库**满足周粒度 OLS 断点回归至少 5 周且截断点两侧各有 $\ge 1$ 周提交的自由度要求）；
   - 以每个仓库首次显式提及 GenAI 的提交日期 $t_{\text{mention}}$ 作为项目专属采纳截断点（而非 GitClear 的全局统一日期），同时计算**行级 14 天流失率** $ch_L(c)$ 与**文件级 14 天流失率** $ch_F(c)$，并比较采纳前后各 360 天的变化。
2. **全量提交与分仓库配对检验均未见流失率普涨，反而以显著下降为主（`ch04#L143-L195, L331-L350`, `ch05#L68-L75`, `[PDF pp. 11–12]`）**：
   - **跨全部提交全局均值（Mann-Whitney 检验与 Cliff's $\delta$）**：平均**文件级流失率从 0.17 降至 0.06**（$p < 0.05$，中等效应 $|\delta| = 0.42$）；平均**行级流失率从 0.68 降至 0.50**（$p < 0.05$，可忽略效应 $|\delta| = 0.09$）。
   - **分仓库配对均值（Wilcoxon 符号秩检验，$n = 151, \alpha = 0.05$，Table 8）**：文件级流失率有 119 个仓库差异显著，其中 **89 个显著下降**、仅 **30 个显著上升**（32 个不显著；中至大效应为 49 个下降 vs 11 个上升）；行级流失率有 120 个仓库差异显著，其中 **87 个显著下降**、仅 **33 个显著上升**（31 个不显著；中至大效应为 49 个下降 vs 15 个上升）。
3. **周粒度断点回归（RDD）与三重稳健性检验揭示高度异质性与收敛特征（`ch04#L196-L315`, `ch05#L76-L91`, `ch06#L17-L28`, `[PDF pp. 11–12, 14]`）**：
   - 在 149 个仓库中，仅 **26 个（17.4%，文件级）** 与 **30 个（20.1%，行级）** 出现统计学显著的断点变化（$p < 0.05$，Table 9），其余 123 个（文件级）与 119 个（行级）均无显著变化；
   - 即便在显著上升趋势的仓库中，绝大多数采纳后斜率为负（即初期上升但随时间减速趋稳）：文件级 15 个上升仓库中有 **12 个（占显著总数 46.2%）为负斜率**，仅 **3 个（11.5%）为正斜率加速恶化**（另有 11 个显著下降）；行级 15 个上升仓库中有 **10 个（33.3%）为负斜率**、仅 **5 个（16.7%）为正斜率**，且与 **15 个显著下降仓库**（3 正斜率、12 负斜率）数量完全持平；
   - 改用全局发布日截断点（2021 年 6 月 Copilot / 2022 年 11 月 ChatGPT）、更换对称带宽（$\pm 90 / \pm 180 / \pm 360$ 天）以及前后平移截断日期的安慰剂检验后，主结论保持稳定。
4. **任务类型拆解（Table 10）定位真实返工风险源（`ch04#L261-L296, L316-L328`, `ch05#L92-L101`, `[PDF pp. 11–12]`）**：
   - 将 RDD 按 RQ1 任务大类拆解后发现，显著流失断点高度集中于**生成类任务（Generation，含代码、测试数据/文件/方法/类、正则、注释、Zod schema、配置）**：文件级 16 个显著（10 上升 | 6 下降，68 不显著），行级 15 个显著（9 上升 | 6 下降，69 不显著）；而**优化类（Optimization，重构与代码改进）**（文件级 1 上升 | 1 下降，行级 2 上升 | 2 下降）与**维护类（Maintenance）**（文件级 0 上升 | 1 下降，行级 0 上升 | 2 下降）未见一致上升模式。

## 原文直引（Verbatim Quote）
> "The average file-based code churn decreased from 0.17 to 0.06 with a significant difference (p < 0.05) and a medium effect (|δ| = 0.42), the average line-based churn decreased from 0.68 to 0.50 with a significant difference (p < 0.05) and a negligible effect (|δ| = 0.09)." `[PDF p. 11, ch04_impact_of_genai_usage_on_code_churn.md#L345-L349]`

> "While we observed that some repositories have an increasing trend in code churn, both the overall trend and the trend in many individual repositories point to a decreasing code churn over time. Therefore, with our data and methodology, we cannot confirm this claim." `[PDF p. 12, ch05_discussion.md#L70-L75]`

> "Across all models, significant discontinuities are concentrated in the generation category, including the generation of code, test data, test methods, regular expressions, and comments. In contrast, optimization and maintenance tasks do not show consistent patterns. In summary, this task-level analysis reveals that GenAI-assisted generation tasks appear more rework-prone than other forms of assistance." `[PDF p. 12, ch05_discussion.md#L95-L101]`

> "This heterogeneity suggests that GenAI’s impact on code churn is context-dependent rather than uniformly negative, as suggested by the GitClear report. ... The difference between our results and the GitClear report can be partially attributed to the methodological differences between the studies. While GitClear used a global cutoff date, we used the first GenAI mention in a repository as a proxy for GenAI adoption, thus following a more fine-grained approach." `[PDF p. 14, ch06_related_work.md#L25-L28, L34-L38]`

## 语境说明与局限提示
引述本论断对勘 GitClear 商业报告时须严守四重方法与时期边界：（1）**隐性使用污染基线风险**：$t_{\text{mention}}$ 仅捕获项目首次显式文字披露，开发者此前未声明的隐性 GenAI 使用可能混入采纳前基线（作者称已借 360 天长窗口与全局截断点/安慰剂检验缓解，`ch07#L133-L146`）；（2）**单一质量指标边界**：本文仅复测 14 天代码流失率（未直接度量 GitClear 2025/2026 报告中同步强调的重复代码块克隆率、移动重构占比下降或异常吞没率，`ch08#L9-L19`）；（3）**工具代际与采样时点**：14,785 个仓库样本获取于 **2024 年 2 月**，检索工具限定为 **ChatGPT 与 GitHub Copilot**，尚未涵盖 2025–2026 年爆发的 Claude Code、Cursor、Devin 等长程自主编码智能体（`ch01#L253-L254`, `ch08#L58-L60`）；（4）**开源严审自选择**：研究对象为自愿披露且经工程化筛选的公开开源仓库，不能直接否认商业企业高压赶工期与 `Tokenmaxxing` 考核下出现代码腐化与审查堰塞湖的经验现实。
