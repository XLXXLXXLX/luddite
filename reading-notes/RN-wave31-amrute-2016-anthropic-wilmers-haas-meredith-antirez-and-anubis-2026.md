---
id: RN-wave31-amrute-2016-anthropic-wilmers-haas-meredith-antirez-and-anubis-2026
type: reading_note
title: "Wave 31 精读札记：Amrute (2016) 论柏林印度 IT 工“认知无产阶级”、Anthropic (2026) 45 分钟自主运行时长与 Wilmers 58 企离岸外包削减、Haas (2026.10) Postgres 19 回溯补丁暴涨 74.6% 延期、Meredith“文盲编程”与 Iaso Anubis 防御起义"
sources:
  - "sources/monographs/amrute_2016_encoding_race_encoding_class/ch01_pages_26-50.md"
  - "sources/web-archive/labor-sociology-tech-workers-2026/anthropic_economic_index_2026_cadences_autonomy_enterprise.md"
  - "sources/web-archive/indie-programmer-blogs-2026/haas-meredith-2026-10-11-postgres19-delay-and-illiterate-programming.md"
  - "sources/web-archive/programmer-blogs-twitter-hn-2026/antirez-2026-control-the-ideas.md"
  - "sources/web-archive/ai-sop-slop-and-anubis-2026/iaso-anubis-nepenthes-2025-2026-anti-scraper-uprising.md"
updated_at: "2026-12-01"
---

# Wave 31 精读札记：种族化认知劳工（Amrute 2016）、Anthropic 2026 经济指数与 MIT Wilmers 58 企调查、PostgreSQL 19 审查过载延期（Haas & Meredith 2026）、antirez 观念控制与 `Anubis`/`Nepenthes` 反爬虫起义

## 1. Sareeta Amrute (2016) *Encoding Race, Encoding Class* 与 2026 年 AI 对全球外包/软件劳动的冲击（Anthropic 2026 & Wilmers 2026）
- **批判萨拉辛“民俗基因组学”与“细胞化时间（cellular time）”认知无产阶级**（`sources/monographs/amrute_2016_encoding_race_encoding_class/ch01_pages_26-50.md#L9-L95`）：Amrute 从 2010 年德国央行高管蒂洛·萨拉辛（Thilo Sarrazin）排外畅销书切入，拓展佛朗哥·“比佛”·贝拉尔迪（Franco "Bifo" Berardi）的**“认知无产阶级（cognitariat）”**概念，指出当代印度签证程序员**“把整天的时间都献给资本，却只在时间被切割为细胞化片段（cellular）的时刻才获得报酬”**（`#L62-L71`）。
- **Anthropic 2026 经济指数（`235,000` 用户 / `400,000` 会话）与 MIT Nathan Wilmers `58` 家企业 / `66` 场访谈**（`sources/web-archive/labor-sociology-tech-workers-2026/anthropic_economic_index_2026_cadences_autonomy_enterprise.md#L19-L70`）：
  1. Anthropic 2026 年报告显示，在对 **`235,000` 名用户（每周活跃使用达 `20` 小时）** 与 **`400,000` 个 Claude Code 编码会话**的追踪中，第 99.9 百分位（top-decile/tail）自主无中断运行时长在三个月内从 **`<25 分钟`翻倍至 `>45 分钟`**，资深用户的完全自动批准（full auto-approve）比例从 **`20%` 升至 `>40%`**，但同时伴随着更频繁的人工紧急打断以及智能体主动停下请求澄清的频率翻倍（`>2x`）；夜间与周末提示词高度集中于美国劳工统计局（BLS）**顶层四分之一高薪职业群体**（`#L23-L48`）。
  2. 麻省理工学院社会学家 **Nathan Wilmers（2026 年 11 月 23 日《Working with AI》报告，涵盖 `58` 家企业的 `66` 场深度访谈）** 发现：截至 2026 年底，企业界**极少发生因 AI 直接导致的本土正式员工裁员，但普遍出现初级岗位招聘放缓（entry-level hiring slowdowns）以及对离岸外包承包商的深度削减（deep cuts to offshore contractors）**，恰与 Amrute 与 Shestakofsky 笔下的跨国双轨外包链形成闭环（`#L49-L70`）。

## 2. Robert Haas (2026.10.30) PostgreSQL 19 延期危机、Iris Meredith (2026.11.22)“文盲编程”、antirez (2026) 与 Xe Iaso `Anubis` 反爬虫起义
- **PostgreSQL 19 回溯补丁暴涨 `+74.6%` 迫使十年准点发布纪录中断并回滚三大核心特性**（`sources/web-archive/indie-programmer-blogs-2026/haas-meredith-2026-10-11-postgres19-delay-and-illiterate-programming.md#L18-L32`）：PostgreSQL 核心提交者 **Robert Haas（2026 年 10 月 30 日）** 披露，由于开发者大规模使用 LLM 扫描历史代码寻找边缘缺陷，4 月 8 日至 9 月 25 日期间 `REL_19_STABLE` 分支提交量从 2025 年同期的 `724` 次激增至 **`1,169` 次（`+61.5%`）**，跨历史稳定分支的回溯补丁（back-patches）更从 **`248` 次飙升至 `433` 次（`+74.6%`）**，彻底耗尽了核心维护者的人工代码审查带宽，导致 **PostgreSQL 19 十年来首次错过 9/10 月发布窗口**，并被迫在最后关头回滚了 3 项重大新特性（`UPDATE/DELETE FOR PORTION OF`、`SQL/PGQ` 与 `ALTER TABLE ... MERGE/SPLIT PARTITION`）。
- **Iris Meredith“文盲编程（Illiterate Programming）”与 antirez“扮作 Linus 掌控观念”**（`sources/web-archive/indie-programmer-blogs-2026/haas-meredith-2026-10-11-postgres19-delay-and-illiterate-programming.md#L33-L43`, `sources/web-archive/programmer-blogs-twitter-hn-2026/antirez-2026-control-the-ideas.md#L11-L46`）：**Iris Meredith（2026 年 11 月 22 日）** 对照高德纳（Donald Knuth）的“文学编程（Literate Programming）”，批判唯命是从（`"yes, boss"`）的编码智能体催生了丧失系统心智模型的**“文盲编程（Illiterate Programming）”**；Redis 作者 **antirez（Salvatore Sanfilippo, 2026）** 则主张资深程序员必须扮演 **Linus Torvalds** 的角色，通过亲手撰写 `DESIGN.md` 死死掌控架构与核心观念（control the ideas），将智能体严格限制在受控实现层。
- **Xe Iaso 的 `Anubis`（SHA-256 工作量证明网关）与 Aaron 的 `Nepenthes`（马尔可夫胡言乱语蜜罐）反爬虫起义**（`sources/web-archive/ai-sop-slop-and-anubis-2026/iaso-anubis-nepenthes-2025-2026-anti-scraper-uprising.md#L11-L40`）：面对无视 `robots.txt`、伪造浏览器指纹并打垮开源基础设施的 AI 训练爬虫，**Xe Iaso（2025–2026）** 开发了强制浏览器完成 SHA-256 哈希工作量证明（PoW）的防御网关 **`Anubis`**（已被 **GNOME、KDE、FFmpeg、SourceHut** 等核心开源基础设施部署），而 **Aaron** 则开发了向违规 AI 爬虫无限投喂合成马尔可夫胡言乱语以迟滞并污染其抓取管线的数字猪笼草蜜罐 **`Nepenthes`**，构成 2025–2026 年开源公地的防御性新卢德直接行动。
