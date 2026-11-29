---
source_url: "https://www.kapwing.com/blog/what-its-like-to-interview-a-software-engineer-preparing-with-ai/"
retrieved_at: "2026-11-28"
published_date: "2025-04-03"
author: "Eric Lu（Kapwing 联合创始人兼工程师）& David Gomes（软件工程师个人博客 davidgomes.com，2025-07-06）"
edition_note: "双篇对勘研究档案，非全文复制。两篇均经 HTTP 200 直接读取：Eric Lu 文发表于 2025-04-03（约 2,487 词，HN 415 pts）；David Gomes 文 https://davidgomes.com/async-queue-interview-ai/ 发表于 2025-07-06（约 1,804 词，HN 255 pts）。严格区分单次面试亲历个案与行业普遍比例。"
epistemic_tier: "B级"
title: "Eric Lu & David Gomes (2025-04 / 07)：候选人 AI 伪造项目经历当场静默两分钟认账，与经典异步队列面试题的 AI 击穿实测"
---

# Eric Lu & David Gomes：面试现场的“两分钟死寂”与技术题库的失效（2025-04 / 2025-07）

- **主文献 URL**：<https://www.kapwing.com/blog/what-its-like-to-interview-a-software-engineer-preparing-with-ai/>（Eric Lu，2025-04-03，约 2,487 词）
- **对勘文献 URL**：<https://davidgomes.com/async-queue-interview-ai/>（David Gomes，2025-07-06，约 1,804 词）

## 1. 核心劳动与面试攻防机制拆解

### A. Eric Lu：L3 全栈工程师视频初面中的 AI 履历包装与追问崩盘
1. **反欺诈前置门槛失效**：为防范过往遭遇的远程代面骗局，Kapwing 规定 30 分钟初筛必须全程开启实时摄像头（camera ON），核验真人与真实名校硕士/LinkedIn 履历一致。候选人“Sam”（化名）准时开摄像头出镜，前 15 分钟对 React、Node、GCP 及视频创作者痛点的阐述极具说服力。
2. **技术细节追问撕开 AI 编造的裂缝**：
   - 谈及“近期最难技术挑战”时，Sam 声称在一家托儿所接送通知创业公司中，因放学演示时爆发短信请求洪峰，自己实现了“后端限流、前端懒加载、DynamoDB 分页（pagination）与重试机制”。
   - 面试官追问业务负载量级：Sam 称一个班级约 30 名学生同时发短信触发了 Twilio API 限流，因此改为“批量发送（batching）”。Eric Lu 当即察觉工程逻辑矛盾——30 条短信根本不足以压垮正常商业套餐下的 Twilio，且批量打包只会加剧瞬时并发而非平抑峰值。
   - 面试官退一步改问其简历白纸黑字写明的 DynamoDB 分页：**“你为什么决定做分页？你具体在给什么数据做分页？”**
3. **两分钟对视死寂与坦白**：
   Sam 说出一句 *"Hm, let me think about that for a second"* 后陷入长达**整整两分钟的视频对视沉默**，仅偶尔发出 *"hm"* 的填充音。当面试官直接追问“你怎么会不知道自己在给什么数据做分页？能不能直接告诉我实话？”时，Sam 当场承认自己是用 AI 准备并捏造了上述后端架构经历（实际仅短暂碰过该项目的 React 前端），面试当场终止。作者反思：若未在行为初面深挖具体数据实体与真实用户界面而放行至下一轮回家作业（take-home project），该候选人必将凭借 AI 轻松拿高分过关。

### B. David Gomes：独立博客实测经典并发编码题在 AI 辅助下的鉴别力塌缩
- 在个人博客 `davidgomes.com` 的长文《Async Queue – One of my favorite programming interview questions》（2025-07-06）中，资深工程师兼高频面试官 David Gomes 复盘了自己沿用多年、用于考察异步并发控制（`maxConcurrency` 队列调度、Promise 状态流转与异常传播）的保留真题。
- 作者实测发现，前沿大模型不仅能瞬间给出零语法瑕疵的标准实现，甚至能主动覆盖过去只有优秀高级候选人才能答出的取消令牌与错误隔离扩展问法。传统依赖“45 分钟内从零手写精巧并发原语”的鉴别机制已无法区分真实工程内功与屏幕背后的实时模型调用，迫使面试官转向考察候选人对既有复杂代码库的现场阅读、取舍辩护与多轮需求突变下的即时重构。

## 2. 精确原文短引

> "I asked, 'Why did you decide to implement pagination? What data were you paginating?' It was at this point that Sam answered, 'Hm, let me think about that for a second.' And then they just became relatively silent, only vocalizing filler words like 'hm'. Two minutes passed as we essentially looked at each other in silence on the video call..." — Eric Lu (2025-04-03)

> "Had we moved this candidate forward, I have no doubt that they would have been able to use AI to pass the take home project with flying colors." — Eric Lu (2025-04-03)

## 3. 在场见证与外推边界（Epistemic Boundary）

- **在场见证（高信度）**：Eric Lu 记录的 L3 岗位视频面试问答链条、Twilio 30 人班级短信逻辑漏洞、DynamoDB 分页追问下的两分钟沉默及候选人亲口承认使用 AI 编造经历，属于第一人称单一真实案例记录；David Gomes 对自己出题标准的复盘属面试官一手方法论自述。
- **边界限定**：Eric Lu 明确指出候选人是在“准备阶段利用 AI 夸大并编造项目方案”而非确认其通话中正运行隐形实时浮窗软件，不可将该个案直接混同于后台进程级作弊软件的渗透率统计。
