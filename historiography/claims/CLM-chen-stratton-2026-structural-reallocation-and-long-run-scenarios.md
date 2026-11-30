---
id: CLM-chen-stratton-2026-structural-reallocation-and-long-run-scenarios
type: claim
scholar: SCH-chen-stratton
work_title: "Artificial Intelligence in the Firm: Bottlenecks in Software Production"
publication_year: 2026
source_tier: A
perspectives: ["quantitative-cliometric", "weberian-institutional"]
local_source_path: "sources/articles/chen_stratton_2026_ai_in_the_firm_bottlenecks/ch06_model_estimation_and_future_impacts.md#L109-L282"
original_pages: "pp. 42-46"
targets_cards: ["THE-task-displacement-and-reinstatement", "CON-deskilling-labor-process", "CON-vibe-coding-and-agentic-verification-tax"]
debate: DEB-automation-productivity-bandwagon
supports: ["CLM-acemoglu-2024-hulten-theorem-modest-ai-tfp-gains", "CLM-acemoglu-restrepo-2019-task-content-displacement-vs-reinstatement"]
rebuts: []
qualifies: ["CLM-autor-2024-ai-expertise-democratization-hypothesis"]
---

## 核心论断命题（Thesis）
通过最小距离法将企业级事件研究矩拟合至两阶段互补生产模型后，AI 编码智能体真实编码生产率实增 `+73.7%`，但企业被迫将大量内部工时由编码转向审查（编码劳动 `-22.7%`、审查劳动 `+43.4%`）；在长期用工可调情景下，由于软件产品需求弹性普遍低于就业扩张临界值（`ε = 3.68`），技术进步将同时推高产出并压缩总就业，且 2031 年就业降幅究竟停留在 `-10.3%` 还是深跌 `-76.2%`，关键取决于 AI 能否攻克审查瓶颈。

## 论证链条与经验依据（Reasoning & Evidence）
1. **结构参数反推与过度识别检验（Table 5）**：利用 6 个实证矩（代码产出、审查产出、审查生产率、软件产出、积压斜率与等待斜率）估计 4 个自由参数，过度识别检验 `J = 2.914`（`p = 0.233`）不能拒绝排队结构模型。估计结果为：`d ln A_C = +0.552***`（编码生产率 **`+73.7%`**）、`d ln A_R = -0.073`（审查生产率 **`-7.0%`**，不显著）、`d ln L_C = -0.257***`（编码劳动 **`-22.7%`**，占比由 `0.657` 降至 `0.508`）、`d ln L_R = +0.361***`（审查劳动 **`+43.4%`**，占比由 `0.343` 升至 `0.492`）、`d ln n = +0.159`（单位软件产出所需代码变更 **`+17.3%`**）。编码生产率冲击向最终产出的对数传导率仅 `0.233`，落差中 **`62.4%`** 由生产瓶颈（劳动撤出编码 + 积压未合并）解释，**`37.6%`** 由残差碎片化/其他下游瓶颈解释（`ch06` pp. 41–43, Table 5 p. 63）。
2. **中期内部重配已近饱和，长期就业走向由产品需求弹性主导（Table 6）**：若总人力不变，企业当前 `0.508 / 0.492` 分配已极接近均衡点 `0.506 / 0.494`，继续内部调配仅能将最终产出由 `+13.7%` 微抬至 `+14.1%`。一旦放开长期雇佣调整，总就业净增要求产品需求价格弹性 `ε > 3.68`（编码就业净增需 `ε > 6.83`）。但既有文献测算的软件产品需求弹性集中于 `1.50–3.73`（均值 `ε = 2.27`），几乎全部低于临界值；在均值弹性下，模型预测最终产出 `+16.1%`、总就业 **`-13.2%`**（编码劳动 `-33.2%`，审查劳动反增 `+24.9%`）（pp. 43–44, Table 6 p. 64）。
3. **2031 年外推模拟：基准能力跃升与真实生产率滞后、审查瓶颈的决定性分化**：结合 METR 任务时长指数翻倍轨迹（约每 129 天翻倍），实验室基准在助手与智能体中位采纳期之间暴涨 `8.43` 倍，而真实企业编码生产率仅增 `1.74` 倍（累计较 AI 前达 `2.34` 倍）；按此斜率外推至 2031 年 `A_C` 达基线 `41` 倍。若审查生产率 `A_R` 停滞，2027 年底产出即在 **`+57.8%`** 见顶、2028 年底触及审查人力上限，2031 年就业仅降 **`-10.3%`**；若 `A_R` 与 `A_C` 同步提速，2031 年产出可达 **`+341.4%`**，但总就业将暴跌 **`-76.2%`**（pp. 45–46）。

## 原文直引（Verbatim Quote）
> "Taking these estimates together, we observe a pass-through rate of the coding productivity shock to final output of 0.233 in log points: an increase in coding productivity of 73.7% leads to an increase in final output of 13.7%. More specifically, we can break down the pass-through of the coding gain to final output as follows. Of the difference between these outcomes, 62.4% can be explained by the production bottleneck — labor withdrawn from coding, together with the code that accumulates in the backlog rather than being merged — and 37.6% by the residual fragmentation term." `[p. 42]`

> "At the mean of the estimates, we would expect to observe an increase in output of 16.1% and a decrease in overall employment of 13.2%. Specifically, this decline comes from a fall in coding employment of 33.2%, while review labor still increases by 24.9% — demonstrating that the labor reallocation goes towards the bottleneck. In other words, the model implies that the firm ships more with fewer engineers, and that engineering work shifts towards review rather than code writing." `[p. 44]`

## 语境说明与局限提示
作者将 `A_R` 固定与 `A_R` 同步提速界定为长期影响的“上下界”：模型仅包含编码与审查两项投入，抽象掉了需求决策、客户沟通、端到端测试等同样难以自动化的环节，因此 `-76.2%` 就业降幅属于极端上界；此外，Table 6 引用的需求弹性来自移动应用、零售软件与主机游戏（未必完全等同企业级 SaaS），且长期外推高度依赖 METR 指数趋势持续成立的假设。
