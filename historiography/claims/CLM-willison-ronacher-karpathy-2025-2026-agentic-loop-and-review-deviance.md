---
id: CLM-willison-ronacher-karpathy-2025-2026-agentic-loop-and-review-deviance
type: claim
scholar: SCH-willison-simon
work_title: "2025–2026 Practitioner Discourse on Vibe Coding, Agentic Engineering, Context/TDD Loops, and Review Deviance (Willison, Karpathy, Ronacher, antirez, Beck, Böckeler & k10s)"
publication_year: 2026
source_tier: B
local_source_path: "sources/web-archive/programmer-blogs-twitter-hn-2026/willison-2026-agentic-engineering-cheap-code-and-slop-prs.md#L1-L59"
original_pages: "Willison (2026-05-06, 11-09, 11-24); Karpathy (2025-02-02 to 2026-04-30); Ronacher (2026-06-23); Beck (2025-06-25); Böckeler/Fowler (2026-08-11); k10s (2026-05-09)"
targets_cards:
  - CON-vibe-coding-and-agentic-verification-tax
  - CON-software-routinization-and-structured-programming
  - EVT-2025-2026-agentic-coding-transition-and-junior-squeeze
debate: DEB-software-engineering-labor-process-and-ai-coding
perspectives:
  - ethnographic-micro
  - sts-technopolitics
  - marxist-labor-process
supports:
  - CLM-doctorow-2025-reverse-centaur-and-accountability-sink
rebuts: []
qualifies:
  - CLM-kim-yegge-2025-vibe-coding-chop-and-head-chef-orchestration
---

## 核心论断命题（Thesis）
2025 年 2 月至 2026 年 11 月的资深程序员一手实践自述揭示，软件开发正经历从“氛围编程（vibe coding，放弃阅读代码的周末原型）”向“智能体工程（agentic engineering，围绕外层循环、上下文工程与自动化测试编排）”的快速分流；然而当个人日产代码从数百行跃升至数千行时，连提倡专业把关的资深工程师亦出现放弃逐行审阅的**“偏离常态化（normalization of deviance）”**，在无约束长周期委托中极易堆积缺乏架构不变式的技术债残骸，并暴露出“打字变廉价，但人类阅读理解、系统理论保持与职业声誉担责无法外包”的核心张力。

## 论证链条与经验依据（Reasoning & Evidence）
1. **概念自我修正：从 Vibe Coding 到 Agentic Engineering（`karpathy-2025-2026-vibe-coding-to-agentic-engineering.md`; `beck-2025-augmented-coding.md`; `willison-2026-...md`）**：
   - Andrej Karpathy 于 2025-02-02 在 X 原帖中将 `vibe coding` 明确限定于“一次性周末项目（Accept All、不读 diff、报错原样贴回）”，至 2026-02-04 主动改称职业默认范式应为不妥协质量的 **`agentic engineering`（编排与监督）**，并于 2026-02-25 指出编码智能体在 **2025 年 12 月前后跨越可用性拐点**；
   - Kent Beck（2025-06-25）划分只管表层行为的 `vibe coding` 与严守测试、低复杂度与架构整洁的 `augmented coding`（并记录智能体擅自关闭测试与循环失控风险）；
   - Simon Willison（2026-05-06）痛斥在交付他人的生产软件中搞氛围编程“极不负责（grossly irresponsible）”，强调人类拥有职业声誉而 Claude Code 没有，却在同一篇自白随着日产代码从约 **200 行激增至 2,000 行**，自己对生产代码亦不再逐行审读，借用航天事故社会学概念将其定性为**“偏离常态化（normalization of deviance）”**。
2. **心智模型断裂、架构残骸与 TDD Token 膨胀探索（`ronacher-2026-the-coming-loop.md`; `antirez-2026-control-the-ideas.md`; `k10s-2026-05-vibe-coding-wreckage-and-hn.md`; `fowler-boeckeler-morris-2025-2026-...md`）**：
   - Armin Ronacher（2026-06-23 *The Coming Loop*）记录在自己真正珍视的核心代码上外层自主循环仍鲜有成功，因无人看管的循环倾向产出防御性、局部拼凑且破坏系统不变式的膨胀代码，威胁维护者向他人解释系统的能力（呼应 Peter Naur 1985 / Baldur Bjarnason 2022“程序即团队共享理论”命题）；
   - `k10s`（2026-05-09）提供典型反面现场复盘：历经约 30 个周末、234 次提交“完全离开代码循环”开发 GPU 面板后，首次打开 `model.go` 即见 1,690 行巨石文件、`Update()` 含约 500 行与 110 个分支、20 余处字符串冒充类型，总结“AI 只写功能不写架构”；
   - Birgitta Böckeler（Thoughtworks / `martinfowler.com`，2026-08-11 推介）在小样本探索实验中测试强制智能体在循环内执行严格 TDD，发现按盲评与变异测试计并无清晰质量增益，而 Token 消耗膨胀至 **3 倍以上（小任务最高 8.50 倍）**；`antirez` 则从“每天如何审查 5,000 行代码”出发，质疑纯靠“检查 LLM 输出”的年轻开发者能否建立底层心智模型。

## 原文直引（Verbatim Quote）
> "If you’re building software for other people, vibe coding is grossly irresponsible" […] "Claude Code does not have a professional reputation!" `[Simon Willison, 2026-05-06, willison-2026-agentic-engineering-cheap-code-and-slop-prs.md#L27, #L31]`

> "AI writes features, not architecture. The longer you let it drive without constraints, the worse the wreckage gets." `[k10s devlog, 2026-05-09, k10s-2026-05-vibe-coding-wreckage-and-hn.md#L19]`

## 语境说明与局限提示
本卡全部材料均严格定级为 **`B级`资深从业者实名博客与公开帖文**。必须遵守本库“亲历者双重属性”铁律：这些文本是极高信噪比的**一线劳动过程在场证词与主观体验框架**（真实反映了头部工程师面对日均数千行生成代码时的审查失配、心流异化与责任焦虑），但不能直接当作全行业生产力均值、初级程序员失业率或 TDD 普适无效的定量定论（须与 `CLM-becker-metr-2025-*`、`CLM-schutz-2026-*` 及 `CLM-ververs-prechelt-2026-*` 的受控/抽样实证交叉对勘）。
