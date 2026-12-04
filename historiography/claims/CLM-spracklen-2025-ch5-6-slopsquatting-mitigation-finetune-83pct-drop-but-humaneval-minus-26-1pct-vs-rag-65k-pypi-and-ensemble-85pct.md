---
id: CLM-spracklen-2025-ch5-6-slopsquatting-mitigation-finetune-83pct-drop-but-humaneval-minus-26-1pct-vs-rag-65k-pypi-and-ensemble-85pct
scholar: SCH-dhuri-spracklen-agent-security
local_source_path: "sources/articles/spracklen_2025_we_have_a_package_for_you_slopsquatting/ch06_discussion_and_conclusion.md#L7-L90"
entities:
  - CON-vibe-coding-and-agentic-verification-tax
  - CON-ai-sop-and-prompt-taylorism
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
debates:
  - DEB-software-engineering-labor-process-and-ai-coding
---

# CLM-spracklen-2025-ch5-6-slopsquatting-mitigation-finetune-83pct-drop-but-humaneval-minus-26-1pct-vs-rag-65k-pypi-and-ensemble-85pct

## [T1] Spracklen等(2025)第5–6节测得包幻觉缓解的残酷权衡：56万样本微调令DeepSeek幻觉率骤降83%(16.14%→2.66%)、三法集成降85%，但HumanEval pass@1暴跌-26.1pp(51.4%→25.3%)。
[T1] Spracklen等(2025)第5–6节测得包幻觉缓解的残酷权衡：56万样本微调令DeepSeek幻觉率骤降83%(16.14%→2.66%)、三法集成降85%，但HumanEval pass@1暴跌-26.1pp(51.4%→25.3%)。

## [T2] 论断展开与一手引证

### 1. 三类前生成缓解方案横向评测（`ch05_mitigation.md#L72-L110`；`ch06_discussion_and_conclusion.md#L20-L65`）
- 指出纯事后白名单过滤易被攻击者抢注幻觉包绕过，遂在 DeepSeek Coder 6.7B（基线幻觉率 `16.14%`）与 CodeLlama 7B（基线 `26.28%`）上测试三种前生成策略：
  - **RAG**（基于前 `20,000` 个热门 PyPI 包构建 `65,000` 条语义问答库）：幻觉率分别降至 **`12.24%`** 与 **`13.40%`**。
  - **自精炼（最多 `5` 轮）**：DeepSeek 降 `19%` 至 `13.04%`，CodeLlama 仅降 `3%` 至 `25.51%`。
  - **监督微调（`560,000` 条有效样本）与三法集成**：微调将 DeepSeek 幻觉率骤降 **`83%`** 至 **`2.66%`**（CodeLlama 降至 `10.27%`）；三法集成进一步把两模型分别压低 **`85%`**（`2.40%`）与 **`64%`**（`9.32%`）。

### 2. 安全收益背后的代码质量崩塌（`#L66-L90`）
- HumanEval 基准测试揭示微调付出了沉重代价：DeepSeek Coder `pass@1` 从 **`51.4%` 暴跌 `-26.1` 个百分点至 `25.3%`**，CodeLlama 从 `19.6%` 跌至 `16.4%`（`-3.1` pp），暴露出“去幻觉”与“保代码能力”之间的尖锐工程张力。
