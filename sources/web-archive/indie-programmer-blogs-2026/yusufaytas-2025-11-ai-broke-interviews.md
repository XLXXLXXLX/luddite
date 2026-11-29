---
source_url: "https://yusufaytas.com/ai-broke-interviews"
retrieved_at: "2026-11-28"
published_date: "2025-11-01"
author: "Yusuf Aytas（软件工程负责人与独立技术博客作者，yusufaytas.com）"
edition_note: "结构化研究摘录，非全文复制。HTTP 200 直接读取，页标 Published November 1, 2025 · 21 min read（全文约 4,172 词），曾登 Hacker News 首页（88 pts）。区分作者作为招聘面试官的亲历现场观察与对行业未来混合面试模式的预测。"
epistemic_tier: "B级"
title: "Yusuf Aytas (2025-11)：《AI Broke Interviews》——技术面试信任崩塌、第二屏幕作弊与重返白板现场"
---

# Yusuf Aytas：《AI Broke Interviews》（2025-11-01）

- **原始链接**：<https://yusufaytas.com/ai-broke-interviews>
- **作者背景**：一线软件工程管理者与面试官，个人独立博客 `yusufaytas.com` 主理人，长期负责多岗位技术筛选与架构/算法面试。
- **文本体量与发表时间**：2025-11-01，约 4,172 词（页标阅读时长 21 分钟）。

## 1. 核心劳动与筛选机制拆解

1. **传统作弊上限的瓦解与信号彻底失真**：
   作者指出，前 AI 时代的远程面试（从脑筋急转弯到 LeetCode 算法题）虽高度人工化且脱离日常工程（能否背出滑动窗口与能否在凌晨 4 点排障线上事故并无强因果），但依赖一个隐含基石——**屏幕对面的候选人就是正在思考的人**。过去即便找朋友场外提示，也受制于人脉、协调延迟与人类错误率；而实时 AI 辅助工具抹平了这一门槛，使完美代码、完美系统设计图乃至完美行为面试（Behavioral）故事成为零门槛商品。
2. **远程视频面试官亲历的“提词器”怪象**：
   - **简历端洪泛**：作者在同一轮招聘中收到同一求职者针对四个不同岗位生成的四份看似完全合规、履历各异的简历，仅因姓名拼写相近并核对出同一个电子邮箱才识破。
   - **编码与追问断层**：候选人跳过了真实工程师思考时必然出现的“声明多余变量、删改废代码、漏掉边界再补救”的粗糙纹理（texture），直接像念提词器一样输出最终最优解，甚至粘贴完美代码时漏掉模型插入的标点。
   - **眼神飘忽与 10% 变体崩溃**：作者记录了典型的实时 AI 辅助体态——候选人复述问题拖延数秒等待模型生成，视线轻微向侧方/第二屏幕漂移（*"Their eyes drift slightly. You think we don’t see that, don’t you?"*）；一旦面试官把题目约束微调 10% 或追问一句模型无标准答案的开放问题（如 *"So… what makes it interesting?"*），刚才对答如流的候选人瞬间卡壳或陷入循环定义。
   - **行为面试的“无停顿 AI 人格”**：有候选人关掉摄像头后全程零停顿、零语气词背诵结构与道德寓意完美无瑕的“类 TED 演讲”故事，令面试官感到自己是在与实时生成的 AI 人设（persona）对话。
3. **面试官的双重认知负荷与诚实求职者的“囚徒困境”**：
   面试官被迫在 45 分钟内同时运行两套评估：（1）此人能否解决问题？（2）此刻正在解题的究竟是不是此人本人？与此同时，诚实不使用场外作弊工具的合格工程师因全市场“超人级完美输出”拉高了通过线而遭受逆向淘汰，陷入“作弊被抓即出局，不作弊因表现不如 AI 辅助者也出局”的道德与生存两难。
4. **向线下实体房间与“抗 AI 面试（AI-Resistant Interviewing）”的防卫性退却**：
   企业恢复现场白板面试（in-person interviews）并非出于怀旧，而是为了切断第二屏幕与隐形桌面助手的物理通道，重新捕获实时认知透明度（犹豫、试错与推翻重来的过程）。作者主张面试重心须从“写代码（Write This Code）”转向“解释并挑错这段烂代码（Explain This Code）”、实时改变业务假设的架构辩论，以及现场调试不确定故障。

## 2. 精确原文短引

> "Candidates read picture-perfect solutions out loud without understanding a line. Others paste flawless code but forget a comma that the model inserted. Some tilt their head and silently read behavioral answers word-for-word. One person froze when asked something AI didn't have an answer: *So… what makes it interesting?*"

> "A human pauses to think. AI-assisted candidates pause to receive a perfect answer. You can mostly feel the rhythm shift. Their eyes drift slightly... Ask them to adjust the problem by 10%, and the fluency vanishes."

> "Interviewers now need to run two separate evaluations at the same time: Can this person solve the problem? Is this person actually the one solving it?"

## 3. 在场见证与外推边界（Epistemic Boundary）

- **在场见证（高信度）**：作者亲历的“同邮箱四份定制简历”、候选人视线漂移复述拖延、微调 10% 条件后瞬间失语、关摄像头零停顿朗读行为面试脚本等细节，属一线技术面试官的一手现场证词。
- **边界限定**：文中未点名具体商业作弊软件品牌（仅统称 *"that shady interview tool"* / 第二屏幕），且未披露所在企业的具体拒录率统计分母；文中提及“Google 宣布恢复线下技术面试”属对同期公开行业动态的引述，其关于“混合筛选成为全行业终局”的判断属规范性推演。
