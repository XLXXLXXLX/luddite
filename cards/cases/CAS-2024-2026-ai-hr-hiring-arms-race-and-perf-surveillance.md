---
id: CAS-2024-2026-ai-hr-hiring-arms-race-and-perf-surveillance
type: case
title: "2024–2026 科技业 AI 人事筛选军备竞赛、面试分化与绩效遥测争议"
names:
  en: "2024–2026 Tech AI HR Screening Arms Race, Interview Bifurcation, and Performance Surveillance"
  aliases: ["Mobley v. Workday", "Interview Coder与重返白板面试", "Ghost Engineers争议", "Perf Review Slop", "欧盟AI法案高风险雇佣AI延期"]
dates:
  start_ns: "2024-01-01"
  end_ns: "2026-11-28"
coverage_status: multi-perspective
perspectives_present:
  - weberian-institutional
  - marxist-labor-process
  - sts-technopolitics
  - quantitative-cliometric
  - ethnographic-micro
perspectives_missing:
  - moral-economy-labor-history
  - contentious-politics
  - neo-luddite-ecological
  - structural-functionalist
  - bourdieusian-field
  - historical-comparative
related_debates:
  - DEB-software-engineering-labor-process-and-ai-coding
  - DEB-automation-productivity-bandwagon
updated_at: "2026-11-28"
---

## [T1] 60秒定性微摘要
追踪2024至2026年科技业人力资源与绩效评估的AI军备竞赛：涵盖简历筛选互博与Workday年龄歧视集体诉讼、编程面试分化为重返白板与强制带AI实操、幽灵工程师争议与AI代写考评，以及欧盟高风险人事AI规制延期。

## [T2] 核心脉络、时效关系边表与学术争鸣光谱

### 2.1 核心演化脉络 / 结构特征
- **简历海投与自动筛选死循环（2024–2026.11）**：求职者用大模型批量生成简历海投，招聘方借 ATS 排序与筛选题拦截——Greenhouse 调查（`2026-11-19`，约 `1,347` 人）显示 **90%** 美国雇主“相信”自己曾因怀疑像 AI 而误拒真实求职者，**57%** 被迫加回人工面试轮；北加州联邦法院 *Mobley v. Workday* 于 **`2025-05-16`** 初步认证 **ADEA 年龄歧视集体诉讼**（种族/残障 Rule 23 动议 `2026-09-14` 提交待审）。
- **技术面试制度双轨大分裂（2025.04–2026）**：2025 年春哥大学生 Roy Lee 发布透明图层作弊工具 `Interview Coder` / Cluely（种子轮 `$530 万`）击穿远程算法题后，Google、Cisco、McKinsey 恢复部分现场白板面试并禁虚拟轮 AI，Anthropic（`2025-07-10`）规定直播轮默认禁用 AI；反之 **Canva 工程博客（`2025-06-11`）** 强制候选人在面试中使用 Copilot/Cursor/Claude 并取代 CS 基础题，Meta 试点允许内置 AI 并录制回放提示词过程。
- **绩效遥测争议与监管真空（2024.11–2026.11）**：斯坦福 Denisov-Blanch 未发表帖声称“`9.5%` 程序员系 `0.1x` 幽灵工程师”遭拆穿仅基于 **70 个 Java 提交**（相关度 `~0.30`），一线工程师痛批抹杀架构与带教隐形劳动；大厂内部出现用 AI 助手（如 Meta `Metamate`）起草年终考评；监管端欧盟虽自 **`2025-02-02`** 禁止职场情绪识别 AI，但 **`(EU) 2026/1744`（`2026-07-08`）将附件 III 招聘与绩效监控高风险义务推迟至 `2027-12-02`**。

### 2.2 时效关系摘要边表（Typed & Temporalized Edges）
| 关联节点 ID | 关系类型 | 有效时段 / 情境 | 一句话关系实质摘要（防 N+1 盲跳） | 核心依据/争鸣 |
| :--- | :--- | :--- | :--- | :--- |
| `CON-algorithmic-management` | `hr-lifecycle-expansion` | 2023–2026 招聘至考评全链 | 承接《量化工人》揭示的自动招聘平台与遥测监控，将算法筛选从蓝领/零工全面推进至高薪软件工程师入职与考评 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-ajunwa-2023-automated-hiring-platforms-and-algorithmic-discrimination`, `CLM-cursor-copilot-workday-eu-2025-2026-ai-hr-and-trajectory-capture` |
| `EVT-2025-2026-agentic-coding-transition-and-junior-squeeze` | `entry-barrier-intensifier` | 2025–2026 应届生求职困局 | 在企业初级编码新招因果降 29% 之上，叠加公开投递渠道信号失灵与“带 AI 审架构 vs 现场白板”双向高门槛挤压 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-brynjolfsson-raymond-2026-canaries-and-copilot-iv-junior-hiring-drop`, `CLM-cursor-copilot-workday-eu-2025-2026-ai-hr-and-trajectory-capture` |
| `CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing` | `evaluation-distortion` | 2024–2026 产出度量扭曲 | 无论是 70 个提交训练的“幽灵工程师”模型还是 Token 排行榜，均以片面显性数字抹杀协调、排障与代码审查隐形劳动 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-forsgren-2018-dora-four-keys-batch-size-and-generative-culture`, `CLM-chen-stratton-amazon-2026-pr-review-bottleneck-and-tokenmaxxing-reversal` |
| `CON-ai-sop-and-prompt-taylorism` | `behavioral-data-coupling` | 2025–2026 提示回放与轨迹采集 | Meta 面试保存候选人提示词回放、IDE 采集编辑器动作与工作流软件录制操作，共同将思维过程变为可审计/可训练资产 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-cursor-copilot-workday-eu-2025-2026-ai-hr-and-trajectory-capture`, `CLM-ajunwa-2023-workplace-bossware-and-worker-data-expropriation` |
| `ORG-tech-worker-coalition-and-unions` | `legal-and-contract-pushback` | 2025–2026 反监控与反歧视 | NYT Tech Guild 起诉管理层用 AI 代理指标秘密考评工程师，与德国企业委员会共同决定权填补欧美行政执法迟滞真空 | `DEB-software-engineering-labor-process-and-ai-coding`, `CLM-cwa-challenger-wilmers-2026-tech-union-ai-bargaining-and-ai-washing` |

### 2.3 学术争鸣光谱（Academic / Historiographical Spectrum）
- **劳动法与制度批判派（Ajunwa 2023 `A级` / 资深工程师反驳长文 `B级`）** vs **代码提交机器学习量化考核派（Denisov-Blanch 2024 `B级`未发表帖 / 效能监控厂商）**：前者指出把复杂社会技术协作简化为 Git 提交或单向视频特征重演了泰罗制伪科学与代理变量歧视，且借第三方 SaaS 供应商制造反歧视法追责真空；后者试图用模型拟合专家对提交的打分淘汰“低产者”，却因小样本（70 提交）与低相关度（~0.30）遭工程界普遍质疑。

## [T3] 深度考证、田野/档案细节与原文引证库
1. **招聘端失灵与司法/审计一手核验（严防网络讹传口径）**：
   - **ATS 机制排雷**：坊间常传“75%–90% 简历被 AI 自动秒拒”，但厂商技术文档（Clera `2026-10-27` 核对 Greenhouse Talent Matching / Workday HiredScore）证实主流 ATS 的 AI 模块主要执行**相关性排序**，硬性自动拒信多由人工预设的资格筛选题触发；Greenhouse `2026-11-19` 的 **`90%`** 准确分母是约 `1,347` 名受访雇主**主观相信**自己曾因简历“看起来像 AI 生成”而误拒真人候选人。
   - **`Mobley v. Workday, Inc.`（`N.D. Cal. 3:23-cv-00770-RFL`, `S级`）**：`2025-05-16` Rita F. Lin 法官仅批准了 **ADEA（年龄歧视法，40 岁以上）初步集体诉讼认证**（29 U.S.C. §216(b) 选择加入制，窗口于 `2026-03-07` 关闭），其突破意义在于认定算法供应商可作为雇主“代理人（agent）”直接受联邦反歧视法约束；但针对非裔与残障的 **Rule 23 集团认证动议直至 `2026-09-14` 方提交（排期 `2027-03-09` 听证）**，截至 `2026-11` 尚无违法责任终局认定。
   - **纽约市 `Local Law 144` 执法失灵（纽约州审计长报告 `2024-N-6`, `2025-12-02`, `S级`）**：自 `2023-07-05` 生效至 `2025-06`，负责执法的纽约市消费者与工人保护局（DCWP）仅收到 **2 件**投诉，抽查 32 家雇主仅认定 1 处违规（州审计员复核发现至少 **17 处**违规），12 通 311 暗访测试电话仅 3 通成功转接。
2. **技术面试分裂、幽灵工程师争议与欧盟高风险义务改期**：
   - **面试两极化**：`Interview Coder` / Cluely 利用操作系统底层图形层透明覆盖绕过屏幕共享，迫使 Google、Cisco、McKinsey 于 2025 年夏恢复部分现场面试；Canva（`2025-06-11` 官方工程博客）则反向要求后端/前端/ML 候选人全程使用 Copilot/Cursor/Claude 并取消孤立算法白板题，重点考察提示拆解、代码审阅与架构把关，而 Anthropic（`2025-07-10` 指南）仍要求直播编码轮默认不用 AI 以测原生功底。
   - **欧盟硬法双日期隔离（`S级`）**：`Regulation (EU) 2024/1689` 第 **5(1)(f)** 条（严禁在工作场所和教育机构使用情绪识别 AI）已自 **`2025-02-02`** 正式适用；原定 `2026-08` 适用的附件 III 第 4 项（招聘筛选、晋升解雇、任务分配、绩效与行为监控高风险 AI 系统义务）经 **`Regulation (EU) 2026/1744`（`2026-07-08`）正式推迟至 `2027-12-02`**。
3. **本卡全量论断挂载索引**：`CLM-ajunwa-2023-automated-hiring-platforms-and-algorithmic-discrimination`, `CLM-ajunwa-2023-workplace-bossware-and-worker-data-expropriation`, `CLM-cursor-copilot-workday-eu-2025-2026-ai-hr-and-trajectory-capture`, `CLM-cwa-challenger-wilmers-2026-tech-union-ai-bargaining-and-ai-washing`, `CLM-brynjolfsson-raymond-2026-canaries-and-copilot-iv-junior-hiring-drop`。
