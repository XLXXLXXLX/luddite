---
source_url: "http://rhaas.blogspot.com/2026/10/postgres-19-is-late-and-its-ais-fault.html"
retrieved_at: "2026-11-28"
published_date: "2026-10-30"
author: "Robert Haas（PostgreSQL 资深核心 Committer、Databricks 首席工程师，rhaas.blogspot.com）& Iris Meredith（云与数据工程师，deadsimpletech.com，2026-11-22）"
edition_note: "双篇一线系统/数据工程师博客对勘档案，非全文复制。均经 HTTP 200 直接读取：（1）Robert Haas 文发表于 2026-10-30（含评论区共约 1,775 词，正文同步刊于 Neon 博客并存于作者十年个人站 rhaas.blogspot.com，Lobste.rs 53 pts）；（2）Iris Meredith 文 https://deadsimpletech.com/blog/illiterate-programming 发表于 2026-11-22（约 2,330 词，Lobste.rs 49 pts）。"
epistemic_tier: "B级"
title: "Robert Haas & Iris Meredith (2026-10 / 11)：审查带宽挤兑与“文盲式编程”——PostgreSQL 19 因 AI 漏洞潮被迫延期回滚，及不读书程序员的沟通溃败"
---

# 核心维护者审查挤兑与“文盲式编程”：Robert Haas 论 PostgreSQL 19 延期与 Iris Meredith 论代码作为人类书写沟通（2026-10 / 2026-11）

- **文献一 URL**：<http://rhaas.blogspot.com/2026/10/postgres-19-is-late-and-its-ais-fault.html>（Robert Haas，2026-10-30）
- **文献二 URL**：<https://deadsimpletech.com/blog/illiterate-programming>（Iris Meredith，2026-11-22，约 2,330 词）

## 1. 核心劳动负担与协作摩擦机制拆解

### A. Robert Haas：发现缺陷零成本 vs 人类 Committer 审查修复高成本的不对称危机
1. **打破十年准点发布铁律与三大核心特性晚期回滚**：
   过去十年间，PostgreSQL 大版本发布严格锁定在每年 9 月中旬至 10 月中旬之间；但 2026 年 **PostgreSQL 19 被迫推迟至 11 月甚至更晚**，且在 8 月 27 日至 9 月 15 日的 Beta 晚期罕见地连续回滚了三项重磅新特性（`UPDATE/DELETE FOR PORTION OF`、`SQL/PGQ` 属性图查询、`ALTER TABLE … MERGE/SPLIT PARTITION`）。
2. **精确 Git 提交统计揭示的“反向补丁洪峰”**：
   Haas 统计了每年 4 月 8 日特性冻结（feature freeze）至 9 月 25 日同期的官方分支提交量：
   - **2025 年同期**：`master` 分支 1,037 次提交，`REL_18_STABLE` 724 次，向更老版本 `REL_17_STABLE` 回溯修补（back-patch）**248 次**；
   - **2026 年同期**：`master` 分支 1,443 次，`REL_19_STABLE` 激增至 **1,169 次（回溯补丁暴涨逾 60%）**，向更老稳定版 `REL_18_STABLE` 回溯修补达 **433 次（同比暴涨逾 74%）**！
3. **审查瓶颈的微观机制（“人类并没有在一年内变聪明”）**：
   外部互联网用户用大模型扫描 PostgreSQL 积攒四十年的历史代码，使发现深层边界 Bug 的难度骤降；但**修 Bug 与审代码的瓶颈丝毫未变**——大模型草拟的补丁往往不符合 PostgreSQL 严苛的内核标准甚至本身是错的，必须由极少数人类核心 Committer 逐行审查、重写并合入。海量历史分支安全与缺陷修复抽干了核心维护者原本用于打磨 v19 新特性的审查注意力，最终导致重大特性晚期流产与发版延期。

### B. Iris Meredith：《Illiterate Programming》（2026-11-22）——当“不阅读、零好奇心”的程序员遇上顺从迎合的管理层指令
1. **代码首先是写给人类的散文沟通，其次才是机器指令**：
   驻新西兰惠灵顿的数据与云工程师 Iris Meredith（`deadsimpletech.com`）从唐纳德·克努特“文学化编程（Literate Programming）”的反面切入，提出尖锐批评：代码库的宏观模块划分与段落流转本质上与长篇散文写作完全同构——不可读、不可理解的代码即便眼下能跑，长期看也是废品。优秀工程沟通的前提是对读者心智与外部世界抱有好奇心（能钻进阅读者脑中预判歧义）。
2. **“唯命是从”的劣币驱逐良币**：
   作者控诉职场中大量拒绝深度阅读与严谨书面沟通的程序员，不仅在日常协作中制造极其高昂的沟通摩擦与不可维护的烂代码，更在管理层胡乱下达违背物理/工程常识的指令（inane diktats）时展现出惊人的就业优势——他们从不质疑，只会微笑着点头说“好的老板（yes, boss）”，迅速糊出一堆无法阅读、无法维护但表面“有活在干”的产出；而不愿放弃可理解性与沟通底线的工程师反而被排挤为“难相处、不合群”。

## 2. 精确原文短引

> "In other words, the number of commits being back-patched not just to the release in progress but also to at least one prior release jumped by more than 74% in a single year... LLMs can draft fixes, but those fixes aren’t always correct or compliant with PostgreSQL standards. So, they still need to be reviewed and committed by humans, and those humans have not gotten any smarter between 2025 and 2026." — Robert Haas (2026-10-30)

> "A codebase, in short, is a written communication to a reader first and something executed by a machine second... Unfortunately, our non-reading colleagues have one major advantage over us in the job market in that they can usually be relied on to smile and nod and say 'yes, boss' to whatever inane diktats have come down from management on any given day." — Iris Meredith (2026-11-22)

## 3. 在场见证与外推边界（Epistemic Boundary）

- **在场见证（高信度定量与亲历）**：Robert Haas 本人即为 PostgreSQL 资深 Committer，其给出的 `2025 vs 2026` 4 月 8 日–9 月 25 日各分支精确 commit 数及三项回滚特性名单具有准一手档案价值（且与 `daniel.haxx.se` 上 curl 项目的漏洞报告洪峰形成完美跨项目互证——区别在于 Postgres 收到的是大量真实陈年 Bug，同样挤爆维护者带宽）。
- **边界限定**：Iris Meredith 文中包含较强的文化精英主义修辞（如批评同行不读文学经典），引用时应剥离其个人文学品味褒贬，严格聚焦其对“代码可读性即书面沟通”与“无脑服从管理指令产出垃圾代码”的组织机制分析。
