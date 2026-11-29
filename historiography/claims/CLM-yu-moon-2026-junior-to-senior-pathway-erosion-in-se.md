---
id: CLM-yu-moon-2026-junior-to-senior-pathway-erosion-in-se
type: claim
scholar: SCH-prechelt-lutz
work_title: "Who Will Become the Next Senior? How Generative AI Erodes the Development Pathway in Software Engineering (Sumin Yu & Taesup Moon)"
publication_year: 2026
source_tier: A
perspectives: ["ethnographic-micro", "marxist-labor-process", "weberian-institutional"]
local_source_path: "sources/articles/yu_moon_2026_who_will_become_next_senior_genai_pathway/ch00_pages_1-16.md#L13-L1158"
original_pages: "pp. 1–11 [PDF pp. 1–11] (arXiv:2607.17067v3, 2026-07 / v3 2026-08-25)"
targets_cards: ["CON-vibe-coding-and-agentic-verification-tax", "EVT-2025-2026-agentic-coding-transition-and-junior-squeeze", "CON-deskilling-labor-process"]
debate: DEB-software-engineering-labor-process-and-ai-coding
supports: ["CLM-rajpal-2026-producing-to-validating-freelancer-deskilling", "CLM-braverman-1974-separation-of-conception-and-execution"]
rebuts: []
qualifies: ["CLM-peng-2023-copilot-rct-sandbox-speedup-and-heterogeneity", "CLM-brynjolfsson-2024-genai-skill-compression-novice-gains", "CLM-zuboff-1988-automate-vs-informate-duality"]
---

## 核心论断命题（Thesis）
Sumin Yu 与 Taesup Moon（2026）基于韩国高密度生成式 AI 采纳情境下对 **$N = 14$** 名准入职初级开发者（`J1–J8`）与资深软件工程师（`S1–S6`）的半结构化访谈与反思性主题分析（RTA）指出，生成式 AI 对初级岗位的冲击不能仅按个体短期提速或单纯劳动力替代（headcount substitution）理解，其深层后果是**通过“吸纳（Absorption）”机制侵蚀软件工程赖以跨代再生产专家技能的职业成长通道**：原本充当**合法边缘参与（LPP, Lave & Wenger 1991）**学徒脚手架的低复杂度外围任务（简单 Bug 修复、常规实现、初步调试与文档）被重定向并入**“资深工程师 + AI”工作流**；叠加大学课堂在相对绩点曲线压力下对 GenAI 的集体规范化，初级工程师丧失了经由**生产性失败（Productive Failure）**习得“知道工作不该怎么做”与高成本代码验证能力的试错体验，而跨资历层级的**情境认知不对称（perceptual asymmetry）**使组织与个体均丧失自发纠偏条件，引发“谁将成为下一代资深工程师”的长期人才断层。

## 论证链条与经验依据（Reasoning & Evidence）
1. **韩国关键案例背景与跨阈值双组访谈设计（Intro, Background & Method, `ch00_pages_1-16.md#L81-L177, #L368-L537`, `[PDF pp. 1–5]`）**：
   - **制度背景**：韩国职场工作相关 GenAI 使用率达 **`51.8%`**（近美国两倍，Bank of Korea 2025b），传统大厂定期公开校招崩溃，2023–2024 年 IT 招聘帖锐减 **`43%`**、应届初级岗位仅占 **`4.4%`**（Lee 2025），形成把调整成本集中转嫁给新进入者的“资历偏向型技术变革”（Bank of Korea 2025a）。
   - **样本分母（$N = 14$，2026 年 3 月韩语访谈，人均约 50 分钟，首尔大学 IRB `2603/004-009`）**：初级组 **8 人（`J1–J8`）** 为 ECE/CS 本科在读或毕业两年内求职者，全员横跨 2022 年 11 月 ChatGPT 发布前后的大学课程；资深组 **6 人（`S1–S6`）** 具 6–12 年以上行业经验，均衡覆盖大型企业 2 人（电子 `S1`、游戏 `S2`）、中型企业 2 人（游戏 `S5`、二手电商 `S6`）与初创企业 2 人（机器人 `S3`、电商创始人 `S4`）。
2. **“吸纳”模式及其组织制度边界条件（Findings Theme 1, `ch00_pages_1-16.md#L555-L629`, `[PDF pp. 5–6]`）**：
   - 资深组普遍反映 GenAI 扩张了其单兵处理半径，使过去派发给新人的外围“杂活”不再流向新人。初创创始人 `S4` 在前一年下半年裁撤大批初级工程师后表示生产力毫无受损，直言初级工程师无法在任何事情上胜过“10 万韩元的 Claude 订阅”。
   - **反例边界（`S1`）**：唯独大型企业 `S1` 表示组内新人工作与学习内容未大变（仅多出 AI 辅助），揭示**“吸纳”在缺乏正式入职培训管线、纯受短期效率核算支配的组织（如初创公司）中运作最无阻拦**，而软件业历史上依赖个人“默默干杂活博取信任”的非正规学徒通道原本就处于**无保护（unprotected）**状态（`#L927-L985`）。
3. **丧失失败体验、验证成本悖论与大学课堂结构性胁迫（Findings Themes 2–3, `ch00_pages_1-16.md#L630-L804`, `[PDF pp. 6–8]`）**：
   - **成绩信号与真实能力脱钩**：`J4` 对比同专业机器学习课（无 AI 苦学）与深度学习课（用 GPT 完成作业），两门课**最终成绩完全相同**，但后者仅剩“更会用 GPT”而无领域内化；初级（`J6`）与资深（`S6`）一致将缺失的核心资深素养界定为**“知道工作不该怎么做”**；`S5` 指出**“用 GenAI 生成代码极其廉价，但验证代码的成本极其昂贵”**——被屏蔽于试错之外的新人恰恰丧失了验证机器输出所需的排错直觉。
   - **相对评分曲线的结构性强制**：在大学课堂中，同伴普遍使用 GPT 拿近乎满分叠加教师默许（`J3`, `J6`），迫使原本试图独立试错的学生（`J4`, `J2`, `J5`）不得不使用 AI 以免绩点掉队，证明生产力挣扎的丧失系制度结构再生产而非个人偷懒。
4. **情境认知不对称阻断自纠与高危行业制度类比（Findings Theme 4 & Discussion, `ch00_pages_1-16.md#L805-L1101`, `[PDF pp. 8–10]`）**：
   - 已越过门槛的资深者凭二十年经验足以甄别 AI 正误（`S4`：“所以我们没事”），招聘时仍要求新人具备“亲手处理真实数据的直接经验”（`S5`），却忽视课堂与职场已抽空该前提；新人深感“核心被掏空”（`J2`）却无组织决策权。作者据此呼吁仿照**航空业 FAA SAFO 13002 手动飞行保留令**与**核电业 NRC 10 CFR § 55.59 模拟器定期复训**，通过强制无 AI 核心课与企业受保护学习空间（如 `S6` 团队“first step, one step, big step”微改动全流程上线设计）人为重建成长阶梯。

## 原文直引（Verbatim Quote）
> "What GenAI is absorbing is the developmental scaffolding through which juniors grow into seniors: the early stages of an apprenticeship-based development pathway, where juniors learn through real-world experience alongside more experienced developers, and expertise is passed down from one generation to the next (Lave and Wenger 1991). When this scaffolding is absorbed, what may disappear is not only entry-level employment but also the very mechanism through which the next generation of seniors, i.e., skilled professionals, is formed." `[PDF p. 1, ch00_pages_1-16.md#L71-L80]`

> "“What can a junior engineer do better than a 100,000-won Claude subscription? I don’t think there’s anything.” ... “The cost of code generation is so cheap by using GenAI, but the cost of code verification is so expensive.” Such verification—knowing what is wrong, what does not work—is the human skill that failure-based learning produces. Yet juniors, by being shielded from failures, are no longer developing it." `[PDF pp. 5, 7, ch00_pages_1-16.md#L577-L578, #L721-L726]`

> "“Everyone except me was using GPT, so everyone except me was getting nearly perfect scores. I no longer had the freedom to work through assignments on my own, making mistakes as I went—so in the end, I had no choice but to use it too.”" `[PDF p. 7, ch00_pages_1-16.md#L751-L755]`

> "“We are in a position to evaluate AI, whether this output is right or wrong, because of twenty years of accumulated experience. The next generation won’t be in that position. Therefore, we are fine.” ... “Who is going to become the next senior? This is a serious problem, and nobody has a solution.”" `[PDF p. 8, ch00_pages_1-16.md#L865-L868, #L907-L908]`

## 语境说明与局限提示
阅读与引用 Sumin Yu 与 Taesup Moon（2026）时须严守四重边界：（1）样本为 $N = 14$ 的探索性定性访谈，旨在揭示微观组织与教育机制，**不用于推断总体发生率或宏观失业归因份额**（作者亦明确承认美国 AI 暴露初级岗位在 2022 年初 ChatGPT 问世前已受疫情后紧缩影响，`[PDF p. 2]`）；（2）截面设计呈现的是同一时点资历位置差异下的情境认知不对称，而非对同一批新人的纵向追踪；（3）韩国兼具全球最高职场 AI 采纳率、刚性在职雇佣保护与校招瓦解，向其他劳动力市场体制推广需经比较检验；（4）严禁将文中 `S4` 等雇主的替代言论反读为“初级工程师确实可被 AI 经济替代”的规范背书（详见作者 Adverse Impact Statement，`[PDF p. 11, #L1191-L1225]`）。
