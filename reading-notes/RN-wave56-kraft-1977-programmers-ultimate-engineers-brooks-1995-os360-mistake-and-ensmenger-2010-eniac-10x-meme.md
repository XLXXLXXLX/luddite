---
id: RN-wave56-kraft-1977-programmers-ultimate-engineers-brooks-1995-os360-mistake-and-ensmenger-2010-eniac-10x-meme
title: "Wave 56 深读札记（三）：Kraft (1977) 程序员作为去技能化“终极工程师”、Brooks (1995) 兰斯大教堂概念完整性与OS/360数百万美元失误及 Ensmenger (2010) ENIAC女程序员与10倍速程序员迷因"
date: "2026-12-04"
sources:
  - "sources/monographs/kraft_1977_programmers_and_managers/ch01_pages_26-50.md#L7-L240"
  - "sources/monographs/brooks_1995_mythical_man_month/ch01_pages_26_50.md#L5-L100"
  - "sources/monographs/ensmenger_2010_computer_boys_take_over/ch05_the_computer_boys_take_over.md#L6-L160"
claims:
  - CLM-kraft-1977-ch1-against-shepard-hebden-clerical-myth-engineers-as-management-extensions-and-programmers-ultimate-engineers
  - CLM-brooks-1995-ch4-reims-cathedral-conceptual-integrity-architecture-vs-implementation-and-os360-10-vs-150-men-mistake
  - CLM-ensmenger-2010-ch1-tukey-software-heterogeneity-eniac-women-coders-1961-datamation-gap-and-10x-programmer-acm-10usd
---

# Wave 56 深读札记（三）：Kraft (1977) 程序员作为去技能化“终极工程师”、Brooks (1995) 兰斯大教堂概念完整性与OS/360数百万美元失误及 Ensmenger (2010) ENIAC女程序员与10倍速程序员迷因

## 一、Kraft (1977) *Programmers and Managers* 第一章：批判 Shepard/Hebden“文员论”与程序员作为将他人劳动常规化的“终极工程师”（`ch01_pages_26-50.md#L7-L240`）

1. **批判 Jon Shepard 与 John Hebden 将软件人员简单贴上“文员”（clerical）标签的管理心理学武器**：
   - Philip Kraft 剖析了社会学界对软件工人阶级位置的早期误读：**Jon Shepard** 在大型保险公司调研中发现程序员、系统分析师乃至高级计算机操作员按薪资水平均属“中层管理”（middle management），却强行将其归为“计算机技术创造的新型文员”（Kraft 痛批其陷入“没有人的工程学”技术神秘主义）；英国学者 **John Hebden** 则把软件人员一分为二——服务高层管理者的系统分析师与服务分析师的编码员/程序员。Kraft 指出，将程序员定义为“文员”实际上是管理层用来**将软件工人沿企业科层向下压制的心理武器**。
2. **工程师作为“管理层的延伸工具”与程序员作为消灭熟练机工及白领岗位的“终极工程师”（Ultimate Engineers）**：
   - 援引 **David Noble（《设计美国》）**与 **Harry Braverman（`1974`）**，Kraft 指出自 19 世纪末以来，现代工程师在劳动过程中扮演双重社会角色：（1）重新设计并拆解他人工作任务以扩大管理层控制；（2）将工作简化至可由低技能工人或机器替代（机器虽在萧条期无法被解雇，但不会罢工、不受工时法限制、不建工会）。
   - 在此意义上，**“计算机程序员是终极工程师”（`"In this sense, computer programmers are the ultimate engineers"`）**：资本雇佣软件专家搜寻一切可标准化的常规活动，从而用自动化系统消灭了**电话接线员、计费文员、熟练机械师（通过数控机床 `numerical control`）、铁路/航空调度员以及打字员（通过文字处理设备 `word processing`）**——随后程序员自身的工作也沦为管理层常规化与去技能化的对象。

## 二、Brooks (1995) *The Mythical Man-Month* 第四章：兰斯大教堂“概念完整性”、架构与实现的贵族/民主分工及 OS/360“数百万美元失误”（`ch01_pages_26_50.md#L5-L100`）

1. **Jean d'Orbais 兰斯大教堂（Reims Cathedral）、功能/概念复杂度比值与架构师“新智力贵族”之辩**：
   - Frederick P. Brooks, Jr. 以 **Jean d'Orbais** 规划的**兰斯大教堂**经八代建筑师仍保持高度统一为例，提出**“概念完整性（conceptual integrity）是系统设计中最重要的考量”**，其终极判准是**功能与概念复杂度的比值**（对比功能极丰但概念繁复的 **OS/360**，以及初等概念极简却不直白易用的 **Mooers TRAC** 与 **Algol 68**）。
   - 为在大型项目中兼顾概念完整性与多手协作，Brooks 援引 **Gerrit Blaauw** 严格区分**架构（architecture，规定发生“什么” `what`，如钟面指针或 **System/360 的 `9` 种不同硬件实现模型**及美标 Fortran IV）**与**实现（implementation，规定“如何”实现 `how`，如康奈尔大学 **R. W. Conway** 团队在严格外部架构约束下高效构建的 **PL/C 编译器**）**，论证少数架构师虽构成规定外部规范的“贵族”，但实现架构同样需要高度创造力。
2. **OS/360 控制程序“数百万美元的惨痛失误”：`10` 人架构团队 `10` 个月 vs `150` 人控制程序团队提前上马导致逾期 `3` 个月且质量低劣**：
   - Brooks 坦承其在开发 OS/360 时犯过一次**“数百万美元的失误”（`"a multimillion-dollar mistake"`）**：当时架构经理拥有 **`10` 名优秀骨干**，主张花 **`10` 个月**先把规范写好，这期间让控制程序团队的 **`150` 人**先做其他辅助研究；而控制程序经理要求立即让 **`150` 人**动手编写规范、由架构团队协调。Brooks 因贪图进度表并担心 `150` 人闲置而采纳了后者，结果正如架构经理预言：**控制程序不仅未能按时完成，反而晚了 `3` 个月，且概念混乱、质量远低于预期**。

## 三、Ensmenger (2010) *The Computer Boys Take Over* 第一章：Tukey“软件”异质性定义、ENIAC 女性编码员、`1961` 年人才缺口与“10 美元入 ACM 自封程序员”（`ch05_the_computer_boys_take_over.md#L6-L160`）

1. **Andrei Ershov 的“16 世纪识字教士”比喻、John Tukey 对“软件”的否定性定义与“软件没有摩尔定律”**：
   - Nathan L. Ensmenger 引述苏联计算机科学家 **Andrei Ershov（`1972`）**将程序员特权比作“16 世纪识字之人”，指出当代计算行业从业人数**已超过所有其他工程与建筑领域的总和**；针对计算机史偏重硬件的盲区，Ensmenger 追溯统计学家 **John Tukey** 对“软件”（`"software"`）的否定性定义（计算机系统中一切非硬件要素），指出到 `1960` 年代末软件已涵盖文档、开发方法论与组织流程，**“对大多数机构而言，软件已变成计算机本身”**，且与越变越小越廉价的硬件相反，**“软件技术没有摩尔定律”（`"There is no Moore's Law for software technology"`）**。
2. **ENIAC 女性“编码员”（coders）的性别化低估、`1961` 年 *Datamation* 危机修辞与“10 倍速程序员 / 10 美元入 ACM”职业边界冲突**：
   - 第一代软件劳动者是二战 **ENIAC 项目的女性“编码员”（coders）**：在硬件至上的地位等级中，插拔面板状如电话交换台，使管理层将编程误判为低技能的女式文书/接线工作，直至 **Maurice Wilkes** 惊觉调试将耗去余生大部分时间，编程才被神化为“黑魔法”（black art）。
   - 商业计算扩张在 `1950` 年代末至 `1960` 年代引爆“编程劳动力危机”：**`1961` 年**行业期刊 ***Datamation*** 警告“编程缺口”（programming gap），`1962` 年 Daniel McCracken 警告“软件动荡”，`1960` 年代中期 ***Fortune*** 杂志报道编程已成为**“全美薪资最高的技术职业”**，同时出现“人员既短缺又过剩”的悖论、影响深远的**“10 倍速程序员”（`"10x programmer"` 生产力差距迷因）**，以及业内对缺乏准入认证的抱怨：**“任何人只要花 `10` 美元加入 ACM（美国计算机协会），就能自封为计算机程序员”**。
