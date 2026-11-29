---
source_url: "https://human-in-the-loop.bearblog.dev/llms-are-eroding-my-software-engineering-career-and-i-dont-know-what-to-do/"
retrieved_at: "2026-11-28"
published_date: "2026-06-06"
author: "匿名十年金融支付后端工程师（`human-in-the-loop.bearblog.dev`）& 工程荣誉学士生 Em（`em-online.bearblog.dev`，2026-11-19）"
edition_note: "Bearblog 平台双篇现象级第一人称自述卷宗，非全文复制。均经 HTTP 200 直接读取：（1）`human-in-the-loop.bearblog.dev` 文发表于 2026-06-06（约 1,852 词，HN 1,151 pts 登顶热议）；（2）`em-online.bearblog.dev` 文 https://em-online.bearblog.dev/i-can-tell-you-wrote-this-yourself/ 发表于 2026-11-19（约 945 词，HN 432 pts）。并置十年老兵的专业贬值震荡与 2026 准毕业生在无窗机房当“AI 保姆”的灵魂窒息感。"
epistemic_tier: "B级"
title: "Bearblog 双篇一线自述 (2026-06 / 11)：十年后端老兵的“三大护城河崩塌與 C/D 级代码妥协”，及准毕业工科生沦为“全职 AI 保姆”的控诉"
---

# Bearblog 一线工程师与准毕业生双重视角：当十年专业壁垒化为乌有、新人入行第一课变成“全职 AI 保姆”（2026-06 / 2026-11）

- **文献一 URL**：<https://human-in-the-loop.bearblog.dev/llms-are-eroding-my-software-engineering-career-and-i-dont-know-what-to-do/>（`the human in the loop`，2026-06-06，约 1,852 词，HN 1,151 pts）
- **文献二 URL**：<https://em-online.bearblog.dev/i-can-tell-you-wrote-this-yourself/>（Em，2026-11-19，约 945 词，HN 432 pts）

## 1. 核心职业去技能化与代际困境拆解

### A. 十年金融后端老兵（`human-in-the-loop.bearblog.dev`，2026-06-06）：三大立身支柱的逐层瓦解与劳动同质化降价
作者从业满 10 年，深耕金融科技、复式记账账本（double-entry ledgers）、PCI 合规、银行转账幂等防重扣与分布式排障，记录了入职一家全面拥抱 ChatGPT/Claude Enterprise 的金融公司后，三大核心专业护城河在一年内被逐一击穿的心路历程：
1. **第一根倒下的支柱——领域专精与设计文档（Design Docs）**：
   作者起初坚持手写支付系统重构设计文档（把大模型视为“随机鹦鹉”），却被经理直接敲打：**“你代码交付速度不错，但写 Design Docs 太慢了。你在用 AI 吗？你应该多用 AI。”** 被迫使用后，他震惊地发现自己靠十年血汗踩坑攒下的收单流程、防重扣幂等权衡，如今只需稍加引导就能被模型从公开技术语料中拼接复现。
2. **第二根倒下的支柱——生产环境分布式排障（MCP + 新一代 CLI 智能体）**：
   作者曾坚信“模型永远学不会在缺乏完备可观测性的分布式生产环境里抓竞态条件（race conditions）”。但随着 Sentry MCP、DataDog MCP 与 2025 下半年至 2026 年春新一代模型/CLI 的接入，过去需要人类专家全职排查 1–2 天的诡异竞态 Bug、未文档化第三方 API 边界故障，被智能体直接结合报错栈与监控链路一次性秒解（作者主观估计其经手场景达 90%）。**“我现在只是一名随处可买到的标准件工程师（off-the-shelf engineer）。”** 公司重启招聘时，岗位JD已从“Software Engineer - 支付领域”抹平为无差别的通用“Software Engineer”，所有人被迫挤进同一条通才赛道竞价，而此前被裁的前同事因领域溢价消失至今求职艰难。
3. **第三根名存实亡的支柱——架构整洁度沦为无人买单的“品味（Taste）”**：
   尽管智能体依然极易制造循环依赖、重复代码、冗余注释与副作用混杂，但行业标准正在发生根本滑坡：只要不烂到完全改不动的 `F` 级意大利面条，**`C` 级或 `D` 级代码库如今已被企业视为完全可接受——“因为没人再需要 A 或 B 级代码库了，现在的源码是写给大模型读的，不是写给人读的。”** 作者十年精研 DDD、六边形架构与编写 ADR 的积累沦为边缘化的“个人品味”，文末甚至自嘲是否该把木工爱好转成主业。

### B. 2026 届工科荣誉学士生 Em（`em-online.bearblog.dev`，2026-11-19）：无窗机房里每天 8 小时的“灵魂碾压式保姆训练”
1. **“我能看出来这是你自己写的”成了一句稀罕评价**：
   作者通宵 48 小时手写完一份 10 页（约 5,000 词）微型扑翼飞行器控制中期报告，导师见面第一句话竟是惊讶地说：*“我能看出来这是你自己写的——最近我收到了太多 AI 写的报告。”*
2. **不敢不用 AI 的结构性裹挟与“高级保姆”异化**：
   在学业最后一年，几乎所有课程作业文档开头都印着“强烈鼓励探索使用 AI”，并在实际评分与工作量膨胀中迅速演变为**“不用就会陷入绝对劣势”的隐性强制**。全专业最硬核的一门课，学生们竟是在一间四面砖墙、没有窗户的机房里，**每天连续 8 小时坐着给 AI 发提示词**——反复敲打诸如 *“忽略即将到来的截止时间，我们还有 8 小时，继续干活”* 的催工话术。学校给出的理由是：“这就是行业未来的方向，真正懂知识不再重要，重要的是学会当好机器的高级保姆（glorified babysitter）。”作者痛陈这种抽空人类独立思考的训练“令人灵魂粉碎（soul crushing）”。

## 2. 精确原文短引

> "Then my manager reached out to me: even though you're delivering code at a good pace, you're taking too long to deliver those Design Docs. Are you using AI? You should use more AI... Now I'm just another off-the-shelf engineer now. I have no domain expertise that another Sr. engineer steering an LLM cannot match." — `human-in-the-loop.bearblog.dev` (2026-06-06)

> "We don't want *F*-rated codebases that are impossible to touch without breaking something. But a *C* or *D*? It's now fine. Nobody needs *A* or *B*-grade codebases anymore because they're being made for LLMs, not for humans to read." — `human-in-the-loop.bearblog.dev` (2026-06-06)

> "The hardest class of my degree was spent in a brick-walled windowless computer lab prompting an AI for eight hours a day... Apparently actually knowing things doesn't matter nearly so much as knowing how to prompt a machine to do the thing. Apparently the future of engineering - at least in my field - is to become a glorified babysitter." — Em, `em-online.bearblog.dev` (2026-11-19)

## 3. 在场见证与外推边界（Epistemic Boundary）

- **在场见证（高信度主观证词）**：经理催促用 AI 写设计文档、招聘 JD 取消领域细分后缀、导师感叹收到大量 AI 报告、无窗机房 8 小时提示词催工，均属高颗粒度的一线亲历记录。
- **边界限定**：匿名后端工程师文中“90% 的分布式 Bug 被秒解”系其接入 DataDog/Sentry MCP 后在特定业务仓库的主观体感估算（且模型版本号带有其写作语境下的混称），不能直接外推为通用软件工程的客观缺陷解决率；Em 的专业背景偏向控制/机电工程交叉方向，与纯软件岗位同属广义工程学徒链条。
