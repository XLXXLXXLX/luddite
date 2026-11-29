---
id: CLM-liu-2026-copilot-or-culprit-ai-oss-bug-reporting-burden
type: claim
scholar: SCH-shihab-emad
work_title: "Copilot or Culprit? How AI Is Changing Open-Source Bug Reporting and Maintenance"
publication_year: 2026
source_tier: A
local_source_path: "sources/articles/liu_2026_copilot_or_culprit_ai_oss_bug_reporting/ch05_how_does_ai_influence_the_handling_of_bu.md#L117-L533"
original_pages: "pp. 1–14, 16–18 (PDF pp. 1–14, 16–18)"
targets_cards:
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
  - CON-vibe-coding-and-agentic-verification-tax
debate: DEB-software-engineering-labor-process-and-ai-coding
perspectives:
  - quantitative-cliometric
  - weberian-institutional
  - marxist-labor-process
supports:
  - CLM-doctorow-2025-reverse-centaur-and-accountability-sink
  - CLM-fu-dhuri-pelechano-2026-ax-context-health-rules-firewall-and-handover
rebuts: []
qualifies:
  - CLM-acemoglu-johnson-2024-endogenous-direction-ai-choice
---

## 核心论断命题（Thesis）
生成式 AI 对开源软件缺陷报告与维护生态的冲击并非单一的“垃圾泛滥”或“全面提效”，而是呈现出严峻的**结构性双轨分化与核验外部性转移**：2024 年至 2026 年第三季度，开源项目中 AI 介入的缺陷报告占比从 **0.7% 激增至 8.3%（2026 年 9 月达 11.1%）**；尽管 AI 显著提升了报告的表面信息完整度与篇幅，但其经维护者确认的总体有效率并未超越普通报告——其中，脱离真实运行场景的 **AI 主动扫库报告（`AI-discovered`）** 有效率显著偏低（$-10.92\text{ pp}$）且逾六成陷入无人理睬的悬置状态；而源于真实使用故障的 **AI 辅助报告（`AI-assisted`）** 虽能触发更深的技术调查，却因 AI 频繁生成失真的复现脚本（被拒率 **23.53% vs 5.14%，OR = 8.16**）与错误技术归因（即便在确认有效的真实漏洞报告中仍有 **32.65% 的技术论断与 33.76% 的拟议修复被拒**），迫使开源维护者付出显著更高的追问与核验劳动（每份报告增加 **+0.46 次维护动作**），直至提交端强制落实“最小可复现用例、先期人工核验、人类具名担责到底”的制度约束，方能将 AI 发现转化为高可信贡献。

## 论证链条与经验依据（Reasoning & Evidence）
1. **101 个开源项目、120,918 份缺陷报告的跨期追踪与双模型人工仲裁编码（`ch00#L42-L103`, `ch02#L210-L262`, `ch03#L47-L167`, `[PDF pp. 1, 4–6]`）**：针对 `curl`（2026 年 1 月因确认漏洞率跌破 5% 关停赏金，4 月回升至 16%，10 月面临“高数量、高质量”验证承压）、Log4j、HackerOne 与 Google 的现实争议，作者抽取 C/C++/Python/Java/JS/TS/Go/Rust 八大语言 100 个高星活跃仓库并纳入 Linux 内核（共 101 个项目），全量分析 **2024-01-01 至 2026-09-30 期间 120,918 份缺陷报告与 503,596 条评论**，通过 GLM 5.3 与 DeepSeek-V4.1-Flash-1017 独立标注并由三名软件工程研究者人工裁决全部分歧，在 550 个“项目×季度”层内配对推断。共检出 **3,000 份 AI 介入报告**（`AI-assisted` 2,508 份占 83.6%，70.06% 源于实际运行；`AI-discovered` 396 份，**51.52% 源于源码审查**，从 2025 年 23 份猛增至 2026 年前 9 个月 372 份；`suspected` 96 份）。
2. **“高完整度假象”与有效率回归检验（`ch04#L115-L390`, `ch05#L40-L83`, `ch09#L46-L167`, `[PDF pp. 7–9, 16]`）**：
   - AI 介入报告的高信息完整度比例显著高于普通报告（**50.70% vs 33.77%**，项目-季度调整差 $+8.72\text{ pp}, q < 0.001$，中位长度 2,573 vs 1,636 字符），且已决子集中的有效率每季度提升 $+4.89\text{ pp}$（高完整度每季度提升 $+5.41\text{ pp}$）；
   - 然而，未决悬置比例同步从 2024 年的 **43.15% 膨胀至 2026 年的 52.19%**，全口径下 AI 报告的确认有效率与普通报告毫无显著差异（调整差 $-0.37\text{ pp}, q \ge 0.44$），**`AI-discovered` 报告的有效率更显著低于同期同项目基线 $-10.92\text{ pp}$（25.51% vs 29.24%，$q = 0.033$，高达 62.37% 未决）**，且被拒时更常包含幻觉式的错误技术论断（`AI-discovered` $+14.44\text{ pp}$，如将硬编码 GitHub 常量误报为远程 SSRF 漏洞）；
   - 对 68,773 份已决报告的 Firth 逻辑回归证明：仅当 AI 用于**辅助复现与测试（$\text{OR} = 2.25$ [1.16, 4.38], $q = 0.026$）**和**问题诊断（$\text{OR} = 1.42$ [1.07, 1.87], $q = 0.024$）**时才显著提高有效率，**纯用 AI 代写润色报告文本（Report Writing, $\text{OR} = 1.05, q = 0.786$）毫无贡献**。
3. **维护者核验税的精细拆解与生成材料高驳回率（`ch05#L134-L533`, `ch09#L168-L201`, `[PDF pp. 9–11, 16]`）**：
   - **`AI-assisted` 报告拉长结案并加重盘问**：30/90 天关闭率显著降低 $-3.43 / -3.27\text{ pp}$，30 天内每份报告触发维护者动作显著多出 **$+0.46$ 次**（$q = 0.018$：实质验证 $+0.24$，初步分拣 $+0.11$），其中**向提交者索要补充信息（Information Requests）反常增加 $+0.10$ 次**，因为维护者必须反复追问才能将真实报错现场与 AI 脑补假说剥离开来；而缺乏人类跟进者的 `AI-discovered` 报告维护动作骤减 **$-0.93$ 次/份**（90 天内关闭的 160 份中有 71 份零评论直接关单）；
   - **76,028 件技术材料评估**：明确由 AI 生成的复现脚本被拒率高达 **23.53%**（其他为 5.14%，$\text{OR} = 8.16$ [3.15, 18.86], $q < 0.001$），技术论断被拒率 **59.46%**（$\text{OR} = 1.57, q = 0.034$），拟议修复采纳率更低（16.87% vs 20.73%，$\text{OR} = 0.49$）；**即便在已获维护者确认有效的真实漏洞报告内部，仍有 32.65% 的技术论断和 33.76% 的拟议修复被驳回或修正**；
   - **维护者防御性用 AI 与三原则干预验证（`ch05#L460-L533`, `ch06#L60-L82`, `ch07#L88-L107`, `[PDF pp. 11–13]`）**：维护者回复中 AI 介入率从 2024 年 0.07% 升至 2026 年 **3.40%**（主要在回复 `AI-assisted` 报告的验证阶段显著上升 $+1.58\text{ pp}$）；作者团队亲自按“可复现性、先期人工验证 API 契约、披露 AI 并由人类具名负责跟进”提交 53 份 AI 模糊测试发现报告，总体确认有效率跃升至 **69.81%（已决报告中达 94.87%）**。

## 原文直引（Verbatim Quote）
> "Paradoxically, this completeness coincides with significantly more Information Requests (+0.10, q = 0.018). To mitigate the potential flaws of AI-generated content (Section 6.3), maintainers must ask follow-up questions to disentangle actual observations from AI hypotheses. Ultimately, while AI-assisted reports trigger deep technical validation, they still require extra effort to filter out generated noise." `[PDF p. 10, ch05_how_does_ai_influence_the_handling_of_bu.md#L217-L223]`

> "Even though AI agents generate well-structured defect hypotheses, their lack of real-world user impact or an active reporter to provide operational context gives maintainers minimal incentive to begin validation, leaving many of these automated findings practically ignored." `[PDF p. 10, ch05_how_does_ai_influence_the_handling_of_bu.md#L235-L239]`

> "Indeed, even within maintainer-confirmed valid reports, 32.65% of technical claims and 33.76% of proposed fixes are ultimately rejected, detailed in Appendix C. This indicates that while AI effectively flags genuine defects, its detailed artifacts often require substantial human correction." `[PDF p. 10, ch05_how_does_ai_influence_the_handling_of_bu.md#L246-L250]`

> "Among reproducers, 23.53% of AI-generated materials are rejected, compared with 5.14% of other materials (OR = 8.16, q < 0.001). In addition, AI-generated technical claims are also challenged more frequently, and proposed fixes are less often used by maintainers." `[PDF p. 10, ch05_how_does_ai_influence_the_handling_of_bu.md#L263-L268]`

## 语境说明与局限提示
本研究为 `CAS-2024-2026-open-source-ai-slop-revolt-and-policies` 提供了迄今最大规模（逾 12 万份 Issue）的纵向定量面板证据，同时修正了“AI 报告全系纯垃圾”的早期单面印象：它证明 AI 充当人类开发者的“复现与诊断副驾驶（Copilot）”并配以人类具名问责（Accountability）时确有高价值（53 份干预样本已决有效率 94.87%），而把未经验证的静态源码猜测或润色长文直接倾倒给开源社区时则沦为消耗公共维护资源的“罪魁祸首（Culprit）”。局限提示：（1）语料库依赖公开 Issue 文本中的显式披露、工具痕迹或维护者指认来识别 AI 介入（2.5% 检出率），那些在本地私下使用 ChatGPT/Claude 润色却抹除痕迹的隐性报告混入了“Other”基线，可能使组间真实差异偏保守；（2）明确标明 AI 生成的底层技术材料子样本较小（265 件：34 个复现器、148 条论断、83 个修复）；（3）作者自提交的 53 份高通过率样本全部来自系统化的模糊测试（fuzzing）结合专业安全团队内部人工预审，代表了高技能专家工作流上限，不能直接等同于普通社区用户的日常报告水平。
