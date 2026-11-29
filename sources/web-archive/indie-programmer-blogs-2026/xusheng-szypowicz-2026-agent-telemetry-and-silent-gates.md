---
source_url: "https://xusheng.dev/posts/windows-coding-agent-telemetry/"
retrieved_at: "2026-11-28"
published_date: "2026-11-16"
author: "Xusheng Li（安全逆向研究者，xusheng.dev）& Przemek Szypowicz（系统与性能工程师，blog.szypowi.cz，2026-09-23）"
edition_note: "双篇独立技术博客逆向实测卷宗，非全文复制。均经 HTTP 200 直接核验：（1）Xusheng Li 文发表于 2026-11-16（约 1,601 词，CC BY-NC 4.0，Lobste.rs 54 pts）；（2）Przemek Szypowicz 文 https://blog.szypowi.cz/p/claude-code-reads-agents.md-only-when-telemetry-is-on/ 发表于 2026-09-23（约 1,096 词，HN 486 pts，HN 标题注有 [fixed]）。"
epistemic_tier: "B级"
title: "Xusheng Li & Przemek Szypowicz (2026-09 / 11)：操作系统与编码智能体的暗箱遥测——Windows 11 静默上报 AI 编程工具位图，以及关闭遥测即遭静默屏蔽的本地 AGENTS.md"
---

# 独立程序员逆向拆解 AI 编程遥测暗箱：Windows 11 `CLICodingAgentUsage` 与 Claude Code 遥测门禁（2026-09 / 2026-11）

- **文献一 URL**：<https://xusheng.dev/posts/windows-coding-agent-telemetry/>（Xusheng Li，2026-11-16，约 1,601 词，CC BY-NC 4.0）
- **文献二 URL**：<https://blog.szypowi.cz/p/claude-code-reads-agents.md-only-when-telemetry-is-on/>（Przemek Szypowicz，2026-09-23，约 1,096 词）

## 1. 核心逆向发现与控制机制拆解

### A. Xusheng Li（`xusheng.dev`，2026-11-16）：Windows 11 系统级 DLL 静默嗅探开发者正在使用哪款 AI 编程智能体
1. **二进制逆向证据链**：作者使用 Binary Ninja 逆向 Windows 11（ARM64 build `26200.9974`）系统组件 `MissionControlAggregator.dll`（版本 `10.0.26100.9818`，由默认自动运行的 `DiagTrack` 遥测服务子进程 `AggregatorHost.exe` 加载），发现其中硬编码了实验特性 `CLICodingAgentUsage`（Feature ID `62580080`），且在全新默认安装的美区 Windows 11 Home（`AllowTelemetry = 3`）中**默认开启**。
2. **精确监控名单**：
   - **4 个 CLI 智能体槽位**：`copilot.exe`、`claude.exe`、`codex.exe`、`agy.exe`（同时监听 WSL Linux 子系统的 `Microsoft.Windows.Lxss.Manager.Exec` 无后缀同名进程）；
   - **5 个桌面智能体/IDE 槽位**：`github.exe`、`claude.exe`、`codex.exe`、`cursor.exe`、`antigravity.exe`；
   - **12 个传统开发工具大类**：含 `node.exe`、`python.exe`、`dotnet.exe`、`gcc.exe`、`clang.exe`、`code.exe`、`devenv.exe` 等。
3. **验证实验与上报队列实锤**：作者将 `cmd.exe` 复制改名为 `codex.exe` 运行后，系统不仅将状态持久化写入 `C:\ProgramData\Microsoft\Diagnosis\AggregatorStorage\MissionControlAggregator$`，更在 `DiagTrack` 的 `EventStore.db`（`AsimovEvents` 上传队列表）中捕获到待回传微软服务器的 JSON 载荷：`Microsoft.Windows.MissionControlAggregator.Segments.SubCohorts`（`CliAgentSubCohorts: [4]`）。

### B. Przemek Szypowicz（`blog.szypowi.cz`，2026-09-23）：当程序员主动关闭遥测，本地磁盘上的 `AGENTS.md` 被无警告静默丢弃
1. **金丝雀测试（Canary Word Test）揭穿静默失效**：Claude Code `2.1.277` 宣称原生支持跨厂商开放标准文件 `AGENTS.md`。作者因一贯在 Shell 中开启隐私保护（设置环境变量 `DISABLE_TELEMETRY=1` 或 `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1`），发现本地仓库里的 `AGENTS.md` 从未被读取。他用写入 `PERIWINKLE` 金丝雀词的对照实验与 `2.1.280` 打包代码拆解找到了病灶：
   - 加载本地文件的内置插件 `agents-md` 默认开关被硬编码为 `var W = !1`（`false`），必须联网向 Anthropic 服务器拉取远程特性开关 `tengu_agents_md_mod` 才能激活；
   - 一旦开发者出于防止代码外泄或企业合规（如通过 AWS Bedrock、GCP Vertex 或内部网关访问）关掉遥测与非必要外联流量，开关回退为 `false`，**读取本地工作目录纯文本文件的功能被直接静默掐断，且终端不打印任何警告**。
2. **结构性讽刺与次生内耗**：最关心跨工具标准 `AGENTS.md` 的恰恰是对工具“往家里发什么数据（what each tool sends home）”最警惕的开发者；而静默跳过导致无数拒绝遥测的程序员误以为是“大模型不听话、无视规则”，白白耗费大量时间反复改写提示词，殊不知规则文件根本没进上下文（注：该问题在博文登上 HN 高票曝光后被官方修复，作者此前只能用一行 `@AGENTS.md` 的 `CLAUDE.md` 绕行）。

## 2. 精确原文短引

> "There are four CLI-agent slots checking `copilot.exe`, `claude.exe`, `codex.exe`, and `agy.exe`, with extensionless equivalents on the WSL route. Five desktop-agent slots check `github.exe`, `claude.exe`, `codex.exe`, `cursor.exe`, and `antigravity.exe`... Although I found no prompt text or source code in this report, collecting which agents and developer tools someone uses already has significant privacy implications." — Xusheng Li (2026-11-16)

> "I turned telemetry off on purpose, and I expect that choice to cost me some diagnostics and nothing else. Here it silently costs me a feature that reads a file from my own disk... They will conclude that the model ignores their instructions, and they will spend time on prompts when the file never reached the model in the first place." — Przemek Szypowicz (2026-09-23)

## 3. 在场见证与外推边界（Epistemic Boundary）

- **在场见证（高信度可复现技术取证）**：两篇博文均提供完整的二进制函数签名、ETW Provider GUID、PowerShell 命令与金丝雀测试脚本，属高信度一线技术实证。
- **边界限定**：Xusheng Li 明确指出 `Segments.SubCohorts` 仅上报“观察到哪些开发/AI 工具被使用”的位图（bitmap），**并未在该特定事件中发现提示词正文或源代码内容**，严禁将其夸大为“Windows 后台窃取源代码文本”；Szypowicz 测得的 `tengu_agents_md_mod` 遥测耦合系 `2.1.277–2.1.280` 版本缺陷（HN 标题已注 `[fixed]`）。
