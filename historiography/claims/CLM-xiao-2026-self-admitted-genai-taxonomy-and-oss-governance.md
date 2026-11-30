---
id: CLM-xiao-2026-self-admitted-genai-taxonomy-and-oss-governance
type: claim
scholar: SCH-xiao-tao
work_title: "Self-Admitted GenAI Usage in Open-Source Software"
publication_year: 2026
source_tier: A
local_source_path: "sources/articles/xiao_2026_self_admitted_genai_usage_oss/ch03_existing_guidelines_for_genai_usage.md#L141-L153"
original_pages: "pp. 4–10 (PDF pp. 4–10)"
targets_cards:
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
  - CON-vibe-coding-and-agentic-verification-tax
debate: DEB-software-engineering-labor-process-and-ai-coding
perspectives:
  - weberian-institutional
  - sts-technopolitics
  - quantitative-cliometric
supports:
  - CLM-oss-policies-2024-2026-gentoo-zig-kernel-ghostty-dco-and-curl
  - CLM-liu-2026-copilot-or-culprit-ai-oss-bug-reporting-burden
rebuts: []
qualifies:
  - CLM-kim-yegge-2025-vibe-coding-chop-and-head-chef-orchestration
---

## 核心论断命题（Thesis）
借用“自认技术债务（SATD）”范式提出**“自认 GenAI 使用（Self-Admitted GenAI Usage）”**分析透镜，通过对 14,785 个工程化开源 GitHub 仓库中人工核验的 **1,292 条显式披露记录（分布于 156 个仓库）**进行三维编码，研究表明：（1）开源开发者对 GenAI 的实际委派高度聚焦于**细粒度源码单元（方法与代码块）生成、自然语言国际化翻译（i18n）与代码重构**，并伴随**由前期 AI 生成直接触发的人类纠错、回滚与求审行动**（凸显 AI 产出的“临时草稿”属性与持续人工监督需求）；（2）开源项目维护者早在 2023–2024 年即已自发建构出**“禁止型（Prohibitive）—限制/披露型（Restrictive）—支持型（Supportive）”三级治理光谱**，核心张力集中在预期提效与训练数据版权/许可证污染、敏感凭据泄露及低质“噪音 PR（noise PRs）”审查负担之间的制度博弈。

## 论证链条与经验依据（Reasoning & Evidence）
1. **高精度人工核验与多维分类体系（RQ1，`ch02#L29-L75, L91-L326`, `ch03#L8-L153`, `[PDF pp. 4–7]`）**：
   - 在 14,785 个工程化仓库的代码注释、文档文件与提交信息中检索 ChatGPT 与 GitHub Copilot 提及，初筛得 **3,004 条**（1,572 提交信息、397 代码注释、1,035 文档文件）；经双人独立抽样盲审（341 条，仅 14 条分歧，Fleiss' $\kappa$ 95% CI 为 **0.87–0.95**）与全量人工复核，剔除 API 调用等假阳性，最终锁定 **1,292 条真阳性记录**（跨 156 个仓库：Java 49、C# 47、TypeScript 37、JavaScript 12、Python 11）；
   - 将 1,008 条高度重复的 Copilot for Pull Requests 记录（其中 1,000 条来自 `pancakeswap/pancake-frontend` 将 AI 生成 PR 描述直接复用为提交信息）先剥离建模再归并，构建出 **32 类任务、10 类内容对象、11 类提及目的**分类体系（三人协作编码，$\kappa$ 分别达任务 `0.81–0.89`、内容 `0.95–0.99`、目的 `0.79–0.92`）：
     - **任务分布（Table 3）**：除 1,009 条 PR 描述外，首位为**生成类**（代码 105、测试数据 9、注释 9、测试文件 8、正则 6、README 4、占位文本 4 等），次位为**翻译类 50 条**（其中 49 条系跨自然语言软件国际化 i18n，仅 1 条系 Python→R 代码转译），第三为**优化类 34 条**（代码重构 29、代码改进 5），第四为**维护类 26 条**（标签修订 8、README 修订 7、文档修订 4 等）；
     - **内容粒度（Table 5）**：除 1,003 条提交信息外，源码类共 **176 条**且集中于局部单元（整函数/方法 47、单文件多代码块 45、单代码块 39、跨文件多代码块 21，而整文件与整类各仅 12 条），项目资产共 **135 条**（文档 106、配置 24、资源 5）；
     - **提及目的（Table 6）**：文档与致谢披露占绝对主导（确认使用 1,236、标注缺陷修复源于 AI 代码 13、删除 Copilot 注释 2），其次为**指导与规范 53 条**（示范用例 25、项目内禁用 18、使用规制 10）、**质量保障 23 条**（请求重构/审查/改进 11、代码风险警示 10、TODO 2）与**归咎局限 4 条**（指责 Copilot 3、回滚 1）。
2. **由 AI 生成触发的“人类后续纠错链”（`ch02#L286-L296, L327-L419`, `[PDF pp. 5–6]`）**：
   - 作者区分“GenAI 任务”与“人类开发者任务”，直接捕获 **20 条由先前 GenAI 行为触发的人类补救记录**：其中 **13 条针对 AI 生成代码**（9 次修 Bug、2 次删除 AI 注释、1 次直接 `Revert 'ChatGPT'` 回滚、1 次将代码注释掉并写明 `"Note: do not trust GitHub Copilot. It may use z as up axis"` [E2]），另有 **7 条**涉及移除并手写替换“重度依赖 Copilot 导致进度缓慢繁琐”的验证模式与配置（如 `vercel/next.js` [E4]）或设定排除条款；此外多条案例显示开发者生成后仍主动向社区请求人工复核（E10、E12）。
3. **开源项目三级治理政策（13 份文档/提交，12 个仓库）与开发者问卷（$n = 8$）（RQ2，`ch03#L169-L476`, `ch04#L8-L52`, `[PDF pp. 8–10]`）**：
   - **禁止型（P1–P6）**：`jqwik-team/jqwik`（P1–P2：贡献者协议要求 100% 亲自撰写，禁止 Copilot/LLM，直指公开仓库训练的版权后果未明）、`shoelace-style/shoelace`（P3：即便修改后亦禁交 AI 代码，直言虽无法强力稽查但拒担伦理与法律风险）、`turms-im/turms`（P4：反对讨论区粘贴 ChatGPT 回复，批评其缺乏批判性思维与项目责任感并建议检测）、`katsutedev/mal4j`（P5）与 `shred/acme4j`（P6）在 PR 模板与接收标准中禁绝 AI 生成代码；
   - **限制型（P7–P10）**：`graycoreio/daffodil`（P7：PR 强制披露 AI 使用）、`owasp/wrongsecrets`（P8：警示 RLHF 可能导致敏感密钥被存储并泄露给其他租户）、`sitespeedio/sitespeed.io`（P9：不用作写代码仅写博客）、`theokanning/openai-java`（P10：允许用 ChatGPT 生成 POJO 但强调必须逐项复核 `@JsonProperty` 等高频错误）；
   - **支持型（P11–P13）**：`avaloniaui/avalonia`（P11：鼓励非英语母语者用 ChatGPT 撰写出色的 PR 描述以加速审查）、`hardisgroupcom/sfdx-hardis`（P12：部署报错排障）、`spring-projects/spring-cli`（P13：自动生成与改写 README 及 `ai add` 工具）；
   - **开发者问卷（联系 30 名贡献者回收 8 份）**：5/8 支持项目立规（聚焦训练语料无授权与生成代码许可证归属不明，如 D1、D3、D6），仅 D5 反对严管以免扼杀生产力；D4/D5/D6 支持 P7 强制披露，D6 指出披露 AI 参与比例可减少“噪音 PR（noise PRs）”并提升审查效率；D5/D6/D8 呼吁以注释、对话链接或 CC BY 4.0 方式记录提示词与来源以支撑长期维护与合规审计（作者据此在讨论中呼应 `SBOM for AI` 溯源标准，`ch05#L257-L270`）。

## 原文直引（Verbatim Quote）
> "For the 1,292 GenAI mentions we analyzed, developers mainly used GenAI tools for code generation, natural language translation, and code refactoring. Source code and documentation files were the dominant generation targets. Acknowledgment of GenAI usage was a common purpose, sometimes combined with warnings about possible negative implications. Another important purpose was regulation (see RQ2). Our analysis revealed patterns of corrective actions following code generation. Our findings show that GenAI tools are actively used in open-source software and that developers are working on guiding their usage." `[PDF p. 7, ch03_existing_guidelines_for_genai_usage.md#L142-L153]`

> "We found 13 policies and guidelines on GenAI usage in open-source software projects, including strict policies prohibiting GenAI usage, policies requiring attribution, but also guidelines encouraging contributors to use GenAI, for example, for translating natural language text. The results of our developer survey reflect the tension between anticipated productivity gains of GenAI tools and legal and ethical implications of their usage." `[PDF p. 10, ch04_impact_of_genai_usage_on_code_churn.md#L45-L52]`

> "Given our manual validation, the precision of the identified GenAI usages is high, even though the overall recall of all GenAI usages is low." `[PDF p. 15, ch07_threats_to_validity.md#L138-L140]`

## 语境说明与局限提示
本论断刻画的是 2023 年至 2024 年初（第一代 ChatGPT/Copilot 时期）开源社区自发涌现的披露规范与治理雏形，使用时须注意三重边界：（1）**高精度、低召回的自选择偏差**：开发者更倾向于在翻译、注释、PR 描述等“安全/琐碎”任务中公开承认使用 GenAI，而在核心业务逻辑或实施严禁政策的仓库中更可能隐瞒不报，因此任务频次反映的是“愿意披露的下界”而非真实使用全貌（`ch07#L109-L133`）；（2）**样本量边界**：RQ2 仅覆盖 12 个仓库的 13 份规则文本及 8 份开发者问卷回复（未向非贡献者展示支持型政策以聚焦治理张力，`ch03#L193-L200`, `ch08#L34-L37, L52-L55`），其结构在 2024–2026 年已进一步演化为 Gentoo/Zig/QEMU/Linux Kernel DCO/Ghostty 等更具法律刚性的头部基础设施守门规约（参见 `CLM-oss-policies-2024-2026-gentoo-zig-kernel-ghostty-dco-and-curl`）；（3）**未覆盖 PR 审查讨论区**：本研究聚焦纳入版本控制的源码注释、文档与提交信息，尚未系统挖掘 GitHub PR 评审对话与 Issue 讨论流（`ch08#L153-L159`）。
