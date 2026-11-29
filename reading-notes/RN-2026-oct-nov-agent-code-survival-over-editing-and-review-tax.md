---
id: RN-2026-oct-nov-agent-code-survival-over-editing-and-review-tax
type: reading_note
scholar: SCH-shihab-emad
work_title: "2026年10–11月软件工程实证组文（一）：智能体代码存活率口径敏感性（Rahman, Begoug & Shihab 2026）、补丁过度编辑归因（Goel, Steenhoek & Hu 2026）与似是而非错误补丁的AI审查努力边界（Shen, Zhang & Wang 2026）"
publication_year: 2026
source_tier: A
source_dir: "sources/articles/rahman_shihab_2026_survival_agent_attributed_code; sources/articles/goel_2026_coding_agents_over_edit; sources/articles/shen_2026_ai_code_reviewer_effort_plausible_wrong"
chapters_read: "rahman_shihab_2026: ch00–ch14 全文顺读 (pp. 1–60); goel_2026: ch00–ch15 全文及附录顺读 (pp. 1–30); shen_2026: ch00–ch09 全文顺读 (pp. 1–18)"
perspectives:
  - quantitative-cliometric
  - marxist-labor-process
  - sts-technopolitics
related_claims:
  - CLM-rahman-shihab-2026-agent-code-survival-measurement-sensitivity
  - CLM-goel-shen-2026-agent-over-editing-and-plausible-wrong-review-effort
updated_at: "2026-11-27"
---

# 精读札记：智能体代码存活率口径之争、过度编辑机制与“以 AI 审 AI”成本边界（2026年11月三篇一手实证预印本联读）

> **文献定位与档案坐标**：本札记按 `toc.md` 从头至尾完整顺读 2026 年 11 月中下旬集中发布的三篇软件工程一手实证预印本（`needs_ocr: false`，均为 `A级` 学术研究文献）：
> 1. **Musfiqur Rahman, Mahi Begoug & Emad Shihab**（Concordia University，**2026-11-19 v2**，`arXiv:2611.21784v2`，共 60 页）：*Revisiting the Survival of Agent-Attributed Code: How Measurement Choices Decide the Verdict*（目录：`sources/articles/rahman_shihab_2026_survival_agent_attributed_code`）。
> 2. **Aakash Goel, Benjamin Steenhoek & Yu Hu**（Microsoft，**2026-11-25/26 v1**，`arXiv:2611.34875v1`，共 30 页）：*How Much Do Coding Agents Over-Edit, and Why? An Empirical Study of Unneeded Edits in Repository-Level Agent Patches*（目录：`sources/articles/goel_2026_coding_agents_over_edit`）。
> 3. **Zax Shen, Hanling Zhang & Zixu Wang**（Trust My Bot & Independent，**2026-11-25 v1**，`arXiv:2611.33639v1`，共 18 页）：*How Much Effort Does an AI Code Reviewer Need? Evidence from Claude 5.5 Models on Plausible-but-Wrong Patches*（目录：`sources/articles/shen_2026_ai_code_reviewer_effort_plausible_wrong`）。

---

## 一、三篇文献构成的软件工程劳动过程与方法论论证结构图

```mermaid
flowchart TD
    G["阶段一：补丁生成与过度编辑（Goel, Steenhoek & Hu 2026）<br/>7,660 条成功轨迹 × 18 个前沿模型 × DRA 逐块回滚归因<br/>① 表面行数膨胀 2.33 倍：SWE-bench Verified 61% 额外编辑为测试，DeepSWE 58% 为源码<br/>② 平均 11% 代码块不必要，且 88.5% 改变运行时行为（人类审查员无法跳过）<br/>③ 83% 冗余代码在首次修复（FIX）时直接写出，调试残留仅 3.9% → 早停无效，DeepSWE 上解决率越高越过度编辑（rs = -0.59）"]
    S["阶段二：合并前门禁与“以 AI 审 AI”局限（Shen, Zhang & Wang 2026）<br/>Claude 5.5 三模型 × 3 档推理努力 × 90 个 Django 补丁（810 次隔离容器审查）<br/>① 高努力虽降低漏检，但无一配置成为强门禁：最强 Opus high 仍放行 45% 似是而非错误补丁<br/>② 训练记忆悖论：Opus 完全默写出官方修复的 Issue 反而更易放行错误补丁（0.57–0.79 vs 0.27–0.54）<br/>③ “看见却放行”：290 次错误放行中 111 次评语点出缺陷仍判 pass；32/55 受基准强化测试过严驱动"]
    R["阶段三：合并后演进、存活率口径敏感性与人类维护税（Rahman, Begoug & Shihab 2026）<br/>AIDev 215 个仓库 × 2,794 个合并 PR × 644,177 行净源码 × 88 条规格曲线<br/>① 防口径焊接铁证：行身份 vs 行号追踪、vendored 过滤、巨型 PR 权重、跨库 vs 同库、聚类标准误决定全自主 Devin 裁决反转（独立行假设 15/22 判更快重写 → 仓库聚类仅 3/22，等同随机置换 p=0.347）<br/>② 跨规格稳健事实：人类监督层（主由 Copilot 驱动，同库 HR=0.653）存活更久；合并后 87.7% 的修改提交由人类开发者完成"]

    G --> S --> R
```

---

## 二、逐篇连续顺读细目、数据集分母与核心机制提炼

### 1. Rahman, Begoug & Shihab (2026)：《重访智能体归属代码的存活率：测量选择如何决定裁决结果》

#### 1.1 研究问题与文献冲突背景（`ch00`–`ch03`, `[PDF pp. 1–12]`）
- **合并后代码存活率（Post-Merge Code Survival / Retention）的学界罗生门（`ch01#L38-L81`, `ch02#L80-L268`, `[PDF pp. 1–6]`）**：软件维护约占软件全生命周期总成本的 70%（Boehm），但 2025–2026 年追踪智能体代码合并后命运的实证研究得出截然相反的裁决：GitClear 行业报告称 AI 辅助代码两周流失率上升；Popescu et al. 发现人类提交保留全部新增行的比例始终高于所有五款智能体；Xia & Miller 追踪 182 个仓库发现智能体代码总体终止率与人类无异（$\text{HR} = 1.11$，不显著）但承受更多缺陷修复维护（$\text{HR} = 1.49$，项目间异质性 $I^2 = 100\%$）；Kraishan 发现 Claude Code、Copilot、Cursor 流失率低于人类而 Codex、Devin 与人类持平；Sawada et al. 报告人类承担了约 83% 的 AI 文件后续维护，而 Takerngsaksiri et al. 却报告 30 天内智能体 PR 的验证修复 PR 中 69.6% 由原智能体自己完成。
- **核心认识论切入**：上述研究各自采取了局部合理的测量选择（Table 1, `ch02#L112-L248`, `[PDF p. 6]`），但没有任何研究检验过这些选择共同变动时如何摆布结论。作者团队重访其早先研究（Rahman et al. [83]）的同一批底层代码，固定数据集而系统变动 **9 项测量选择**，构建 **88 条存活分析规格曲线（Specification Curve）**。

#### 1.2 样本漏斗、分母核查与归属校验（`ch04`, `[PDF pp. 13–22]`）
- **精确样本漏斗（`ch04#L67-L101, L170-L216`, `[PDF pp. 13–16]`）**：
  - 源数据 AIDev 包含 5 款智能体（GitHub Copilot、Cursor、Claude Code、OpenAI Codex、Devin）在公共 GitHub 仓库提交的 **932,791 个 PR**；
  - 筛选同时含智能体与人类 PR 的仓库（816 个）→ 具开源许可证（666 个）→ 未归档、有版本发布且至少 2 名贡献者（566 个）→ 剔除各语言 PR 数、议题数或规模底四分位（剩 266 个）及代码比异常值（剩 256 个）→ 定位默认分支合并提交且至少新增 1 行源码：**215 个仓库（TypeScript 占 25.6%，Python 占 20.0%）、2,802 个已合并 PR（2024-12-28 至 2025-07-30 合入，随访至 2025-12-31 23:59:59 UTC，每行至少观测 5 个月）、854,139 行新增源码**；
  - 剔除第三方复制与工具生成路径（vendored/generated：早先规则识别 **205,180 行**，其中 **96% 位于人类 PR**；本研究新增规则再剔除 `zz_generated` 等 **4,102 行**，8 个纯生成文件 PR 随之退出）及 680 行（0.11%）无法在后续 diff 中核实改动的代码行，最终主分析集锁定为：**215 个仓库、2,794 个已合并 PR（1,327 个人类 PR、1,055 个人类监督智能体 PR、412 个全自主 Devin PR）、644,177 行已验证代码（人类基线 378,756 行；人类监督层 177,787 行：Copilot 67,398、Codex 48,867、Claude Code 48,182、Cursor 13,340；Devin 87,634 行）、60,058 个代码块（hunks）、149,468 次验证修改事件、5,303 个首次修改提交**。
- **双向归属污染审计（`ch03#L88-L96`, `ch04#L102-L157`, `[PDF pp. 9, 14–15]`）**：
  - 智能体侧抽检 325 个合并 PR：88.9% 确由智能体完成实质代码修改（67.1% 纯智能体，21.8% 人机混合），6.2% 实为人类编写（Devin 为 0%）；
  - 人类基线侧分层抽检 200 个 PR（人工精读核验 100 个）：21.0% 来自 Dependabot/Renovate 等自动化依赖机器人（但仅占人类基线 378,756 行中的 **676 行**，剔除后跨库与同库 HR 变动均小于 0.005），另有 **5.5%（95% CI [2.8%, 8.9%]）** 存在未被 AIDev 元数据捕获的隐性 AI 辅助痕迹（9 种污染率敏感性情景下点估计方向完全不变，`ch12#L75-L83`, `[PDF p. 53]`）。

#### 1.3 九大测量选择如何决定或逆转存活率裁决（`ch05`–`ch10`, `[PDF pp. 23–48]`）
1. **选择一：行追踪机制（位置追踪 vs 身份追踪，RQ1 Step 1，`ch04#L226-L256`, `ch05#L98-L108, L227-L284`, `[PDF pp. 16–17, 24–27]`）**：
   - 在完全相同的 276,314 个抽样单元上对比三种追踪器，并对 300 个分层抽样单元（有效 299 个）逐提交人工盲核：按出生行号追踪（line-number tracking）记录的修改率几乎翻倍（人类 64.5% vs 身份追踪 29.0%，Devin 63.8% vs 34.9%，人类监督 46.8% vs 18.3%），但其“已修改”判定的**真实精确率仅 35.9%**（43.4% 系将文件重命名/移动或截断列表误判为整文件删除，46.9% 系上方插入代码导致行号位移而内容未变，即**约三分之二的记录修改从未发生**！）；而带重命名/复制检测的一父链反向身份追踪（`git blame --reverse -M -C`）精确率高达 **98.7%**（召回率 92.8%）。
   - 因为行号追踪对人类代码修改率的虚增幅度（+35.5 个百分点）大于对 Devin 代码的虚增（+28.9 个百分点），Devin 的跨库风险比（HR）仅因换用粗糙的行号追踪就从 **1.294 跌至 0.992**。
2. **选择二：Vendored 与生成代码过滤（RQ1 Step 2，`ch05#L285-L300`, `[PDF p. 27]`）**：
   - 保留 vendored 与构建产物文件时，由于 96% 的 vendored 行集中在人类 PR（多为整包重生成的 bundle 文件），人类代码修改率虚高至 46.5%（智能体仅 20.4% / 21.7%），使人类监督层与 Devin 的跨库 HR 假性低至 **0.376 与 0.389**（仿佛智能体代码寿命是人类的近三倍）；剔除后人类修改率降至 25.0%，两者跨库 HR 立即回升至 **0.888 与 0.896**。
3. **选择三：分析单元、权重与单一大 PR 支配效应（RQ1 Steps 3–4，`ch05#L301-L359`, `[PDF pp. 27–28]`）**：
   - 全量身份追踪下，Devin 的点估计方向完全随计数权重翻转：**按行等权 HR = 0.896**（看似存活更久）→ **按 PR 等权 HR = 1.187** → **按代码块（hunk）等权 HR = 1.56**（仓库聚类 CI [1.07, 2.28]）→ **PR 内限采 20 文件×100 行 HR = 1.292**。
   - **微观罪魁定位**：仅 `pdfme/pdfme` 仓库中的单个 Devin PR `#1059` 就新增了 **36,537 行源码，占整个队列全部 Devin 代码行的 41.7%**，且窗口内仅 4.8% 被修改！前 5 大 Devin PR 合计占 **50.2%** 的 Devin 代码行（修改率仅 5.5%），而其余 407 个 Devin PR 的行修改率高达 **37.5%**！按行等权实质上是让 5 个巨型 PR 独裁决定整个智能体层级的命运；而人类监督层分布均匀得多（前 5 大 PR 占 23.9% 行，修改率 20.2% vs 其余 20.1%），故三种单元下 HR 稳定低于 1（0.888、0.722、0.834）。
4. **选择四：修改定义——语法触碰 vs AST 结构变更（RQ2，`ch06#L46-L180`, `[PDF pp. 29–31]`）**：
   - 所有内容修改事件中 **18.8% 仅改动空白字符**（Devin 达 21.0%）；在具 `tree-sitter` AST 状态的修改中，Devin 承受了最高比例的纯叶节点改动（变量重命名、字面量微调、格式化：**14.2%** vs 人类监督 7.0% vs 人类 5.8%，如 `lingodotdev/lingo.dev#689` 一次 PHP 代码风格修复使语法定义记入 128 行 Devin 修改，而 AST 结构定义仅记 17 行）。切换至 AST 结构定义不改变效应方向，但过滤格式化噪音后使**同仓库内人类监督智能体的存活优势越过显著性门槛（HR = 0.717, 95% CI [0.477, 0.921]，Bonferroni 校正后 97.5% CI [0.456, 0.950]）**。
5. **选择五与六：比较范围（跨仓库 vs 同仓库）与方差估计量（RQ3，`ch04#L540-L563`, `ch07#L82-L177`, `[PDF pp. 22, 33–36]`）**：
   - **近乎互斥的仓库生态**：215 个仓库中 150 个含人类监督代码、31 个含 Devin 代码，**仅 10 个仓库同时包含两者（Jaccard 重叠度 0.058）**，且 Devin 所在仓库规模更大（贡献者中位数 9 vs 4，$p < 0.001$）。
   - **独立行假设导致的 50 倍置信区间缩窄幻觉**：同一仓库的代码行由同批提交成片修改，将 644,177 行当作独立样本的模型标准误（Devin log-HR SE = **0.008**）比按仓库聚类的标准误（SE = **0.38**）窄约 **50 倍**！在跨库 22 条规格中，Devin 被判为“更快被修改（modified sooner）”的数量从独立行假设下的 **15/22**、按 PR 聚类下的 **9/22**，在按仓库聚类后暴跌至仅 **3/22**（全为 hunk 规格），经 500 次 PR 标签随机置换检验 $p = 0.347$，完全落入随机噪声区间！
   - **同仓库分层结果与统计功效警钟**：在同仓库内（500 次整库重抽样 cluster bootstrap），人类监督层在 11/22 规格下显著存活更久（置换 $p = 0.008$，中位 HR = 0.77），且按单智能体拆解证明该效应主要由 **GitHub Copilot** 贡献（53 个共享仓库，**HR = 0.653** [0.459, 0.954]；Codex 0.831、Cursor 0.379、Claude Code 0.934 均不显著）。而 Devin 在 31 个共享仓库中 **22/22 规格均报告“无显著差异”（行级 HR = 1.059 [0.409, 2.076]）**——但作者严格计算最小可检测风险比（MDE）指出：受限于 31 个聚类，唯有真实 HR **低于 0.32 或高于 3.13（三倍以上差距）** 才能以 80% 把握检出，故绝不可将“未检出差异”误读为“Devin 与人类代码一样耐用”！
6. **选择七：观测时间窗与队列筛选伪影（RQ1 Step 5 & Sec. 10.1，`ch05#L360-L373`, `ch10#L107-L179`, `[PDF pp. 28, 46]`）**：
   - 将随访期门槛从 $\ge 5$ 个月拉长至 $\ge 8$ 个月时，Devin 跨库行级 HR 从 **0.896 猛增至 1.704**（聚类下“更快被修改”规格从 3 条增至 8 条，$p = 0.046$）。但反事实拆解证明：剔除同样 142 个不足 8 个月的较晚 PR（占 Devin 61.7% 代码行，恰含 `pdfme#1059`）却把剩余 270 个 PR 同样截断在 150 天，HR 依然是 **1.717**！可见改变结论的是**固定截止日下长窗口对早期队列的筛选效应**，而非时间流逝本身。此外，Devin 首周高流失（HR = 1.72）在 5 次分半留出仓库检验中 **0/5 复现**（`ch07#L325-L329`, `[PDF p. 36]`）。
7. **选择八：修改意图分类器（关键词规则 vs 验证后的多模型 LLM，RQ4，`ch08#L52-L323`, `[PDF pp. 37–40]`）**：
   - 在 618 个人工盲标提交上，传统关键词/Conventional Commits 规则与人类一致性仅 $\kappa = 0.38$（把 584 个三模型一致判为功能扩展/完善的提交误标为缺陷修复；早先研究若做子串匹配甚至会把智能体自动添加的 `Co-authored-by` 匹配进 `auth` 预防性维护，使效应量翻倍，`ch03#L226-L228`），而三个异源大模型（DeepSeek-V4.1-Flash、gpt-oss-120b、MiniMax-M3.1-Flash，总 API 成本约 $47）及多数票/Dawid-Skene 聚合达 **$\kappa = 0.69\text{–}0.72$**，与两名人类标注者间的一致性（$\kappa = 0.68$）持平（仅看提交消息不看 diff 亦达 $\kappa = 0.68\text{–}0.74$；三模型全票一致占 84.3% 且准确率 86.0%，2:1 分歧处准确率跌至 54.3%，恰可精准路由人工复核）。
   - 仅关键词规则声称 Devin 修改意图显著异于人类（$p < 0.001, V = 0.11$），所有 LLM 分类器均证伪该差异（$p \ge 0.37, V \le 0.03$）；经混淆矩阵纠偏后，人类监督、Devin 与人类代码的缺陷修复占比几乎完全重合（多数票单矩阵纠偏：**24.0%、24.4%、23.6%**，即均约四分之一修改用于修 Bug）。
8. **选择九：合并后谁在维护智能体代码（RQ5，`ch09#L56-L243`, `[PDF pp. 42–43]`）与五项已发表设计重跑（`ch10#L180-L312`, `ch11#L9-L20`, `[PDF pp. 46–48]`）**：
   - **铁打的经验事实——人类承担了近九成维护劳动**：按首次修改提交计，**人类开发者完成了智能体代码合并后 87.7% 的修改提交（2,070 个中的 1,816 个：人类监督代码 88.6%，Devin 代码 85.7%，计入智能体 `Co-authored-by` 尾标后仍达 83.7%）**！即便按对智能体最有利的“合并后 7 天内跟进 PR”口径，Devin 代码由智能体跟进的比例最高也仅 **29.9%**（30 天内为 25.5%，人类监督代码为 13.3%）。当智能体确实介入修改时，几乎必是原智能体自改（Devin 85/88，合并后中位 **2.8 天**极速跟进原任务未尽事项；Copilot 143/166，中位 **42.0 天**后做常规维护）。
   - **重跑五项已发表研究（Table 17, `[PDF p. 47]`）**：在同一批 AIDev 数据上复现这五项研究的设计后，Xia & Miller 的“缺陷修复维护更高”随分类器从关键词切换至 LLM 而从 HR 0.68 跳至 1.37（均不显著）；Popescu et al. 与 Kraishan 的单智能体差异在控制同仓库比较模型后全部消失（唯余 Copilot 存活更久，HR = 0.65，$p = 0.015$）；Devin 的 30 天粗略跟进率劣势（51.7% vs 46.0%）在 31 个共享仓库内部直接反转为 OR = 0.86。

---

### 2. Goel, Steenhoek & Hu (2026)：《编码智能体过度编辑了多少，为什么？》

#### 2.1 方法创新：Delta Residue Attribution (DRA) 与双基准校准（`ch02`–`ch03`, `[PDF pp. 3–5]`）
- 既有研究仅对比补丁行数或相对单一参考补丁的编辑距离，无法区分“合法的不同解法”“有益的新增测试”与“真正多余的代码变更”。作者构建 **DRA（Delta Residue Attribution）**：精确重放智能体文件编辑工具调用（SWE-bench Verified 重放成功率 96.7%，即 6,925/7,164，剔除控制运行失败后分析 **6,728 个补丁 / 30,265 个单元**；另含多语言长程基准 **DeepSWE 932 个补丁 / 26,209 个单元**，总计 **18 个前沿模型、7,660 条成功轨迹**），将最终补丁拆分为可独立回滚的连续变更块（units），追踪每块的最后写入步骤并由规则+大模型裁判（GPT-6.1 Sol，由 Claude Opus 5.5 在 10,000 步上交叉核验一致率 84.4%，$\kappa = 0.69$）标定角色（`DEBUG` 含 Explore/Reproduce/Probe，`FIX` 含 Fix/Refine，`CLEANUP`），逐一回滚每个单元并重跑任务测试集以测定代码必要性精度 $\text{NP}_{\text{code}}$，同时用完全相同的方法测定人类开发者真实补丁（SWE-bench Verified 470 个任务 / 1,317 个代码单元；DeepSWE 103 个任务）作为校准基线。

#### 2.2 五大核心实证发现与 Code Review 税的技术根源（`ch04`–`ch06`, `ch09`–`ch13`, `[PDF pp. 5–9, 18–29]`）
1. **表面补丁膨胀的构成拆解（RQ1 & RQ2，`ch04#L41-L163`, `ch10#L171-L206`, `[PDF pp. 5–7, 19–20]`）**：
   - 按总修改行数计，SWE-bench Verified 上中位模型改动行数是人类开发者的 **2.33 倍**（跨模型 0.94–5.10 倍；剔除测试文件后中位比仍为 **1.09 倍**）。
   - 在全部“额外编辑（未计分测试 + 不必要单元）”中，SWE-bench Verified 上 **61% 是测试文件编辑**（81.5% 的补丁改了测试，60% 的变更行在测试文件中）、**21% 是源码**、**13% 是文档**、**5% 是注释/格式**；但在长程特性开发基准 **DeepSWE** 上（单补丁单元数约为前者 6 倍），额外编辑发生结构逆转——**58% 是源码冗余**，测试仅占 26%！
   - 对 271 个有效实例、**1,962 个 `mutmut` 语法变异体**的动态变异测试表明：智能体新增测试虽多为事后补写（52.0% 完全写在最后一次必要代码修改之后，仅 **8.7%** 经历了先红后绿的严格 TDD），但杀死了 **68.1%** 的注入缺陷（显著高于同文件既有回归测试的 45.6%，低于官方任务测试的 77.1%），并捕获了官方测试漏网缺陷的 **22.7%**（占全量变异体的 5.2%）；同时在含冗余源码的补丁中，**37.8% 的测试单元引用了冗余源码独有的符号**（把冗余代码“锁死”在自测中，`ch12#L52-L53`, `[PDF p. 26]`）。
2. **预言机盲区与强化探针下的必要性反转（`ch04#L45-L55`, `ch09#L21-L57`, `[PDF pp. 5, 18–19]`）**：
   - 在仅跑官方任务测试 $O_{\text{test}}$ 时，智能体平均 $\text{NP}_{\text{code}} = 0.887$（即平均约 **11%** 代码块不必要），表面略优于人类开发者的 $0.864$（18 模型中 11 个显著高于人类，唯 Gemini 3.6/3.7/3.8 Flash 三模型显著留有更多冗余代码，$\Delta_{\text{dev}}$ 为 $-0.074$ 至 $-0.095$）。
   - **关键方法论反转**：官方测试集本身不完备，把 33%（434/1,317）的人类开发者代码单元误判为“不必要”！当作者对 3,559 个智能体与 432 个人类“测试不必要”单元运行 8 组差分行为探针（differential behavioral probes）升级为强化预言机 $O^+$（将虽未被官方测试覆盖、但行为与人类参考补丁一致的 35.5% 智能体单元与 84.0% 人类单元救回为必要）后，人类开发者 $\text{NP}_{\text{code}}$ 升至 **0.970**，智能体升至 **0.925**，**智能体相对人类的差距从 $+2.3$ 个百分点翻转为显著劣势 $-4.5$ 个百分点（$p = 9.6 \times 10^{-5}$；在至少含两个代码单元的补丁上劣势扩大至 $-11.0$ 个百分点，$p = 1.1 \times 10^{-9}$，$O^+$ 下 18 个模型中 12 个显著差于人类、0 个优于人类）**！
3. **为何人类审查员承受沉重负担：88.5% 的冗余代码改变运行时行为且深嵌于修复步骤内部（RQ2–RQ4，`ch04#L122-L191`, `ch09#L44-L49`, `[PDF pp. 6–7, 18]`）**：
   - **绝非无害死代码**：差分探针实测证明，在 3,559 个 $O_{\text{test}}$ 不必要智能体代码单元中，**高达 88.5%（3,151 个）在回滚时会改变程序实际行为**——除 35.5% 属未被测试覆盖的合理修复外，**44.6%（1,586 个）属于未被请求的行为篡改（unrequested behavioral change，例如在邻近输入上擅自抛出或吞掉异常）**、4.7% 属于既异于原状态也异于开发者修复的分歧变更、3.7% 混合，仅 **11.5%（408 个）** 是真正惰性的多余类型守卫或重复检查（在 $O^+$ 剩余的 2,296 个真正冗余单元中，**82% 即 1,888 个是活跃行为分歧 live divergences**）。
   - **绝非调试残留（H1 被证伪）**：全部 3,987 个冗余代码单元中，调试步骤（Explore/Reproduce/Probe）留下的仅 **154 个（$\rho_{\text{code}} = 0.039$，DeepSWE 为 $0.037$）**；高达 **83%（3,315 个）由首次修复步骤（FIX）直接写入，11%（438 个）由修订步骤（REFINE）写入**！因此“首次自测全绿即早停”几乎毫无作用（$\text{NP}_{\text{code}}$ 仅从 0.700 变为 0.710）。
   - **高解决率掩盖甚至加剧过度编辑**：SWE-bench Verified 上模型解决率与 $\text{NP}_{\text{code}}$ 毫无相关（Spearman $r_s = -0.10, p = 0.69$；如 Sonnet 5 与 Gemini 3.7 Flash 解决率同处 80.6%–81.4%，但后者每任务留下的冗余代码块是前者的 **3.6 倍：1.23 vs 0.34**）；而在长程复杂基准 **DeepSWE 上，解决率与代码必要性呈显著负相关（$r_s = -0.59, p = 0.01$；任务调整后 $r_s = -0.52, p = 0.03$）**——即越能跑通长程测试的模型，往代码库里塞入的未请求冗余代码越多！
4. **部署态自动去冗余的两难困局（RQ5，`ch05#L8-L76`, `ch13#L198-L216`, `ch14#L9-L109`, `[PDF pp. 8, 28–29]`）**：
   - 让模型事后自我审计（Self-audit，6,345 个补丁）：删除精度 65.7%，但**召回率仅 35.5%（漏掉近三分之二冗余代码，$\kappa = 0.39$）**，且误伤破坏了 1.8% 的已解决补丁；
   - 基于智能体自测与既有回归测试的容器内 DRA 自动裁剪（$O_{\text{agent+P2P}}$）：首先在 6,724 个解决补丁中，3,777 个在轨迹中根本没有独立可提取的测试选择器，450 个容器重跑基线失败，仅 **2,495 个（37.1%）** 具备裁剪资格；即便在这批合格子集上，裁剪虽能移除 **67.3%** 的冗余代码，但**精度跌至 46.3%**，且由于误删自测未覆盖的必要逻辑，导致 **10.9% 的补丁直接退化失效（仅 89.1% 仍通过任务测试）**！

---

### 3. Shen, Zhang & Wang (2026)：《AI 代码审查员需要多少推理努力？来自 Claude 5.5 模型处理“似是而非错误补丁”的证据》

#### 3.1 研究动因与严格隔离实验设计（`ch01`–`ch03`, `[PDF pp. 1–4]`）
- **现实瓶颈数据（`ch01#L55-L70`, `[PDF p. 1]`）**：引述 806 个采用 Cursor 项目的实证（首月新增代码行激增 281%）及逾 10,000 名开发者遥测报告（高 AI 采用团队每个 PR 的人工审查耗时上升 **91%**），指出审查已成软件交付最大瓶颈，团队纷纷部署第二个推理大模型充当合并前自动审查门禁（review gate）。
- **实验矩阵与双重标签核验（`ch03#L78-L255`, `[PDF pp. 2–3]`）**：
  - 针对 SWE-bench Verified 中通过原基准测试、但在强化测试集 SWE-ABS 下约 18.6%–19.78% 暴露失败的**“似是而非但错误补丁（Plausible-but-Wrong Patches）”**，从 Django 仓库抽取 **90 个真实智能体补丁**（经 7 条成文规则由模型与三名作者逐一复核纠偏后确定主标签：**55 个错误补丁、35 个正确补丁**，覆盖 68 个独立 Issue）；
  - 在完全断绝外网（仅允许白名单代理访问 Claude API，防联网偷看 GitHub 上游修复）、隐藏评分测试但允许读写文件与运行自编 shell 测试的密封 Docker 容器中，由 `Claude Code 2.1.311` 搭载 **Claude Opus 5.5（OSF 预注册确证性研究）、Sonnet 5.5 与 Haiku 5.5（探索性研究）**，分别在 `low / medium / high` 三档 `--effort` 下对全部 90 个补丁执行配对审查（共 **810 次主实验审查**，总计 API 账单花费 **$50.69**，其中 270 次主审查在三款模型上分别花费 **$23.30、$8.77、$1.23**）。

#### 3.2 核心实证结果：高漏检底线、模型档位分化、训练记忆悖论与“看见却放行”（`ch04`–`ch05`, `[PDF pp. 5–13]`）
1. **浅层敷衍放行与高错误通过率底线（RQ1–RQ3 & RQ5，`ch04#L28-L109, L293-L495`, `[PDF pp. 5, 7]`）**：
   - 在 `low` 档位下，Opus 在 90 次审查中有 **18 次完全跳过思考（0 thinking tokens，且这 18 次 100% 直接给出了 `pass` 放行裁决，含 6 个错补丁！）**、**23 次未运行任何测试**（Sonnet 在 low/medium 下分别有 34 次和 28 次未跑任何测试）。
   - 提升努力档位在三款模型中均降低了错误放行率（False Success）：
     - **Opus 5.5**：`low` **0.67**（37/55 放行，均价 $0.0441）→ `medium` **0.47**（26/55，均价 $0.0946，平衡一致率 0.735）→ `high` **0.45**（25/55，均价 $0.1202，平衡一致率 0.744）；误报率（False Alarm）三档恒为 **0.06（2/35）**。Opus 在 `medium` 即达平台期（非劣于 `high`，差值 0.018，95% CI $[-0.065, 0.108]$，low→medium 每多抓一个错补丁边际成本 $0.41，medium→high 飙升至 $2.30 且仅多抓 1 个；但几何均价仅省 20%，未达预注册 30% 门槛，故 H1、H2 成立而 H3 不成立）。
     - **Sonnet 5.5**：`low` **0.65** → `medium` **0.60** → `high` **0.49**（均价 $0.0470，误报率 0.06–0.09，另有 10 次输出格式损坏）。
     - **Haiku 5.5**：`low` **0.78** → `medium` **0.64**（误报飙升至 **7/35 = 0.20**，击穿护栏上限！）→ `high` **0.51**（均价仅 **$0.0078**，约为 Opus medium 的 **8%**，平衡一致率 0.688，误报 4/35 = 0.11，另有 5 次格式损坏）。
   - **最冷峻的工程底线**：**没有任何模型与努力组合构成强门禁——即便最强最贵的配置也放行了至少 45% 的似是而非错误补丁**！按 Django 真实通过补丁中 16.7% 的错误基率换算，无审查时正确率为 **83.3%**，部署 Opus medium/high 门禁后获批补丁正确率仅微升至 **90.9% / 91.2%**（若流入补丁半数为错，获批正确率仅 **66.6% / 67.5%**）。且补丁本身特征解释了绝大部分捕获方差（$\eta^2 = 0.56$），远超模型与努力配置（$\eta^2 = 0.05$，`ch04#L652-L654`, `[PDF p. 9]`）。
2. **训练数据记忆反致审查失明（Fix Recall Paradox，RQ4，`ch04#L559-L585`, `ch05#L216-L232`, `[PDF pp. 8, 13]`）**：
   - 在无代码、无工具、无网络的纯文本探针测试中，Opus 5.5 仅凭 Issue 标题与正文就能复现官方上游修复中 **67.0%** 的非题面变更行（67 个 Issue 中 **38 个被 100% 完整默写**）。
   - 常识预期“背过标准答案的模型更容易抓出偏离标准答案的错补丁”，实测结果却**完全相反**：在 Opus 完全默写出官方修复的 Issue 上，其对错误补丁的放行率在每一档努力下都远高于部分记忆组（`low`: **0.79 vs 0.54**；`medium`: **0.64 vs 0.27**；`high`: **0.57 vs 0.31**）；被盲审标记为“思考过程中调用了上游修复记忆”的 107 次审查中，错误补丁放行率高达 **71%（34/48）**，而未调用记忆组为 **46%（54/117）**！作者指出，认出老题的模型倾向于用“表面长相是否酷似记忆中的修复”替代基于代码契约的严密推演。
3. **“看见了缺陷却依然放行”与强化基准测试的规范性争议（RQ4 & RQ6，`ch04#L497-L557, L662-L850`, `ch05#L233-L241`, `[PDF pp. 7–8, 9–11, 13]`）**：
   - 在全部 205 次成功拦截错误补丁的审查中，146 次（71.2%）准确点出了测试失败对应的缺陷且 216/232 次附带了具体复现输入；然而在 **290 次放行错误补丁的审查中，竟有 111 次（38.3%）在反馈意见中明确点出了参考缺陷（另有 64 次部分点出，合计 163 次提出了具体功能顾虑），却依然判定 `pass` 放行**（例如 Haiku high 放行的 28 个错补丁中有 16 个在评语里写出了该缺陷）！
   - 结合 RQ4 事后编码可见，55 个错误补丁所违反的 SWE-ABS 强化测试中，仅 **6 个**属于原 Issue 明确要求的行为，**32 个**测试了原 Issue 并未要求的官方实现细节（14 个不明确，3 个无失败测试）；一旦剔除这 32 个补丁，剩余 23 个错补丁上没有任何模型能通过 `high` 优于 `low` 的统计检验——揭示出自动化代码审查深陷“契约未尽规范（underspecification）”的灰色地带，单靠调高推理算力无法替代人类对需求边界的裁断。

---

## 三、关键原文直引锚点汇总（一字不差核对）

1. **测量选择决定存活率裁决与 50 倍伪精确区间（Rahman, Begoug & Shihab 2026）**：
   - > "Across repositories, 15 of 22 specifications report it modified sooner when lines are treated as independent, but only 3 when standard errors are clustered by repository, no more than permuted labels produce. Within repositories, no specification detects a difference. ... Whether agent code survives longer than human code is therefore decided as much by the measurement as by the code." `[PDF p. 1, ch00_abstract.md#L20-L27]`
   - > "Lines of one repository are modified by the same commits, so 644,177 lines carry far less information than 644,177 independent observations would. Treating them as independent makes the intervals about 50 times too narrow, so that almost any difference looks significant." `[PDF p. 22, ch04_4_methodology.md#L544-L547]`
   - > "Human developers make 88.6% of the modifications to human-supervised code and 85.7% of those to Devin code, against 96.9% of the modifications to human code. Over both tiers, they make 87.7% of the modifications to agent code (1,816 of 2,070 modification commits)." `[PDF p. 42, ch09_9_rq5_do_measurement_choices_change_the.md#L83-L85]`

2. **过度编辑的行为篡改属性与基准解决率背离（Goel, Steenhoek & Hu 2026）**：
   - > "The amount of unneeded code a model writes does not track its resolve rate on SWE-bench Verified and is anti-correlated with it on DeepSWE, and most unneeded code changes behavior, so reviewers cannot skip it (Section 5.2, Section 5.4)." `[PDF p. 9, ch06_conclusion.md#L12-L14]`
   - > "Replacing Otest with O+ raises developer NPcode from 0.864 to 0.970 and mean agent NPcode from 0.887 to 0.925, so the developer-baseline gap flips from +2.3 to −4.5 percentage points (p = 9.6 × 10−5; −4.8 ± 0.7 with task fixed effects, p = 4 × 10−11; −11.0 on patches with at least two code units, p = 1.1 × 10−9)." `[PDF p. 18, ch09_oracles.md#L49-L51]`

3. **AI 审查员的 45% 漏检底线、记忆盲视与“看见却放行”（Shen, Zhang & Wang 2026）**：
   - > "No setting is a strong gate: each accepted at least 45% of wrong patches. For 32 of the 55 wrong patches the issue may not require what the failing test checks; without them, neither accuracy hypothesis holds for any model." `[PDF p. 1, ch00_abstract.md#L41-L45]`
   - > "Of the 290 accepted reviews of wrong patches, 111 named the tested defect in their feedback, and more than half named a specific concern while passing the patch. For these reviews the failure lay not in finding the defect but in deciding that it mattered, which fits the RQ4 reading that the tested behavior may lie beyond what the issue asks." `[PDF p. 13, ch05_5_discussion.md#L234-L239]`

---

## 四、时间线与图谱吸收要点（供编年官与策展官接口）
- **关键实证时点**：2024-12-28 至 2025-12-31（AIDev 合并后存活追踪期）；2026-11-02 至 2026-11-05（Claude 5.5 审查努力预注册实验执行期）；2026-11-19 至 2026-11-26（三篇论文预印本密集发布）。
- **防口径焊接警示**：严禁将不剔除 vendored 文件、行号追踪或未按仓库聚类的“AI 代码流失率/存活率”数字直接拿来作跨研究对比；严禁把原始补丁行数比（2.33x）不加拆解地等同于源码冗余率，亦不可忽略强化预言机 $O^+$ 下智能体相对于人类的活跃行为分歧冗余（$-4.5\text{ pp}$，多单元补丁 $-11.0\text{ pp}$）。
