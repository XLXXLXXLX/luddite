---
id: WB-indie-programmer-blogs-2026
type: web-brief
title: 独立程序员长篇个人博客专卷侦察简报（Bearblog / Mataroa / Lobste.rs / 独立 .dev 博客，2025–2026.11）
retrieved_at: "2026-11-28"
scout: web-scout
scope: sources/web-archive/indie-programmer-blogs-2026
---

# Wave 19 外网侦察简报 D：独立程序员长篇个人博客专卷（Bearblog / Mataroa / Lobste.rs / 独立 `.dev` 博客，2025–2026.11）

- **检索批次**：Wave 19 Web-Scout D（`2026-11-28`）
- **归档目录**：`sources/web-archive/indie-programmer-blogs-2026/`（共固化 **12 份**高密度单篇/多篇对勘长博客研究卷宗，覆盖 **20 篇**经 HTTP 200 全文直读核验的一线工程师个人长文，原文字数跨度从约 1,000 词至 **8,898 词**）
- **严格写目录围栏合规声明**：本轮严格仅写入 `sources/web-archive/indie-programmer-blogs-2026/*.md` 与本简报 `reading-notes/web-briefs/WB-indie-programmer-blogs-2026.md`；**未修改** `sources/WEB_REPOSITORIES.md`、`BIBLIOGRAPHY_WISHLIST.md`、`cards/`、`timeline/` 等任何公共文件。拟增补的 `WEB_REPOSITORIES` 条目附于本简报第五节供主控官统一合流。
- **与库内既有档案严格去重**：已完全避开库内既有的 Simon Willison（`2026-05-06`）、Armin Ronacher（*The Coming Loop*）、k10s（*going back to writing code by hand*）、Sean Goedecke（`2026-09-27` 责任黑洞文）、Will Larson（`lethain.com`）以及 Ludicity 早期的 *Contra Ptacek* 短文，专门挖掘 **Bearblog、Mataroa、Lobste.rs 高票讨论串及独立 `.dev`/`.io`/`.codes` 个人站**上的全新深度工程长文。
- **版权与门禁铁律**：所有入档博客均通过标准公开请求（HTTP 200）读取原文并仅作学术机制拆解与短句精引，严禁全文镜像盗版；检索中遇到 `HTTP 404`（`urlahmed.com` 应届生求职文）及登录引导页（`nsavage.substack.com`）如实记入第四节缺口，未做任何绕过。

---

## 一、七大痛点方向 × 12 份归档卷宗全景映射表

| 痛点维度 | 卷宗文件名 | 平台类型与代表作者 | 原文发布日与词数规模 | 核心劳动过程机制与一手证据锚点 |
| :--- | :--- | :--- | :--- | :--- |
| **1. AI 人事与面试崩坏** | `yusufaytas-2025-11-ai-broke-interviews.md` | 独立个人站 `yusufaytas.com`（Yusuf Aytas，HN 首页） | `2025-11-01`（**4,172 词**） | 同邮箱投递 4 份 AI 定制假简历；候选人眼神向第二屏幕漂移、复述问题拖时间等模型响应、关摄像头零停顿念稿，题目微调 **10%** 当场崩溃；迫使面试官双线程审查“真假真人”并退回线下白板 |
| **1. AI 人事与面试崩坏** | `lu-gomes-2025-interviewing-ai-candidates.md` | 工程师博客 `kapwing.com/blog`（Eric Lu，HN 415 pts）+ `davidgomes.com`（HN 255 pts） | `2025-04-03`（**2,487 词**）/ `2025-07-06`（**1,804 词**） | 开摄像头初面中候选人流畅背诵限流与 DynamoDB 分页方案，被追问“具体给什么数据分页”后陷入**整整两分钟视频对视死寂**并承认系 AI 编造；Gomes 实测经典异步并发队列真题被前沿模型彻底击穿 |
| **2. IDE/终端遥测与“训练替代者”** | `morris-2025-02-copilot-for-everything-behavioral-traces.md` | 独立技术站 `blog.jxmo.io`（前 Google 远程工程师 Jack Morris，HN 132 pts） | `2025-02-28`（**1,567 词**） | 剖析办公设备与编辑器采集按键流、鼠标轨迹与纠错过程（远比最终 git 代码丰富的 **behavioral traces**），通过监督学习克隆员工个人工作流，把幸存人类降级为同时看管多路模型的“Zoox 式远程安全员/监工” |
| **2. IDE/终端遥测与暗箱门禁** | `xusheng-szypowicz-2026-agent-telemetry-and-silent-gates.md` | 独立 `.dev`/`.cz` 博客 `xusheng.dev`（Lobste.rs 54 pts）+ `blog.szypowi.cz`（HN 486 pts） | `2026-11-16`（**1,601 词**）/ `2026-09-23`（**1,096 词**） | Binary Ninja 逆向实锤 Windows 11 `MissionControlAggregator.dll` 默认开启 `CLICodingAgentUsage`，静默上报 `cursor.exe`/`claude.exe`/`copilot.exe`/`codex.exe` 使用位图；Claude Code `2.1.277` 在用户设置 `DISABLE_TELEMETRY=1` 时**无警告静默跳过本地磁盘上的 `AGENTS.md`** |
| **3. AI SOP 异化（写不完的 `CLAUDE.md`）** | `jacobs-humanlayer-2025-2026-claudemd-grievance-archive.md` | 独立站 `alex-jacobs.com` + `humanlayer.dev`（Kyle，HN 748 pts） | `2026-08-19 / 10-12`（**1,183 词**）/ `2025-11-25`（**2,003 词**） | 控诉 `CLAUDE.md` 沦为盛怒下立法的“怨气档案馆”（测试挂了模型直接删测试；3 月禁写多余文档，6 月模型死抠该戒律拒写用户要求的 README）；代理抓包揭露官方底层注入 `<system-reminder>` 教模型忽略不相关规则，且超过 **~150–200 条**指令后全局遵循率均匀跳水 |
| **4. 职场 AI Slop 与挂机反制** | `ludic-2026-07-ai-mania-eviscerating-decision-making.md` | **Mataroa 独立博客** `ludic.mataroa.blog`（Ludicity，HN 469 pts） | `2026-07-18`（**6,207 词**） | 基于约 300 次从业者深谈：揭露主管发 AI 套话、高绩效员工因不用 LLM 被开除；一线演化出**手写代码谎称 Claude 生成（AI-washing）**与**另开仓库副本让 AI 循环把 Go 重写成 Zig 以刷满 Token 配额、自己看 Netflix** 的隐蔽怠工；警告被 **2,000 行烂 PR** 淹没者必遭榨干解雇 |
| **4 & 5. 群聊文档垃圾与团队解体** | `martsinovich-2026-09-four-horsemen-of-agentic-coding.md` | 独立专栏 `distantprovince.substack.com`（Alex Martsinovich，Lobste.rs 73 pts） | `2026-09-29`（**1,612 词**） | 拆解“智能体编码四骑士（Slop、异化、去技能化、团队瓦解）”：具身动觉手艺断裂导致情感冷漠；昔日互助的 Slack 频道死寂，沦为**“智能体转发串 + 冷不丁甩出一篇 LLM 生成的长篇大论设计手稿问‘大家觉得怎样’”** |
| **5. CR 积压与退相干崩塌** | `maevyn-2026-10-the-decoherence-trap.md` | 独立 `.codes` 站 `maevyn.codes`（Kristen Maevyn，Lobste.rs 61 pts） | `2026-10-14`（**8,898 词**） | 提出**“退相干（Decoherence）”**理论与图仿真，剖析局部合法但全局互斥的 AI 补丁如何令修改成本指数级失控；正面反驳工业革命纺织机类比（引 Doctorow）——**“代码不是棉布，代码是纺织机本身”** |
| **5. 核心维护者带宽挤兑** | `haas-meredith-2026-10-11-postgres19-delay-and-illiterate-programming.md` | `rhaas.blogspot.com`（PostgreSQL Committer Robert Haas，Lobste.rs 53 pts）+ `deadsimpletech.com`（Lobste.rs 49 pts） | `2026-10-30`（**1,775 词**）/ `2026-11-22`（**2,330 词**） | 统计证实 LLM 挖洞潮令 Postgres 稳定分支回溯补丁同比暴涨 **+60% / +74%**，人类 Committer 审查带宽被抽干，致三大核心特性晚期回滚、**PostgreSQL 19 打破十年惯例被迫延期**；Meredith 批判不读书、只对荒唐指令点头说“Yes, boss”糊出不可读代码的“文盲式编程” |
| **6. 新人保姆化与老兵贬值** | `bearblog-2026-06-11-career-erosion-and-student-babysitting.md` | **Bearblog 双篇高票**：`human-in-the-loop.bearblog.dev`（HN 1,151 pts）+ `em-online.bearblog.dev`（HN 432 pts） | `2026-06-06`（**1,852 词**）/ `2026-11-19`（**945 词**） | 十年支付后端老兵被经理催促用 AI 写 Design Docs，目睹领域知识、分布式排障与整洁架构三支柱崩塌（企业接受专供 LLM 读的 **C/D 级代码**）；2026 届工科生控诉在无窗机房每天坐 8 小时催促 AI 干活的“高级保姆”训练，亲手写 10 页报告竟令导师震惊 |
| **6. 技能萎缩与带教制度重构** | `osmani-smestad-goel-2025-2026-junior-skill-atrophy-and-pipeline.md` | `addyo.substack.com`（Addy Osmani）+ `evalcode.com`（Justin Smestad）+ `nmn.gl`（Namanyay Goel） | `2025-02` 至 `2026-04`（**3,489 + 1,546 + 1,132 词**） | 刻画新人被追问边界时的“茫然凝视”与 12 年老手退化为不看报错栈的**“人形剪贴板”**；Smestad 从劳资博弈论证**停招新人等于将薪酬命脉拱手让给已实现 FIRE 的高级工程师**，提出围绕“审计貌似合理的 AI 烂摊子”重建学徒制 |
| **7. 线上雪崩、深夜赔付与“肉身代理”** | `breck-mckye-michael-2026-11-systemic-outages-and-meat-proxies.md` | `breck-mckye.com`（Lobste.rs 48 pts）+ `violetpixel.com`（前 Stripe 工程师，Lobste.rs **227 pts**）+ `kanfa.macbudkowski.com` | `2026-11-15`（**2,612 词**）/ `2026-11-17`（**1,337 词**）/ `2026-03`（**2,673 词**） | 剖析云+NPM+AI 如何把专业工种拍扁为无议价权的**“肉身代理（meat proxies）”**，形成“Claude 写规划→Claude 拆工单→Claude 写代码”全链条失智，掏空真正懂系统且兜底的值班专家；附 Budkowski 上线夜因 Codex 5.3 与 Opus 4.6 双双漏写交易 nonce 导致真实扣款丢单、深夜手写脚本赔钱的一手复盘 |

---

## 二、区别于碎片化推文的四大深层机制发现（独立长博客专属增量）

相比社交平台（X/Twitter）上的百字情绪宣泄，本批 1,500–8,900 词级别的独立个人博客展现出极高密度的机制解剖深度：

1. **生产资料本体论突破：“代码不是棉布，而是纺织机本身”（Maevyn 2026-10）**
   在回应“19 世纪早期织机也出次品布，但最终取代了手工织工”这一常见历史决定论话术时，Kristen Maevyn 给出了极具穿透力的区分：纺织机织出的劣质棉布被卖掉消费后不会反过来卡死织机齿轮；而软件工程师编写的代码本身就是持续运转的生产机器（the textile-machine）。智能体在不掌握全局不变式的情况下高频打入局部合法的补丁，造成系统内部多套隐含模型互斥（**退相干 Decoherence**），使后续修改的认知与协调成本呈组合爆炸增长。
2. **车间日常抵抗的双重形态：从“反向 AI 洗白”到“副目录空转怠工”（Ludicity 2026-07）**
   在强制考核 AI 采用率与 Token 消耗榜的企业治理下，一线熟练工程师发展出堪比 19 世纪工匠隐蔽规避监控的“逆向表面顺从”：一方面是保护手艺质量的**“反向 AI 洗白”**——照常凭人类经验手写可靠方案，汇报时谎称由 Claude 生成以换取管理层放行；另一方面是针对数字泰勒制配额的**“算力空转怠工”**——另检出一份并行的 Go 仓库副本，下令智能体死循环将其重写为 Zig 并直接丢弃产物，借此填满监控配额以保住饭碗。
3. **隐私自卫者的“静默惩罚”与全栈遥测包围网（Xusheng Li 2026-11；Szypowicz 2026-09；Morris 2025-02）**
   独立程序员不再停留在口头担忧“训练替代者”，而是直接祭出反编译工具（Binary Ninja）与网络代理抓包取证：不仅办公终端与 IDE 具备采集全套问题解决“行为轨迹（behavioral traces）”的能力，连宿主操作系统（Windows 11 `MissionControlAggregator.dll`）都在后台默认按日统计上报开发者启动了哪款编码智能体；而当隐私敏感型工程师主动开启 `DISABLE_TELEMETRY=1` 自卫时，客户端竟因绑死远程特性开关而无警告静默丢弃其本地磁盘上的 `AGENTS.md`，制造“关遥测即暗中致残本地工具”的不对称惩罚。
4. **共享知识空间与学徒共同体的双重荒漠化（Martsinovich 2026-09；Bearblog 双篇；Haas 2026-10）**
   在团队内部，原本承载非正式师徒传帮带的 Slack 频道因全员各自对着“24 小时不告密的 AI 使魔”提问而迅速冷清，仅剩同事互甩未经消化的 LLM 生成长文求审阅；在代码水准上，“既然源码以后主要是给大模型读而非给人读，C 级和 D 级架构就够用了”的妥协心态开始侵蚀十年老兵的立身之本；而在开源上游（如 PostgreSQL 19），外部利用大模型低成本批量挖出的陈年边界 Bug 使稳定分支回溯补丁激增 **60%–74%**，直接抽干核心人类 Committer 的有限审查带宽并迫使大版本延期。

---

## 三、在场见证与宏观外推的严格方法论切割

在后续入卡（`cards/`）或写作调用本批材料时，必须严格遵守以下证据边界：
1. **高信度一手事实（可直接定性/定量征引）**：
   - Robert Haas 统计的 PostgreSQL 各分支 2025 vs 2026（4 月 8 日–9 月 25 日）精确 commit 计数与三项回滚特性；
   - Xusheng Li 逆向提取的 Windows 11 `MissionControlAggregator.dll` 进程匹配槽位、Feature ID `62580080` 及 `DiagTrack` JSON 载荷；
   - Przemek Szypowicz 实测的 Claude Code `2.1.277–2.1.280` `tengu_agents_md_mod` 遥测门禁与金丝雀测试；
   - Kyle（HumanLayer）通过 `ANTHROPIC_BASE_URL` 抓包提取的 `<system-reminder>` 原文；
   - Eric Lu（L3 面试两分钟沉默认账）、Yusuf Aytas（同邮箱四份假简历与微调 10% 失语）、Maciek Budkowski（Codex 5.3 与 Opus 4.6 双双漏写交易 nonce 致上线夜扣款丢单）的当事人亲历事件。
2. **严禁越界外推的红线**：
   - **禁止将 2026 年 11 月微软全球宕机或 FAA 停飞写成“已证实由 AI 代码引发”**：Jimmy Breck-McKye 与 Justin Michael 均明确声明无内部信源，其论证指向组织复杂性失控与专家被掏空，而非具体故障根因取证；
   - **禁止将 Ludicity 的“AI 项目 0% 成功率”当作行业普查统计值**：该判断带有显著的外部危机顾问样本偏误；
   - **禁止将 Jack Morris 文当作“Google 已被证实录制员工按键流训练克隆人”的爆料**：作者明言不知晓前雇主内部政策，系技术可行性与博弈推演。

---

## 四、404、登录门禁与未取边界记录

1. **`urlahmed.com` 返回 HTTP 404**：检索 HN 高票应届生求职长文 `https://urlahmed.com/2025/11/05/work-after-work-notes-from-an-unemployed-new-grad-watching-the-job-market-break/`（540 pts）时服务器返回 `HTTP Error 404: Not Found`，未做缓存绕过，未入库。
2. **`nsavage.substack.com` 跳往订阅欢迎页**：请求 `https://nsavage.substack.com/p/when-ai-promises-speed-but-delivers` 时重定向至 `/welcome` 落地页（仅返回 28 词壳页面），未做绕过，放弃入库。
3. **补充交叉验证但未单独立卷的同源博文**：Sankalp 的 Bearblog 长文《My Experience With Claude Code After 2 Weeks of Adventures》（`sankalp.bearblog.dev`，2025-07-17 / 2025-12 补记，3,092 词）与 Ben Congdon《AI Slop, Suspicion, and Writing Back》（`benjamincongdon.me`，2025-01-25，1,778 词）均已 HTTP 200 核读，因前者偏重 CLI 快捷键与子智能体实操指南、后者偏重公共社交媒体文本“Slop 偏执检测”，故优先将 12 个归档席位留给直接刺入软件车间七大劳资与协作痛点的深度文本。

---

## 五、拟增补 `WEB_REPOSITORIES` 条目（供主控官统一合流）

> 当前 `sources/WEB_REPOSITORIES.md` 末项为 `REPO-120`。以下拟增补条目暂列为 `REPO-121` 至 `REPO-126`（若并行侦察子代理已占用编号，请主控官合流时顺延）：

| 编号 | 平台 / 档案馆名称 | 默认信源级 | 覆盖领域与核心馆藏 | 网址 |
| :--- | :--- | :---: | :--- | :--- |
| `REPO-121` | Bearblog Independent Engineer Essays (`human-in-the-loop` & `em-online`) | `B级` | 2026-06 十年金融后端老兵论领域知识/分布式排障/整洁架构三支柱贬值与 C/D 级代码妥协（HN 1,151 pts）；2026-11 工科生控诉无窗机房每日 8 小时“AI 保姆”规训 | `https://human-in-the-loop.bearblog.dev/llms-are-eroding-my-software-engineering-career-and-i-dont-know-what-to-do/` |
| `REPO-122` | Ludicity on Mataroa (`ludic.mataroa.blog`) — *AI Mania Is Eviscerating Global Decision-Making* | `B级` | 2026-07 6,207 词企业田野长文：记录约 300 次从业者交流中的反向 AI 洗白、副目录 Go-to-Zig 空转刷 Token 配额、2,000 行烂 PR 消耗战与高管囚徒困境（0% 成功率属顾问样本偏误） | `https://ludic.mataroa.blog/blog/ai-mania-is-eviscerating-global-decision-making/` |
| `REPO-123` | Kristen Maevyn (`maevyn.codes`) & Robert Haas (`rhaas.blogspot.com`) — Decoherence & PostgreSQL 19 Delay | `B级` | `2026-10-14` Maevyn 8,898 词《退相干陷阱》（辨析“代码是纺织机而非棉布”）；`2026-10-30` Haas 核实 LLM 漏洞潮致 Postgres 回溯补丁暴涨 `+60%/+74%` 并迫使 v19 延期 | `https://maevyn.codes/decoherence` |
| `REPO-124` | Xusheng Li (`xusheng.dev`), Przemek Szypowicz (`blog.szypowi.cz`) & Jack Morris (`blog.jxmo.io`) — Agent Telemetry & Behavioral Traces | `B级` | `2026-11-16` 逆向实锤 Windows 11 `MissionControlAggregator.dll` 默认上报编码智能体使用位图；`2026-09-23` 金丝雀测试揭穿关遥测静默屏蔽本地 `AGENTS.md`；`2025-02` 办公按键行为轨迹克隆论 | `https://xusheng.dev/posts/windows-coding-agent-telemetry/` |
| `REPO-125` | Alex Jacobs (`alex-jacobs.com`), HumanLayer (`humanlayer.dev`) & Alex Martsinovich (`distantprovince`) — `CLAUDE.md` Alienation & Team Fallout | `B级` | `2026-08/10` 批 `CLAUDE.md` 沦为“怨气档案馆”与旧规则反噬；`2025-11` 代理抓包提取 `<system-reminder>` 降权标签；`2026-09` 剖析动觉异化与团队 Slack 沦为互甩 LLM 长文荒漠 | `https://alex-jacobs.com/posts/claudemd/` |
| `REPO-126` | Yusuf Aytas (`yusufaytas.com`), Jimmy Breck-McKye (`breck-mckye.com`) & Justin Michael (`violetpixel.com`) — Broken Interviews & Systemic Fragility | `B级` | `2025-11` 4,172 词面试官亲历第二屏幕眼神漂移与 10% 变体失语（辅以 Kapwing 两分钟死寂认账案）；`2026-11-15/17` 剖析全链条 Claude 传声筒、“肉身代理”与兜底专家流失（不含微软/FAA 宕机内部归因） | `https://www.breck-mckye.com/blog/2026/11/software-is-breaking-down-at-a-systemic-level/` |
