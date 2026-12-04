# RN-wave64: Schutz等(2026)脑电“氛围悖论”、Spracklen等(2025)幻觉包缓解精度权衡与Ververs等(2026)242人协作语义谱系

## 1. Schutz, Choudhuri & Sarma 等 (2026) 引言与综述：EEG 揭示“氛围悖论”
- 来源：`sources/articles/schutz_2026_vibe_paradox_eeg_vibe_coding/ch00_pages_1-12.md#L15-L180`。
- 俄勒冈州立大学与 OpenBCI 开展 `11` 人、`22` 场交叉实验（GitHub Copilot Chat 对 Cursor Agent；个人项目对遗留代码库），采集 **`7,924` 个 EEG 数据点、`984` 次屏幕活动转换与 `141` 条提示词**。
- 直接证伪“氛围编程”两大直觉：（1）委派智能体后，即便面对**个人自有项目**，开发者的脑电趋近-回避动机（AW）仍停留在中性附近，呈现**“兴趣萎缩（interest atrophy）”**；（2）认知负荷不仅未降反而高于非智能体 AI；（3）交互层级上移至应用行为验证，且在遗留库使用智能体者反常地报告了更高的 AI 信任（自动化自满）。结论：**智能体省下的敲键功夫，正以动机投入萎缩与认知负荷上升为代价**（实质脱离 / material disengagement）。

## 2. Spracklen 等 (2025) 第 5–6 节：包幻觉缓解策略的“精度-安全”残酷权衡
- 来源：`sources/articles/spracklen_2025_we_have_a_package_for_you_slopsquatting/ch05_mitigation.md#L22-L110` 与 `ch06_discussion_and_conclusion.md#L7-L90`。
- 指出纯白名单后过滤易被攻击者抢注绕过，重点评估三种前生成缓解方案（DeepSeek Coder 6.7B 基线幻觉率 `16.14%`、CodeLlama 7B 基线 `26.28%`）：
  - **RAG**（基于前 `20,000` 个热门 PyPI 包生成 `65,000` 条语义问答向量库）：DeepSeek 降至 `12.24%`、CodeLlama 骤降至 `13.40%`。
  - **自精炼（Self-Refinement，最多 `5` 轮）**：DeepSeek 降 `19%` 至 `13.04%`，CodeLlama 仅降 `3%` 至 `25.51%`。
  - **监督微调（`560,000` 条有效样本）**：DeepSeek 幻觉率暴降 **`83%`** 至 `2.66%`（优于所有 ChatGPT 模型），三法集成更将两模型分别降 **`85%`**（`2.40%`）与 **`64%`**（`9.32%`）；但致命代价是 **HumanEval `pass@1` 分别暴跌 `-26.1` 个百分点（`51.4% → 25.3%`）与 `-3.1` 个百分点（`19.6% → 16.4%`）**。

## 3. Ververs, Dadkhah & Prechelt (2026) 第 8 节：分工（DIVIDE）与协作（COLLAB）的质性谱系
- 来源：`sources/articles/ververs_prechelt_2026_developers_split_roles_coding_agent/ch08_8_results_3_notions_of_collaboration.md#L9-L135`。
- 表 6 量化显示：面对熟悉易验证任务（`DC01`），仍有 **`34%`** 使用者（`n=160`）与 `31%` 非使用者倾向协作而非纯委派（`59%` 分工）；面对陌生微妙任务（`DC02`），高达 **`78%`** 使用者与 `67%` 非使用者选择协作。
- 质性编码提炼 `collab-if-*`（5 码）、`collab-by-*`（8 码）、`collab-for-*`（9 码）三大族，最常见协作范式依次为：（1）**盘问式理解（`collab-by-interview`）**——先让智能体出原型再不断追问直至彻底理解；（2）**人类最高权威（`collab-by-humanauthority`）**——“我始终拥有最终决定权”；（3）**逐项审批（`collab-by-approval`）**，并伴随明确的对过度依赖与技能退化的恐惧（`preference-keepskill`）。
