---
id: CLM-cursor-copilot-workday-eu-2025-2026-ai-hr-and-trajectory-capture
type: claim
scholar: SCH-ajunwa-ifeoma
work_title: "Cursor/Windsurf/Copilot/Claude Code Data Terms (2025–2026), Mobley v. Workday Orders (2025–2026), Canva/Anthropic Interview Docs & EU Reg. 2026/1744"
publication_year: 2026
source_tier: S
perspectives: ["weberian-institutional", "marxist-labor-process", "sts-technopolitics"]
local_source_path: "sources/web-archive/ai-hr-surveillance-and-trajectory-capture-2026/2025-2026-ide-privacy-terms-cursor-windsurf-copilot-claude.md#L15-L81"
original_pages: "Cursor Data Use (2026-09-03); Windsurf Security (2025-03-11); GitHub Copilot Notice (eff. 2026-04-24); N.D. Cal. 3:23-cv-00770-RFL (2025-05-16); Reg. (EU) 2026/1744 (2026-07-08)"
targets_cards: ["CON-ai-sop-and-prompt-taylorism", "CAS-2024-2026-ai-hr-hiring-arms-race-and-perf-surveillance", "CON-algorithmic-management"]
debate: DEB-software-engineering-labor-process-and-ai-coding
supports: ["CLM-ajunwa-2023-automated-hiring-platforms-and-algorithmic-discrimination", "CLM-ajunwa-2023-workplace-bossware-and-worker-data-expropriation"]
rebuts: []
qualifies: ["CLM-eu-2024-platform-directive-algorithmic-prohibitions"]
---

## 核心论断命题（Thesis）
核查 2025 至 2026 年主流 AI 编程工具数据条款、联邦法院裁定与欧美监管公报证实：**（1）行为轨迹采集已按账户等级分层写入合同默认设置——企业版普遍默认零保留/免训练，而个人/消费者版（未开启隐私模式的 Cursor、未启用零保留的 Windsurf 个人版、自 `2026-04-24` 生效的 GitHub Copilot 个人版及消费者选择开启或调用 `/bug` 的 Claude Code）合法采集提示词、代码片段、`editor actions` 与 `user trajectories` 用于改进和训练模型；（2）科技招聘与面试在 AI 冲击下裂变为“重返线下房间防作弊”与“强制带 AI 实操”两套制度，而针对算法人事与职场监控的法律救济仍处拉锯期（*Mobley v. Workday* 仅获 ADEA 年龄初步集体认证，纽约市 `Local Law 144` 两年仅 2 件投诉，欧盟则于 `2026-07-08` 将附件 III 高风险雇佣监控 AI 义务推迟至 `2027-12-02`）**。

## 论证链条与经验依据（Reasoning & Evidence）
1. **IDE“企业免训 vs 个人默认入训”合同结构与行为轨迹字段（`2025-2026-ide-privacy-terms-cursor-windsurf-copilot-claude.md#L15-L81`）**：
   - **Cursor**（约 `2026-09-03` 版）：Team/Enterprise 默认开启 Privacy Mode；个人 Free/Pro 非自动开启，关闭时可存储代码库、提示词与 **`editor actions`（编辑器动作）**以训练模型。
   - **Windsurf / Codeium**（`2025-03-11` 安全页）：个人方案须主动选择加入零保留，否则日志可含代码片段与 **`user trajectories`（用户行为轨迹）**存入 BigQuery（注：2026-06 Cognition 收购更名后的默认开关二手对照表存在分歧，严格并列存疑）。
   - **GitHub Copilot**（`2026-03-25` 公告，**`2026-04-24`** 生效）：`Free/Pro/Pro+/Max` 个人版交互数据（含接受或编辑过的建议、光标上下文）除非用户退出，默认用于训练和改进模型（退出仅向前生效；Business/Enterprise 排除）。
   - **Claude Code**（`2025-08-28` 起）：消费者账户允许改进时保留 **5 年**（不允许保留 30 天），通过 **`/bug`** 提交的会话保留 **5 年**；配合 Stack Overflow 2026 调查（`58.7%` 给出回避理由者中 `17.1%` 首推担忧技能退化或亲手训练替代者，同时 `82.8%` 在岗使用 AI）与 *Sixth Tone*（`2026-05-28`）记录百度算法工程师离职前一周被要求蒸馏自身工作流（`B级`单案采访），勾勒出“使用与防备并存”的车间实态。
2. **AI 招聘筛选诉讼、面试分裂与“幽灵工程师”方法论排雷（`WB-ai-hr-surveillance-and-trajectory-capture-2026.md#L17-L28`）**：
   - **简历与诉讼边界**：Greenhouse 调查（`2026-11-19`，约 `1,347` 名招聘方）中 `90%` 美国雇主“相信”自己曾因怀疑像 AI 而误拒真人（属主观信念非实测误杀率）；北加州联邦法院 *Mobley v. Workday*（`3:23-cv-00770-RFL`）于 **`2025-05-16`** 仅初步认证了 **ADEA 年龄歧视集体诉讼**（种族/残障 Rule 23 动议迟至 `2026-09-14` 提交、`2027-03-09` 听证，尚无责任判决）。
   - **面试双轨分裂**：继 2025 春 `Interview Coder` / Cluely（种子轮 `$530 万`）击穿远程算法面试后，Google、Cisco、McKinsey 等对部分轮次恢复现场面试并禁虚拟轮 AI；相反 **Canva 工程博客（`2025-06-11`）** 强制要求候选人在面试中使用 Copilot/Cursor/Claude 并取代传统 CS 基础筛查，Meta 试点录制回放候选人提示词（“It’s not cheating”），而 **Anthropic 候选人指南（`2025-07-10`）** 规定直播技术面试默认禁用 AI。
   - **“幽灵工程师”数据拆穿（`B级`）**：斯坦福 Yegor Denisov-Blanch 流传的“`9.5%` 工程师系 `0.1x` 幽灵（远程 `14%` vs 坐班 `6%`）”源自 `2024-11-20` 未发表帖，Jellyfish（`2025-01-16`）核查揭示其底层模型仅训练于 **18 名专家评分的 `70` 个 Java 提交**（可维护性相关仅约 `0.30`），遭资深工程师长文批驳抹杀了架构设计、排障与带教等不可见劳动。
3. **欧美监管硬法生效与延期并存（`S级`官报与审计）**：
   - 欧盟《AI 法案》（`Regulation 2024/1689`）**第 5(1)(f) 条禁止职场与教育情绪识别 AI 已于 `2025-02-02` 正式生效**；但 **`Regulation (EU) 2026/1744`（`2026-07-08` Digital Omnibus）将附件 III 第 4 项（招聘、晋升解雇、任务分配与员工绩效行为监控高风险 AI 义务）从原定 `2026-08` 推迟至 `2027-12-02`**。纽约州审计长（`2025-12-02`，`2024-N-6`）审计纽约市 `Local Law 144` 亦揭露两年仅 2 件投诉、DCWP 审查 32 企仅检出 1 处违规（审计员检出至少 17 处）。

## 原文直引（Verbatim Quote）
> "It’s not cheating." `[CoderPad report on Meta AI-enabled coding interview pilot, 2025-10-30, archived in WB-ai-hr-surveillance-and-trajectory-capture-2026.md#L20]`

## 语境说明与局限提示
本卡主干锚定 `S级` 法院命令、欧盟条例、州审计长报告、厂商数据条款及公司官方工程指南（注：部分官网直连受本环境 SSRF 规则限制未绕过，采用检索索引中的原页精确条文并交叉核验；卷宗内所涉新闻报道与问卷信念数据已在论证中单列为 `B级` 并严锁统计分母）。严禁将欧盟附件 III 高风险雇佣 AI 义务误写为已于 2026 年 8 月生效，亦严禁将 *Mobley v. Workday* 2025-05-16 初步年龄集体认证误写为已认证种族/残障 Rule 23 集体或已判违法。
