---
id: CLM-rahman-shihab-2026-agent-code-survival-measurement-sensitivity
type: claim
scholar: SCH-shihab-emad
work_title: "Revisiting the Survival of Agent-Attributed Code: How Measurement Choices Decide the Verdict"
publication_year: 2026
source_tier: A
local_source_path: "sources/articles/rahman_shihab_2026_survival_agent_attributed_code/ch00_abstract.md#L12-L28"
original_pages: "pp. 1–4, 13–55 (PDF pp. 1–4, 13–56)"
targets_cards:
  - CON-vibe-coding-and-agentic-verification-tax
  - CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing
debate: DEB-software-engineering-labor-process-and-ai-coding
perspectives:
  - quantitative-cliometric
  - sts-technopolitics
  - marxist-labor-process
supports:
  - CLM-doctorow-2025-reverse-centaur-and-accountability-sink
  - CLM-goel-shen-2026-agent-over-editing-and-plausible-wrong-review-effort
rebuts: []
qualifies:
  - CLM-zuboff-1988-automate-vs-informate-duality
  - CLM-acemoglu-johnson-2023-ai-illusion-and-machine-usefulness
---

## 核心论断命题（Thesis）
关于 AI 编码智能体代码合并后“存活更久、与人类相当抑或更快被重写（高流失用后即弃）”的实证冲突，在很大程度上并非源于智能体本身的质量差异，而是由**九项统计测量口径选择（行追踪算法、第三方与生成代码过滤、分析单元与巨型 PR 权重、语法 vs AST 结构修改定义、跨仓库 vs 同仓库分层范围、聚类方差估计量、观测时间窗隐含的队列筛选、提交意图分类器以及维护者身份规则）**共同制造的方法论效应：在同一批开源代码上，人类监督型智能体（主由 GitHub Copilot 驱动）跨规格稳健表现出高于或等于人类代码的存活率，而全自主智能体 Devin 的裁决完全随测量选择在“存活更久、无显著差异、更快被改”三极之间翻转；与此同时，穿越全部 88 条规格与所有窗口口径唯一不动摇的劳动过程事实是——**智能体代码合并后的长期维护并未转移给智能体，87.7% 的修改提交仍由人类开发者承担**。

## 论证链条与经验依据（Reasoning & Evidence）
1. **固定底层队列与 88 条规格曲线（Specification Curve）设计（`ch04#L67-L216, L540-L577`, `ch05#L11-L47`, `[PDF pp. 13–16, 22–23]`）**：研究自 AIDev 数据集的 932,791 个智能体 PR 中按工程化软件标准筛得 **215 个公共 GitHub 仓库、2,802 个已合并 PR、854,139 行新增源码**；剔除第三方复制与构建生成路径（vendored/generated 共 209,282 行，其中旧规则识别的 205,180 行有 **96% 集中在人类 PR**）及 680 行未验证修改后，锁定 **2,794 个合并 PR（1,327 人类、1,055 人类监督智能体、412 全自主 Devin）、644,177 行已验证代码（人类基线 378,756 行；人类监督层 177,787 行；Devin 87,634 行）、60,058 个代码块（hunks）与 5,303 个首次修改提交**，系统组合各文献已采用的测量选项拟合 88 个 Cox 比例风险模型并与 500 次 PR 标签随机置换分布对勘。
2. **四大口径陷阱如何凭空制造或逆转“AI 代码短命/长寿”裁决（`ch05#L98-L373`, `ch06#L46-L180`, `ch07#L82-L165`, `[PDF pp. 24–35]`）**：
   - **行位置追踪虚增两倍伪修改与 vendored 扭曲**：对 299 个抽样单元逐提交盲核证实，按出生行号追踪记录的修改率是跨重命名/移动身份追踪（`git blame --reverse -M -C`）的约 2 倍（人类 64.5% vs 29.0%），但其“已修改”判定仅 **35.9% 准确**（身份追踪达 **98.7%**），仅换追踪器就将 Devin 跨库风险比（HR）从 1.294 压至 0.992；若不剔除 vendored 文件，项目重生成打包文件使人类修改率从 25.0% 飙至 46.5%，把两类智能体跨库 HR 假性压低至 **0.376 与 0.389**。
   - **单个巨型 PR 绑架行级权重与时间窗队列**：仅 `pdfme/pdfme#1059` 一个 PR 就占去全部 Devin 代码行的 **41.7%（36,537 行）** 且修改率仅 4.8%（前 5 大 PR 占 50.2% 行、修改率 5.5%，其余 407 个 PR 修改率达 **37.5%**），致使 Devin 跨库 HR 按行计为 **0.896**（看似更耐用）、按 PR 等权计反转为 **1.187**、按 hunk 计升至 **1.56**；将随访窗口提至 $\ge 8$ 个月使 Devin 行级 HR 从 0.896 跳至 **1.704**，但剔除同批 142 个较晚 PR 并截断在 150 天仍得 **1.717**，证明效应完全来自**队列构成筛选**而非长期腐化。
   - **独立行假设的 50 倍伪精确区间与仓库错位**：人类监督层（150 库）与 Devin（31 库）仅共享 10 个仓库（Jaccard 重叠度 **0.058**）；忽略同库相关性的独立行标准误（SE = 0.008）比按仓库聚类标准误（SE = 0.38）窄约 **50 倍**，使 Devin 跨库 22 条规格中“更快被修改”的显著裁决从独立行假设下的 **15/22** 骤降至仓库聚类下的 **3/22**（置换检验 $p = 0.347$，不异于随机洗牌）。同仓库分层下，人类监督层在 `tree-sitter` AST 结构修改定义（滤除占内容改动 18.8% 的纯空白修改与重命名叶节点修改）下显著存活更久（**HR = 0.717** [0.477, 0.921]，单智能体层面仅 **GitHub Copilot** 在 53 个共享仓库中显著，**HR = 0.653** [0.459, 0.954]）；Devin 在 31 个共享仓库中 **0/22 检出显著差异**（HR = 1.059 [0.409, 2.076]）。
3. **意图分类器纠偏与五项前人研究重跑验证（`ch08#L52-L323`, `ch10#L180-L312`, `[PDF pp. 37–40, 46–48]`）**：在 618 个人工盲标提交上，关键词规则一致性仅 $\kappa = 0.38$（把 `fix:` 代码风格格式化全算作修缺陷，凭空造出 Devin 意图差异），而三款异源大模型（DeepSeek-V4.1-Flash、gpt-oss-120b、MiniMax-M3.1-Flash）达 $\kappa = 0.69\text{–}0.72$（媲美双人一致性 $\kappa = 0.68$）；混淆矩阵纠偏后人类监督、Devin 与人类代码的缺陷修复占比重叠于 **24.0%、24.4%、23.6%**。重跑五篇已发表论文设计证实，每篇头条结论均随单一测量选择改变而位移或消失。
4. **合并后维护劳动的人类归属（`ch09#L56-L243`, `[PDF pp. 42–43]`）**：跨所有分析单元、时间窗（7 天 / 30 天 / 全窗口）与作者识别规则，**人类开发者完成了智能体代码合并后 87.7% 的首次修改提交（1,816/2,070；人类监督代码 88.6%，Devin 代码 85.7%，含 `Co-authored-by` 尾标仍为 83.7%）**；智能体修改占比最高仅达 7 天内 Devin 跟进 PR 的 29.9%，且几乎全为原智能体在合并后数日内（Devin 中位 2.8 天）补完原任务。

## 原文直引（Verbatim Quote）
> "For code from human-supervised agents, mostly GitHub Copilot, the choices change the size of the effect but not its direction. For code from the fully-autonomous agent Devin, they decide the verdict. Across repositories, 15 of 22 specifications report it modified sooner when lines are treated as independent, but only 3 when standard errors are clustered by repository, no more than permuted labels produce. Within repositories, no specification detects a difference. LLM intent classifiers agree with human labels about as well as two humans agree with each other, whereas keyword rules do not (𝜅= 0.69 to 0.72 against 0.38), and the two reach different verdicts on why agent code is modified. Humans make most modifications to agent code under every unit and window. Re-run on our data, five published designs each change their result with a single choice. Whether agent code survives longer than human code is therefore decided as much by the measurement as by the code." `[PDF p. 1, ch00_abstract.md#L18-L27]`

> "Model-based standard errors treat each of the 644,177 lines as independent. For the Devin line model, the standard error of the log hazard ratio is 0.008 when lines are treated as independent and 0.38 when they are clustered by repository. Lines of one repository are modified by the same commits, so 644,177 lines carry far less information than 644,177 independent observations would. Treating them as independent makes the intervals about 50 times too narrow, so that almost any difference looks significant." `[PDF p. 22, ch04_4_methodology.md#L542-L547]`

> "One PR explains most of the difference. Devin’s PR #1059 in pdfme/pdfme adds 36,537 lines, 41.7% of all Devin lines in the cohort, and only 4.8% of them are modified within the window. The five largest Devin PRs hold 50.2% of Devin lines, and 5.5% of their lines are modified, against 37.5% in the other 407 Devin PRs. When each line counts once, these few PRs set the verdict for Devin. When each PR counts once, they weigh as much as any other PR." `[PDF p. 27, ch05_5_rq1_how_do_line_tracking_and_the_unit.md#L315-L319]`

> "Counted per modifying commit, maintaining agent code is mostly human work (Table 14). Human developers make 88.6% of the modifications to human-supervised code and 85.7% of those to Devin code, against 96.9% of the modifications to human code. Over both tiers, they make 87.7% of the modifications to agent code (1,816 of 2,070 modification commits). When an agent does modify agent code, it is almost always the agent that wrote it." `[PDF p. 42, ch09_9_rq5_do_measurement_choices_change_the.md#L82-L86]`

## 语境说明与局限提示
本文是防止将商业报告（如 GitClear 笼统代码流失率）与异质学术研究首尾“口径焊接”的方法论标杆，但引用时须严守三重经验边界：（1）**正向存活偏差（Survivorship Bias）**：队列仅包含成功通过人类代码审查并合入主分支的 PR，而智能体 PR 在合并前被拒率显著高于人类 PR，因此“Copilot 已合并代码存活更久”混杂了合并前更严苛的人工筛选与任务选择，绝不能外推为未经筛选的原始生成代码质量；（2）**统计功效边界**：Devin 与人类共享仓库仅 31 个，同库比较的 80% 最小可检测效应为 $\text{HR} < 0.32$ 或 $> 3.13$，故“未检出显著差异”仅代表缺乏检出三倍以内差距的统计功效，不代表两者真实寿命相等；（3）**工具与时期边界**：全自主层仅含 2025 年 8 月前的 Devin，尚不含 2026 年上半年大规模涌现的 Jules（约 7.6 万合并 PR）与 Kiro（约 1.1 万合并 PR），且人类基线中估计含有约 5.5% 未留元数据痕迹的本地隐性 AI 辅助代码。
