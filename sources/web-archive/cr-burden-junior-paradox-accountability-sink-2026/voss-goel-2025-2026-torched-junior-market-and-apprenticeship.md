---
source_url: "https://seldo.com/posts/ai-has-torched-the-market-for-junior-programmers"
retrieved_at: "2026-11-28"
published_date: "2026-07-04"
author: "Laurie Voss & Namanyay Goel"
edition_note: "结构化对勘摘录，非全文镜像。并置 npm 前联合创始人兼数据负责人 Laurie Voss 独立博客 seldo.com 两篇 2026 年深度分析——2026-07-04《AI has torched the market for junior programmers》与 2026-11-02《A proposal: how to hire junior engineers in the age of AI》——以及开发者 Namanyay Goel 2025-02-14 爆款个人长文《New Junior Developers Can't Actually Code》（https://nmn.gl/blog/ai-and-learning，HN id=43074852）。全部经 HTTP 200 原文直读核验。"
epistemic_tier: "B级"
title: "Laurie Voss 与 Namanyay Goel (2025–2026)：初级程序员就业市场“焦土化”与学徒制断梯"
---

# 初级程序员市场“焦土化”与学徒制断梯：Laurie Voss 与 Namanyay Goel 实证对勘

## 1. 文献定位与核验信息

1. **Laurie Voss**（npm 联合创始人，长期主持 JavaScript / AI 开发者生态量化调查）：
   - *"AI has torched the market for junior programmers"*, `seldo.com`, `2026-07-04`（`<https://seldo.com/posts/ai-has-torched-the-market-for-junior-programmers>`，HTTP 200 原文直读）
   - *"A proposal: how to hire junior engineers in the age of AI"*, `seldo.com`, `2026-11-02`（`<https://seldo.com/posts/a-proposal-how-to-hire-junior-engineers-in-the-age-of-ai>`，HTTP 200 原文直读）
2. **Namanyay Goel**（资深全栈开发者，Giga AI 创始人）：
   - *"New Junior Developers Can't Actually Code"*, `nmn.gl`, `2025-02-14`（`<https://nmn.gl/blog/ai-and-learning>`，自述阅读量超百万；HN `id=43074852` 录得 115 pts / 134 comments，HTTP 200 原文直读）

---

## 2. 宏观就业分母解构：为什么“总体就业增长”掩盖了“青年程序员屠杀”？（Laurie Voss, 2026-07-04）

Voss 对此前自己在 2025 年初作出的乐观预测（“AI 作为新抽象层将创造海量新程序员岗位”）进行了坦率的数据纠偏，梳理出极具穿透力的**年龄分层剪刀差**：

### 2.1 年龄与职业细类数据（引证 Stanford DEL、BLS、Indeed 与企业披露）
- **年龄断崖（Stanford Digital Economy Lab，Brynjolfsson, Chandar & Chen 2025-11，基于美国 ADP 薪资面板，以 2022 年 10 月为基期）**：**22–25 岁美国软件开发者就业人数较 2022 年末峰值暴跌 19%**（控制企业个体冲击与利率敏感度后，AI 暴露职业青年相对跌幅仍达 **16%**，且精准集中于“AI 替代而非增强”的任务密集型岗位）；与此同时，**30 岁以上各年龄段全部正增长，41–49 岁资深开发者反而增长 14%**。
- **时间节点锁定智能体（Agentic Coding）**：青年曲线并非在 2022 年底 ChatGPT 发布时跳水，而是 2023 年缓步下滑，在 **2024 年至 2025 年初加速恶化**——“恰恰发生在编码助手从‘自动补全单行代码’升级为‘独立完成整张工单（completing tickets）’的时刻”。
- **为什么总体平均研究“看不见”灾难？**：美国劳工统计局（BLS）显示软件开发者总就业从 2022 年 5 月的 153 万增至 2025 年 5 月的 169 万（`+10%`），2022 年 10 月以来总就业仍增 `+4.4%`。Voss 指出原因在于**统计分母权重**：22–25 岁初级群体仅占开发者总劳动力的约 **8%**，因此针对初级群体的毁灭性萎缩在全年龄加权均值中几乎被高龄组增长完全抹平。
- **BLS 细分工种分化（2024-05 至 2025-05 单年）**：按他人规格说明书写代码的狭义 `"computer programmer"` 单年骤降 **16%**（此前 BLS 十年预测跌幅仅为 6%），Web 开发者跌 **11%**，QA 测试跌 **6.5%**；而需要判断“应该构建什么”的系统分析师（`+4.4%`）、数据科学家（`+12%`）与广义软件开发者（`+2%`）保持正增长。此外，初级软件招聘帖较 2022 峰值跌 **28%**，计算机科学（CS）应届毕业生失业率升至 **6.1%**（高于文科专业）。
- **头部 AI 原生企业的入职缩水（2026-11-02 补充）**：Voss 在 11 月续篇中进一步引述公开数据——连处于 AI 编码最前沿的 **Anthropic 自身，新招工程师中初级人员占比也从 2025 年的 `27%` 断崖式降至 `9%`**；2025 年 5 月至 2026 年 5 月新增软件岗位招聘中 **71% 明确要求资深工程师**；Salesforce 上一财年甚至冻结了新工程师招聘（对比少数逆向实验：IBM 宣称将初级招聘翻三倍但彻底重构为客户沟通与规格定义岗；Shopify 将实习生规模从百人扩至超千人、Cloudflare 2026 年设 1,111 名实习生目标，用超长带薪试用替代失效的算法面试）。

### 2.2 “长尾开发者出现了，但没有程序员头衔”与师徒链条的崩断
Voss 指出，软件创建活动本身正在爆炸（GitHub 年度新增 3,600 万账户与 1.21 亿仓库，80% 新用户首周即用 Copilot；iOS App Store 新应用提交量在连跌八年后于 2025 年增 `24%`、2026 年 Q1 同比暴增 **`80%`**，令苹果审核周期从两天拖长至数周；Vercel 与 Lovable 披露 60%–63% 用户为非开发者）。但职业工程界的**师徒养成链条（apprenticeship inside employment）**彻底断了：

> "The career on-ramp for professional software engineers used to work like this: you got hired to write mediocre code, a senior engineer reviewed it, you slowly absorbed judgment through repetition and correction, and a decade later you were the senior engineer. That chain is now broken. AI now writes the mediocre code, so nobody hires the junior developer, so nobody is in the queue to become the senior who reviews things."（2026-07-04 原文）

与此同时，安全审计警报频传：Veracode 2025 报告显示 **45%** 的 AI 生成代码未能通过基础 OWASP 安全测试；针对 vibe-coded 应用的抽检发现 **10%** 存在直接暴露用户数据的严重行级安全（RLS）漏洞——“软件正在被疯狂造出来，但判断力层（judgment layer）根本跟不上”。

---

## 3. 师徒信任破裂的微观现场：从“苦思求索”到“秒贴报错”（Namanyay Goel, 2025-02-14）

如果说 Voss 刻画了需求侧的“不招新人”，Goel 则记录了已入职新人在日常协作中引发的**师徒信任危机**：
- **“代码能跑，一问全懵”**：Goel 观察到身边的初级开发者全天候挂着 Copilot、Claude 或 GPT，交付速度空前，但一旦在 Code Review 中追问**“为什么选这种写法而非另一种？边界情况怎么处理？”**，得到的只有沉默与茫然（*"Crickets... Blank stares"*）。
- **Stack Overflow 博弈式学习 vs 聊天框浅层喂饭**：前 AI 时代新人查错被迫在 Stack Overflow 阅读多位资深老手围绕同一问题的争辩、权衡与原理剖析（知其然更知其所以然）；如今新人甚至懒得切浏览器窗口，直接在编辑器内把报错喂给模型一键应用补丁，彻底跳过了形成长期系统直觉所必需的**认知挣扎（struggling through problems）**。
- **Code Review 的异化**：当新人提交的不再是自己苦思后带有个人理解局限的代码，而是未经消化的 AI 生成物时，传统 Code Review 的教学契约随之瓦解——资深工程师不得不改变审查方式，从“检查代码能否运行”转向当面拷问“你还考虑过哪些备选方案？为什么选这个？”，强迫新人重新经历推理过程。

---

## 4. 认识论层级与边界说明

- **信源等级（B级）**：Voss 的文章属高质量行业二手统计综合与制度评论（其在文末完整列出了 Stanford DEL、BLS、NBER WP 33777 等一级数据源，引用其中的宏观数字时应回溯原始统计分母，如“22–25 岁”系年龄代理指标而非严格工龄指标；且 Voss 本人任职于 AI 评估初创公司，其文末推荐“用判分智能体做模拟客户需求面试”带有明确披露的职业立场）。Goel 的文章属从业者主观经验观察（`1,000,000 views` 为自述流量），不能单独外推为全体应届生能力普查，但精准反映了资深带教者的普遍挫败感。
