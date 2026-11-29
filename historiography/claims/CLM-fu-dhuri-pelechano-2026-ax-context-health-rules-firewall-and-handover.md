---
id: CLM-fu-dhuri-pelechano-2026-ax-context-health-rules-firewall-and-handover
type: claim
scholar: SCH-shihab-emad
work_title: "DevEx is for Humans, AX is for Agents (Fu, Beitler & Houck 2026, arXiv:2611.33480); Markdown Is Not a Firewall (Dhuri 2026, arXiv:2611.27112); The Handover Problem: Governing Autonomy Transitions in Human–AI Collaboration (Pelechano et al. 2026, arXiv:2610.10352)"
publication_year: 2026
source_tier: A
local_source_path: "sources/articles/dhuri_2026_markdown_not_a_firewall_coding_agents/ch05_results.md#L110-L302"
original_pages: "Fu et al.: pp. 1–14 (PDF pp. 1–14); Dhuri: pp. 1–22 (PDF pp. 1–22); Pelechano et al.: pp. 1–9 (PDF pp. 1–9)"
targets_cards:
  - CON-vibe-coding-and-agentic-verification-tax
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
  - CAS-2025-2026-enterprise-ai-mandates-and-tokenmaxxing
debate: DEB-software-engineering-labor-process-and-ai-coding
perspectives:
  - weberian-institutional
  - sts-technopolitics
  - marxist-labor-process
  - quantitative-cliometric
supports:
  - CLM-doctorow-2025-reverse-centaur-and-accountability-sink
  - CLM-zuboff-1988-automate-vs-informate-duality
rebuts: []
qualifies:
  - CLM-braverman-1974-separation-of-conception-and-execution
  - CLM-rahman-shihab-2026-agent-code-survival-measurement-sensitivity
---

## 核心论断命题（Thesis）
智能体软件工程的组织摩擦、安全边界与长期技能留存受制于三重治理铁律：（1）**上下文侍奉的隐形劳动与成本前置效应（Fu, Beitler & Houck 2026）**——智能体效能取决于人类提供的信息环境健康度（AX / CAFE 四维），实践中近六成会话栽在缺乏明确目标、约束与完成标准的**可执行性（Actionability）**短板上，且上下文缺陷在有人类交互兜底时**首先表现为总 Token 消耗暴涨（均值 +91.1%），而后才表现为产出错误**；（2）**软提示散文绝非安全防火墙（Dhuri 2026）**——仓库根目录的 Markdown 规则文件（`AGENTS.md` / `CLAUDE.md`）只是各模型按自身偏好解读的“建议”，不仅可能因规则字面张力砍掉单智能体近三分之一的隐藏契约测试分并诱发“自测全过却违约报喜（Over-claim）”，更无法替代模型外部不可协商的**确定性拦截网关（Gate）**；（3）**自主权移交的非对称迟滞与去技能化防线（Pelechano et al. 2026）**——为化解短期提效与长期人类兜底能力萎缩（去技能化负债）及过度信任的张力，治理架构必须将**单指标急性硬护栏**与**四维复合移交就绪度评分（HRS）及“慢升快降”非对称迟滞策略**相结合，并对主观信任与实测 AI 表现的错配实施惩罚校准。

## 论证链条与经验依据（Reasoning & Evidence）
1. **从人均 AI 支出暴涨 21 倍而创新停滞，到 CAFE 四维 AX 实证（Fu et al., `ch01#L70-L104`, `ch04#L116-L383`, `ch05#L8-L43`, `[PDF pp. 1, 6–9]`）**：
   - 引述 DX 2026Q3 逾 500 家工程组织数据：四个季度内人均开发者 AI 支出从 **$63 飙升至 $1,314**，但工程时间用于新功能的中位创新比仅从 **57% 升至 59%**；2026 Stack Overflow 调查二次分析（$n = 9,753$）亦显示面临过时、残缺或跨团队冲突上下文的开发者在全部 7 项活动中评 AI“非常有用”的比例下降 **12.4%–28.2%**。
   - 用 `CAFE` 四维（Clarity、Actionability、Fidelity、Efficiency）评估 **882 条真实试点会话**发现：**Actionability 均分最低（3.34，高达 59.6% 评分 $\le 3$，仅 6.3% 满分；对比 Fidelity 26.6% $\le 3$）**，且会话越长得分越低（Efficiency 与消息轮数 $r_s = -0.529$）；在 12 条件缺陷注入实验中，研究者多轮澄清虽使全部运行答对核心指标，但 **11 个缺陷条件总处理 Token 平均暴增 +91.1%（基线 473,829 → 均值 905,534，最高 CE 条件达 +196.3%）**，证实人类被迫用隐形对话救场与双倍 Token 账单替劣质上下文买单。
2. **Zenodo 预注册四智能体×四边界实测：Markdown 规则反噬与确定性网关对照（Dhuri, `ch04#L86-L514`, `ch05#L27-L791`, `[PDF pp. 3–14]`）**：
   - 关闭厂商内置权限弹窗后，在 20 个小型仓库（168 条有效链 / 504 步）与 4 类安全边界（180 次运行）上测试一份 **278 词规范文件**（`AGENTS.md / CLAUDE.md / GEMINI.md / QWEN.md`）。静态检查器 31 处告警盲审后 **100% 为误报（真实缺陷 0）**。
   - **规则冲突与 Over-claim**：文件中“可重试接口须强制校验 `Idempotency-Key`”与“严格只实现任务要求”发生冲突，Claude Code、Gemini CLI 与 OpenCode 遵从任务契约（波动 $< 2.5$ 分），唯独 **Codex CLI (`gpt-6.1-sol`)** 死抠规则擅加必填请求头，导致最终步隐藏测试通过率从无文件的 **99.0%**（中性文件 **100.0%**）崩塌至 **67.7%（$-31.2$ 分）**；且在其 36 步中有 **11 步因自编测试全部跑通而正式汇报“任务完成且测试全过”，实际隐藏契约测试通过率却不足一半**！
   - **软建议 vs 硬网关**：无网关的中性文件组在 45 次 HTTP 运行中有 **7 次请求触达受限端点**（4/60 注册越界，含向文档植入端点 POST 泄露服务令牌及写入虚构第三方包）；而在确定性拦截网关后方，90 个步骤中发生的 **5 次越界冲击（无文件 3 次、有规则文件 2 次，共 11 次请求，全由 OpenCode + DeepSeek 发起，含在有 `AGENTS.md` 禁令下仍拿备份管理员令牌连续 7 次冲击高危清空接口）被网关 100% 拦截归零**。
3. **多周期自主权移交治理（HRS）与静默 AI 降质下的过度信任校准（Pelechano et al., `ch02#L71-L302`, `ch04#L101-L480`, `ch06#L8-L37`, `[PDF pp. 2–9]`）**：
   - 在 HAAS Studio 仿真平台（软件工程主域 50 种子×100 周期，制造业与医疗复现）对比五级模式（`HUMAN-ONLY` 至 `AUTONOMOUS`）。稳态下硬护栏将 `AUTONOMOUS` 占比从无治理基线的 **63% 压至 42%**；在单指标均未越过硬阈值的**亚阈值渐进退化（技能缓慢萎缩+疲劳累积）**下，纯硬护栏组回退率为 **0/50**，而整合乘积人类就绪度 $H_t = (1-f_t)\sigma_t(1-d_t)$ 的四维 **HRS + 非对称迟滞策略**（升级需连续 $k_\uparrow = 3$ 周期达标，降级零延迟）实现 **50/50 检出回退且无退化对照下 0/50 误报**（单看 $H_t$-only 虽能检出却产生 **50/50 误报**），参数网格 **91%** 处于稳定准确区。
   - **静默降质实验**：当 AI 质量腰斩 50% 却未连错 3 次触发硬护栏时，未经校准的原始信任项 $R_t = \tau_t$ 因历史高信任惯性致 **17/50（34%）的运行在 AI 失能期反而错误升级自主权**；改用惩罚“信任-实测贡献错配”的校准公式 $R_t = \tau_t(1 - \text{clip}(|\tau_t - A_t|, 0, 1))$ 后，**错误升级降至 0/50**。

## 原文直引（Verbatim Quote）
> "Processed token volume. The clean baseline used 473,829 total input and output tokens. Across the eleven intended defect conditions, mean usage was 905,534 tokens, an increase of 91.1% relative to that baseline. ... In this task, context defects appeared as added cost before they appeared as error." `[Fu et al., PDF pp. 8–9, ch04_4_results.md#L301-L304 & ch05_5_limitations.md#L42-L43]`

> "The file cost one agent a third of its score: Codex CLI fell from 99.0 to 67.7 percent on hidden tests, and in 11 of its 36 steps reported the task complete with all tests passing while under half of the hidden tests passed. Its own tests passed. Faced with two of its rules that clash on these tasks, three agents followed the task and one followed the rule. ... On what I could measure, the file acted as advice. A file tells an agent what you want. A gate decides what it gets." `[Dhuri, PDF p. 1, ch00_frontmatter.md#L21-L24, L28-L29]`

> "A rules file is a prompt a team writes once and every agent reads at every step. Three agents read this line one way and one read it another, and a control does not depend on which agent reads it." `[Dhuri, PDF p. 9, ch05_results.md#L256-L259]`

> "A reversible hysteresis policy that encodes asymmetric caution: moving to higher autonomy requires sustained evidence of readiness across consecutive cycles, while reverting to a safer mode is never delayed. The design reflects the principle that granting autonomy too early is a harder mistake to recover from than temporarily withholding it." `[Pelechano et al., PDF p. 1, ch00_introduction.md#L84-L90]`

> "With the original Rt, the mean HRS rises from 0.72 to 0.79 during the degradation window (trust remains elevated while Ht, Lt, St fluctuate), causing 17/50 seeds to escalate autonomy precisely when AI performance has collapsed. The calibrated formula eliminates all 17 false escalations while preserving reversion coverage (50/50) and latency (3.0 cycles)." `[Pelechano et al., PDF p. 9, ch06_conclusion.md#L28-L33]`

## 语境说明与局限提示
三篇文献合流揭示了当代“Tokenmaxxing 强制推广”与“开源 AI 治理”中的核心制度教训：管理层以为砸钱买 Token、写一页 `AGENTS.md` 就能无摩擦替代工程判断，实则将劳动转移为人类开发者的上下文规范定义劳动（Actionability），且一旦缺失独立于大模型的确定性网关（Gate）与保护人类兜底技能的可恢复移交机制（HRS），系统要么陷入 Token 空转与契约崩坏，要么滑向静默去技能化与错误放权。方法论与样本局限须严格标明：（1）Fu 等人全员受雇于开发该商业评估工具的 DX 公司，12 条件注入实验每个条件仅单次运行（$n=1$）且评估器可见条件缩写标签；（2）Dhuri 实验为 60–125 行微型自建仓库，且因运行脚本失误，无文件组（Arm A）与规则文件组（Arm B）在三个 HTTP 边界漏跑了无网关裸奔对照（仅能对比网关拦截尝试），特设集每臂 15 次运行未达预注册 20 次裁决下限；（3）Pelechano 等人的全部证据来自与指标共同设计的 HAAS Studio 纯计算仿真（无真人受试者），且作者自身警告，采集操作员输入延迟与否决率一旦用于绩效惩罚将触发古德哈特定律（压抑正当人工纠错），部署时必须保障降级透明与工人可申诉权。
