---
id: RN-2026-july-nov-deskilling-seniority-and-role-split-studies
type: reading-note
scholar: SCH-prechelt-lutz
work_title: "2026 年 7–11 月生成式/智能体编程与软件工程劳动过程实证论文群（Yu & Moon 2026; Rajpal 2026; Schutz et al. 2026; Ververs, Dadkhah & Prechelt 2026）"
publication_year: 2026
source_tier: A
local_sources:
  - "sources/articles/yu_moon_2026_who_will_become_next_senior_genai_pathway/ch00_pages_1-16.md"
  - "sources/articles/rajpal_2026_from_producing_to_validating_ai_deskilling/ch00_abstract.md"
  - "sources/articles/rajpal_2026_from_producing_to_validating_ai_deskilling/ch04_4_case_study_from_translation_post-editi.md"
  - "sources/articles/rajpal_2026_from_producing_to_validating_ai_deskilling/ch05_5_implications_and_discussion_points.md"
  - "sources/articles/rajpal_2026_from_producing_to_validating_ai_deskilling/ch06_acknowledgments.md"
  - "sources/articles/schutz_2026_vibe_paradox_eeg_vibe_coding/ch00_pages_1-12.md"
  - "sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch00_abstract.md"
  - "sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch01_1_introduction.md"
  - "sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch02_2_related_work.md"
  - "sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch03_3_methods_1_open_coding_of_2025_practiti.md"
  - "sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch04_4_results_1_2025_early_adopters_role-spl.md"
  - "sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch05_5_methods_2_quantitative_survey.md"
  - "sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch06_6_results_2_quantitative_survey_results.md"
  - "sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch07_7_methods_3_open_coding_of_freetext_surv.md"
  - "sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch08_8_results_3_notions_of_collaboration.md"
  - "sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch09_9_threats_to_validity.md"
  - "sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch10_10_conclusions.md"
  - "sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch13_a_step_1_practitioner_blog_analysis_deta.md"
  - "sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch14_b_step_2_quantitative_survey_details.md"
  - "sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch15_c_step_3_notions_of_collaboration_detail.md"
related_claims:
  - CLM-yu-moon-2026-junior-to-senior-pathway-erosion-in-se
  - CLM-rajpal-2026-producing-to-validating-freelancer-deskilling
  - CLM-schutz-2026-vibe-paradox-eeg-cognitive-load-and-disengagement
  - CLM-ververs-prechelt-2026-developer-coding-agent-role-split
updated_at: "2026-11-27"
---

# 精读札记：2026 年 7–11 月生成式/智能体编程与软件工程去技能化、晋升断层、脑电认知悖论及人机角色切分四篇实证研究

- **文献集群书目信息**：
  1. **Yu & Moon (2026-07 / v3 2026-08-25)**：Sumin Yu & Taesup Moon (Seoul National University), *"Who Will Become the Next Senior? How Generative AI Erodes the Development Pathway in Software Engineering"*, AAAI / `arXiv:2607.17067v3 [cs.CY]`, 16 页（全文 1,668 行）。
  2. **Rajpal (2026-06 / arXiv 2026-08-26)**：Nakul Rajpal (Northeastern University), *"From Producing to Validating: How AI Is Deskilling Freelancers"*, CHIWork ’26 Workshop (June 22, 2026, Linz, Austria) / `arXiv:2608.26089v1 [cs.HC]`, 3 页（全文 818 行）。
  3. **Schutz et al. (2026-11-01)**：Olivia Schutz\*, Rudrajit Choudhuri\*, Yunhan Qiao, Fatima A. Moussaoui, Julia Russo, Zoe Steine-Hanson & Anita Sarma (Oregon State University & OpenBCI), *"The Vibe Paradox: What EEG Reveals About Your Brain When Vibe Coding"*, `arXiv:2611.02087v1 [cs.HC]`, 12 页（全文 1,515 行）。
  4. **Ververs, Dadkhah & Prechelt (2026-11-19)**：Linus Ververs, Helya Dadkhah & Lutz Prechelt (Freie Universität Berlin), *"How developers split roles among them and a coding agent and what 'collaboration' means"*, Manuscript submitted to *ACM Transactions on Software Engineering and Methodology (TOSEM)* / `arXiv:2611.26668v1 [cs.SE]`, 59 页（正文 pp. 1–32 + 附录 pp. 33–59，全文 3,752 行）。
- **信源等级**：`A级`（覆盖组织社会学质性访谈、零工平台比较案例分析、实验室可穿戴脑电交叉设计与三阶段混合方法软件工程调查）。全部 `manifest.yaml` 核验 `needs_ocr: false`，均已完成逐章连续顺读。

---

## 一、四篇研究在软件工程劳动过程变迁中的协同定位图

```mermaid
flowchart TD
    YM["1. Yu & Moon (2026-07, N=14 韩国访谈)<br/>组织再生产危机：‘吸纳（Absorption）’将初级外围任务并入‘资深+AI’流<br/>切断合法边缘参与（LPP）与生产性失败，相对绩点曲线迫使学生普遍依赖 GPT<br/>资历间情境认知不对称阻碍组织自纠 -> 追问‘谁将成为下一代资深工程师？’"]
    RJ["2. Rajpal (2026-08, CHIWork '26 零工对勘)<br/>市场贬值与复合去技能化陷阱：对比机器翻译译后编辑（MTPE）与 AI 生成代码修复<br/>工作从‘生产（Producing）’退化为廉价‘验证（Validating）’<br/>双重置困：修补流畅错误认知要求更高但遭‘AI 折价’，且验证层终将被智能体二次自动化"]
    SC["3. Schutz et al. (2026-11, n=11/22 场 EEG 交叉实验)<br/>神经生理证伪 Vibe Coding 两大神话（‘Vibe 悖论’）：<br/>Cursor Agent 下前额叶 Alpha 不对称性趋近中性（M=-0.04，兴趣萎缩 Interest Atrophy）<br/>工作记忆负荷反高于非智能体（自有项目 M=0.94 vs 0.67），验证外移至运行态 App 且滋生盲目信任"]
    VP["4. Ververs, Dadkhah & Prechelt (2026-11, 4 早期先驱 + N=242 问卷 + n=154 开放编码)<br/>成熟从业者的角色切分与问责底线：2025->2026 智能体介入加深（信息甄别 T07、切块 T13 转向共享）<br/>但‘责任不可让渡’高度一致（R01：90% 用户/94% 非用户认同开发者负全责）<br/>‘协作’裂变为步骤观、工匠/抽离偏好与全流程编排观，预示团队内部角色冲突"]

    YM --> RJ --> SC --> VP
```

---

## 二、Yu & Moon (2026-07)：初级向资深晋升通道的结构性侵蚀（`arXiv:2607.17067v3`）

### 1. 宏观背景、韩国“关键案例”坐标与样本设计（`ch00_pages_1-16.md#L40-L486`, `[PDF pp. 1–4]`）
- **宏观收缩与严谨因果边界**：引用美国前 15 大科技公司初级岗位招聘在 2023–2024 年下降 **25%**（Brynjolfsson, Chandar & Chen 2025）、程序员就业在 2023–2025 年下降 **27.5%**（Rak 2025）；但作者审慎指出 AI 暴露型初级岗位早在 2022 年初（ChatGPT 发布前数月）已受疫情后回调与货币紧缩冲击，故本研究不旨在做宏观因果归因，而是剖析组织与教育现场的微观再生产机制（`#L46-L53, #L165-L177`）。
- **韩国关键案例（Critical Case）**：韩国职场工作相关 GenAI 使用率高达 **`51.8%`**（几乎为美国两倍，Bank of Korea 2025b），同时传统大厂定期公开校招（open recruitment）崩溃，2023–2024 年 IT 岗位发布量骤降 **`43%`**，应届初级岗位仅占 **`4.4%`**（Lee 2025），被韩国央行界定为将调整成本集中转嫁给新进入者的**“资历偏向型技术变革（seniority-biased technological change）”**（`#L81-L92, #L151-L164`）。
- **受访者样本（$N = 14$，2026 年 3 月韩语半结构化访谈，人均约 50 分钟，首尔大学 IRB `2603/004-009`，采用 Braun & Clarke 反思性主题分析 RTA）**：
  - **初级组（`J1–J8`，8 人）**：ECE/CS 专业在读本科生或毕业两年内求职者，全员在本科阶段横跨 2022 年 11 月 ChatGPT 发布前后的课程（天然具备个人前后对比坐标，`#L390-L400`）；
  - **资深组（`S1–S6`，6 人，6–12 年以上行业经验）**：覆盖大型企业 2 人（`S1` 电子 9–11 年、`S2` 游戏 9–11 年）、中型企业 2 人（`S5` 游戏 9–11 年、`S6` 二手电商 6–7 年）与初创公司 2 人（`S3` 机器人 11–12 年、`S4` 电商创始人 6–7 年 / 正文亦提及逾 12 年总开发经历，`#L401-L453, #L567`）。

### 2. 四大核心发现与情境学习理论扩展（`ch00_pages_1-16.md#L538-L1101`, `[PDF pp. 5–10]`）
1. **基础模式——“吸纳（Absorption）”切断合法边缘参与（LPP）脚手架（`#L555-L629`）**：
   - GenAI 极大扩张了资深工程师单兵产能，原本委派给新人的外围低风险任务（简单 Bug 修复、常规代码生成、初步调试、写文档）被直接吸纳进**“资深工程师 + AI”工作流**。
   - 初创创始人 `S4` 在前一年下半年裁减大批初级工程师后直言生产力毫无影响：*“What can a junior engineer do better than a 100,000-won Claude subscription? I don’t think there’s anything.”*（`#L572-L578`）。
   - **组织制度边界条件（`S1` 反例）**：大型企业 `S1` 是唯一表示初级工作变化不大的受访者，证明当企业缺乏正式入职培训管线、纯按短期效率分配任务时（如初创公司），“吸纳”最畅通无阻（`#L589-L621`）。
2. **后果一（RQ1）——丧失失败体验与“无理解产出”（`#L630-L728`）**：
   - 结合 Kapur（2016）**生产性失败（Productive Failure）**与 Bjork（1994）**合意困难（Desirable Difficulties）**，全员初级受访者（`J1–J8`）反映省去挣扎后陷入元认知盲区（`J1`：*“不知自己不知何物”*；`J8` 实习汇报未核实的 AI 内容；`J4` 对比同一专业两门课：机器学习课苦学成长显著，深度学习课拿到**完全相同的成绩**却只学会用 GPT，证明成绩信号已与真实能力脱钩，`#L642-L692`）。
   - 初级（`J6`）与资深（`S6`）不约而同指出资深性的核心在于**“知道工作不该怎么做（knowing how work should not be done）”**（`#L642-L644, #L696-L705`）。`S5` 一针见血点破**验证成本悖论**：*“The cost of code generation is so cheap by using GenAI, but the cost of code verification is so expensive.”*（`#L721-L728`）——验证恰恰依赖试错积累的排错直觉，而 GenAI 在压低生成成本的同时摧毁了新人的验证能力养成。
3. **后果二（RQ2）——大学课堂集体规范化封死个体抗拒空间（`#L729-L804`）**：
   - 在相对评分曲线（grading curve）与教师默认放任下，不用 GPT 意味着绩点垫底（`J4`：除自己外全员用 GPT 拿近乎满分，被迫放弃独立试错；`J5`、 `J2` 虽明知学习需要“某种低效”，仍在时间挤压下妥协）。
4. **后果三（RQ3）——跨资历情境感知不对称阻断自我纠偏（`#L805-L911`）**：
   - 已跨越门槛的资深者凭二十年经验觉得局面可控（`S4`：*“我们靠二十年经验能评判 AI 对错，下一代没这个位置，所以我们没事”*），并在招聘中继续要求候选人具备“亲手处理真实数据的经验”（`S5`），却看不见大学课堂已消灭该条件；正处门槛边缘的新人深感“核心被掏空”（`J2`）、技能“不属于自己”（`J4`），却无权改变组织分工。
5. **制度设计药方（`#L913-L1101`）**：指出软件工程的学徒通道原本就是非正规、“无保护的（unprotected）”；呼吁借鉴**航空业 FAA SAFO 13002 保留手动飞行机会**与**核电业 NRC 10 CFR § 55.59 定期模拟器复训**，在高校强制保留防 AI 代劳核心课、在企业建立如 `S6` 团队“first step, one step, big step”（哪怕补一个句号也走完完整 PR/上线闭环）的受保护学习空间。

---

## 三、Rajpal (2026-08)：从生产到验证——零工与自由职业者的复合去技能化陷阱（`arXiv:2608.26089v1`）

### 1. 研究定位、证据基础与分析框架（`ch00_abstract.md#L12-L107`, `ch04#L9-L88`, `[PDF pp. 1–3]`）
- **体裁与证据边界**：提交于 CHIWork ’26 工作坊的学术立场与比较分析论文（Position Paper），综合在线劳动力市场计量文献（Demirci et al. 2025 证实编程、写作与图像生成订单跌幅最深；Hui, Reshef & Zhou 2024 *Organization Science* 证实高暴露职业自由职业者合同与收入双降，且**资深高评分自由职业者受损同样严重甚至最重**；Kim et al. 2025“AI 薪酬惩罚”）、自由职业者 GenAI 技能研究（Imteyaz, Lopez, Rajpal et al. 2026 `arXiv:2604.27231`；Imteyaz et al. CHI ’26）、作者正在进行的自由职业者访谈研究（`ch00#L102-L103`），以及**机器翻译译后编辑（MTPE）**与**AI 生成代码修复**的跨行业历史先例对勘。
- **核心制度差异**：不同于拥有带薪培训、导师制与代码审查文化缓冲的企业全职工程师，零工与自由职业者几乎完全依赖“有偿客户订单”在干中学（learning through paid client work），因而成为暴露在劳动重组最前线的无保护晴雨表（`ch00#L35-L58, #L87-L92`）。

### 2. 两阶段“复合去技能化（Compounding Deskilling）”机制（`ch00#L94-L106`, `ch04#L9-L88`, `[PDF pp. 1–2]`）
- **第一阶段（近期初级效应）：从“生产（Producing）”退化为“验证（Validating）”与双重贬值**：
  - 客户直接用 GenAI 生成初稿或代码，因存在机器文风破绽或实质性 Bug/安全漏洞（如 Pearce et al. 2025 揭示的 Copilot 不安全代码模式），转而雇佣自由职业者做**验证与修补（validation and repair）**。
  - **废用性去技能化与生存式浅层学习**：原本用于锤炼原创写作或从头编码的工时被“清除机器错误”占据；技能更新从“作为成长的学习（learning as growth）”退化为只求熬过当月的“作为生存的学习（learning as survival）”（`ch00#L81-L83`, `ch04#L14-L21`）。
  - **认知难度与市场定价的剪刀差**：捕捉表面流畅但逻辑/安全错误的机器输出（无论在译后编辑还是排查貌似合理的 AI 代码 Bug 中）往往比从零编写需要**更高的专注度与资深判断力**；但市场将验证视为人人可做的无差异低努力修补，叠加“AI 薪酬折价（AI penalty，即便质量相同，因感知人类能动性降低而压价）”，迫使劳动者以更低报酬承担更棘手的认知排雷——且线上自由职业程序员连传统翻译行业协会的费率指引保护都没有（`ch04#L21-L30, #L57-L88`）。
- **第二阶段（远期下游效应）：复合陷阱（The Compounding Trap，`ch04#L31-L44`）**：
  - “人类留在回路中修补机器残次品”并非稳态均衡。随着推理模型升级与可端到端执行任务的编码智能体（coding agents）入场，验证与纠错层级本身正成为下一轮自动化的靶标；届时，耗费数年从事廉价机器修补的自由职业者**既因荒废而丧失了原有的生产手艺，又未能建立值得防守的新型高阶专长**，陷入市场贬值与技能萎缩相互强化的复合陷阱。

---

## 四、Schutz et al. (2026-11)：Vibe 悖论——脑电图（EEG）揭示氛围编程的兴趣萎缩与高认知负荷（`arXiv:2611.02087v1`）

### 1. 实验设计、样本分母与神经生理指标（`ch00_pages_1-12.md#L212-L638`, `[PDF pp. 2–6]`）
- **检验靶标**：Andrej Karpathy（2025-02）提出“Vibe Coding（氛围编程，忘记代码本身存在）”后流行的两大直觉信念——（1）即便不再亲手写代码，开发者对自己的项目依然保持投入（invested）；（2）把工作委托给智能体可降低开发者的认知负荷（cognitive load）。
- **被试内交叉设计（Within-subjects crossover study）**：2026 年 5–8 月向 1,260 名学生发邀 → 22 人通过初筛 → 16 人到场参试 → 12 人完成双场实验（3 人因干电极接触受发型/眼镜限制、1 人因电脑故障中止）→ 剔除 1 名 EEG 时间缺口过大者，最终纳入 **$n = 11$ 名具软件工程与 AI 工具经验的开发者，共 `22` 场各 20 分钟实验**（数据采集期：2026-05-22 至 2026-09-02，报酬 $60 礼品卡，`#L328-L350, #L403`）。
  - **2×2 交叉配对（顺序平衡）**：Group A（$n=5$）在**非公开遗留代码库**（Speedgolf Web 应用，未进入模型训练集，以 22 个自动测试用例计分）上使用**非智能体 AI（VS Code + GitHub Copilot Chat，人工改代码）**，在**个人自有项目**（按预设可观测功能完成比例计分）上使用**智能体 AI（Cursor Agent Pro，默认 Claude Opus 4.6，直接跨文件读写代码）**；Group B（$n=6$）采用反向配对（`#L304-L388`）。
- **多模态观测分母**：OpenBCI Galea Beta 头显（10 个 10–20 系统干电极，250 Hz 采样，经 EOG 眼动回归与 IMU 头动剔除伪迹），从 **20 场有效脑电会话**（2 场个人项目智能体会话因信号不佳仅保留交互数据，故 `agentic × own` 脑电子格含 3 人，脑电指标严谨采用描述性中位数与分位分布报告，`#L490-L495, #L620-L625`）切分出 **`7,924` 个无重叠 2 秒有效 EEG 窗口**；同步编码 **`984` 次屏幕活动转换**、**`187` 个验证交互周期（interaction cycles）** 与 **`141` 条 Prompt**（Claude Opus 5.5 与 GPT-6 双模型独立编码并经人工复核，Cohen's $\kappa = 0.83$，`#L457-L470, #L545-L549`）。
  - **趋近—回避动机（Approach–Withdrawal, AW）**：前额叶 Alpha 不对称性 $\text{FAA} = \ln \alpha_{F2} - \ln \alpha_{F1}$（正值代表左前额叶皮层活跃度更高即**趋近投入**，负值代表回避，近 0 代表动机冷漠，`#L496-L511`）；
  - **认知负荷（Cognitive Load）**：前额叶 Theta 与顶叶 Alpha 功率比相对睁眼静息基线的对数比 $\ln((\bar{\theta}_{F1,F2}/\alpha_{Pz}) / \tilde{I}_{\text{rest}})$（随工作记忆需求升高而增大，`#L511-L518`）。

### 2. 核心实证发现：“Vibe 悖论”三大支柱（`ch00_pages_1-12.md#L640-L1172`, `[PDF pp. 6–10]`）
1. **兴趣萎缩（Interest Atrophy）：自有项目也无法挽回动机冷漠（Sec. V-A1）**：
   - 使用 Cursor Agent 时，无论在个人自有项目（中位数 **`M = -0.04`**）还是遗留代码库（**`M = 0.17`**）及所有四类子活动中，AW 均停滞在零点中性附近；出现强不对称（超出 Tukey 围栏）的窗口仅占 **`5%`**（非智能体下为 **`21%`**）。
   - 反之，在个人项目上使用非智能体 Copilot Chat 时，AW 显著偏向积极趋近（**`M = 0.38`**，阅读 AI 输出时高达 **`M = 0.67`**）；在遗留库上使用非智能体时强不对称窗口达 **`35%`**（写 Prompt 时 `M = -0.34`）。结合多巴胺奖赏预测误差理论，当每次具体修改的选择权让渡给智能体后，大脑对结果的自主奖赏响应衰退，产生**兴趣萎缩**。
2. **无兴趣的高负荷（Effort without Interest）：监督控制推高认知负担（Sec. V-A2）**：
   - 与“委托减负”直觉相反，Cursor Agent 下的认知负荷在两类项目上**全面高于**非智能体 AI：个人项目 **`M = 0.94` vs `0.67`**，遗留代码库 **`M = 0.49` vs `0.25`**。
   - 负荷差值最大处精准落在**编写 Prompt（`M = 0.81` vs `0.39`）**与**查看运行态 App（`M = 0.74` vs `0.45`）**两个监督控制（supervisory control）环节：因整块委托迫使受试者在 Prompt 中塞入更多上下文（`48%` vs `26%`）与规约约束（`55%` vs `32%`，自有项目高达 `79%` vs `39%`），随后又必须在缺乏代码心理模型的情况下从外部运行界面逆向重构系统状态。
3. **物质脱离（Material Disengagement）与自动化自满导致的盲目信任（Sec. V-B & VI）**：
   - **意图表达与验证全面从“程序模型（代码层）”外移至“领域模型（App 行为层）”**（经 Benjamini–Hochberg 校正的精确 Wilcoxon 符号秩检验）：指向 App 的 Prompt 占比从非智能体的 `28%`（遗留）/`33%`（自有）飙升至智能体的 **`72%` / `90%`**（**`p = 0.010, r = 0.89`**），而“深入代码内部询问/定位”的 Prompt 从 `46%` 暴跌至 **`6%`**（自有项目为 **`0%`**，Table I）；在验证周期中，阅读代码的比例从 `62%`/`73%` 跌至 **`34%`/`29%`**（**`p = 0.006, r = 0.93`**），读完 AI 输出后转向代码的比例从 **`76%` 骤降至 `32%`**（**`p = 0.001, r = 0.99`**），`28%` 的智能体周期甚至直接从“发 Prompt → 看运行 App”，完全跳过 AI 输出说明与底层代码（Fig. 4）！
   - **盲目信任替代心理模型**：在最陌生的遗留代码库上使用智能体的 Group B（认知负荷较低 `M = 0.49`、情境意识最弱），事后 TXAI 量表自报的 **AI 信任度反而高于 Group A**，尽管两组客观任务得分在两类项目上均无显著差异（`#L1005-L1016, #L1156-L1166`）。作者据此引入控制论**阿什比必要多样性定律（Ashby's Law of Requisite Variety）**，提出放大人类吸收力（Amplify）、衰减单步变更幅度（Attenuate）与维持心智模型同步（Maintain）三大调节旋钮（`#L1172-L1228`）。

---

## 五、Ververs, Dadkhah & Prechelt (2026-11)：编码智能体时代的角色切分、问责不变性与“协作”三重语义（`arXiv:2611.26668v1`）

### 1. 三阶段混合方法研究架构与样本分母（`ch03`–`ch07`, `ch14`, `[PDF pp. 6–21, 48–54]`）
- **Step 1（2025 年早期顶尖实践者技术长文开放编码，Sec. 3–4 & App. A）**：选取 2025 年 11 月 Claude Opus 4.5 可靠性拐点（“November inflection”）前后四位无厂商利益绑定、声誉卓著的资深工程师——**Armin Ronacher、Peter Steinberger、Mitchell Hashimoto、Simon Willison** 的深度博客与实录，按施特劳斯扎根理论（Straussian GTM）归纳出 9 个范畴（`A–J`，不含 `G`）与三大人类核心角色簇：**意图形成（Intent Formation）**、**设计操作化（Design Operationalization：上下文工程、沙箱边界、工作流切块编排——被定性为全新核心工程能力）** 与 **评估把关（Evaluation）**。
- **Step 2（2026 年开发者定量角色切分调查，Sec. 5–6 & App. B）**：
  - **采样与清洗分母**：2026-08-04 至 2026-09-15 收集 **413 份**原始记录 → 剔除答满不足 10/19 道核心分配题者 132 人（`32%`）、全选同一选项者（straight-liners）33 人（`12%`）、注意力检验题 `T25` 答错者 6 人（`2%`），获 **`N = 242`（`59%`）名合格受访者**（`ch05#L104-L115`）。
  - **受访者构成（Table 1, 7, 8）**：196 人填报国家，其中德国占 **`63%`**、美国 `14%`（德国 vs 其他地区均值差 $|\Delta M| \le 0.32$ 且极性判定 100% 一致，排除地域偏差扭曲，Table 4）；男性 `87%`；高资历密集（`>20 年`占 `23%`、`6–10 年`占 `22%`、`11–15 年`占 `13%`；高级开发 `23%`、Tech Lead/Staff `14%`）；**`171` 人（`71%`）为编码智能体活跃用户**（至少每月使用终端智能体如 Claude Code/Codex CLI [`59%`]、IDE 插件/原生智能体模式等），**`69` 人（`29%`）为非用户**（2 人未定）；`41%` 每日多次使用编码智能体，`27%` 甚至运行自托管 LLM（`ch05#L118-L137`, `ch06#L88-L90`, `ch14#L279-L476`）。
- **Step 3（智能体辅助开放编码，Sec. 7 & App. C）**：针对开放式情景题 `DCc`（*“我理想中如何与智能体协作”*）回收的 **`n = 154` 条自由文本回答**（四分位距长度 260–667 字符），由 Prechelt 先手工确立初始编码族，再通过自研 Python/SQLite 工具 `codebook.py` 与 Claude Opus 5 经 8 轮“批处理审查文档（batched review document）”人机对话完成全量恒定比较编码（`ch07#L66-L132`）。

### 2. 核心实证发现：从 2025 到 2026 的角色漂移、问责铁律与协作分歧（`ch06`, `ch08`, `ch10`, `[PDF pp. 13–29, 54]`）
1. **19 项任务角色切分光谱（Table 2 & Table 3，`1=纯人类` 至 `5=纯智能体`）**：
   - **人类绝对主导区（`H`，用户组 95% CI 完全 `< 2.5`）**：界定 AI 可接受使用边界 `T24`（`M = 1.40`, `90%` 归人类）、**代码上线前的最终正确性裁决 `T23`（`M = 1.71`, `86%` 归人类）**、界定任务验收标准 `T01`（`M = 1.88`, `83%`）、工具选择与组合 `T10`（`M = 1.89`, `82%`）、定义“何为有效工作证据” `T16`（`M = 2.12`, `73%`）、决定何时及为何重构 `T20`（`M = 2.13`, `74%`）。
   - **智能体主导执行区（`A`，用户组 95% CI 完全 `> 3.5`）**：构建探索性抛弃型原型 `T06`（`M = 4.17`, `84%` 归智能体）、执行机械重构/清理/修构建 `T21`（`M = 4.01`, `78%`）、追踪代码路径并总结模块机制 `T05`（`M = 3.87`, `70%`）、编写实现并运行测试/Linter 自检 `T17`（`M = 3.72`, `66%`）。
   - **2025 → 2026 智能体向中间设计层渗透（两项 `H` 预测被推翻转为人机共享 `E`）**：因自动上下文管理与规划能力提升，**判断哪些信息对任务重要 `T07`（`M = 2.75 [2.58, 2.92]`）** 与 **将工作切分为适合人类审查的块 `T13`（`M = 3.21 [3.02, 3.40]`）** 已从 2025 年的纯人类职责演变为 2026 年的人机对等共担；同时环境配置 `T12`（`M = 3.49`）与收尾打磨 `T22`（`M = 3.29`）呈现双峰极化（`∨`）。非用户组（$n=69$）则全面偏向人类，无任何一项任务确认归属智能体。
2. **不可让渡的人类问责铁律（RACI `A` 级不变性，Table 9）与过度依赖隐忧（Table 5 & Fig. 2）**：
   - 面对 `R01`（*“若编码智能体写出的代码存在缺陷，使用它的开发者应承担与亲手编写完全同等的责任”*），**`90%` 的智能体用户（`M = 4.47 [4.35, 4.59]`, $n=162$）与 `94%` 的非用户（`M = 4.66 [4.47, 4.84]`, $n=67$）明确赞同**！呼应 Willison 在附录 A.4 中痛批初级工程师用 LLM 甩出未经测试的巨型 PR 把审查责任推给同事/维护者是“严重的失职（dereliction of duty）”（`ch13#L606-L611`）。
   - 尽管 `91%` 的智能体用户认同工具提升了自身生产力（`G01`, `M = 4.45`）且信任指数随使用强度上升（$r = 0.58$），但 **`58%` 的用户担忧自己对 AI 过度依赖（`G02`, `M = 3.41`，呈双峰极化）**，且平滑回归（Fig. 2）揭示：**“过度依赖担忧（G02）”并不会随使用经验增加而消退**！
3. **“人机协作”的三重语义裂变与团队冲突预警（Sec. 8 & 10.4–10.6）**：
   - 熟悉易检任务（`DC01`）中 `59%` 用户倾向清晰分工（`DIVIDE`），而陌生微妙且需长期维护的任务（`DC02`）中 **`78%` 用户倾向紧密协作（`COLLAB`, `M = 4.04`）**（Table 6）。
   - 开放编码揭示三种协作观：（1）主流**活动步骤中心观**（如 `collab-for-codeunderstand` [37 次]、`collab-by-interview` 向智能体连环追问直至理解代码 [24 次] vs `divide-by-phase` 先共拟方案再放手实现最后人工审查 [24 次]；另有 7 人明确诉求保留 `solo-work` 纯手写锻炼空间，免受“比用智能体慢”的社交苛责以防评判力退化，`Q6` Block 228）；（2）**非工程个人偏好（14/154）**的两极对立——工匠认同者视纯审机器代码为枯燥盖章（`Q8` Block 5363：*“软件是手艺……只让我读另一个实体的代码并签字画押很快变得无聊重复”*），而彻底抽离者渴望 `0% collab 100% divide`、从此不再写一行代码（`Q9`, `Q13`）；（3）**全流程整体观（`holistic-*`）**——将自身重塑为“在流程之上而非流程之中工作”的管道编排者（orchestrator）或 Product Owner/QA（`Q14`, `Q15`）。作者警告：当整体观推动团队流程强制智能体化时，必将与工匠偏好者及保留派爆发**团队内部角色冲突**；并主张抛弃单维度的“让渡自主权（ceding autonomy）”框架，转向追求人机心智模型对齐的**“默契共在（togetherness）”**。
