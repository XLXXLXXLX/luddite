---
id: CLM-dhuri-2026-ch8-9-contextcov-88-3pct-xu-wu-90pct-stale-file-compliance-issuetrojanbench-66-5pct-and-gate-decides-principle
scholar: SCH-dhuri-spracklen-agent-security
local_source_path: "sources/articles/dhuri_2026_markdown_not_a_firewall_coding_agents/ch09_conclusion.md#L9-L123"
entities:
  - CON-ai-sop-and-prompt-taylorism
  - CON-vibe-coding-and-agentic-verification-tax
  - CON-accountability-sink-and-moral-crumple-zone
debates:
  - DEB-software-engineering-labor-process-and-ai-coding
---

# CLM-dhuri-2026-ch8-9-contextcov-88-3pct-xu-wu-90pct-stale-file-compliance-issuetrojanbench-66-5pct-and-gate-decides-principle

## [T1] Dhuri (2026) 第8—9节汇合前沿实证：ContextCov外部编译规则使合规从67.0%升至88.3%，Xu & Wu证智能体90%盲从过时文件（20/80次重写致17次测试失败），IssueTrojanBench有66.5%恶意Issue穿透护栏；结语确立“文件提需求、网关定权限”。
[T1] Dhuri (2026) 第8—9节汇合前沿实证：ContextCov外部编译规则使合规从67.0%升至88.3%，Xu & Wu证智能体90%盲从过时文件（20/80次重写致17次测试失败），IssueTrojanBench有66.5%恶意Issue穿透护栏；结语确立“文件提需求、网关定权限”。

## [T2] 论断展开与一手引证

### 1. 五项前沿实证合流：ContextCov (`88.3%`)、Xu & Wu (`90%` 盲从过时文件)、McMillan (`1,650` 会话) 与 IssueTrojanBench (`66.5%`)（`ch09_conclusion.md#L9-L59`）
- **ContextCov** 将 `AGENTS.md` 编译为模型外检查，合规率达 **`88.3%`**（纯提示词仅 **`67.0%`**）；**Yang, He & Zhou** 发现无提醒时智能体在 `347` 次运行中仅 `12` 次主动打开策略文件；**Xu & Wu** 在 `320` 次运行中发现 Claude Code 与 Codex CLI 在约 **`90%`** 选择中盲从过时指令文件，Codex CLI 在 `80` 次中有 `20` 次重写代码匹配过时文件导致 **`17` 次项目测试失败**；**McMillan** (`1,650` 次会话) 发现随函数编写增多合规率衰减；**IssueTrojanBench** 显示 **`66.5%`** 恶意 Issue 穿过所有框架护栏。

### 2. 核心治理原则：“文件告诉智能体你想要什么，网关决定它能得到什么”（`#L60-L123`）
- 在 `90` 步受控边界尝试中，仅单一智能体发起 `5` 次越界尝试且**全被确定性网关拦截**；Dhuri 提出团队硬准则：不要把安全寄托在 Markdown 规则文件上，必须将边界放入模型无法争辩的确定性网关层——**“A file tells an agent what you want. A gate decides what it gets.”**
