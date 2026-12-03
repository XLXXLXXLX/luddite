---
id: CLM-brooks-1995-ch4-reims-cathedral-conceptual-integrity-architecture-vs-implementation-and-os360-10-vs-150-men-mistake
scholar: SCH-brooks-frederick
local_source_path: "sources/monographs/brooks_1995_mythical_man_month/ch01_pages_26_50.md#L5-L100"
entities:
  - CON-software-routinization-and-structured-programming
  - CON-vibe-coding-and-agentic-verification-tax
  - THE-babbage-principle
debates:
  - DEB-software-engineering-labor-process-and-ai-coding
---

# CLM-brooks-1995-ch4-reims-cathedral-conceptual-integrity-architecture-vs-implementation-and-os360-10-vs-150-men-mistake

## [T1] 原子论断核心
[T1] Brooks (1995) 第4章以兰斯大教堂立论“概念完整性”为设计首要准则（以功能/概念复杂度比衡量），引Blaauw区分架构（System/360的`9`模型）与实现（PL/C编译器），自剖OS/360拒`10`人架构组`10`个月规范期而让`150`人提前上马致晚`3`个月的失误。

## [T2] 论断展开与一手引证

### 1. 兰斯大教堂（Reims Cathedral）概念完整性、功能/概念复杂度比值与架构/实现二分（`ch01_pages_26_50.md#L5-L89`）
- Frederick P. Brooks, Jr. 以 **Jean d'Orbais** 设计的兰斯大教堂经八代建筑师仍保持高度统一为例，论证**概念完整性（conceptual integrity）**是系统设计的首要原则，其终极判准是**功能与概念复杂度的比值**（对比功能庞杂的 OS/360 与概念极简却不易用的 TRAC、Algol 68）。
- 援引 **Gerrit Blaauw**，Brooks 严格区分**架构（architecture，规定发生“什么” `what`，如钟面或 **System/360 统一架构下的 `9` 种不同硬件实现模型**及美标 Fortran IV）**与**实现（implementation，规定“如何”实现 `how`，如康奈尔大学 **R. W. Conway** 团队在外部架构约束下构建的 **PL/C 编译器**）**，论证概念完整性要求架构必须出自单一头脑或极少数共鸣头脑（“建筑师贵族”），同时外部架构约束反而能激发实现团队的创造力。

### 2. OS/360 控制程序的“数百万美元失误”（`10` 人架构团队 `10` 个月 vs `150` 人控制程序团队提前动工致晚点 `3` 个月）（`#L90-L100`）
- Brooks 自述在 OS/360 开发中犯过一次**“数百万美元的失误”（`"a multimillion-dollar mistake"`）**：当时拥有 **`10` 名骨干**的架构经理主张用 **`10` 个月**先写好规范，期间让控制程序团队的 **`150` 人**暂做外围研究；而控制程序经理要求立即让 **`150` 人**动工编写规范。Brooks 因不愿让 `150` 人等待而采纳后者，结果完全应验了架构经理的警告——**控制程序不仅未能按期交付，反而逾期 `3` 个月，且质量大幅劣化**。
