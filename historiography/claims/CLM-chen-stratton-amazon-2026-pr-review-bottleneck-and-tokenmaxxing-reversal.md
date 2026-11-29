---
id: CLM-chen-stratton-amazon-2026-pr-review-bottleneck-and-tokenmaxxing-reversal
type: claim
scholar: SCH-forsgren-nicole
work_title: "Artificial Intelligence in the Firm: Bottlenecks in Software Production (Chen & Stratton, Nov 19, 2026) & Amazon SDE Role Guideline Memo (Terkowitz, Oct 27, 2026)"
publication_year: 2026
source_tier: A
perspectives: ["quantitative-cliometric", "weberian-institutional", "marxist-labor-process", "sts-technopolitics"]
local_source_path: "sources/web-archive/engineering-management-ai-2026/2026-11-harvard-chen-stratton-software-production-bottlenecks.md#L15-L78"
original_pages: "Chen & Stratton Nov 19, 2026 JMP pp. 1–6; Amazon Official Memo Oct 27, 2026; DORA Insights June 2, 2026"
targets_cards: ["CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing", "CON-vibe-coding-and-agentic-verification-tax", "CON-algorithmic-management"]
debate: DEB-software-engineering-labor-process-and-ai-coding
supports: ["CLM-forsgren-2018-dora-four-keys-batch-size-and-generative-culture", "CLM-brooks-1995-brooks-law-conceptual-integrity-and-no-silver-bullet", "CLM-goel-shen-2026-agent-over-editing-and-plausible-wrong-review-effort"]
rebuts: []
qualifies: ["CLM-peng-2023-copilot-rct-sandbox-speedup-and-heterogeneity", "CLM-kim-yegge-2025-vibe-coding-chop-and-head-chef-orchestration"]
---

## 核心论断命题（Thesis）
Fiona Chen 与 James Stratton（哈佛大学 2026-11-19 求职论文，`A级`）基于 **655 家企业、720,542 名员工、4.45 亿条工程事件**（2021-01 至 2026-08）的交错双重差分估计，结合亚马逊 2026-10-27 官方 SDE 角色指南备忘录（`S级`）与 DORA 2026-05/06 研究证实：**企业部署第二代 AI 编码智能体虽使原始代码行数（`+44.0%`）与发起 PR 数（`+35.7%`）剧增，但最终工单交付增幅微弱（`+13.7%`）且无显著净裁员，因为不可替代的人类代码审查（Code Review）沦为全链条硬瓶颈（PR 合入耗时暴涨 `+56.1%`），迫使企业将编码劳动削减 `22.7%`、审查劳动扩张 `43.4%`；与此同时，2026 年上半年以内部排行榜强推的 `tokenmaxxing`（刷 Token 考核）因诱发算力爆仓与高严重度生产宕机而遭遇制度性折返，转为熔断个人榜单但保留 P10/P90 采用率分位数监控**。

## 论证链条与经验依据（Reasoning & Evidence）
1. **4.45 亿条工程事件揭示“中间代码激增—最终软件卡壳—审查劳动转移”（Chen & Stratton 2026-11-19，`2026-11-harvard-chen-stratton-software-production-bottlenecks.md#L28-L78`）**：
   - 依托企业安全/法务采购审批周期外生差异识别：第一代编码助手使 LOC `+30.4%`、PR `+20.9%`，而 Jira 工单解决 `-1.5%`；第二代编码智能体使 LOC **`+44.0%`**、提交 **`+36.0%`**、PR **`+35.7%`**，但 Jira 工单解决仅 `+13.7%`（边缘显著），工程活跃人数无显著变化（`-2.6%`）。
   - **Code Review 堰塞湖**：软件工程师仅 `30%–40%` 工时用于写代码，且 `82.8%` 的审查须由熟悉该模块的工程师完成、高级工程师代码有 `75.7%` 须另一名高级工程师把关。引入编码智能体后，PR 提交至合入总耗时暴涨 **`+56.1%`**（排队积压 `+59.9%`、活跃审查 `+58.5%`、单变更评论数 `+38.6%`）；尽管 **`79.1%`** 的样本企业已采购 AI 代码审查工具，绝大部分实质审查仍必须保留人类在回路（LinearB 2026 对 811 万个 PR 的追踪亦显示 AI PR 30 天合入率仅 `32.7%` vs 人工 `84.4%`）。
   - 结构模型反推显示：编码纯生产率虽升 `+73.7%`，审查生产率却因隐藏缺陷降 `-7.0%`，迫使企业内部把**编码劳动投入削减 `-22.7%`、审查劳动投入增加 `+43.4%`**。
2. **从 `Tokenmaxxing` 虚荣排行榜到宕机反噬与《文艺复兴开发者》制度折返（`2026-03-10-amazon-ai-outages-kirorank-and-renaissance-developer-memo.md#L15-L52` & `2026-06-dora-conaway-tokenmaxxing-and-vanity-metrics.md`）**：
   - 2025–2026 年上半年，大厂将 AI 采用率与原始 Token 消耗纳入绩效与内部榜单（Meta `Claudeonomics` 85,000+ 员工 30 天烧掉 `60.2 万亿 Token` 诱发线上 SEV 故障后次日关停；Uber 2026 Q1 烧穿全年预算；亚马逊 `2026-03` 因工程师采信智能体从过时内部 Wiki 推断的错误建议引发零售主站 6 小时瘫痪并增设高级工程师审批锁，`2026-05` 关停被刷榜的 `KiroRank`；DORA 研究员 Evan Conaway 于 `2026-06-02` 正式发文批判 `Tokenmaxxing` 制造生产力剧场与知识囤积）。
   - `2026-10-27`，亚马逊全球商店副总裁兼杰出工程师 Terk Terkowitz 公开发布新版 SDE 角色指南备忘录（`S级`企业官方文件），提出“文艺复兴开发者”，公开点名 **`tokenmaxxing` 违背节俭信条、考核 LOC 违背创新简化信条**，却在同一文件中指示管理者针对职业发展与组织绩效重点排查 AI 采用率的**第 10 分位数（P10 掉队团队）与第 90 分位数（P90 前沿团队）**，浓缩了“纠偏虚荣指标”与“维持结构性采用高压”并存的管理张力。

## 原文直引（Verbatim Quote）
> "AI substantially increases code output but has small effects on final software output and no detectable effect on employment. Code review becomes the bottleneck. Code waits longer to reach a reviewer, spends longer in active review, and receives more requested changes." `(Fiona Chen & James Stratton, Nov 19, 2026, Harvard Job Market Paper, Abstract & p. 4; 2026-11-harvard-chen-stratton-software-production-bottlenecks.md#L42)`

> "We know that using these metrics could, if used as a target instead of a measure, drive negative outcomes, increasing costs (tokenmaxxing is at odds with frugality), and increasing complexity (measuring LOC is at odds with invent and simplify)." `(Terk Terkowitz, Amazon VP / Distinguished Engineer, Official SDE Role Guideline Memo, Oct 27, 2026; 2026-03-10-amazon-ai-outages-kirorank-and-renaissance-developer-memo.md#L46)`

## 语境说明与局限提示
引述哈佛—Jellyfish 研究时必须严格区分先后两个版本时间窗：2026-10 媒体报道的初稿（截至 `2026-03`，约 3 亿事件）为 PR `+23%`、审查耗时 `+49%`；`2026-11-19` 最新 122 页定稿（扩展至 `2026-08`，4.45 亿事件）为 LOC `+44.0%`、PR `+35.7%`、审查耗时 `+56.1%`，严禁将两版点估计混拼。同时注意 GitClear（2026-07，6.23 亿变更重复块 `+81%`）与 Xiao et al.（*IEEE TSE* 2026-04，151 个开源仓未见 Churn 普涨）的商业赶工 vs 开源严审边界差异。
