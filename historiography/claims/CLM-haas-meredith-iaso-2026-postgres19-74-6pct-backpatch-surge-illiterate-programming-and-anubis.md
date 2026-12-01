---
id: CLM-haas-meredith-iaso-2026-postgres19-74-6pct-backpatch-surge-illiterate-programming-and-anubis
type: claim
title: "Haas (2026) 论 LLM 刷洞致 PostgreSQL 19 回溯补丁暴涨 74.6% 延期并回滚三大特性、Meredith“文盲编程”、antirez 观念控制与 Iaso Anubis 反爬虫起义"
scholar: SCH-iaso-haas-meredith-oss-defense
work: "Robert Haas (Oct 30, 2026); Iris Meredith (Nov 22, 2026); antirez (2026); Xe Iaso Anubis & Aaron Nepenthes (2025–2026)"
year: 2026
debate: DEB-software-engineering-labor-process-and-ai-coding
stance: Open_Source_Commons_Gatekeeping
confidence: High
local_source_path: "sources/web-archive/indie-programmer-blogs-2026/haas-meredith-2026-10-11-postgres19-delay-and-illiterate-programming.md#L18-L43"
targets_cards:
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
  - CON-vibe-coding-and-agentic-verification-tax
  - CON-ai-sop-and-prompt-taylorism
supports:
  - CLM-liu-2026-120918-oss-bug-reports-curl-bounty-collapse-and-reproduction-validity-split
  - CLM-spracklen-iaso-2025-2026-slopsquatting-workslop-and-anubis-defense
updated_at: "2026-12-01"
---

> **[T1]** Haas (2026.10) 披露 LLM 刷洞令 Postgres 19 稳定分支提交增 61.5%、回溯补丁暴涨 74.6%（248→433），榨干审查带宽致十年来首次延期并回滚 3 项大特性；Meredith 批判“文盲编程”，Iaso 与 Aaron 以 Anubis 工作量证明网关和 Nepenthes 蜜罐反击 AI 爬虫。

## 1. 核心论断与定量证据 (Core Claim & Quantitative Evidence)
- **PostgreSQL 19 回溯补丁暴涨 `+74.6%` 打破十年准点发布纪录并迫使回滚 3 项重大特性**：PostgreSQL 核心提交者 **Robert Haas（2026 年 10 月 30 日）**（`sources/web-archive/indie-programmer-blogs-2026/haas-meredith-2026-10-11-postgres19-delay-and-illiterate-programming.md#L18-L32`）指出，随着开发者使用大模型批量扫描代码库挖掘边缘 bug，2026 年 4 月 8 日至 9 月 25 日期间 `REL_19_STABLE` 分支提交量从 2025 年同期的 `724` 次跃升至 **`1,169` 次（`+61.5%`）**，跨旧稳定分支的回溯补丁（back-patches）更从 **`248` 次飙升至 `433` 次（`+74.6%`）**。海量补丁彻底耗尽了核心提交者（committers）的人工审查与合并带宽，导致 **PostgreSQL 19 十年来首次未能按期在 9/10 月发布**，并迫使社区在最后关头忍痛回滚了 3 项已合并的重大新特性：**`UPDATE/DELETE FOR PORTION OF`（时态表更新）、`SQL/PGQ`（属性图查询）与 `ALTER TABLE ... MERGE/SPLIT PARTITION`**。
- **Iris Meredith“文盲编程（Illiterate Programming）”与 antirez“扮作 Linus 掌控观念”**：**Iris Meredith（2026 年 11 月 22 日）**（`#L33-L43`）化用 Donald Knuth 的“文学编程（Literate Programming）”，指出百依百顺（`"yes, boss"`）的编码智能体纵容糟糕架构，催生出既不理解代码也丧失系统理论建构（Naur 1985）的**“文盲编程（Illiterate Programming）”**；Redis 创始人 **antirez（Salvatore Sanfilippo, 2026）**（`sources/web-archive/programmer-blogs-twitter-hn-2026/antirez-2026-control-the-ideas.md#L11-L46`）则提出资深工程师必须像 **Linus Torvalds** 那样通过亲手编写 `DESIGN.md` 牢牢掌控系统观念，绝不向智能体让渡设计主权。
- **`Anubis`（SHA-256 PoW 网关）与 `Nepenthes`（马尔可夫胡言乱语蜜罐）的开源反爬虫起义**：**Xe Iaso（2025–2026）**（`sources/web-archive/ai-sop-slop-and-anubis-2026/iaso-anubis-nepenthes-2025-2026-anti-scraper-uprising.md#L11-L40`）开发了要求客户端完成 SHA-256 工作量证明以拦截暴力 AI 训练爬虫的网关 **`Anubis`**（获 **GNOME、KDE、FFmpeg、SourceHut** 部署），而 **Aaron** 开发了向违规爬虫无限投喂合成马尔可夫废话的迷宫蜜罐 **`Nepenthes`**。

## 2. 文献溯源与知识图谱定位 (Provenance & Graph Positioning)
- **原典定位**：`sources/web-archive/indie-programmer-blogs-2026/haas-meredith-2026-10-11-postgres19-delay-and-illiterate-programming.md#L18-L43`、`sources/web-archive/programmer-blogs-twitter-hn-2026/antirez-2026-control-the-ideas.md#L11-L46` 及 `sources/web-archive/ai-sop-slop-and-anubis-2026/iaso-anubis-nepenthes-2025-2026-anti-scraper-uprising.md#L11-L40`。
- **史学增量**：以 PostgreSQL 19 稳定分支 `+74.6%` 回溯补丁危机与 `Anubis`/`Nepenthes` 公地防卫闭环了开源基础设施的验证税与反圈地抗争。
