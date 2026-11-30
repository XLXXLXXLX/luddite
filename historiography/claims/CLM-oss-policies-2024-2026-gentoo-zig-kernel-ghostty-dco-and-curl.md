---
id: CLM-oss-policies-2024-2026-gentoo-zig-kernel-ghostty-dco-and-curl
type: claim
scholar: SCH-willison-simon
work_title: "Open-Source AI Contribution Policies (Gentoo, Zig, NetBSD, QEMU, Linux Kernel, Ghostty) & Daniel Stenberg curl Vulnerability Triage Logs (2024–2026)"
publication_year: 2026
source_tier: S
local_source_path: "sources/web-archive/programmer-blogs-twitter-hn-2026/oss-ai-policies-gentoo-zig-netbsd-qemu-kernel-ghostty.md#L1-L103"
original_pages: "Official Repository Governance Policies (Gentoo 2024-04-14; Zig CoC; NetBSD; QEMU; Linux Kernel coding-assistants; Ghostty AI_POLICY.md) & Stenberg Blog Logs (2026-06-15, 2026-10-22, 2026-11-18)"
targets_cards:
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
  - CON-vibe-coding-and-agentic-verification-tax
debate: DEB-software-engineering-labor-process-and-ai-coding
perspectives:
  - weberian-institutional
  - sts-technopolitics
  - moral-economy-labor-history
supports:
  - CLM-doctorow-2025-reverse-centaur-and-accountability-sink
rebuts: []
qualifies:
  - CLM-kim-yegge-2025-vibe-coding-chop-and-head-chef-orchestration
---

## 核心论断命题（Thesis）
面对生成式 AI 与编码智能体将代码与漏洞报告生成边际成本压向零、同时将高昂验证成本外部化给无偿或小团队维护者的“公地审查危机”，2024–2026 年主流开源基础设施项目并非统一采取恐技排斥，而是围绕**版权溯源（DCO）与人类连带责任不可让渡原则**分化出“全面禁用—推定污染事前审批—强制披露且人类负全责”三级制度化防线；同期 `curl` 的维护日志表明，冲击已从早期的纯幻觉垃圾（slop）演变为 2026 年下半年高数量、冗长且真假掺杂（或将普通 Bug 夸大为安全漏洞）的结构性核验重负。

## 论证链条与经验依据（Reasoning & Evidence）
1. **三级制度化门禁分化（`oss-ai-policies-gentoo-zig-netbsd-qemu-kernel-ghostty.md`, `S级`官方政策与`B级`说明）**：
   - **第一档（明确禁止进入贡献）**：Gentoo 理事会于 2024-04-14 决议禁止任何经自然语言处理工具协助创作的贡献（基于版权、质量与审查人力伦理，但不禁打包上游 AI 软件）；Zig《行为准则》（覆盖 Codeberg `ziglang` 组织）明令禁止 LLM 生成代码与文本，Loris Cro（2026-04-29）阐明项目“押注的是合并后仍能持续负责的人类贡献者”，万行首 PR 与追问下暴露的模型套话使接纳 LLM 贡献在维护经济学上不理性；QEMU 现行 `code-provenance` 文档亦因生成器无法满足 DCO (b)(c) 条款而一律拒绝疑似 AI 生成补丁。
   - **第二档（推定污染与事前书面批准）**：NetBSD 提交指南将 Copilot、ChatGPT、Code Llama 输出推定为受污染代码（tainted code），须获 core 团队事先书面批准方可提交。
   - **第三档（允许辅助、强制披露与人类全责担保）**：Linux 内核 `coding-assistants` 文档明确规定**智能体不得签署开发者原创证明（DCO）**，维护者带宽系稀缺资源，人类提交者必须完整理解并独立捍卫每一行代码，讲不清者维护者可不经详审直接拒绝；Ghostty 的 `AI_POLICY.md` 在项目内部重度使用 AI 的同时，对外部贡献者强制工具与程度披露、要求脱离 AI 解释改动，并针对把验证负担转嫁给维护者的“不合格驾驶者”设立公开谴责机制（维护者豁免）。
2. **`curl` 漏洞报告危机的两阶段实录（`curl-stenberg-2025-2026-ai-reports.md`, `B级`维护者一手日志）**：
   - Daniel Stenberg 记录 `curl` 因不堪重负于 **2026-07-01 至 08-03 暂停接收非付费合同漏洞报告**（8.22.0 版本顺延至 09-02）；
   - 2026-10-22 日志进一步校准叙事：自 2026 年春以来低级幻觉 slop 已基本消失，近数月收到的数百份报告每一份均有 AI 参与，核心负担转为报告虽然通常指向真实代码现象但篇幅冗长、不可轻率忽略；
   - **2026-11-18 Anthropic `OSS-Scanner` 批量提交实测**：单次提交 45 个声称的安全漏洞中，最终确认真实安全漏洞 **5 个（11.1%）**、普通非安全 Bug **36 个（80%，远高于 2026 年常规报告约 43% 的“只是普通 Bug”比例）**、非 Bug **3 个**、逻辑完全颠倒 **1 个**——揭示自动化扫描器正将海量低危缺陷以高危安全警报形式倾泻至核心维护者案头。

## 原文直引（Verbatim Quote）
> "Tools can increase the volume of contributions, while maintainer bandwidth remains a scarce resource. ... Agents must not sign off (no DCO from an AI); a human developer must review all code and take full responsibility; if you cannot explain it, do not submit it." `[Linux Kernel Documentation, docs.kernel.org/process/coding-assistants.html, archived in oss-ai-policies-gentoo-zig-netbsd-qemu-kernel-ghostty.md]`

> "Low-effort AI contributions place the verification burden on maintainers." `[Ghostty AI_POLICY.md, archived in oss-ai-policies-gentoo-zig-netbsd-qemu-kernel-ghostty.md]`

## 语境说明与局限提示
本论断严格区分两类信源等级：Gentoo、Zig、NetBSD、QEMU、Linux 内核与 Ghostty 的官方仓库规范属 **`S级`现行制度原件**（其中 NetBSD 与 Ghostty 规则页无明确写入日，QEMU 2026-11 邮件列表放宽提议尚未合入主干故不作既成规则）；Daniel Stenberg 与 Loris Cro 的个人博客属于 **`B级`核心维护者一线日志**，精确反映了头部基础设施项目的审查负载，不可直接等同于 GitHub 全量中小项目的平均数据（后者须与 `CLM-liu-2026-copilot-or-culprit-ai-oss-bug-reporting-burden` 的 101 项目 120,918 份报告统计并读）。
