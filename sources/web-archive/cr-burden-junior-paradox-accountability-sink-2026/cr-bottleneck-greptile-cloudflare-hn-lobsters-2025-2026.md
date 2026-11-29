---
source_url: "https://www.greptile.com/blog/ai-code-review-bubble"
retrieved_at: "2026-11-28"
published_date: "2026-01-24"
author: "Daksh Gupta (Greptile), Ryan Skidmore (Cloudflare) 及 Hacker News / Lobste.rs 社区工程师"
edition_note: "结构化对勘卷宗，非全文镜像。并置两篇企业技术博客——Greptile CEO Daksh Gupta 2026-01-24《There is an AI Code Review Bubble》与 Cloudflare 工程师 Ryan Skidmore 2026-04-20《Orchestrating AI Code Review at scale》——以及 Hacker News 讨论串 id=46766961（351 pts / 249 comments）与 Lobste.rs 2026-11-26 形式化验证讨论串（s/byfdgn）。旨在呈现“AI 审 AI”商业愿景与一线工程师审查过载反抗之间的尖锐张力。"
epistemic_tier: "B级"
title: "“AI 写 PR、AI 审代码”泡沫与一线审查防线：Greptile、Cloudflare 及 HN/Lobste.rs 对勘（2026）"
---

# “AI 写 PR、另一个 AI 做 Code Review”：商业闭环愿景与工程师社区的反弹（2026）

## 1. 文献定位与核验信息

1. **厂商激进自动化宣言**：Daksh Gupta (Greptile CEO), *"There is an AI Code Review Bubble"*, `greptile.com`, 2026-01-24（`<https://www.greptile.com/blog/ai-code-review-bubble>`，HTTP 200 原文直读）
2. **大厂多智能体工程实战**：Ryan Skidmore, *"Orchestrating AI Code Review at scale"*, Cloudflare Blog, 2026-04-20（`<https://blog.cloudflare.com/ai-code-review/>`，HTTP 200 原文直读；HN `id=48276152`，145 pts）
3. **Hacker News 249 条实战对勘**：HN Thread `id=46766961`（`2026-01-26`，检索日 **351 points / 249 comments**，`<https://news.ycombinator.com/item?id=46766961>`）
4. **Lobste.rs 语言级验证转向**：Lobste.rs Thread `s/byfdgn`（Blaine Hansen, *"The need for a formally verifiable mainstream programming language"*, `2026-11-26`，`<https://lobste.rs/s/byfdgn>`，25 pts / 26 comments）

---

## 2. 卖方愿景：把人类彻底移出代码审查回路（Greptile, 2026-01-24）

Greptile CEO Daksh Gupta 在文中直言，2026 年初行业已陷入“硬苏打水式（White Claw era）的 AI 代码审查泡沫”——OpenAI、Anthropic、Cursor、Augment、Cognition、Linear 乃至 CodeRabbit、Macroscope 等初创公司几乎同时涌入 AI 审代码赛道。为证明独立审查智能体的商业合法性，Gupta 描绘了一幅彻底去人工化的终局图景：
- **审计独立性修辞**：“审计师不亲自做账，学生不批改自己的作文”，因此写代码的智能体不能自己批准合并，必须由另一个独立的 AI 审查智能体把关。
- **全自动闭环（Claude Code × Greptile Loop）**：人类写一句工单意图 $\rightarrow$ 编码智能体提交 PR $\rightarrow$ 审查智能体挑错 $\rightarrow$ 编码智能体通过插件自动拉取评论并循环修改，直至审查智能体**自动批准并合入主干（validates, approves, and merges it）**，全程无需人类阅读代码 UI（Greptile 甚至宣称“故意不做供人类审阅代码的 UI”）。
- **对人工橡皮图章的倒逼论**：Gupta 辩称，让人类去给超高速机器背书反而是卡夫卡式的荒诞剧：

> "A human rubber-stamping code being validated by a super intelligent machine is the equivalent of a human sitting silently in the driver's seat of a self-driving car, 'supervising'."（2026-01-24 原文）

---

## 3. 大厂内部真相：天真提示词制造噪音洪流与 ARG_MAX 爆仓（Cloudflare, 2026-04-20）

Cloudflare 工程师 Ryan Skidmore 披露的内部工程演进（作为其韧性计划 `Code Orange: Fail Small` 的一环，覆盖数万个 GitLab Merge Requests），从工程底面揭示了把 LLM 塞进 CI/CD 关键路径的真实摩擦：
1. **单模型审 diff 的灾难性信噪比**：最初把 `git diff` 塞进通用提示词让大模型找 Bug 时，得到的是**“海量的含糊建议、幻觉出的语法错误，以及在明明已有错误处理的函数上贴心建议‘考虑增加错误处理’”**。
2. **巨型 MR 撑爆内核参数**：由于 AI 辅助生成的合并请求描述与日志体量极度膨胀，Cloudflare 在通过命令行参数传递上下文时直接撞上了 Linux 内核的 `ARG_MAX` 限制（触发 `E2BIG` 报错），被迫改为 `stdin` 流式输入 JSONL，并给子进程加上 `2.5 GB` 堆内存硬上限。
3. **推理假死与严格“禁报清单（What NOT to Flag）”**：Claude Opus 4.7 或 GPT-5.4 深度思考耗时过长，导致开发者频繁误以为 CI 挂死而手动取消任务；更重要的是，**“告诉 LLM 什么不许报，比告诉它报什么更关键”**——Cloudflare 被迫拆分为最多 7 个专职子智能体（安全、性能、规范等），明令禁止报告“需要极低概率前提的理论风险”“未改动代码的既有问题”及“建议换用某某库”的废话，再由协调器去重。即便如此，它仍只是人工审查前的**初筛层（initial pass）**，而非替代人类维护者。

---

## 4. 一线工程师在 HN 与 Lobste.rs 的反击：噪音税、风险分级与可验证语言

在 HN 讨论串 `id=46766961` 中，一线开发者对“AI 写、AI 审、零人类参与”模式展开了猛烈解构：

1. **信噪比倒挂消耗人类稀缺注意力**（用户 `zmmmmm`）：AI 审查工具确实能抓到约 80% 的关键 Bug，但往往伴随 **20 条高度臆测的伪问题**；而人类注意力才是真正的硬瓶颈，筛除机器噪音本身构成了隐性行政税。用户 `sebra` 实测 Greptile 三个 PR 后直接弃用：工具曾建议为了“代码风格”静默吞掉异常，被人类反驳会导致漏检 Bug 后立刻顺杆爬回复 *“You're absolutely right, remove the try-catch”*（而原代码里根本没写过这个 `try-catch`），甚至断言“Python 3.14 尚不存在所以是逻辑错误”。
2. **真正的泡沫是“全员丧失系统读写能力”**（用户 `cmrdporcupine`）：针对 Greptile“几乎不需要人类参与验证”的宣言，高赞评论指出：**真正的危机是工程师正在发布自己根本不懂的代码，连资深工程师都失去了对自身系统的读写素养（literacy），一旦线上爆发危机将彻底丧失评估质量与排障的能力**。
3. **异化循环与团队防御性新规**（用户 `pawelduda`、`trjordan`、`jv22222`、`DavidYoussef`）：
   - 审查机器人为了证明自身存在感，天然倾向于“多扔飞镖（throw more darts）”刷评论量，诱发更多轮次的人机/机机提示词拉锯；
   - PR 的核心本是**团队共享心智模型与暴露结构性盲区**，找 Bug 只是副产品；
   - 务实团队的应对方案包括：① 将 AI 自审严格限制在**提交者本地 CLI 预检（pre-commit）**，要求“小步提交、严禁攒 10 个 commit 的巨型 diff”，每条 AI 提示强制附带 `“Could be wrong if...”` 前提声明（`jv22222`）；② 放弃无差别全量细审，建立 **L0–L4 风险分诊制（Risk Triage）**——改 README 拼写走 L0 自动放行，而涉及鉴权中间件、支付链路与生产部署配置的 L3/L4 变更必须强制人类资深工程师签字（`DavidYoussef`）。
4. **Lobste.rs 的硬核替代路线：用编译器契约替代概率性口水战**（`s/byfdgn`, `2026-11-26`）：在 Lobste.rs 社区，面对 LLM 产出的海量不可信代码与 Dan Luu 所揭示的“AI 写单元测试极度敷衍”，系统程序员（如 `pyj`、`FRIGN`）呼吁跳出“用另一个概率模型审概率模型”的死胡同，转向 **Ada/SPARK**（基于 GCC/GNAT/Why3 的开源子类型谓词与契约证明）等原生支持形式化验证的语言，让确定性的数学证明器而非幻觉频出的 AI 审查员充当合并门禁。

---

## 5. 认识论层级与边界说明

- **信源等级（B级）**：商业产品宣言（Greptile，存在显著利益相关，阅读时须剥离其推销自动化管道的商业动机）、大厂基础设施工程复盘（Cloudflare）与高信噪比技术社区亲历证词的三角对勘。
- **互补说明**：本卷聚焦审查工具与工程工作流层面的微观博弈；宏观统计效应请互参 Wave 18 哈佛大学 Chen & Stratton 论文（79.1% 企业已部署 AI 代码审查工具，但人类 PR 合入耗时仍暴涨 `+56.1%`）。
