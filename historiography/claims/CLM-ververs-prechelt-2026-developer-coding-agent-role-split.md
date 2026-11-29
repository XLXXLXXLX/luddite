---
id: CLM-ververs-prechelt-2026-developer-coding-agent-role-split
type: claim
scholar: SCH-prechelt-lutz
work_title: "How developers split roles among them and a coding agent and what 'collaboration' means"
publication_year: 2026
source_tier: A
perspectives: ["ethnographic-micro", "weberian-institutional", "sts-technopolitics"]
local_source_path: "sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch06_6_results_2_quantitative_survey_results.md#L97-L350"
original_pages: "pp. 1–29, 45–59 [PDF pp. 1–29, 45–59] (ACM TOSEM Submission / arXiv:2611.26668v1, 2026-11-19)"
targets_cards: ["CON-vibe-coding-and-agentic-verification-tax", "CON-software-routinization-and-structured-programming"]
debate: DEB-software-engineering-labor-process-and-ai-coding
supports: ["CLM-zuboff-1988-automate-vs-informate-duality", "CLM-thompson-paul-1989-critique-of-unilinear-deskilling"]
rebuts: []
qualifies: ["CLM-braverman-1974-separation-of-conception-and-execution", "CLM-doctorow-2025-reverse-centaur-and-accountability-sink", "CLM-schutz-2026-vibe-paradox-eeg-cognitive-load-and-disengagement"]
---

## 核心论断命题（Thesis）
Linus Ververs、Helya Dadkhah 与 Lutz Prechelt（2026）通过三阶段混合方法研究（2025 年 4 位顶尖早期实践者深度长文扎根编码、2026 年 **$N = 242$** 名从业者定量调查与 **$n = 154$** 条自由文本智能体辅助开放编码）揭示：在 Claude Code 等终端/IDE 编码智能体普及后，软件开发并未滑向“AI 取代人类判断”的单维让权，而是确立了**“问责绝对归人、执行大幅下放、中间设计层渐进共享”的角色切分格局**——2025 年先驱与 2026 年广大智能体用户（$n=171$）均压倒性坚持**人类对缺陷代码的最终问责不可让渡**（`R01`：**`90%` 用户与 `94%` 非用户认同**），将意图界定、验收标准与上线终审牢牢留在人类一侧，将原型试探、代码路径追踪、机械重构与带测试实现交予智能体，而**判断关键上下文信息（`T07`）与切分可审查工作块（`T13`）已从 2025 年的纯人类职责演变为 2026 年的人机共担**；与此同时，从业者对“协作”的理解分裂为**局部活动步骤观**、两极化的**工匠创造 vs. 彻底抽离个人偏好**以及将智能体管道化为主导流程的**全流程整体观**，叠加不随经验消退的过度依赖担忧（`58%`），预示着团队强制推行智能体化流程时将爆发深刻的角色与认同冲突。

## 论证链条与经验依据（Reasoning & Evidence）
1. **Step 1：2025 年早期顶尖实践者的三簇角色边界与“设计操作化”新专长（Sec. 3–4 & App. A, `ch03#L15-L48`, `ch04#L10-L99`, `ch05#L12-L21`, `[PDF pp. 6–9, 33–47]`）**：
   - 对 Armin Ronacher、Peter Steinberger、Mitchell Hashimoto 与 Simon Willison 四位非厂商关联资深工程师 2025 年实践长文做施特劳斯扎根编码，提炼出三大人类核心簇：（1）**意图形成**（目标/架构/技术栈决策归人）；（2）**设计操作化（Design Operationalization）**——通过上下文工程、提示约束、安全沙箱与“PR 级爆炸半径切块”打造可供智能体可靠行动的系统基座，构成区别于传统手写编码与被动监工的**全新核心工程能力**；（3）**评估与问责**（按 RACI 矩阵，智能体永远不能担任 `A` 即 Accountable；Willison 严词区分不负责任的 *vibe coding* 与可证明工作的 *vibe engineering*，斥责初级工程师甩出未经测试的巨型 AI PR 为“失职”）。
2. **Step 2：2026 年 $N=242$ 调查的 19 项角色切分转移与问责不变性（Sec. 5–6 & App. B, Tables 1–5 & 7–10, `ch05#L104-L137`, `ch06#L80-L865`, `ch14#L279-L476`, `ch15#L9-L105`, `[PDF pp. 11–18, 53–54]`）**：
   - **样本清洗分母**：2026-08-04 至 2026-09-15 自 413 份原始记录中剔除漏答过多（132 人）、直线作答（33 人）与注意力题 `T25` 失败者（6 人），得 **`N = 242` 名有效受访者**（63% 德国、14% 美国，德与非德均值差 $|\Delta M| \le 0.32$ 且极性 100% 一致；**`171` 名智能体活跃用户 [`71%`]** vs **`69` 名非用户 [`29%`]**；`59%` 使用 Claude Code/Codex CLI 等终端智能体，`41%` 每日多次调用）。
   - **19 项任务分配（Table 2，1=纯人类，3=对等，5=纯智能体）**：智能体用户将界定 AI 合规使用 `T24`（`M = 1.40`, `90%` H）、**上线前最终正确性裁决 `T23`（`M = 1.71`, `86%` H）**、任务合格标准 `T01`（`M = 1.88`, `83%` H）、工具选型 `T10`（`M = 1.89`）、重构决策 `T20`（`M = 2.13`）与有效证据定义 `T16`（`M = 2.12`）明确归人；将抛弃型原型 `T06`（`M = 4.17`, `84%` A）、机械重构清理 `T21`（`M = 4.01`, `78%` A）、追踪代码路径 `T05`（`M = 3.87`, `70%` A）与编码自测 `T17`（`M = 3.72`, `66%` A）明确归智能体；而 2025 年预测归人的**判定任务关键信息 `T07`（`M = 2.75 [2.58, 2.92]`）**与**切分可审查工作块 `T13`（`M = 3.21 [3.02, 3.40]`）**均被推翻并转向人机对等共享（`E`）。非用户组（Table 3）则全面偏向人类、零项确认归属智能体。
   - **问责共识与过度依赖悖论**：`R01`（智能体代码出错时开发者应负与亲手编写同等责任）获 **`90%` 用户（`M = 4.47`）与 `94%` 非用户（`M = 4.66`）**赞同（Table 9）；虽 `91%` 用户认可提效（`G01`, `M = 4.45`）且信任随使用强度提升（$r = 0.58$），但 **`58%` 用户担忧过度依赖 AI（`G02`, `M = 3.41`，呈双峰极化）**，且该担忧**不随使用强度增加而减弱**（Fig. 2）。
3. **Step 3：$n=154$ 自由文本揭示的“协作”三重维度与默契共在（Sec. 7–8 & 10.4–10.6, Table 6 & App. C, `ch08#L71-L267`, `ch09#L9-L31`, `ch10#L59-L97`, `[PDF pp. 22–29, 57–59]`）**：
   - 熟悉易检任务（`DC01`）中 `59%` 用户倾向清晰分工（`DIVIDE`），而陌生微妙且需维护的任务（`DC02`）中 **`78%` 用户倾向紧密协作（`COLLAB`, `M = 4.04`）**。
   - 经 8 轮人机受控开放编码析出三层语义：（1）**工程步骤层**（最高频目标为 `collab-for-codeunderstand` 理解代码 [37 例]、最高频手段为 `collab-by-interview` 追问智能体 [24 例] 与 `divide-by-phase` 分阶段交接 [24 例]；另有 7 例诉求保留纯手写 `solo-work` 空间以防评判能力退化且免遭同事嫌慢压力，`Q6` Block 228）；（2）**非工程个人偏好（14/154）**分裂为视软件为手艺、厌恶沦为“无聊审查盖章员”的工匠派（`Q8` Block 5363）与渴望“0% 协作 100% 外包、再不写一行代码”的抽离派（`Q9`, `Q13`）；（3）**全流程整体观（`holistic-*`）**将开发者重定义为“在流程之上工作”的管道编排者（orchestrator）或 Product Owner/QA（`Q14`, `Q15`）。作者据此批判“AI 自主权（autonomy）”是理论死胡同，主张以追求人机双向理解对齐的**“默契共在（togetherness）”**重构协作分析。

## 原文直引（Verbatim Quote）
> "• Design operationalization is a distinct engineering competence. Translating intent into agent-suitable structures is neither traditional coding nor passive oversight. It constitutes a new core engineering competence: designing systems in which agents can act reliably. • Accountability for outcomes is invariant under delegation. Across all four cases, the human holds himself fully accountable no matter how much work is delegated." `[PDF p. 8, ch04_4_results_1_2025_early_adopters_role-spl.md#L94-L98]`

> "Q8(Block 5363): [constraint-unsettledstyle Right now I am unsure about the whole development lifecycle. While I see benefits in using agents and delegating whole tasks to it, [collab-for-ownership it limits my own understanding of the existing solution and I fear to loose required knowledge]. [preference-making In addition it interferes with my personal taste, I like to be a developer, and I see software as craftsmanship. What is my value by only defining some tasks.] [constraint-selfdiscipline While still being responsible I have to motivate me to read code and concepts of another identity (the agent) and judge. [preference-worksatisfaction This quickly gets boring, repetitive] and leads to a situation where I just sign a contract where the machine says it works.]]" `[PDF p. 25, ch08_8_results_3_notions_of_collaboration.md#L204-L211]`

> "In particular, the holistic view implies that agentic coding may dominate the team process instead of being discretionary developer tool use and some of the personal styles may contradict what this new team process is going to demand. We expect both phenomena to become a source of tension and possible conflict for teams. ... Second, we believe the very notion of AI autonomy is a dead end. Agents are tools. They follow the developer's prompt. But they are also complex adaptive systems [29] and hence their behavior is difficult to predict." `[PDF p. 29, ch10_10_conclusions.md#L77-L80, #L92-L93]`

## 语境说明与局限提示
本研究为理解编码智能体落地后软件工程师内部的分层与再技能化提供了关键中层框架：它证明高资历、高自主权的资深工程师（样本中半数为高级/首席角色，`27%` 甚至运行自托管模型）能够通过“设计操作化”重构高端控制权，从而修正单线去技能化宿命论；但同时也从经验内部暴露出三道结构性裂痕——（1）“权力下放智能体、问责百分百归人”在时间压力下极易退化为受访者 `Q8` 自陈的“闭眼签字画押”（即 Doctorow 所称“责任黑洞”）；（2）样本通过社交网络与 LinkedIn 非概率招募（德国占 63%、男性占 87%、重度终端智能体用户密集），作者明确声明**不做总体统计代表性推断**（`[PDF pp. 2, 11, 27]`）；（3）第 3 步采用 Claude Opus 5 辅助恒定比较编码，虽由人类全权把控编码簿定义，但个别文本片段边界切分不宜直接当作精确词频统计使用（Sec. 7.4，`[PDF p. 22]`）。
