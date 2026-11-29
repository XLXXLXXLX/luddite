# Wave 19 外网侦察简报 C：AI 人力资源管理、职场监控与行为轨迹采集（2025–2026.11）

- **检索批次**：Wave 19 Web-Scout C（`2026-11-28`）
- **归档目录**：`sources/web-archive/ai-hr-surveillance-and-trajectory-capture-2026/`（**11** 份结构化研究卷宗）
- **写目录围栏**：只写入上述目录与本简报。未修改 `sources/WEB_REPOSITORIES.md`、`BIBLIOGRAPHY_WISHLIST.md`、`cards/`、`timeline/` 或其他文件。下面的 `REPO-*` 与 `W-*` 是给主控合流用的建议，编号接在现库末尾 `REPO-120`、`W-114` 之后。
- **体裁比例**：卷宗主体是法院命令、官报、厂商条款、公司工程博客与从业者长文。X 帖只在幽灵工程师一条里作为数字的原出处保留，并立即接上 Jellyfish 与两篇工程师长文。没有用零碎短帖充当证据。
- **门禁**：eur-lex、osc.ny.gov、techcrunch.com、computerworld.com、docs.anthropic.com、cursor.com、docs.github.com 的直接抓取在本环境返回 SSRF（解析到 `198.18.0.0/15`）。未做绕过。这些 S 级文本使用搜索索引中的官报与原页摘录，并在卷宗里写明。Forbes、Business Insider、华盛顿邮报付费墙未绕过。

与库内已有卷宗的分工：Stack Overflow 2026 的 **17.1%**、Shopify / Microsoft / Meta Token 榜与埃森哲周登录，已在 `engineering-management-ai-2026/`。本批只引用，不重做。

---

## 一、十一份卷宗

| 序号 | 文件 | 等级 | 核对后必须保住的表述 | 未取 |
| :---: | :--- | :---: | :--- | :--- |
| 01 | `2025-2026-ats-resume-doom-loop-vendor-docs-and-practitioner-samples.md` | `B` | Greenhouse 雇主调查（约 1,347 人，**2026-11-19**）：美国雇主 **90%** 相信自己因“像 AI”拒过真人；**86%** 改了流程，其中 **57%** 加了一轮人面。这是信念不是误杀率。Clera **2026-10-27** 对照厂商文档：Greenhouse Talent Matching 与 HiredScore 是排序，筛选题才自动拒绝。Morrison **2026-05-16** 的 12 名招聘经理、60 条解析器批注里，**“检测为 AI 简历”为零** | 不采信“75% 简历在人看到前被 ATS 拒绝” |
| 02 | `2023-2026-mobley-v-workday-preliminary-collective-not-rule23.md` | `S` | **2025-05-16** 只初步认证了 **ADEA 年龄集体**（N.D. Cal. 3:23-cv-00770-RFL，Lin 法官）。种族、性别、残障的 Rule 23 动议 **2026-09-14** 才提交，听证 **2027-03-09**。无责任认定、无和解。选择加入窗口 **2026-03-07** 关闭 | 15,000 名加入者是被告 2026-11-10 书状的转述，未下载 PDF |
| 03 | `2025-2026-interview-coder-cluely-and-the-return-to-the-room.md` | `B` | TechCrunch **2025-04-21**：Roy Lee / Cluely 种子轮 **530 万美元**，哥大处分后两人退学，Amazon 拒绝对个人案评论但要求候选人确认不用未经授权的工具。Computerworld **2025-08**：Google、Cisco、McKinsey 对部分候选人恢复现场；Google 禁止虚拟面试中的 AI | ARR 与 15 万用户是自述；2026-03 承认夸大收入的报道未打开原文，不采用具体收入 |
| 04 | `2025-canva-anthropic-meta-primary-interview-texts.md` | `S/B` | Canva 工程博客 **2025-06-11**（Newton）要求后端、机器学习、前端在面试中使用 Copilot / Cursor / Claude，并用该轮替换 CS 基础筛选。Anthropic 指南 **2025-07-10**：直播面试默认不用 AI。CoderPad **2025-10-30** 引 Meta：“It’s not cheating.” 提示词会被回放保存 | Meta 的小时数与职级规则来自候选人攻略，未升为官方 |
| 05 | `2024-2025-ghost-engineers-denisov-blanch-and-engineer-rebuttals.md` | `B` | 9.5%、远程 14%、坐班 6%、900 亿美元来自 **2024-11-20** 未发表帖。Jellyfish **2025-01-16**：模型练在 **18 人、70 个 Java 提交**上，可维护性相关约 **0.30**。作者 **2024-12-03** 承认自我选择与假阳性，并称不能单凭模型做决定 | 没有证据表明 Meta、Microsoft 或 Block 的裁员使用了该模型 |
| 06 | `2025-2026-perf-review-generation-and-ai-impact-scores.md` | `B` | BW People 转 BI（**2025-11-11**）：Meta 在裁掉 AI 组织约 600 人后推动用内部助手 Metamate 起草年终评语，**非强制**。pyn.ai **2026-11-19** 把“评语贴进 ChatGPT”写成带去标识警告的经理手册 | Medium 上“AI 排名 24 名工程师”在付费墙后且像合成故事，不采信。Block 无原始备忘录，不单列数字 |
| 07 | `2025-2026-ide-privacy-terms-cursor-windsurf-copilot-claude.md` | `S` | Cursor 关掉隐私模式时可存储 **editor actions** 并训练；企业默认开启隐私模式，个人版不是。Windsurf 安全页 **2025-03-11** 写明未开零保留时日志可含 **user trajectories**。Copilot 个人版自 **2026-04-24** 默认用交互数据训练，除非退出；Business/Enterprise 排除。Claude Code 消费者自 **2025-08-28** 可选，打开则保留 5 年；`/bug` 记录保留 5 年 | Cognition 更名后的 2026 默认值二手来源互相矛盾，只记录矛盾 |
| 08 | `2025-2026-workflow-capture-scribe-recall-and-activity-monitors.md` | `B/S` | Forbes **2026-05-10**：Scribe 记录 **1,500 万**条工作流，记者写“教代理而非教人仍早期”。Recall：托管设备默认移除（Microsoft Learn）；BBC **2025-04-11** 与 Ars **2025-04-21** 记选择加入重发；Signal **2025-05** 挡截屏。ActivTrak 量的是在 AI 工具里的时间，Teramind 卖屏幕录像 | 没有把 Hubstaff/ActivTrak 写成已经在做 RL 训练 |
| 09 | `2026-training-your-replacement-longform-accounts.md` | `B/A` | Sixth Tone **2026-05-28**：化名百度工程师离职前一周被做成内部模型，自称替代 90% 工作，同事中出现扣留流程。HackerNoon **2026-10-28** 把一次次纠正写成训练替代者。17.1% 只按已入库调查的原口径引用 | 90% 与炼魂不是统计 |
| 10 | `2024-2026-eu-ai-act-article5-and-annex-iii-postponement.md` | `S` | 第 **5(1)(f)** 条职场与教育情绪识别禁令自 **2025-02-02** 适用，医疗或安全例外。附件 III 第 4 项仍把招聘、晋升解雇、任务分配与绩效行为监控列为高风险，但 **(EU) 2026/1744（2026-07-08）** 把该章义务改到 **2027-12-02**，附件 I 改到 **2028-08-02** | 未下载官报 PDF 全本。不能再说“2026-08 已强制人类监督并通知工会” |
| 11 | `2023-2026-nyc-local-law-144-comptroller-enforcement-audit.md` | `S` | 执法自 **2023-07-05**。州审计长 **2025-12-02**（2024-N-6，覆盖至 2025-06）：**2** 件投诉；DCWP 复查 32 家只发现 1 处问题，审计员发现至少 **17** 处；12 通 311 测试电话仅 3 通到达 DCWP | 未下载 1.21 MB 审计 PDF。2026 年未见修正是合规评论的结论，不是公报检索 |

---

## 二、容易焊错的分母

| 流传说法 | 核对后 |
| :--- | :--- |
| 2025 年法院认证了 Workday 对 40 岁以上、非裔和残障求职者的集团 | 只认证了年龄上的**初步集体**。非裔与残障到 2026-11 仍是待听证的 Rule 23 动议。没有任何歧视判决 |
| 附件 III 招聘与绩效 AI 自 2026-08 起强制人类监督并通知工会 | 原定如此。**2026-07-08** 的修订条例把附件 III 高风险义务改到 **2027-12-02**。情绪识别不在这张改期表里，它自 **2025-02-02** 就是禁止项 |
| 90% 的简历被 AI 误杀 | 90% 是雇主**相信**自己误拒过看起来像 AI 的真人。厂商文档把 AI 写成排序。一份 60 条解析器批注的小样本里没有“AI 文风”这一拒绝原因 |
| 斯坦福证明 9.5% 的工程师是幽灵、应被裁掉 | 数字来自未发表帖。训练集是 70 个 Java 提交。作者本人否定单凭模型决策，并承认愿意参加研究的公司可能本来就觉得人手有问题 |
| Anthropic 代表“强制带 AI 面试”的一派 | 它的 2025-07-10 指南写的是直播面试默认**禁止** AI，除非该轮另行标明。强制使用写在 Canva 的工程博客里 |
| 17.1% 的开发者因为害怕训练替代者而停用 AI | 已入库口径：58.7% 给出了回避理由，其中居首的一簇是 17.1%；同时 82.8% 在岗使用 AI |
| 关掉 Cursor 隐私模式只是少收集一些崩溃日志 | 条款写的是可以存储代码库、提示词和编辑器动作并用于训练。企业默认不开这扇门，个人版默认不关 |
| Scribe、ActivTrak、Recall 都在用员工屏幕训练智能体 | 只有 Scribe 的报道把记录说成未来代理的教材，且记者写这项仍早期。Recall 是本机、选择加入、托管设备默认没有。ActivTrak 公开卖的是应用时长 |

---

## 三、四条机制，按证据强度

1. **公开招聘的信号在两边同时变便宜。** 求职者用模型定制和海投，招聘方用规则、排序和“像 AI”的怀疑收缩注意力。Greenhouse 的问卷把这种怀疑量化成 90% 的自我报告，又用加一轮人面当作补救，同时自己出售语音 AI 面试。*Mobley* 把供应商拖进了联邦反歧视程序，但 2026 年底还停在证据开示和认证争点。纽约市的审计法已经写了三年，执行记录是两年两件投诉。
2. **面试分裂成两种考试。** 2025 年春的 Interview Coder 让远程算法题变得不可观察。夏天 Google、Cisco、McKinsey 把部分轮次叫回房间，并在虚拟轮禁用 AI。同一年 Canva 用工程博客要求候选人带着 Copilot、Cursor 和 Claude 来，Meta 的试点被 CoderPad 写成“这不是作弊”，而 Anthropic 在直播轮关闭模型。允许派录制的是提示与修订，禁止派购买的是到场。
3. **看不见的劳动先被模型漏掉，再被绩效表要求用模型来叙述。** 幽灵工程师争议的核心不是有没有人摸鱼，而是一个在可维护性上与专家相关只有约 0.30 的 Java 小样本，被拿去谈论裁员与远程。2025 年底 Meta 的内部助手开始被用来起草评语，制度上另有“AI 影响分”。Git 痕迹与流畅评语都偏爱留下文本的人。
4. **轨迹采集已经写进个人版合同，屏幕采集还停在产品叙事。** 2025-08 的 Claude、2026-04 的 Copilot、未开隐私模式的 Cursor、未开零保留的 Windsurf，都允许把会话或轨迹用于改进模型。企业合同大多把训练排除在外，所以争议集中在个人账户默认值、反馈按钮和登录前看不到的开关。Scribe 与 Recall 说明操作序列正在被保存；它们还不是 IDE 条款那种已经生效的训练许可。欧盟已经禁止用情绪识别做这件事，但把招聘和绩效监控的高风险义务整体推到了 2027 年底。

---

## 四、本批没有打开的门

1. **SSRF，未绕过**：EUR-Lex 官报 PDF、纽约州审计长 PDF、TechCrunch、Computerworld、Anthropic 文档、Cursor 与 GitHub 文档的直连。卷宗使用的是索引中的原文句，并写了检索日。
2. **付费墙，未绕过**：*Business Insider*（Metamate）、*Forbes* 全文页、*Washington Post*（幽灵工程师报道）、*The Information* 不在本批范围。
3. **故意不采信**：面试辅导站上的“38.5% 作弊率”、简历博客的“75% ATS 拒绝”、Medium 会员故事体的工程师排名、Cognition 2026 条款二手表里互相矛盾的默认值。
4. **Lobsters**：本次没有定位到一篇可单独建档的同题长文，没有用检索失败假装成“社区沉默”。

---

## 五、建议并入 `sources/WEB_REPOSITORIES.md` 的行（`REPO-121` 至 `REPO-131`）

现库末尾是 `REPO-120`。下表沿用五列，供合流，不在本批直接写入该文件。

| 编号 | 平台 / 档案馆名称 | 默认信源级 | 覆盖领域与核心馆藏 | 网址 |
| :--- | :--- | :---: | :--- | :--- |
| `REPO-121` | Greenhouse 2026 Future of Hiring 与 Fall 2026 Hire Standard（经 ZDNET、HR Dive、PR Newswire） | `B级` | 约 1,347 名招聘方的 AI 申请调查：90% 相信误拒过像 AI 的真人；86% 改流程；另有一份求职者调查与 97% 申请到不了对话的 Hire Standard。厂商自产，信念不是误杀率 | `https://www.prnewswire.com/news-releases/nine-in-ten-employers-believe-theyve-turned-away-real-candidates-as-ai-floods-job-applications-302947413.html` |
| `REPO-122` | Clera 与 Charlie Morrison：ATS 厂商行为说明及 60 条拒信批注 | `B级` | 2026-10-27 对照 Greenhouse、Ashby、Workday/HiredScore 的排序与自动拒绝边界；2026-05-16 十二名招聘经理的便利样本 | `https://www.getclera.com/blog/does-ats-reject-your-resume` |
| `REPO-123` | *Mobley v. Workday* 公开命令（vLex 2025-05-16；Justia 2026-07-01） | `S级` | 北加州 3:23-cv-00770-RFL。初步 ADEA 集体认证原文；Rule 23 至 2027-03-09 听证。无责任判决 | `https://case-law.vlex.com/vid/mobley-v-workday-inc-1089222856` |
| `REPO-124` | Canva Engineering Blog — AI-Assisted Coding Interviews（2025-06-11，2025-10-20） | `S级` | Simon Newton 与 Karl Hörnlund 的两篇工程长文：面试期望使用 Copilot、Cursor、Claude，并替换 CS 基础筛选 | `https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/` |
| `REPO-125` | Anthropic Candidate AI Guidance（2025-07-10）与 CoderPad / Meta 试点博文（2025-10-30） | `S/B级` | Anthropic 直播面试默认禁止 AI；CoderPad 引述 Meta 允许内置助手并保存提示回放 | `https://www.anthropic.com/candidate-ai-guidance` |
| `REPO-126` | TechCrunch（2025-04-21）与 Computerworld（2025-08-22）：Interview Coder 与回房间 | `B级` | Cluely 530 万美元种子轮与哥大处分；Google、Cisco、McKinsey 部分恢复现场面试并限制虚拟轮 AI | `https://www.computerworld.com/article/4044734/to-counter-ai-cheating-companies-bring-back-in-person-job-interviews.html` |
| `REPO-127` | Jellyfish、yieldcode.blog、nocturnalknight.co — Ghost Engineers 反驳长文（2024-12 至 2025-01） | `B级` | 把 9.5% 拆回 70 个 Java 提交的训练集，并记录资深工程师对不可见劳动的论证。原帖未发表 | `https://jellyfish.co/blog/ghost-engineers/` |
| `REPO-128` | Cursor、Windsurf/Codeium、GitHub Copilot、Claude Code 数据使用条款（2025-03 至 2026-09） | `S级` | 隐私模式、editor actions、user trajectories、2026-04-24 Copilot 个人版默认训练、2025-08-28 Claude 消费者选择与 `/bug` 五年保留 | `https://cursor.com/data-use` |
| `REPO-129` | Forbes on Scribe（2026-05-10）、Microsoft Learn Recall、BBC 与 Ars Technica | `S/B级` | 1,500 万条工作流的流程挖掘叙事；Recall 在托管设备上默认移除、本机保存、2025-04 重新推出 | `https://learn.microsoft.com/en-us/windows/client-management/manage-recall` |
| `REPO-130` | EUR-Lex：Regulation (EU) 2024/1689 2026-07-27 合并文本与 (EU) 2026/1744 | `S级` | 第 5(1)(f) 条自 2025-02-02；附件 III 高风险义务改至 2027-12-02 | `https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng` |
| `REPO-131` | New York State Comptroller Audit 2024-N-6（2025-12-02）Local Law 144 | `S级` | DCWP 对 AEDT 法的执法审计：两件投诉、32 家公司 1 对 17 的不合规差距 | `https://www.osc.ny.gov/state-agencies/audits/2025/12/02/enforcement-local-law-144-automated-employment-decision-tools` |

---

## 六、建议并入 `BIBLIOGRAPHY_WISHLIST.md` 的条目（`W-115` 至 `W-120`）

现库末尾是 `W-114`。

| 编号 | 著者与题名 | 类别 / 信源级 | 核心用途 | 状态 |
| :--- | :--- | :---: | :--- | :--- |
| `W-115` | Lin, J., Rita F. *Mobley v. Workday, Inc.*, No. 3:23-cv-00770-RFL, Order Granting Preliminary Collective Certification (N.D. Cal. May 16, 2025) 及 2026-06-22、2026-07-01 后续令 | `primary` / `S级` | AI 招聘供应商作为歧视被告的程序史；必须与 Rule 23 未决状态一起读 | Web 卷宗已入。PACER 全卷未下载 |
| `W-116` | European Parliament and Council. Regulation (EU) 2024/1689 与 Regulation (EU) 2026/1744（Digital Omnibus on AI, 8 July 2026） | `primary` / `S级` | 情绪识别禁令与附件 III 雇佣类高风险义务改期的权威文本 | Web 卷宗已入官报摘录。OJ PDF 可整本收入 `sources/primary/` |
| `W-117` | New York State Comptroller. *Enforcement of Local Law 144* (Audit 2024-N-6, Dec 2, 2025) | `primary` / `S级` | 美国地方法对 AEDT 偏差审计的执法失败记录 | 公告要点已入卷宗。1.21 MB PDF 待下载，不绕过 |
| `W-118` | Denisov-Blanch, Yegor, et al. 支撑“十名专家”提交评分的技术论文（Jellyfish 2025-01-16 所引的 70 提交训练集）及任何后续同行评议版 | `articles` / `A级` | 把病毒化的 9.5% 放回可检验的样本与相关。未发表期间不得当 A 级结论使用 | 待获取正式 PDF。反驳长文已入 Web 卷宗 |
| `W-119` | Newton, Simon. “Yes, You Can Use AI in Our Interviews” 与 Hörnlund, Karl. “AI Interview Success”（Canva Engineering, 2025） | `primary` / `S级` | 强制 AI 面试一轮的公司工程文本，可与 Anthropic 2025-07-10 指南对读 | Web 卷宗已入摘录 |
| `W-120` | He Qitong. “He Quit Baidu. But First He Had to Build an AI Version of Himself.” *Sixth Tone* (May 28, 2026) | `articles` / `B级` | 离职蒸馏的长篇采访，对应“训练替代者”的在场仪式，不能外推为比率 | Web 卷宗已入。全文可再存一份摘录，不镜像整站 |
