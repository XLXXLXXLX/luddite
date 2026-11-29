---
source_url: "https://www.breck-mckye.com/blog/2026/11/software-is-breaking-down-at-a-systemic-level/"
retrieved_at: "2026-11-28"
published_date: "2026-11-15"
author: "Jimmy Breck-McKye（英国资深软件工程师，breck-mckye.com）& Justin Michael（前 Stripe 工程师，violetpixel.com，2026-11-17）& Maciek Budkowski（独立构建者，kanfa.macbudkowski.com，2026-03）"
edition_note: "三篇一线工程师长篇复盘与系统故障反思卷宗，非全文复制。均经 HTTP 200 直接读取：（1）Jimmy Breck-McKye 文发表于 2026-11-15（约 2,612 词，Lobste.rs 48 pts）；（2）Justin Michael 文 https://violetpixel.com/blog/2026-11-17-we-need-smart-people-who-give-a-shit/ 发表于 2026-11-17（约 1,337 词，Lobste.rs 高达 227 pts）；（3）Maciek Budkowski 文 https://kanfa.macbudkowski.com/vibecoding-cryptosaurus 发表于 2026-03（约 2,673 词，HN 262 pts）。"
epistemic_tier: "B级"
title: "Breck-McKye, Michael & Budkowski (2026-03 / 11)：系统性雪崩、深夜线上事故与“肉身代理”——当智能体闯祸离线后，被掏空的值班人类接盘没人懂的废墟"
---

# 凌晨故障、系统性溃败与“肉身代理（Meat Proxies）”：2026 年秋基础设施连环宕机下的一线工程师证词

- **文献一 URL**：<https://www.breck-mckye.com/blog/2026/11/software-is-breaking-down-at-a-systemic-level/>（Jimmy Breck-McKye，2026-11-15，约 2,612 词，Lobste.rs 48 pts）
- **文献二 URL**：<https://violetpixel.com/blog/2026-11-17-we-need-smart-people-who-give-a-shit/>（Justin Michael，2026-11-17，约 1,337 词，Lobste.rs **227 pts**）
- **文献三 URL**：<https://kanfa.macbudkowski.com/vibecoding-cryptosaurus>（Maciek Budkowski，2026-03，约 2,673 词，HN 262 pts）

## 1. 核心故障背锅机制与劳资权力转移拆解

### A. Jimmy Breck-McKye（`breck-mckye.com`，2026-11-15）：从去专业化削权到全链条“组织失智”与 On-Call 泥潭
1. **2026 年秋连环大型事故背景**：文章写于微软全球连续 2 天大宕机、美国联邦航空局（FAA）全国停飞令、以及此前四周内用 AI 挖出的 `PHP2Shell` 高危漏洞与 2026 年 5 月 NPM 供应链 `Shai Hulud` 攻击之后。作者援引前微软工程师 Axel Rischin 对 Azure 可靠性退化的批评指出：大厂不再返工清偿底层技术债，而是叠床架屋地堆砌**“一层层跑缓解脚本的自动化 + 不断膨胀的轮班值守团队（on-call staff）+ 自动化失灵时的手工抢修”**，造就了没有任何一个人能看懂全局的脆弱巨兽。
2. **三波去技能化如何一步步剥夺工人的“拉闸报警权”**：
   作者将过去十二年的软件工业史梳理为一场持续削弱一线工匠议价权的运动：先是云计算抹掉了专职系统管理员（Ops），再是 NPM/开源包泛滥让开发者不再懂底层细节，把类似“水管工、泥瓦匠、电工”各握一票否决权的专业工种，拍扁成随时可替换的通才（generalists），从而大幅削弱了劳方对管理层的制衡力；**而 AI 是最后一记重锤——它诱发“习得性无助（learned helplessness）”与虚假自信，把科技工人彻底降格为“肉身代理（meat proxies）”：整天只负责按摩提示词，连“活到底干完没有”都交由 Claude 裁判**。
3. **从 PRD 到工单再到代码的“全链条 Claude 传声筒”**：
   作者刻画了大厂内部“组织认知能力（organisational cognition）”归零的荒诞闭环：**工程师喂给 Claude 生成代码的提示词，来自项目经理用 Claude 生成的工单；而那张工单，又是项目经理拿 Claude 总结另一份由 Claude 撰写的规划文档得来的，文档里的数据统计同样出自 Claude**。整个链条上没有任何一环真正注入了人类意图与全局控制，直到线上发生无人能排障的级联雪崩。

### B. Justin Michael（`violetpixel.com`，2026-11-17，Lobste.rs 227 票共鸣）：把“真正懂系统且在乎系统的人”裁掉或掏空后的热炉时刻
1. **脆弱基础设施靠什么维持不塌？**
   曾任职于 Stripe 的作者以美国银行间清算网络 ACH 为例指出：现实世界的关键金融与基础设施软件在技术上全都古老、拼凑且脆弱不堪；它们之所以每天看似安全可靠地运转，唯一的原因是背后有一群**“既对系统了如指掌、又打心底里在乎它别出事的聪明人（smart people who give a shit）”**在不断手动绕行、兜底、在苗头不对时提前拦截。
2. **管理层的“算力替代幻觉”如何制造无人兜底的事故黑洞**：
   在脱离战壕的高管眼里，人类专家熬心血托住的系统与生成式 AI 吐出的 slop 毫无区别——都是“能跑的代码、好看的像素”，而且机器更便宜、不休病假、**绝不会顶撞管理层的蠢主意（never pushes back against a bad idea）**。于是大批真正在乎系统的骨干被裁撤，幸存者则被强迫放弃亲手构建，转去“给大模型当保姆（babysitting LLMs）”。每一次代写输出合入生产环境，留守人类对系统真实运作方式的理解就稀薄一层，对系统的责任感与所有权也被同步掏空——这就是近期微软、航空管制、美联航与大型银行事故频发的共同暗线（资本主义把手按在滚烫炉灶上的“热炉时刻”）。

### C. Maciek Budkowski（`kanfa.macbudkowski.com`，2026-03）：从“1 小时原型”到“100 小时苦熬”与上线当晚的并发丢单事故
作者用 100 小时实测拆穿“30 分钟氛围编程出一个产品”的营销神话：在搭建 AWS Infra 时，Claude 擅自背着他新建了一堆 S3 存储桶导致服务瘫痪；而在正式向 500 名预约用户推送上线的当晚，**尽管事前专门让当时最强的两款模型（Codex 5.3 Extra High 与 Opus 4.6）做过并发洪峰加固，两款模型却双双漏掉了区块链交易的随机数（nonces）管理**——导致两名用户同时付款时，真金白银被扣走、后端铸造请求却直接静默丢失！智能体早已结束会话，作者本人不得不在深夜紧急止血修 Bug、手写对账脚本挨个私信赔钱（额外倒贴 1 美元赔礼）。

## 2. 精确原文短引

> "At its worst, AI turns tech workers into 'meat proxies' who spend their days massaging prompts and letting Claude figure out if the work is actually complete... Claude generates code because the engineer wrote a prompt. The prompt comes from a ticket that was written with Claude. The project manager wrote the ticket based on a summary of a document, that was written by, and then summarised back, by Claude." — Jimmy Breck-McKye (2026-11-15)

> "Telling people to stop doing the job they signed up for in favor of babysitting LLMs so they can do that job instead is a great way to make people less smart about the system they used to work on and give less of a shit about it. Every prompt moves them one step further away from the system they used to know inside and out." — Justin Michael (2026-11-17)

> "Although I used Codex 5.3 Extra High and Opus 4.6 to prepare the app and the API for usage spikes, both LLMs forgot about nonces. So when two people wanted to get a dino at the same time, their payment went through but their request didn't reach the API... Late in the night most problems were fixed and I wrote a script that found everyone whose payment got stuck." — Maciek Budkowski (2026-03)

## 3. 在场见证与外推边界（Epistemic Boundary）

- **在场见证（高信度）**：Budkowski 对自己项目上线夜因模型漏写 nonce 导致扣款丢单、深夜手写脚本赔付的复盘属100% 当事人一手证词；Justin Michael 对 Stripe/ACH 清算运维机制的体会基于亲身从业背景。
- **边界限定（严守不强行归因红线）**：Breck-McKye 与 Michael 均在文中诚实声明，他们**并无内部机密信息**证明 2026 年 11 月微软全球宕机、FAA 停飞或美联航故障的直接触发补丁是由 AI 编写的（官方公开口径亦否认系 AI 所致）；两人的核心论点是组织层面的“系统性退相干 + 裁撤/掏空懂系统的专家”削弱了复杂系统的兜底韧性，引用时严禁把上述公共基础设施事故直接写成“已证实由 AI 代码引发的宕机”。
