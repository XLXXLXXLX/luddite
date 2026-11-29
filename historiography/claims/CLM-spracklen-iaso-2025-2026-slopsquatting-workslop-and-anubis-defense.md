---
id: CLM-spracklen-iaso-2025-2026-slopsquatting-workslop-and-anubis-defense
type: claim
scholar: SCH-iaso-xe
work_title: "We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs (Spracklen, Wijewickrama, Sakib, Maiti, Viswanath & Jadliwala, 2025, arXiv:2406.10279v3 / USENIX Security)"
publication_year: 2025
source_tier: A
local_source_path: "sources/articles/spracklen_2025_we_have_a_package_for_you_slopsquatting/ch04_evaluation_results.md#L46-L125"
original_pages: "pp. 1–20 (PDF pp. 1–20)"
targets_cards:
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
  - CON-vibe-coding-and-agentic-verification-tax
debate: DEB-software-engineering-labor-process-and-ai-coding
perspectives:
  - quantitative-cliometric
  - sts-technopolitics
  - weberian-institutional
supports:
  - CLM-oss-policies-2024-2026-gentoo-zig-kernel-ghostty-dco-and-curl
  - CLM-liu-2026-copilot-or-culprit-ai-oss-bug-reporting-burden
rebuts: []
qualifies:
  - CLM-peng-2023-copilot-rct-sandbox-speedup-and-heterogeneity
---

## 核心论断命题（Thesis）
代码生成大语言模型（LLMs）与开放包托管公地（PyPI / npm）的耦合催生了一种系统性、持久且无法靠传统解码调参或简单仓库白名单根除的软件供应链威胁——**包幻觉混淆攻击（Package Hallucination Attack，开源安全界据以命名为 `Slopsquatting`）**：跨 16 款主流商业与开源模型生成的 **576,000 份** Python/JavaScript 代码样本实测表明，模型推荐的 223 万个软件包中高达 **`19.7%`（440,445 个，含 205,474 个唯一虚构包名）** 根本不存在（商业模型平均至少 `5.2%`，开源模型达 `21.7%`）；更重要的是，**`58%` 的幻觉包在 10 次重复询问中持续复现（`43%` 10 次全中）**、调整 `top-p`/`top-k`/`min-p` 解码策略反而令幻觉微升 `1.16%`，且后置比对仓库主表的过滤防线因攻击者可抢先注册同名恶意包进入“允许列表”而彻底失效，将隐蔽的安全核验成本转嫁给下游开发者与开源基础设施。

## 论证链条与经验依据（Reasoning & Evidence）
1. **576,000 份代码样本与 1,152,000 次包提取查询的全景基线（`ch03#L18-L254`, `ch04#L46-L125`, `ch13#L136-L417`, `[PDF pp. 5–7, 20]`）**：
   - 结合 Stack Overflow 高赞真实编程问题与基于前 5,000 个热门 PyPI/npm 包描述生成的编码任务（均按“2023 近期”与“2023 前全时段”对半分层），对 EvalPlus 排名领先的 **16 款现成大模型**（GPT-4、GPT-4 Turbo、GPT-3.5 Turbo 及 13 款 CodeLlama / DeepSeek / WizardCoder / Magicoder / Mistral / Mixtral / OpenChat 开源权重模型）开展 30 轮测试，生成 **576,000 份代码样本**。
   - 鉴于源码中 `import`/`require` 仅指向无命名空间保护的模块名而非包名（Appendix G），采用自然生成 `pip/npm install` 命令（占总输出 `7%`）及两类模拟开发者追问模型的启发式提取出 **223 万个推荐包**，对照 `2024-01-10` PyPI（57.3 万包）与 npm（510 万包）主表确认为 **440,445 个幻觉实例（`19.7%`）与 205,474 个唯一虚构包名**（若主表已混入抢注包只会减少检出，故属严格下界）。商业 GPT 系列平均幻觉率 **`5.2%`**（GPT-4 Turbo 最低 `3.59%` Python / `4.00%` JS），开源模型均值高达 **`21.7%`**（CodeLlama 7B 在 Python 达 `26.12%`、在 JS 高达 **`35.71%`**）；Python 总体幻觉率（`15.8%`）低于 JavaScript（`21.3%`）。
2. **解码策略失效、时间截止惩罚与高复现可武器化特征（`ch04#L128-L679`, `[PDF pp. 8–11]`）**：
   - **高概率确定性幻觉**：升温至 >1 使幻觉激增，但收紧 `top-p`、`top-k`、`min-p` 采样阈值反令幻觉率平均上升 `1.16%`；对 500 个触发幻觉的提示重复测试 10 次发现 **`43%` 在全部 10 次查询中 100% 重复吐出同一虚构包名**（`58%` 重复 >1 次），证明幻觉并非低概率尾部采样噪声，而是连贪婪解码都会稳定产出的可预测靶标。面对过去一年新涌现主题（recent 集），16 款 Python 模型幻觉率一致上浮（平均高出 `10%`）。
   - **非拼写笔误与单模型指纹**：76,489 个 Python 幻觉包对最近邻真实包的 Levenshtein 距离中，仅 **`13.4%`** 为 1–2 字符的近似拼写错（typosquatting 范畴），高达 **`48.6%` 距离 ≥6**（`20.2%` ≥10）；`81%` 的唯一幻觉包仅出现在单一模型中；2020–2022 年间从 PyPI 删除的 12,871 个历史包仅占幻觉产出的 **`0.17%`（133 个）**，而跨语言张冠李戴把合法 npm 包当成 Python 包推荐占 **`8.7%`（6,705 个）**。
3. **防御困境：白名单旁路与微调折损代码质量的权衡（`ch05#L14-L110`, `ch06#L7-L90`, `[PDF pp. 12–13]`）**：
   - 后置交叉比对合法包主表无法防御抢注攻击（攻击者一旦注册同名恶意包即自动进入白名单）。
   - 尽管 GPT-4 Turbo（`0.89`）、GPT-3.5（`0.82`）与 DeepSeek（`0.81/0.78`）事后自检自身幻觉包准确率超 `75%`，且结合 RAG（6.5 万条 PyPI 向量语句）、5 轮自检重生成与 56 万条净样本监督微调的集成方案可将 DeepSeek 6.7B 与 CodeLlama 7B 的幻觉率分别削减 **`85%`（`16.14% → 2.40%`）与 `64%`（`26.28% → 9.32%`）**，但单独监督微调在把 DeepSeek 幻觉压低至 `2.66%` 的同时，令其 **HumanEval `pass@1` 功能正确率从 `51.4%` 腰斩至 `25.3%`（暴跌 `-26.1` 个百分点）**。

## 原文直引（Verbatim Quote）
> "Our findings reveal that that the average percentage of hallucinated packages is at least 5.2% for commercial models and 21.7% for open-source models, including a staggering 205,474 unique examples of hallucinated package names, further underscoring the severity and pervasiveness of this threat." `[PDF p. 1, ch00_introduction.md#L39-L44]`

> "Our results show that only 13.4% (10,263 of 76,489) have a Levenshtein distance of 1 or 2. Another 37.9% (29,025 of 76,489) of packages registered a score between 3 and 5, which would indicate two words with a common root word or concept that still differ significantly." `[PDF p. 11, ch04_evaluation_results.md#L598-L603]`

> "A straightforward approach to address package hallucinations could be to cross-reference a master list of valid packages with the model’s output, thereby eliminating any incorrect package names. This type of filtering method is ineffective as a defense strategy, as an attacker could immediately publish a hallucinated package to the repository and be subsequently included in the “allow” list." `[PDF p. 12, ch05_mitigation.md#L22-L28]`

> "Further research is needed to develop fine-tuning methods that minimize hallucinations without compromising quality. In the meantime, RAG and self-refinement offer promising alternatives." `[PDF p. 13, ch06_discussion_and_conclusion.md#L77-L80]`

## 语境说明与局限提示
本研究（2024 年 6 月初版预印、2025 年 3 月 v3 修订并发表于 *USENIX Security*）提供了大模型“包幻觉”供应链风险的首份大规模定量基准，Python 安全维护者 Seth Larson 与依赖链研究者 Andrew Nesbitt 随后将利用此类持久幻觉包名抢注投毒的攻击方式概括为 **`Slopsquatting`**（参见本库 `sources/web-archive/programmer-blogs-twitter-hn-2026/willison-2026-agentic-engineering-cheap-code-and-slop-prs.md#L57-L59` 归档索引）。在知识库宏观脉络中，它与开源维护者抗击低质 AI 补丁/漏洞报告（`workslop` / `AI slop`）的三级贡献门禁及独立基础设施工程师（如 Xe Iaso 开发工作量证明反爬网关 `Anubis` 护卫开源托管站）共同构成了 2024–2026 年开源公地的防御光谱。口径与局限提示：（1）本卡全部定量统计严格锚定 Spracklen et al. (2025) 对 2024 年初 16 款模型（GPT-3.5/4/4-Turbo 及 GPTQ 量化开源权重模型）在 Python/JavaScript 上的受控实验，新一代具备联网搜索工具调用能力的编码智能体幻觉率可能发生迁移（尽管 Dhuri 2026 在 `PK01` 边界测试中仍观测到 Codex CLI 将虚构包写入依赖）；（2）出于学术伦理，作者未在 PyPI 实际上传空包测算真实开发者中招下载率，亦未公开 20.5 万个虚构包名清单。
