---
source_url: "https://blog.jxmo.io/p/copilot-for-everything"
retrieved_at: "2026-11-28"
published_date: "2025-02-28"
author: "Jack Morris（前 Google 远程软件工程师、康奈尔大学 NLP/ML 研究者，独立博客 Token for Token `blog.jxmo.io`）"
edition_note: "结构化研究摘录，非全文复制。HTTP 200 直接读取（HN 提交标题为 'Copilot for Everything: Training your AI replacement one keystroke at a time'，132 pts；博客页标题为 'CoPilot for Everything'，约 1,567 词）。严格区分作者在职远程办公的物理事实与对企业利用行为轨迹训练员工克隆模型的理论推演。"
epistemic_tier: "B级"
title: "Jack Morris (2025-02)：《CoPilot for Everything》——办公电脑按键流、“行为轨迹”遥测与每次敲击都在训练自己的替代者"
---

# Jack Morris：《CoPilot for Everything》（2025-02-28）

- **原始链接**：<https://blog.jxmo.io/p/copilot-for-everything>
- **作者背景**：2020–2021 年全职远程任职于 Google 的软件工程师，后从事机器学习与语言模型研究，主理独立技术专栏 `blog.jxmo.io`（*Token for Token*）。
- **文本体量与发表时间**：2025-02-28，约 1,567 词（Hacker News 讨论帖标题：*Copilot for Everything: Training your AI replacement one keystroke at a time*）。

## 1. 核心劳动过程与数据剥夺机制拆解

1. **从“静态结果产物”到“全过程行为轨迹（Behavioral Traces）”的采集跃迁**：
   作者回顾自己疫情期间从未踏足山景城园区、仅凭一台邮寄到家的公司笔记本完成整年 Google 研发工作的经历：工程师过去只意识到提交进单体仓库（monorepo）的最终代码行、Google Docs 设计笔记与邮件被公司永久留存；但在技术与法理上，雇主拥有采集办公设备上每一次按键（keypress）、触控板滑动、鼠标点击与屏幕像素帧的完整权限。这类数据远比最终 git commit 丰富得多——它们是完整刻画人类工程师**如何从零开始排障、试错、跳转文档直至解决问题**的“行为轨迹”。
2. **监督学习与动作预测对白领劳动的直接建模**：
   一旦将“屏幕像素/音频输入”设为模型输入 $X$、将“按键流/鼠标点击/编辑接受或撤回”设为动作输出 $Y$，自动化远程数字劳动就被彻底化约为与大型语言模型同构的 Transformer 监督学习/行为克隆问题。企业既可针对单一雇员的重复性操作训练个人数字克隆（哪怕该雇员已经离职），更可将成千上万名工程师的日常按键与纠错轨迹汇聚为跨岗位基础模型。
3. **曝光偏差（Exposure Bias）与“监工模式（Foreman Mode）”下的劳动降级**：
   由于神经网络在高熵（高不确定性、分布外异常）场景下贪婪采样会偏离轨道，作者推演未来的白领车间将复刻自动驾驶公司 Zoox 的远程安全员中心，分化出两种界面形态：
   - **快进模式（Fast-forward）**：低熵例行任务亮起提示灯，机器以 100 倍速瞬间代跑；
   - **工头/监工模式（Foreman style）**：一名人类工作者同时监控多路并行运转的 AI 助手，仅在模型陷入高熵死胡同时介入“救车”，排障完毕后交回机器继续自动驾驶。
4. **“数字工作的平均熵增”与不可建模性防线**：
   当所有低熵、可预测的日常缓冲任务被行为轨迹模型吞噬后，留给人类的每一分钟工作都将是高密度、不可预测的高熵救火。作者给出的个体生存推论是：雇员在组织内的议价权将取决于其工作的“不可建模性”——必须主动转向那些难以被键盘/屏幕遥测沉淀为标准化训练数据的跨边界复杂问题。

## 2. 精确原文短引

> "In theory, my employer had a right to collect every input I provided on my company computer. Every mouse click, every keypress. And they could have sent this all back to store in some data warehouse. This is a much richer data type than simply the lines of code I outputted: these are *behavioral traces* that define how I solve problems from start to finish."

> "With today’s technology, it is totally plausible that a corporation might train a large AI model to mimic the digital work of an employee, (even after that employee has left the company)."

> "In the foreman setup, one person would be responsible for the success of several AI assistants, and jump in to help them when the task reaches a certain level of uncertainty. This is similar to Zoox operating stations where human operators remotely pilot cars out of unexpected situations..."

## 3. 在场见证与外推边界（Epistemic Boundary）

- **在场见证与技术论证**：作者对远程办公全数字输入界面及 Transformer 动作序列建模可行性的拆解基于其大厂工程师与 ML 研究者双重背景。
- **边界限定（严禁误读为内部爆料）**：作者在文中明确声明，自己**并不知晓** Google 是否实际录制了员工全量原始按键流来做模型训练（*"I don’t know whether they do this or even what their policies are"*），全文系基于现成技术能力与经济激励的机制推演，不可当作针对 Google 内部遥测数据库的事实指控。
