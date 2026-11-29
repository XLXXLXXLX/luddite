---
title: "屏幕、流程与活动记录（2025-04 至 2026-11）：微软 Recall、Scribe 的 1,500 万条工作流、ActivTrak / Teramind 的活动监控——以及它们还不是同一件事"
source_url: "https://www.forbes.com/sites/rashishrivastava/2026/05/10/this-ai-startups-software-watches-employees-as-they-work-to-reduce-inefficiencies/"
retrieved_at: "2026-11-28"
published_date: "2026-05-10"
author: "Rashi Shrivastava（Forbes）；BBC；Ars Technica；The Verge；Microsoft Learn；ActivTrak 与 Teramind 的产品对照"
source_tier: "B级"
epistemic_tier: "Recall 的产品边界以 Microsoft Learn 为 S，新闻核验为 B。Scribe 的客户与工作流数字是 Forbes 对公司的报道（B），且记者写明“教代理而非教人”仍处于早期。监控软件的录屏能力不等于已经构成 RL 训练集。"
archive_mode: "structured_research_dossier"
edition_note: "Forbes 付费墙未绕过，使用搜索索引中的文章正文。Microsoft Learn 的 Recall 管理页摘录经多份 2026 年指南复述同一默认策略。"
---

# 记录白领怎么干活，和把记录送进智能体，中间还隔着公司自己的承认

## 1. Scribe：先把流程录成指南，再把指南说成代理的教材

Forbes，Rashi Shrivastava，**2026-05-10**（站点显示 2026-05-11）：Jennifer Smith 2019 年共同创立的 Scribe，软件在员工工作时记录操作，以便以后让 AI 代理接过重复任务。报道中的经营数字：

- 客户包括 LinkedIn、HubSpot、T-Mobile 等，文中写 **80,000** 家客户用它的指南培训新人、寻找低效环节。
- **2026 年 4 月**宣布年化经常性收入跨过 **1 亿美元**。
- 超过 **600 万**名员工的笔记本上有该应用。约 **60 万**个组织使用免费版，免费版记录浏览器里的工作；付费版还能记录桌面应用。价格从 20 美元订阅到五至七位数合同。
- 建在 OpenAI、Anthropic 和 Google 模型之上的系统，已经记录并分析 **1,500 万**条不同工作流（入职、处理工单、回复客户），观察到人在 **40,000** 个业务应用之间如何移动。
- 例子：营销软件公司 Klaviyo（报道中的 2025 年收入 12 亿美元）发现销售代表为查一个潜在客户要在多个工具间花掉几小时，这段过程“将来可以自动化”。

记者写了一句不能删的限定：**Teaching agents, rather than humans, is still nascent.** 产品今天的主用途仍是给人看的操作指南。把员工的隐性路径变成内部自动化代理的语料，是公司叙事和记者承认的方向，**不是已经完成的替代统计**。没有独立审计证明这 1,500 万条工作流已经训练出替代原岗位的模型。

## 2. Windows Recall：本机快照，管理者默认不能替你打开

时间线只保留核对过的节点：

| 时间 | 文本 | 要点 |
| :--- | :--- | :--- |
| 2024 预览 | 安全研究者与报道迫使微软暂停 | 最初版本被描述为默认开启且数据库防护不足。Ars Technica **2025-04-21** 回顾：预览期的问题不只是记录一切，而是仓促、默认开启、任何能碰到机器的人都能读库 |
| **2025-04-11** | BBC，Imran Rahman-Jones | 向部分 Copilot+ PC 的 Windows Insider 重新推出，每隔数秒截屏。欧盟用户要等到 2025 年更晚。隐私研究者 Kris Shrishak 称选择加入是改进，但**无法同意的其他人**（聊天对象、客户）仍会被拍进去。英国 ICO 称持续与微软沟通，期待透明，且个人数据不被用于收集时目的之外 |
| **2025-04-21** | Ars Technica，Andrew Cunningham | 快照是前台窗口的屏幕图像加 OCR 文本。敏感信息过滤借用 Purview 技术，对信用卡、网银、驾照、工资单、密码管理器“时灵时不灵”。只对 Copilot+ PC |
| **2025-05** | Signal | 在 Windows 11 上默认阻挡截屏，明确针对 Recall。2026-11 的云安全联盟笔记称这一阻挡后来扩展到移动端，以应对操作系统级代理读屏幕 |
| **2026-04-15** | The Verge | Alexander Hagenah 的 TotalRecall Reloaded 声称通过注入 Recall 宿主进程、在数据离开飞地前往显示时截获明文，无需提权。他称已负责任披露，微软关闭报告并表示不构成漏洞。Hagenah 的核心异议是：官方说飞地能挡住“潜伏的恶意软件搭便车”，而他认为并不能 |
| Microsoft Learn（页内更新可见至 **2026-08**） | 管理员文档 | **托管设备上 Recall 默认禁用并移除。** 管理员不把 Allow Recall 打开，用户自己无法在托管设备上启用。快照在本机保存和分析，**不上传微软**，微软与管理员都不能查看快照。打开与读取需 Windows Hello。文档同时承认：它使用的是普通 Windows 截屏 API，和其他截屏软件共享同一类风险 |

德国数据保护从业者 **2026-11-25** 的说明补了一条容易漏的边界：Windows Enterprise、教育版，以及被 Intune、批量许可或域管理的 Pro，算托管设备，因而默认没有 Recall。一台只用本地账户或微软账户、没有设备管理的 Pro 笔记本，在微软的分类里可以算未托管，从而向用户提供该功能。HR、医疗和律所屏幕上出现的是别人的数据。Recall 即使不离开设备，也在本机建成一份可搜索的劳动过程档案。

## 3. ActivTrak 与 Teramind：监控产品，不要写成动作模型的训练集

LeadChange **2026-10-30** 的产品对照（厂商页面核对，不是独立测试）：两者都用桌面代理记录应用和网站。ActivTrak 偏向工时、排班和“AI 使用洞察”；Teramind 偏向数据防泄漏、行为分析和**屏幕录像与取证**，录像可回放并用 OCR 搜索。ActivTrak 的屏幕截图是 Screen Details 附加组件，不是基础功能。

ActivTrak 自己的研究口径是**在 AI 工具里度过的时间**，不是屏幕内容。Larridin **2026-11-19** 的对比写：ActivTrak 能说某人在 ChatGPT 里待了 40 分钟、在 Cursor 里待了一小时，公开页面不展示这些时间生产了什么。Adaptd **2026-11-16** 转述的一项 ActivTrak 分析称，2026 年 4–9 月、467 家公司、**9,140** 名员工中，AI 用户的工作日跨度是 8.4–9.1 小时，非用户 7.6 小时。这是监控公司对自己客户遥测的发布，有自我选择，且量的是在线跨度不是产出。

Hubstaff 一类工具同样出售键鼠活动与工时截图。本会话没有打开一份 Hubstaff 或 Teramind 声称“用员工录像训练计算机使用模型”的公告。**不能把工时监控市场写成已经在做 RL 的事实。** 能写的是：Teramind 的屏幕录像与 OCR、Scribe 的逐步工作流、Recall 的本机快照，在技术上是同一类“操作序列”原料；其中只有 Scribe 的创始叙事明确指向未来的代理。

## 4. 和 IDE 轨迹的差别

IDE 条款采集的是已经发生在模型对话里的代码与编辑动作，合同上可以直接成为训练数据。屏幕与流程软件采集的是模型还没参与的排障路径。前者是反馈；后者是示范。2026 年的材料支持第二种采集正在商品化，不支持“每家安装了 ActivTrak 的公司都在训练替代员工的智能体”。
