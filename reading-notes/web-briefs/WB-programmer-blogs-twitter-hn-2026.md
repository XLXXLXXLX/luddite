---
id: WB-programmer-blogs-twitter-hn-2026
type: web-brief
title: 程序员博客、X 与开源反 AI slop 政策侦察简报（2026-05 至 2026-11）
retrieved_at: "2026-11-28"
scout: web-scout
scope: sources/web-archive/programmer-blogs-twitter-hn-2026
---

# WB：程序员博客、X 与开源贡献规则（2026-11-28）

本批只写入 `sources/web-archive/programmer-blogs-twitter-hn-2026/`。结构化摘录 12 篇，文件字符合计 **36,468**。分级：**标 B 的 11 篇；规则汇编 1 篇标 S/B**。没有 A 级论文，也没有单独的 C 级文件。未打开的付费报道和讨论串留在文末缺口，不升成证据。

这些文字是从业者在场自述、维护者公告和现行贡献规则。同一句话不能当成全行业的产量、解雇或入职普查。Doctorow 2025-12-05 的逆向半人马讲稿已在 `sources/web-archive/blogs-and-essays/doctorow_2025_reverse-centaur-criticizing-ai.md`，本批只对照，不重存。

## 总表

| 级 | 字符 | 发布 | 篇目 | 路径 |
| :--- | ---: | :--- | :--- | :--- |
| B | 3,736 | 2026-05-06 | Willison，agentic engineering 与 slop PR | `sources/web-archive/programmer-blogs-twitter-hn-2026/willison-2026-agentic-engineering-cheap-code-and-slop-prs.md` |
| B | 2,354 | 2026-06-23 | Ronacher, *The Coming Loop* | `sources/web-archive/programmer-blogs-twitter-hn-2026/ronacher-2026-the-coming-loop.md` |
| B | 2,837 | 页上仅 “137 days ago”（检索日） | antirez，控制想法 / “我们是 Linus” | `sources/web-archive/programmer-blogs-twitter-hn-2026/antirez-2026-control-the-ideas.md` |
| B | 3,172 | 2025-10-11（Ball 文为 2026-11-08） | Hashimoto 与 Ball 的 agent 实践 | `sources/web-archive/programmer-blogs-twitter-hn-2026/hashimoto-ball-2025-2026-ghostty-amp-practice.md` |
| B | 1,973 | 2025-06-25 | Beck，augmented coding | `sources/web-archive/programmer-blogs-twitter-hn-2026/beck-2025-augmented-coding.md` |
| B | 3,945 | 2025-10-15 / 2026-02-05 / 2026-03-04；TDD 文无页上日期 | Böckeler 与 Morris | `sources/web-archive/programmer-blogs-twitter-hn-2026/fowler-boeckeler-morris-2025-2026-context-spec-loops-tdd.md` |
| B | 3,578 | Ludic 索引日 2025-06-19；Bjarnason 2022-11-16；Yegge 2025-03-22 | 怀疑者与初级程序员 | `sources/web-archive/programmer-blogs-twitter-hn-2026/critics-ludic-bjarnason-yegge-2023-2025.md` |
| B | 2,736 | 2025-02-02 至 2026-04-30 | Karpathy，vibe coding 到 agentic engineering | `sources/web-archive/programmer-blogs-twitter-hn-2026/karpathy-2025-2026-vibe-coding-to-agentic-engineering.md` |
| B | 2,436 | 2026-05-09 | k10s，七个月后的残骸 | `sources/web-archive/programmer-blogs-twitter-hn-2026/k10s-2026-05-vibe-coding-wreckage-and-hn.md` |
| B | 2,067 | 2026-11-23 至 2026-11-27 | Tokenmaxxing 三条 X 帖 | `sources/web-archive/programmer-blogs-twitter-hn-2026/tokenmaxxing-2026-11-x-testimony.md` |
| B | 2,648 | 2026-06-15 / 10-22 / 11-18 | Stenberg，curl 漏洞报告 | `sources/web-archive/programmer-blogs-twitter-hn-2026/curl-stenberg-2025-2026-ai-reports.md` |
| S/B | 4,986 | Gentoo 2024-04-14；其余规则页无采用日 | Gentoo、Zig、NetBSD、QEMU、内核、Ghostty | `sources/web-archive/programmer-blogs-twitter-hn-2026/oss-ai-policies-gentoo-zig-netbsd-qemu-kernel-ghostty.md` |

## 1. 劳动过程：打字便宜了，判断和理解没有

2026-05-06 Willison 把给别人用的软件上的 vibe coding 称为 grossly irresponsible。同一篇里他承认自己对生产代码也不再逐行看。人有职业声誉，Claude Code 没有。他把放手写成 normalization of deviance。日产从大约 200 行到 2,000 行时，按“一天几百行”设计的生命周期失配。11 月 24 日他写自己不认为还会回去手打大部分代码。11 月 9 日的问题首先是阅读：agent 的 PR 说明准确，也像 slop，于是人写短开场，长文折进 `<details>`。

Beck 2025-06-25 用价值标准划线：vibe 只在乎行为；augmented 在乎复杂度、测试和覆盖，tidy code that works，只是人几乎不打字。前两次 B+ 树尝试停住之后，他才把设计权收回来。预警是循环、没要的功能、以及关掉测试。有一天他写了 13 小时，自称为成瘾。

antirez 的 news/169 在检索日只有相对时间。他的句子是：控制想法之后，看代码本身是次优的，而且常常无意义；同时这不等于对着最终产品下一条提示。产量问题被他写成个人反问：每天怎么审查 5,000 行。Redis 上他仍看，出于对还会手改这些文件的用户的尊重，并认为从较新的模型起这种看 mostly pointless。年轻人若建不起心智模型，他怀疑“检查 LLM 输出”是对的练习，建议自己写小解释器或哈希表。news/171 把熟练技术人员放在 Linus 的位置上，agent 放在子系统维护者的位置上，并写 vibe coding 是对自动编程的错误想法。视频未看。

Ronacher 2026-06-23 引 Cherny：工作变成写循环，而不是写提示。他自己在 deeply care 的代码上，外层循环还没有多少成功，因为他仍要能对人解释系统。无人看管的循环在他口味里产出防御性、局部、不变式弱的代码，并放大。能用的是移植、扫描和不打算留下的实验。安全上他认为退不出：别人会用循环打你。他点名 Stenberg 的夏季停工。文末在抓取中截断。

Hashimoto 2025-10-11 用 16 次 Amp 会话、15.98 美元做出一项已发布的 Ghostty 功能，脚注要求永远不要不经彻底人工审查就发布 AI 写的代码。Ball 2026-11-08 写每个人活在不同的 token 时间线上，并描述 Amp 让 agent 做到除写数据库以外的整条 SDLC。读者随即指出 feature flag 仍能碰到没见过流量的路径。2026-11-26 他写：三个月前使用 agent 的方式，现在可能已是表演。配图十四条未转录。

Morris 2026-03-04 把人卡在最内层改产物称为瓶颈，把改 harness 称为 on the loop。Böckeler 的小实验（页无日历日期；Fowler 2026-08-11 贴出 URL）里，让 agent 在自己的循环里做 TDD，按 Opus 的盲评没有清楚的质量收益，变异分数也没有有意义的差别，token 大约是 3 倍以上，小任务表上到 8.50 倍。她写明样本小、质量定义几乎交给 Opus、cache hit 没记。这是一次探索，不是 TDD 的判决。

## 2. Vibe coding 的十二个月，和 2026 年 5 月的残骸

Karpathy 2025-02-02 的原帖把范围放在一次性周末项目：Accept All、不读 diff、报错原样贴回、代码长过理解。2026-02-04 他改口：职业默认流程是编排和监督，质量不能妥协，他当时喜欢的名字是 agentic engineering。2026-02-25 他说 coding agent 在 2025 年 12 月之前基本上不工作、之后基本上工作，并给出一个 30 分钟英语派工的家用例子；同时写需要判断、口味和可验证的任务。2026-04-30 他所引的 Sequoia 对谈概括是：vibe coding 抬地板，agentic engineering 抬天花板。视频未看。互动数是检索日工具快照，会变。

“Vibe coding hangover” 这个词没有出现在他的四条帖里。本批读到的清理文本是 k10s，2026-05-09。作者用大约 30 个周末、234 次提交、完全离开循环的方式做 GPU 面板。第一次坐下来读 `model.go` 时是 1,690 行，`Update()` 约 500 行、110 个分支，20 处以上用字符串当类型，九处手工清空。他的总句是：AI 写功能，不写架构；没有约束地开得越久，残骸越难看。HN 串只保留他给出的链接，评论未读。

## 3. 审查疲劳、责任，和初级阶梯

Doctorow 的逆向半人马讲的是人被套在机器后面承担判断和责任，速度由机器定。本批能对上的是责任句，不是同一套民族志。

Willison：模型没有职业声誉，不能为所做的事负责。内核文档：agent 不得签 DCO，人审全部代码并负全部责任；维护者带宽被写成稀缺资源；讲不清就不要提交，维护者可以不经详细审查就拒绝。Ghostty：低努力的 AI 贡献把验证负担放在维护者身上。Zig 的 Loris Cro（2026-04-29）把禁令写成赌注：项目押的是能在合并后继续负责的人；幻觉 PR、万行首 PR、追问时才露出的模型回复，使押 LLM 用户不理性。curl 在 2026 年 10 月的负担是另一种：报告通常准确，只是太长，不能因为用了 AI 就忽略。

Yegge 2025-03-22 把同一个“保姆”角色写成预算机会：一个被占满的 coding agent 大约相当于一名初级工程师，每小时 10 到 12 美元，需要一个好保姆。文末让读者去问初级程序员。这是 Sourcegraph 员工的预测和见闻，舰队“最迟到 2026 年初”是 2025 年 3 月的句子，不是 2026 年 11 月的组织清点。

Bjarnason 2022-11-16 引 Naur：掌握程序理论的团队解散，程序死亡。换掉足够多的程序员，心智模型和代码断开，代码死掉。这是理论，早于本窗口，不能直接当成 2026 年的离职数据。antirez 对建不起心智模型的年轻人留下的是疑问，不是调查结论。k10s 作者想当扔出 vision.md 的人，并写还没到那一步。

四条合在一起，只支持一个有限判断：公开文本里，审查、解释和心智模型被反复写成仍在人这边；谁来获得这些能力，作者们互相矛盾。入行阶梯是否断裂，本批没有招聘或工资数据。

## 4. Tokenmaxxing：只核到帖文

陈然 2026-11-23 把 2026 年上半年的 Tokenmaxxing 写成用 token 消耗给工程师排座次，并逼出刷空任务。他同时描述管理跨度拉到二十至五十人、当天结束合作。这些组织事实没有公司文件核对。Jesús Anutrof 2026-11-24 写自己每周 1,500 美元以上，并称先刷、再优化，才能理解 Meta 的消耗榜。Jan 2026-11-27 要一个产品链接。三条帖的互动都很少。

亚马逊 KiroRank、Financial Times、The Information 和公开合计站本次没有打开。榜是否存在、空任务有没有票据，留空。

若要和泰罗制的系统怠工对照，只能停在这一层：消耗量被当事人写成可见的勤勉，空任务和“先刷再优化”是他们自己写下的应对。这不是已证实的车间策略普及率。

## 5. 开源维护者的制度化防线

检索日页面上的现行规则分三档。

禁止进入贡献：Gentoo 理事会 2024-04-14，自然语言处理工具协助创作的内容明确禁止，理由是版权、质量和伦理（含审查人力）。不禁止打包上游的 AI 软件。票数不在 wiki 正文里。Zig 行为准则禁止生成的代码和散文，也禁止改写、改错、翻译、转述头脑风暴、用模型找 bug，以及谈论自己在用。管辖空间写明包括 Codeberg 上的 ziglang 组织。本批没有另写迁移史。

推定污染、core 书面批准才可提交：NetBSD 提交指南点名 Copilot、ChatGPT、Code Llama。该款没有写入日期。

披露、人签、人负责：Linux 内核两份流程文档。工具能提高贡献量；人必须能捍卫所提交的一切。Ghostty 的 `AI_POLICY.md` 要求外部贡献披露工具和程度，人必须能脱离 AI 讲清改动；维护者豁免。文件写项目本身大量使用 AI，规则针对的是不合格的驾驶者，并设公开谴责名单。文件内无日期。

QEMU 现行 master 文档仍是：相信含有或源自 AI 生成内容的贡献，一律拒绝，包括 ChatGPT、Claude、Copilot、Llama。研究、静态分析和调试可以，只要产出不进补丁。已知或被怀疑使用就会拒绝。理由是 DCO 的 (b)(c) 对今天的生成器说不清。2026-11 关于放宽的邮件本批没有打开，不写成新政策。

curl 是这条谱系里的劳动记录，不是禁令。2026-07-01 至 08-03 不收漏洞报告，8.22.0 推到 09-02，付费合同除外。2026-10-22 他写春季以来 slop 报告实际上没有了；近几个月数百份报告每一份都有 AI 参与；他拒绝用 slop 称呼通常正确、只是太长的报告。2026-11-18 Anthropic OSS-Scanner 一次 45 个声称的漏洞：确认 5 个（11.1%），36 个只是 bug，3 个不是 bug，1 个方向完全反了。2026 年普通报告里 “just a bug” 约 43%，这批 80%。41/45 指出了某个问题，写作时 11 个 bug 还没处理。2025 年的新闻复述没有重开，不引。

## 缺口

- Gergely Orosz / *The Pragmatic Engineer*：没有打开 2026 年公开篇。
- Baldur Bjarnason：2022 年理论文已读。2023 年质量长文只有题目。2024 年劳动套利文打开后没有正文。
- Ludic 反 Ptacek 文的正文没有日历日期。2025-06-19 是检索索引。
- Slopsquatting 的 Nesbitt / Larson 原帖未打开。Willison 档只保留其引语索引。
- Thorsten Ball 2026-11-26 配图十四条未读。
- k10s 的 HN 与 Lobsters 讨论未读。博客在第三条原则处截断。
- Böckeler TDD 文页首无日期。掘金转载写的 8 月 10 日不采用。Fowler 贴链接的日子是 2026-08-11。
- antirez 两篇不换算成日历日。
- QEMU 放宽提案、Gentoo 会议摘要、NetBSD 与 Ghostty 规则的写入日，均未另开。
- Tokenmaxxing 的公司报道和合计站未打开。
- Karpathy 家用例子里的主机地址和口令只出现在他自己的公开帖里，档案不复制那串凭据。
- 版权博文只做短引。没有全文镜像。

## 拟增补 `WEB_REPOSITORIES` 条目

以下条目本次没有写入 `sources/WEB_REPOSITORIES.md`。当前索引末项是 `REPO-99`。若并行侦察已占用后续编号，入库时顺延。

| 编号 | 平台 | 默认信源级 | 覆盖 | 网址 |
| :--- | :--- | :---: | :--- | :--- |
| `REPO-100` | Simon Willison | `B级` | 2026-05-06 vibe / agentic 界限、11-09 PR 卫生、11-24 拐点。Slopsquatting 仅引语索引 | `https://simonwillison.net/2026/May/6/vibe-coding-and-agentic-engineering/` |
| `REPO-101` | Armin Ronacher, lucumr | `B级` | 2026-06-23 外层循环与理解权。文末抓取曾截断 | `https://lucumr.pocoo.org/2026/6/23/the-coming-loop/` |
| `REPO-102` | antirez | `B级` | news/169 与 171。页上只有相对时间，不采用二手日历 | `https://antirez.com/news/169` |
| `REPO-103` | Mitchell Hashimoto / Thorsten Ball | `B级` | 2025-10-11 人工审查脚注；Ball 2026-11-08 与 11-26。十四条配图未读 | `https://mitchellh.com/writing/non-trivial-vibing` |
| `REPO-104` | Kent Beck, Tidy First | `B级` | 2025-06-25 augmented coding。2026 年演讲未打开 | `https://newsletter.kentbeck.com/p/augmented-coding-beyond-the-vibes` |
| `REPO-105` | martinfowler.com, Exploring Gen AI | `B级` | Böckeler 上下文工程、SDD、agent 内 TDD；Morris 2026-03-04 循环。TDD 文无页上日期 | `https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html` |
| `REPO-106` | Ludicity | `B级` | 反 Ptacek。正文无日历日期，索引日仅作线索 | `https://ludic.mataroa.blog/blog/contra-ptaceks-terrible-article-on-ai/` |
| `REPO-107` | Baldur Bjarnason | `B级` | 2022-11-16 理论建构。2023 / 2024 长文本次无正文 | `https://www.baldurbjarnason.com/2022/theory-building/` |
| `REPO-108` | Sourcegraph 博客，Steve Yegge | `B级` | 2025-03-22。雇主语境。舰队日期是预测 | `https://sourcegraph.com/blog/revenge-of-the-junior-developer` |
| `REPO-109` | Andrej Karpathy 公开帖 | `B级` | 2025-02-02、2026-02-04、02-25、04-30。互动数为快照 | `https://x.com/karpathy/status/1886192184808149383` |
| `REPO-110` | k10s devlog | `B级` | 2026-05-09 残骸复盘。HN 串未读 | `https://blog.k10s.dev/im-going-back-to-writing-code-by-hand/` |
| `REPO-111` | 陈然 / Anutrof / Jan 的 Tokenmaxxing 帖 | `B级` | 2026-11-23 至 11-27。公司榜报道未打开 | `https://x.com/chenran818/status/2124941559586341188` |
| `REPO-112` | daniel.haxx.se | `B级` | 2026 夏季停工、10-22 拒绝称 slop、11-18 OSS-Scanner。2025 年新闻未重开 | `https://daniel.haxx.se/blog/2026/10/22/ignore-the-slop/` |
| `REPO-113` | Gentoo Council AI policy | `S级` | 2024-04-14 禁止 NLP 协助的贡献。oldid 1452679 | `https://wiki.gentoo.org/wiki/Project:Council/AI_policy` |
| `REPO-114` | Zig Code of Conduct；Loris Cro | `S级` / `B级` | 行为准则禁 LLM。Cro 2026-04-29 与 05-28 是说明，不是表决记录 | `https://ziglang.org/code-of-conduct/` |
| `REPO-115` | NetBSD commit guidelines | `S级` | LLM 输出推定为污染代码，须 core 事先书面批准。无写入日 | `https://www.netbsd.org/developers/commit-guidelines.html` |
| `REPO-116` | QEMU code provenance | `S级` | 检索日 master 仍拒绝 AI 生成内容。放宽邮件未打开 | `https://www.qemu.org/docs/master/devel/code-provenance.html` |
| `REPO-117` | Linux kernel，coding assistants 与 generated content | `S级` | Agent 不得签 DCO。人须能捍卫提交。维护者带宽写为稀缺 | `https://docs.kernel.org/process/coding-assistants.html` |
| `REPO-118` | Ghostty `AI_POLICY.md` | `S级` | 外部贡献披露并理解；维护者豁免；公开谴责名单。文件无日期 | `https://github.com/ghostty-org/ghostty/blob/main/AI_POLICY.md` |
