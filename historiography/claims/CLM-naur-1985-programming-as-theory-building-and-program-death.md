---
id: CLM-naur-1985-programming-as-theory-building-and-program-death
type: claim
scholar: SCH-naur-peter
work_title: "Programming as Theory Building (Microprocessing and Microprogramming 15(5), 1985, pp. 253–261; Euromicro 84 Keynote)"
publication_year: 1985
source_tier: A
local_source_path: "sources/articles/naur_1985_programming_as_theory_building/ch00_pages_1-9.md#L514-L613"
original_pages: "pp. 253–261 (PDF pp. 1–9)"
targets_cards:
  - CON-ai-sop-and-prompt-taylorism
  - CON-vibe-coding-and-agentic-verification-tax
  - EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
debate: DEB-software-engineering-labor-process-and-ai-coding
perspectives:
  - sts-technopolitics
  - ethnographic-micro
  - marxist-labor-process
  - historical-comparative
supports:
  - CLM-brooks-1995-brooks-law-conceptual-integrity-and-no-silver-bullet
  - CLM-ensmenger-2010-nato-1968-software-crisis-and-routinization-limits
  - CLM-yu-moon-2026-junior-to-senior-pathway-erosion-in-se
rebuts: []
qualifies:
  - CLM-kraft-1977-structured-programming-and-chief-programmer-deskilling
  - CLM-kim-yegge-2025-vibe-coding-chop-and-head-chef-orchestration
---

## 核心论断命题（Thesis）
编程的本质目的与首要产出并非制造源代码文本、规格说明书或辅助文档（“文本生产观”），而是由人类程序员团队在头脑中建构并持有一套关于“现实世界事务如何映射并由程序执行予以支撑”的默会**理论（Theory，吉尔伯特·赖尔意义上的理智认识能力）**。由于该理论建立在对现实情境相似性的非规则化直觉把握之上，不仅任何固定步骤的“编程方法（标准作业程序 SOP）”都注定沦为幻觉，而且一旦掌握该理论的程序员团队解散，即便程序仍在机器上正常跑出结果，**“程序死亡（program death）”**便已发生——仅凭存留源码与完备文档实现“程序复活”在原则上严格不可能，新世代程序员唯有在老一代理论持有者的密切指导与亲手实践中方能完成理论传承，故工业管理层将程序员视作受规程控制、低责任且可轻易替换的生产零件从根本上违背软件演化的认识论规律。

## 论证链条与经验依据（Reasoning & Evidence）
1. **两起大型软件演化现场案例：完备源码与详尽文档无法承载核心设计理论（`ch00_pages_1-9.md#L98-L187`, `[PDF p. 2]`）**：
   - **案例一（编译器语言扩充与十年腐烂）**：团队 B 为实现语言小幅扩充 $L+M$，签约获取原编译器开发团队 A 的全部带注释源码、详尽设计讨论文档及人工顾问支持。设计审查中，即便高度投入的团队 B 仍屡次无视现有编译器结构内建且已在文档中长篇阐明的机制，提出破坏原结构简洁性的外挂补丁方案，全赖团队 A 成员凭在场理论一眼识破并给出结构内解法；其后该编译器移交无团队 A 指导的其他程序员维护约 10 年，原初强有力的架构虽仍可见，却已被各式无定形增补（amorphous additions）彻底架空失效。
   - **案例二（20 万行工业实时监控系统排障）**：在按传感器环境逐套定制交付的约 200,000 行实时工业监控系统中，自设计期起全职浸润数年的安装与故障诊断程序员仅凭现成心智知识与带注释源码即可高效排障（甚至想不出还有何种额外文档有用）；而握有全套系统文档与厂商培训的客户侧运维程序员团队却频繁因对既有文档理解不足陷入困境，须向原班团队求助方能迎刃而解。
2. **赖尔（Ryle）心智理论、反规则无限倒退与三大超越性维度（`ch00_pages_1-9.md#L188-L361`, `[PDF pp. 2–4]`）**：
   - 援引 Gilbert Ryle《心的概念》（1963）与 Thomas Kuhn（1970）对科学范式例题的分析：遵循规则本身就有高明与拙劣之分，若智能行为依赖规则，就必须制定“如何遵循规则的规则”，陷入荒谬的**无限倒退（infinite regress）**；把握理论仰赖识别现实世界情境间的相似性（如同辨认人脸、旋律或酒味），在原则上不可形式化为有限规则或判据。
   - 拥有程序理论的程序员在三个本质领域必然超越一切书面文档：① 能双向解释程序每一局部/整体结构与现实世界活动的映射，并基于对整个现实世界的理解裁断哪些外部事务与程序相关；② 能为程序每一局部何以如此提供最终植根于直接直觉判断的理由；③ 面对现实变化提出的新修改需求时，能感知其与既有运行机制的相似性，从而避开虽满足外部输入输出却破坏长期生命力的“未整合补丁（unintegrated patches）”（`#L479-L513`, `[PDF pp. 5–6]`）。
3. **“程序生—死—复活”周期律、师徒带教必要性与对工业泰罗制管理观的批驳（`ch00_pages_1-9.md#L514-L836`, `[PDF pp. 6–9]`）**：
   - **死亡与学徒传承**：团队解散即触发程序死亡；新程序员仅读代码与文档不足以接管系统，必须像学乐器演奏一样在掌握理论的资深者监督指导下亲手实践并探讨程序与现实边界；仅靠文档逆向“复活”死程序严格不可能，往往不如推倒重写。
   - **拒斥机械方法与可替换零件论**：结合 Feyerabend（1978）、Medawar（1982）、Polya（1957）及 Floyd 等人（1984）对五种软件开发方法的实证研究，指出个人所持理论无内在分块与固定顺序，规定动作序列与文档产出的“正确编程方法”并不存在；批评 Oskarsson（1982）分析大型商业系统修改时完全无视 500 名受雇程序员的资历与决策分布，直指工业管理层将人脑类比为按规程运转的机器、把程序员当作低责任可替换组件的做法必须废止，程序员须获授等同于工程师与律师的永久专业人员与管理者地位。

## 原文直引（Verbatim Quote）
> "Accepting that programs will not only have to be designed and produced, but also modified so as to cater for changing demands, it is concluded that the proper, primary aim of programming is, not to produce programs, but to have the programmers build theories of the manner in which the problems at hand are solved by program execution." `[PDF p. 1, ch00_pages_1-9.md#L15-L21]`

> "For a program to retain its quality it is mandatory that each modification is firmly grounded in the theory of it." `[PDF p. 6, ch00_pages_1-9.md#L504-L506]`

> "The building of the program is the same as the building of the theory of it by and in the team of programmers. ... The death of a program happens when the programmer team possessing its theory is dissolved. ... Revival of a program is the rebuilding of its theory by a new programmer team." `[PDF p. 6, ch00_pages_1-9.md#L525-L538]`

> "It follows that on the Theory Building View, for the primary activity of the programming there can be no right method." `[PDF p. 7, ch00_pages_1-9.md#L649-L651]`

> "At the level of industrial management these views support treating programmers as workers of fairly low responsibility, and only brief education. On the Theory Building View the primary result of the programming activity is the theory held by the programmers." `[PDF p. 8, ch00_pages_1-9.md#L776-L781]`

## 语境说明与局限提示
本文原系图灵奖得主、ALGOL 60 报告主编 Peter Naur 于 1984 年 8 月哥本哈根 Euromicro 84 大会发表的特邀主旨演讲（1985 年正式刊印），原针对 1970–1980 年代结构化编程方法热潮与“软件工厂”流水线管理思潮而发。在 2022–2026 年大语言模型与编码智能体转型中，该文成为解释三大当代悖论的基石性认识论文献：（1）为何不读代码的 `vibe coding` 与外部零理解倾倒的智能体 PR 虽能跑通局部测试，却以“未整合补丁”加速代码库过早“程序死亡”；（2）为何企图用一页 `AGENTS.md` / `CLAUDE.md` 散文规则（AI SOP / 提示词泰罗制）替代人类在场直觉裁量屡屡失灵；（3）为何斩断初级工程师在资深者监督下亲手试错的学徒通道（LPP）会瓦解下一代维护者建构系统理论的能力。局限提示：本文属基于作者长期大型系统工程观察与分析哲学推演的定性认识论论文，未开展受控实验或大规模定量统计（Naur 本人在第 7 节亦指出严格受控实验成本高昂），且其“赋予程序员等同律师/工程师的永久高地位”属职业规范诉求，在资本主义企业跨国劳动套利与风投短期估值约束下的现实制度阻力需结合 Kraft、Ensmenger、Amrute 与 2026 年实证研究共同审视。
