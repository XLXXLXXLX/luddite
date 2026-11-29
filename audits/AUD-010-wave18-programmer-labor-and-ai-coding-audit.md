# AUD-010 · Wave 18 程序员劳动过程与 AI 编码转型对勘审计

| 严重级别 | 缺陷数 | 涉及文件数 | 替换片段数 |
| :--- | ---: | ---: | ---: |
| P0 | 10 | 10 | 34 |
| P1 | 4 | 4 | 6 |

## P0

### 1. Rajpal 立场稿被写成 26 人访谈研究

sources/articles/rajpal_2026_from_producing_to_validating_ai_deskilling/ch00_abstract.md 第 29–30、102–106 行：单作者工作坊立场稿援引正在进行的访谈，完整研究稿仍在准备中。未报告 26 人或跨国程序员样本。

**glossary/CONCEPT_GENEALOGY_INDEX.md，第 196 行**

Target

~~~~text
**2026 全球自由职业与离岸软件外包 AI 转型（Rajpal et al., 2026-08 `A级`）**：对 26 名跨国软件自由职业者访谈证实，生成式 AI 将外包程序员从“生产代码”推向“替客户与黑箱模型做验证兜底”，伴随费率压缩、客户不切实际交期预期与基础手写调试能力萎缩
~~~~

Replacement

~~~~text
**自由职业中的生产与验证（Nakul Rajpal，2026-08，工作坊立场稿）**：作者援引一项仍在进行的自由职业者访谈，提出客户可能将常规生产交给生成式 AI、再雇人校验和修正，并讨论其对费率与技能积累的潜在影响
~~~~

### 2. Schutz 实验的对照条件和行为指标写错

sources/articles/schutz_2026_vibe_paradox_eeg_vibe_coding/ch00_pages_1-12.md 第 659–698、811–816、979–983 行：对照条件使用非智能体 AI；76% 和 32% 是从模型输出转向代码的比例。

**glossary/CONCEPT_GENEALOGY_INDEX.md，第 197 行**

Target

~~~~text
Vibe Coding 令内在兴趣塌陷（`-0.04` vs 手写 `+0.38`）却因上下文监控使客观脑力负荷反升（`0.94` vs `0.67`）、代码精读时间由 `76%` 跌至 `32%`
~~~~

Replacement

~~~~text
自有项目中智能体条件的前额叶趋近动机指标接近中性（`-0.04`，非智能体 AI 条件为 `+0.38`），认知负荷指标较高（`0.94` 对 `0.67`）；从 AI 输出转向代码的比例为 `32%`，非智能体 AI 条件为 `76%`
~~~~

### 3. METR 将仓库平均规模写成逐库下限

sources/articles/becker_metr_2025_early_2025_ai_oss_productivity/ch01_methodology.md 第 38–39 行报告仓库平均约 110 万行，ch07_factor_analysis.md 第 208–210 行亦以平均规模描述。

**cards/concepts/CON-vibe-coding-and-agentic-verification-tax.md，第 56 行**

Target

~~~~text
14 个仓库均 **`>110 万行`** 代码
~~~~

Replacement

~~~~text
14 个仓库平均约 **`110 万行`** 代码
~~~~

### 4. Willison 与 k10s 的改写被标为逐字引文

sources/web-archive/programmer-blogs-twitter-hn-2026/willison-2026-agentic-engineering-cheap-code-and-slop-prs.md 第 27、31 行和 k10s-2026-05-vibe-coding-wreckage-and-hn.md 第 19 行给出不同措辞。

**historiography/claims/CLM-willison-ronacher-karpathy-2025-2026-agentic-loop-and-review-deviance.md，第 40 行**

Target

~~~~text
> "Vibe coding on software meant for other people to use is grossly irresponsible. ... Humans have professional reputations; Claude Code does not." `[Simon Willison, 2026-05-06, archived in willison-2026-agentic-engineering-cheap-code-and-slop-prs.md]`
~~~~

Replacement

~~~~text
> "If you’re building software for other people, vibe coding is grossly irresponsible" […] "Claude Code does not have a professional reputation!" `[Simon Willison, 2026-05-06, willison-2026-agentic-engineering-cheap-code-and-slop-prs.md#L27, #L31]`
~~~~

**historiography/claims/CLM-willison-ronacher-karpathy-2025-2026-agentic-loop-and-review-deviance.md，第 42 行**

Target

~~~~text
> "AI writes features, not architecture; the longer you drive without constraints, the uglier the wreckage." `[k10s devlog summary, 2026-05-09, archived in k10s-2026-05-vibe-coding-wreckage-and-hn.md]`
~~~~

Replacement

~~~~text
> "AI writes features, not architecture. The longer you let it drive without constraints, the worse the wreckage gets." `[k10s devlog, 2026-05-09, k10s-2026-05-vibe-coding-wreckage-and-hn.md#L19]`
~~~~

### 5. 未检出就业缺口被扩写为资深工程师显著获益

sources/web-archive/labor-sociology-tech-workers-2026/stanford_del_2025_2026_canaries_in_the_coal_mine.md 第 43–44 行报告 31 岁以上群体未出现可比缺口。harvard_mit_2025_2026_seniority_biased_tech_change.md 第 38 行报告总技术在岗人数和离职未见显著变化。

**historiography/claims/CLM-brynjolfsson-raymond-2026-canaries-and-copilot-iv-junior-hiring-drop.md，第 19 行**

Target

~~~~text
，而 31 岁以上资深工程师就业稳健甚至因增强互补而显著获益
~~~~

Replacement

~~~~text
；ADP 样本中，31 岁以上劳动者未出现可比缺口，采购周期研究亦未检出技术人员总数或离职的显著变化
~~~~

### 6. curl 批次报告的范围和有效性被写错

cards/cases/CAS-2024-2026-open-source-ai-slop-revolt-and-policies.md 第 62–65 行汇总维护者日志。该批有 45 份声称安全漏洞的报告和另附的 23 份普通 Bug；45 份中 41 份指向真实代码问题。

**glossary/CONCEPT_GENEALOGY_INDEX.md，第 199 行**

Target

~~~~text
2026-11 仍遭 70+ 垃圾轰炸
~~~~

Replacement

~~~~text
2026-11 维护日志复盘一批 45 份声称是安全漏洞的报告，其中 5 份确认为安全漏洞、36 份指向普通缺陷
~~~~

### 7. Greenbaum 引文起始行偏移

sources/monographs/greenbaum_2004_windows_on_the_workplace/ch01_pages_26-50.md 第 49 行出现该引文开头。

**historiography/claims/CLM-greenbaum-2004-office-reengineering-and-intensified-flexibility.md，第 38 行**

Target

~~~~text
ch01_pages_26-50.md#L50-L57
~~~~

Replacement

~~~~text
ch01_pages_26-50.md#L49-L57
~~~~

### 8. Peng 耗时降幅被写成速度增幅

sources/articles/peng_2023_github_copilot_developer_productivity/ch00_pages_1-19.md 第 133–137 行，以完赛时间为结果变量，55.8% 为耗时缩短比例。

**glossary/CONCEPT_GENEALOGY_INDEX.md，第 197 行**

Target

~~~~text
测得 `+55.8%` 提速
~~~~

Replacement

~~~~text
测得完赛者平均耗时缩短 `55.8%`
~~~~

**cards/concepts/CON-vibe-coding-and-agentic-verification-tax.md，第 46 行**

Target

~~~~text
以沙盒 `+55.8%` 提速奠定新手技能压缩论
~~~~

Replacement

~~~~text
在沙盒中测得完赛者平均耗时缩短 `55.8%`，并探索了按工作经验划分的差异
~~~~

### 9. 逐字引文改写了原文所有格

Schutz 归档 ch00_pages_1-12.md 第 659–666、695–698、811–816、1167–1171 行，Yu 与 Moon 归档 ch00_pages_1-16.md 第 577–578、865–868 行，以及 Rajpal 归档 ch04_4_case_study_from_translation_post-editi.md 第 33–43 行。逐字引用保留所引文本的撇号。

**historiography/claims/CLM-schutz-2026-vibe-paradox-eeg-cognitive-load-and-disengagement.md，第 34 行**

Target

~~~~text
> "With the agent, participants' AW stayed near neutral on both project types (own projects: M = −0.04; legacy codebase: M = 0.17) and across every activity (see Fig. 3a). Strong asymmetries in either direction were rare with the agent (5% of windows, compared with 21% with non-agentic AI), which indicates that participants were largely motivationally indifferent to the outcomes when working with the agent, regardless of project type. ... With the agent, participants' cognitive load was higher than with non-agentic AI on both project types (own projects: M = 0.94 vs. 0.67; legacy codebase: M = 0.49 vs. 0.25; see Fig. 3b)." `[PDF p. 6, ch00_pages_1-12.md#L659-L666, #L695-L698]`
~~~~

Replacement

~~~~text
> "With the agent, participants’ AW stayed near neutral on both project types (own projects: M = −0.04; legacy codebase: M = 0.17) and across every activity (see Fig. 3a). Strong asymmetries in either direction were rare with the agent (5% of windows, compared with 21% with non-agentic AI), which indicates that participants were largely motivationally indifferent to the outcomes when working with the agent, regardless of project type. ... With the agent, participants’ cognitive load was higher than with non-agentic AI on both project types (own projects: M = 0.94 vs. 0.67; legacy codebase: M = 0.49 vs. 0.25; see Fig. 3b)." `[PDF p. 6, ch00_pages_1-12.md#L659-L666, #L695-L698]`
~~~~

**historiography/claims/CLM-schutz-2026-vibe-paradox-eeg-cognitive-load-and-disengagement.md，第 36 行**

Target

~~~~text
participants'
~~~~

Replacement

~~~~text
participants’
~~~~

**historiography/claims/CLM-schutz-2026-vibe-paradox-eeg-cognitive-load-and-disengagement.md，第 38 行**

Target

~~~~text
developers'
~~~~

Replacement

~~~~text
developers’
~~~~

**historiography/claims/CLM-yu-moon-2026-junior-to-senior-pathway-erosion-in-se.md，第 37 行**

Target

~~~~text
I don't think there's anything.
~~~~

Replacement

~~~~text
I don’t think there’s anything.
~~~~

**historiography/claims/CLM-yu-moon-2026-junior-to-senior-pathway-erosion-in-se.md，第 41 行**

Target

~~~~text
won't
~~~~

Replacement

~~~~text
won’t
~~~~

**historiography/claims/CLM-rajpal-2026-producing-to-validating-freelancer-deskilling.md，第 34 行**

Target

~~~~text
post-editor's
~~~~

Replacement

~~~~text
post-editor’s
~~~~

### 10. 2.2 关系边引用未落盘节点

写入前复查未见 CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing、DEB-software-engineering-labor-process-and-ai-coding、ORG-tech-worker-coalition-and-unions。下列替换移除未解析的依据引用或目标行。空 Replacement 表示删除该行。

**cards/concepts/CON-software-routinization-and-structured-programming.md，第 31 行**

Target

~~~~text
`DEB-software-engineering-labor-process-and-ai-coding`, 
~~~~

Replacement

~~~~text

~~~~

**cards/concepts/CON-software-routinization-and-structured-programming.md，第 32 行**

Target

~~~~text
`DEB-software-engineering-labor-process-and-ai-coding`, 
~~~~

Replacement

~~~~text

~~~~

**cards/concepts/CON-software-routinization-and-structured-programming.md，第 33 行**

Target

~~~~text
`DEB-software-engineering-labor-process-and-ai-coding`, 
~~~~

Replacement

~~~~text

~~~~

**cards/concepts/CON-software-routinization-and-structured-programming.md，第 34 行**

Target

~~~~text
`DEB-software-engineering-labor-process-and-ai-coding`, 
~~~~

Replacement

~~~~text

~~~~

**cards/concepts/CON-software-routinization-and-structured-programming.md，第 35 行**

Target

~~~~text
`DEB-software-engineering-labor-process-and-ai-coding`, 
~~~~

Replacement

~~~~text

~~~~

**cards/concepts/CON-software-routinization-and-structured-programming.md，第 36 行**

Target

~~~~text
`DEB-software-engineering-labor-process-and-ai-coding`, 
~~~~

Replacement

~~~~text

~~~~

**cards/concepts/CON-software-routinization-and-structured-programming.md，第 37 行**

Target

~~~~text
| `ORG-tech-worker-coalition-and-unions` | `dialectical-countermovement` | 1970s 反工会伪专业主义 → 1998–2026 建会 | 早期管理层借“伪专业主义”与FLSA豁免切分瓦解美国DP工会，后在永久临时工、外包贬值与AI监控冲击下催生WashTech、TWC与CWA科技工会 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-kraft-1977-systems-analyst-coder-fragmentation-and-professionalism`, `CLM-greenbaum-2004-office-reengineering-and-intensified-flexibility` |
~~~~

Replacement

~~~~text

~~~~

**cards/concepts/CON-vibe-coding-and-agentic-verification-tax.md，第 35 行**

Target

~~~~text
`DEB-software-engineering-labor-process-and-ai-coding`, 
~~~~

Replacement

~~~~text

~~~~

**cards/concepts/CON-vibe-coding-and-agentic-verification-tax.md，第 36 行**

Target

~~~~text
`DEB-software-engineering-labor-process-and-ai-coding`, 
~~~~

Replacement

~~~~text

~~~~

**cards/concepts/CON-vibe-coding-and-agentic-verification-tax.md，第 37 行**

Target

~~~~text
`DEB-software-engineering-labor-process-and-ai-coding`, 
~~~~

Replacement

~~~~text

~~~~

**cards/concepts/CON-vibe-coding-and-agentic-verification-tax.md，第 38 行**

Target

~~~~text
| `CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing` | `organizational-amplification` | 2025–2026 大厂强制令与刷榜 | 高管强推Token排行榜与AI使用考核放大过度编辑与大批量未审PR，导致审查队列积压、线上宕机与生产力剧场 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-forsgren-2018-dora-four-keys-batch-size-and-generative-culture`, `CLM-fu-dhuri-pelechano-2026-ax-context-health-rules-firewall-and-handover` |
~~~~

Replacement

~~~~text

~~~~

**cards/concepts/CON-vibe-coding-and-agentic-verification-tax.md，第 39 行**

Target

~~~~text
`DEB-software-engineering-labor-process-and-ai-coding`, 
~~~~

Replacement

~~~~text

~~~~

**cards/concepts/CON-vibe-coding-and-agentic-verification-tax.md，第 40 行**

Target

~~~~text
`DEB-software-engineering-labor-process-and-ai-coding`, 
~~~~

Replacement

~~~~text

~~~~

**cards/concepts/CON-vibe-coding-and-agentic-verification-tax.md，第 41 行**

Target

~~~~text
`DEB-software-engineering-labor-process-and-ai-coding`, 
~~~~

Replacement

~~~~text

~~~~

**cards/cases/CAS-2024-2026-open-source-ai-slop-revolt-and-policies.md，第 34 行**

Target

~~~~text
`DEB-software-engineering-labor-process-and-ai-coding`, 
~~~~

Replacement

~~~~text

~~~~

**cards/cases/CAS-2024-2026-open-source-ai-slop-revolt-and-policies.md，第 35 行**

Target

~~~~text
`DEB-software-engineering-labor-process-and-ai-coding`, 
~~~~

Replacement

~~~~text

~~~~

**cards/cases/CAS-2024-2026-open-source-ai-slop-revolt-and-policies.md，第 36 行**

Target

~~~~text
| `CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing` | `external-internal-mirror` | 2025–2026 公地门禁 vs 大厂内卷 | 与企业内部强推AI冲榜酿成审查拥堵互为镜像，开源核心维护者凭借无雇主强制约束的项目自治权率先确立人类担责硬边界 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-oss-policies-2024-2026-gentoo-zig-kernel-ghostty-dco-and-curl`, `CLM-willison-ronacher-karpathy-2025-2026-agentic-loop-and-review-deviance` |
~~~~

Replacement

~~~~text

~~~~

**cards/cases/CAS-2024-2026-open-source-ai-slop-revolt-and-policies.md，第 38 行**

Target

~~~~text
`DEB-software-engineering-labor-process-and-ai-coding`, 
~~~~

Replacement

~~~~text

~~~~

## P1

### 1. 招聘流量和就业存量的比较缺少共同基准

CLM 同行已注明两项研究分别采用在岗存量和新招流量。两估计来自不同人群、研究设计和参照组，数值差不能解释为流量相对存量的普遍降幅。

**historiography/claims/CLM-brynjolfsson-raymond-2026-canaries-and-copilot-iv-junior-hiring-drop.md，第 38 行**

Target

~~~~text
（流量降幅在算术上大于存量降幅）
~~~~

Replacement

~~~~text
（采用不同样本、估计量和参照组）
~~~~

### 2. 跨实验比较写成任务复杂度与熟悉度的识别结果

Peng 的独立服务器任务和 METR 的成熟仓库实验各自在样本内随机分配工具使用条件。跨实验差异还包含开发者资历和工具，见 L2 编年第 26 行。

**data/DATA-01-luddism-wages-and-automation-series.md，第 361 行**

Target

~~~~text
两者共同标定任务复杂度与代码库熟悉度对 AI 净效应的反转边界
~~~~

Replacement

~~~~text
两项实验分别估计各自条件下的耗时差异；跨实验差异同时涉及任务、开发者、工具与代码库环境
~~~~

### 3. 把问卷责任态度写成实际事故追责

sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch15_c_step_3_notions_of_collaboration_detail.md 的 R01 为规范态度题，90% 与 94% 分别以该题 162 名用户和 67 名非用户为分母。

**cards/concepts/CON-vibe-coding-and-agentic-verification-tax.md，第 39 行**

Target

~~~~text
无权拒用却背负90%+终极事故追责的“逆向半人马”困境
~~~~

Replacement

~~~~text
开发者对智能体缺陷责任的规范态度：R01 中，90% 的用户组作答者（162 人）与 94% 的非用户组作答者（67 人）认同开发者应承担同等责任
~~~~

**data/DATA-01-luddism-wages-and-automation-series.md，第 362 行**

Target

~~~~text
**`90%` 用户与 `94%` 非用户认同开发者对智能体缺陷负同等全责**
~~~~

Replacement

~~~~text
**R01 作答者中，用户组（162 人）有 `90%`、非用户组（67 人）有 `94%` 认同开发者对智能体缺陷负同等责任**
~~~~

### 4. 工作坊立场稿的证据分级越界

sources/articles/rajpal_2026_from_producing_to_validating_ai_deskilling/ch00_abstract.md 第 29–30、102–106 行。归档记录为提交至工作坊的立场稿，尚无同行评议发表依据。

**historiography/claims/CLM-rajpal-2026-producing-to-validating-freelancer-deskilling.md，第 7 行**

Target

~~~~text
source_tier: A
~~~~

Replacement

~~~~text
source_tier: B
~~~~

**data/DATA-01-luddism-wages-and-automation-series.md，第 362 行**

Target

~~~~text
`A级` 预印本群
~~~~

Replacement

~~~~text
研究预印本；Rajpal 为 `B级` 工作坊立场稿
~~~~
