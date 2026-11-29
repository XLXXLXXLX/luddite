---
id: CLM-kraft-1977-structured-programming-and-chief-programmer-deskilling
type: claim
scholar: SCH-kraft-philip
work_title: "Programmers and Managers: The Routinization of Computer Programming in the United States"
publication_year: 1977
source_tier: A
local_source_path: "sources/monographs/kraft_1977_programmers_and_managers/ch02_pages_51-75.md#L781-L948"
original_pages: "Introduction pp. 9–10 (PDF pp. 18–19); Ch. 1 pp. 20–27 (PDF pp. 29–36); Ch. 3 pp. 51–63 (PDF pp. 60–72); Ch. 6 pp. 99–101 (PDF pp. 108–110); Appendix pp. 108–110 (PDF pp. 117–119)"
targets_cards:
  - CON-software-routinization-and-structured-programming
  - CON-deskilling-labor-process
debate: DEB-software-engineering-labor-process-and-ai-coding
perspectives:
  - marxist-labor-process
  - ethnographic-micro
  - sts-technopolitics
supports:
  - CLM-braverman-1974-separation-of-conception-and-execution
  - CLM-braverman-1974-machinery-as-capital-control-tool
  - CLM-kraft-1977-systems-analyst-coder-fragmentation-and-professionalism
rebuts: []
qualifies: []
---

## 核心论断命题（Thesis）
曾作为企业自动化与裁汰文书/蓝领岗位排头兵的计算机程序员，在软件诞生仅一代人之内便经历了**“去技能化者自身的去技能化（the de-skiller de-skilled）”**：尽管计算机科学家（如 Edsger Dijkstra、David Gries）提出**结构化编程（structured programming）**的学术初衷是提升程序逻辑的数学清晰度并扩展程序员理解力，但在资本主义盈利与劳动力控制逻辑筛选下，电子数据处理（EDP）管理层将结构化编程、**模块化（modularization）**与**主程序员团队（Chief Programmer Team, CPT）**锻造为“没有传送带的软件装配线”——通过把程序员允许使用的控制流严格限制在顺序、条件分支与循环三种预设逻辑内，首次在脑力劳动内部实现了对**“思维方式与决策模式”的工业化标准统一**，消除了管理层对个人工匠式程序员的依赖，使大多数编码岗位可由培训数月、薪资低三分之一的年轻初级人员随时替换。

## 论证链条与经验依据（Reasoning & Evidence）
1. **科学家学术意图与管理层阶级筛选的分析性切割（Intro & Appendix, `ch00_pages_1-25.md#L663-L698`, `ch04_pages_101-125.md#L773-L848`, `[pp. 9–10, 108–110 / PDF pp. 18–19, 117–119]`）**：克拉夫特并未将结构化编程简单斥为阴谋，而是区分了 Böhm-Jacopini 定理与 Dijkstra 反 `GOTO` 宣言的学术认知目标与企业应用现实——在雇佣制下，决定何种软件科学创新以何种组织形态落地于成本削减与雇员规训的，是 EDP 经理而非计算机科学家。
2. **35 岁成本替换线与罐装软件的生产局限（Ch. 1 & Ch. 3, `ch01_pages_26-50.md#L557-L568`, `ch02_pages_51-75.md#L597-L675`, `[pp. 27, 54–56 / PDF pp. 36, 63–65]`）**：早在 1959 年 SDC 研讨会上，管理顾问便公开把“将程序员彻底从编写运行程序中清除出去”奉为终极理想；深度访谈揭示了残酷的账本算计——工作六七年、年薪涨至 1.5–1.6 万美元的 35 岁老程序员面临被“回收（recycled）”淘汰，因为刚出校门的毕业生经五六个月培训即可按 1 万美元年薪承担常规模块任务。预封装“罐装程序（canned programs）”仅标准化了软件**消费**，唯有改造编程本身的劳动过程才能标准化软件**生产**。
3. **结构化编程与模块化：对“思维逻辑”的流水线切分（Ch. 3 & Ch. 6, `ch02_pages_51-75.md#L771-L875`, `ch04_pages_101-125.md#L342-L416`, `[pp. 57–59, 99–100 / PDF pp. 66–68, 108–109]`）**：在结构化编程普及前，分析师/程序员/编码员的头衔边界在日常作业中处处重叠；结构化编程禁止跨模块自由跳转与越权调用数据集，犹如限制电视机装配工只能按工程师指定阻值焊接特定电阻，使复杂系统拆解为大量互不知晓全局的独立黑箱“模块（modules）”，并将差错从难以捉摸的个人特质（idiosyncratic）转化为任何人皆可按规排查的系统性常规错误。
4. **主程序员团队（CPT）的“外科手术室”威权等级制与车间实证（Ch. 3, `ch02_pages_51-75.md#L876-L1052`, `[pp. 59–63 / PDF pp. 68–72]`）**：剖析 IBM 联邦系统部 Harlan Mills 与 F. Terry Baker（1972《纽约时报》项目）推广的 CPT 编制——主程序员独占概念架构与核心编码；备份程序员（Backup Programmer）兼任学徒与防止主程序员跳槽的“替代保险”；编程图书管理员专司文书归档；外围程序员则在严密监督下填写局部代码。对同班结业的两名年轻高中女编码员的访谈显示，她们每日 11:42 准时结伴午餐，却因分属局部 PL/I 维护与底层汇编模块而彼此完全无法理解对方的工作内容。

## 原文直引（Verbatim Quote）
> "Indeed, the principle was simple: if managers could not yet have machines which wrote programs, at least they could have programmers who worked like machines. Until human programmers were eliminated altogether, their work would be made as machine-like-that is, as simple and limited and routine-as possible." `[Chapter 3, Book p. 57 / PDF p. 66, ch02_pages_51-75.md#L781-L786]`

> "Structured programming, in short, has become the software manager's answer to the assembly line, minus the conveyor belt but with all the other essential features of a mass-production workplace: a standardized product made in a standardized way by people who do the same limited tasks over and over without knowing how they fit into a larger undertaking." `[Chapter 3, Book p. 59 / PDF p. 68, ch02_pages_51-75.md#L869-L875]`

> "It is all here, quite plain and quite explicit: the major division between conceptual and routine tasks; a "Backup Programmer" who acts as both apprentice and potential replacement for the chief creative (and supervisory) worker; the modularization, i.e., fragmentation and standardization of work into routine segments." `[Chapter 3, Book p. 60 / PDF p. 69, ch02_pages_51-75.md#L925-L930]`

> "Structured programming makes it possible to organize programming along the lines of industrial rather than craft production. In this case, what is standardized is not a material product like an automobile or a package of breakfast cereal or a bank statement. What is standardized is a mode of thought, a logic, a pattern of decision-making." `[Chapter 6, Book p. 99 / PDF p. 108, ch04_pages_101-125.md#L364-L370]`

## 语境说明与局限提示
本论断是软件劳动过程社会学的开山之作，首次证明工业资本主义拆解技艺、实现可替换控制的逻辑并不止步于体力制造与普通文书，同样指向高技术脑力核心层。阅读与援引时须注意两重历史边界：（1）克拉夫特本人在第 3 章末尾（`[p. 62 / PDF p. 71]`）留有审慎限定，承认当时的编程“主要仍是一种心智技能，至少目前还不等同于流水线工作”；（2）正如计算史家 Nathan Ensmenger（2010）后续依托行业档案所修正的，克拉夫特在相当程度上把 Baker 等管理学宣传文本（如事后因缺陷被替换的《纽约时报》CPT 样板）当成了普遍车间现实，低估了软件“适应性维护”的异质复杂性以及程序员凭借高流动率与非正式拒斥文档对“软件工厂”体制的持续瓦解。
